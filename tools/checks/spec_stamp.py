#!/usr/bin/env python3
"""spec-stamp check. For every screens/<name>/spec.md:
 - front matter rev equals the newest row of the rev log, and prototype_build equals tokens.json source;
 - each screen render record, when present, carries the same pinned prototype hash;
 - every rule has rule, states, tokens, measures; tokens exist; every pair is a declared contrast pair;
 - every `measures: yes` rule has an entry in frames/metrics.json;
 - every `uses` component has a row in components/components.md;
 - every state has its fixture and a frame per platform and theme, listed in frames/frames.json;
 - metrics.json, frames.json and every fixture carry the screen's rev (an integer applies to a single screen; with several screens
   use an object {screen: rev}).
Then, across all screens together:
 - every rule in metrics.json belongs to some spec, every frame in frames.json is asked for by some state row,
   every PNG under frames/ is listed in frames.json, and every listed frame has the right sha256 and size and matches
   metrics.json frame_sizes or a state-specific reference size."""

import hashlib, re, struct, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, Report, load_json


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = {}
    for ln in (m.group(1) if m else "").splitlines():
        k, _, v = ln.partition(":")
        fm[k.strip()] = v.strip()
    rules = {}
    for block in re.split(r"\n### ", text)[1:]:
        head, _, body = block.partition("\n")
        rid = head.split()[0]
        d = {}
        for ln in body.splitlines():
            mm = re.match(r"- (\w+): (.*)", ln)
            if mm:
                d[mm.group(1)] = mm.group(2).strip()
        if rid in rules:
            raise ValueError(f"duplicate rule id: {rid}")
        rules[rid] = d
    states = []
    sec = re.search(r"## States\n(.*?)\n## ", text, re.S)
    for ln in (sec.group(1) if sec else "").splitlines():
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if (
            len(cells) >= 5
            and cells[0] not in ("id", "---")
            and not cells[0].startswith("-")
        ):
            states.append(cells)
    revs = [
        int(x) for x in re.findall(r"^\| (\d+) \| \d{4}-\d{2}-\d{2} \|", text, re.M)
    ]
    return fm, rules, states, revs


def rev_of(obj, screen):
    r = obj.get("spec_rev")
    return r.get(screen) if isinstance(r, dict) else r


def check_render_pin(rep, frames, screen, expected_build):
    records = frames.get("screen_render")
    if records is not None and records.get(screen, {}).get("sha256") != expected_build:
        rep.error(f"{screen}: screen_render sha256 differs from pinned prototype_build")


def self_test():
    rep = Report("spec-stamp self-test")
    for record, should_fail in (({"sha256": "pin"}, False), ({"sha256": "other"}, True), ({}, True)):
        example = Report("example")
        check_render_pin(example, {"screen_render": {"screen": record}}, "screen", "pin")
        if bool(example.errors) != should_fail:
            rep.error(f"unexpected render pin result for {record}")
    return rep.finish()


def main():
    rep = Report("spec-stamp")
    tokens = load_json(ROOT / "tokens" / "tokens.json")
    source = tokens["source"]
    if source.get("screen_builds") and source["note"].count(
        "Screen frames and measurements identify the pinned build in screen_builds."
    ) != 1:
        rep.error("tokens source note must mention screen_builds exactly once")
    names = set(tokens["dimensions"]) | set(tokens["colors"]) | set(tokens["shadows"])
    pairs = {f"{p['fg']}/{p['bg']}" for p in tokens["contrast_pairs"]}
    comps = set(
        re.findall(
            r"^\| ([a-z0-9-]+) \|",
            (ROOT / "components" / "components.md").read_text(),
            re.M,
        )
    ) - {"id"}
    metrics = load_json(ROOT / "frames" / "metrics.json")
    frames = load_json(ROOT / "frames" / "frames.json")
    all_rules, all_frames = set(), set()
    specs = sorted((ROOT / "screens").glob("*/spec.md"))
    for spec in specs:
        screen = spec.parent.name
        text = spec.read_text(encoding="utf-8")
        if re.search(r"(?m)^\|[^\n]*\|\n\n+(?=\|)", text):
            rep.error(f"{screen}: blank line inside table")
        try:
            fm, rules, states, revs = parse(text)
        except ValueError as exc:
            rep.error(f"{screen}: {exc}")
            continue
        rev = int(fm.get("rev", 0))
        if not revs or max(revs) != rev:
            rep.error(
                f"{screen}: front matter rev {rev} is not the newest rev-log row {max(revs) if revs else None}"
            )
        expected_build = tokens["source"].get("screen_builds", {}).get(
            screen, tokens["source"]["build_sha256"]
        )
        if (fm.get("prototype_build") != expected_build
            or frames.get("screen_builds", {}).get(screen, frames["source_build"]["sha256"]) != expected_build
            or metrics.get("screen_builds", {}).get(screen, metrics["source_build"]["sha256"]) != expected_build):
            rep.error(f"{screen}: prototype_build differs from frame or metrics source")
        check_render_pin(rep, frames, screen, expected_build)
        for c in [x.strip() for x in fm.get("uses", "").split(",") if x.strip()]:
            if c not in comps:
                rep.error(f"{screen}: uses {c!r}, not in components.md")
        for rid, d in rules.items():
            if rid in all_rules:
                rep.error(f"duplicate rule id across specs: {rid}")
            all_rules.add(rid)
            for k in ("rule", "states", "tokens", "measures"):
                if k not in d:
                    rep.error(f"{rid}: missing {k}")
            for t in [x.strip() for x in d.get("tokens", "").split(",") if x.strip()]:
                if t not in names:
                    rep.error(f"{rid}: unknown token {t!r}")
            for p in [x.strip() for x in d.get("pairs", "").split(",") if x.strip()]:
                if p not in pairs:
                    rep.error(f"{rid}: pair {p} is not a declared contrast pair")
            if d.get("measures") == "yes" and rid not in metrics["rules"]:
                rep.error(f"{rid}: measures yes but no entry in frames/metrics.json")
        for who, obj in (("metrics.json", metrics), ("frames.json", frames)):
            if rev_of(obj, screen) != rev:
                rep.error(
                    f"{who} spec_rev for {screen} is {rev_of(obj, screen)}, spec rev is {rev}"
                )
        for sid, fx, plats, themes, _ in states:
            fpath = ROOT / "fixtures" / screen / fx
            if not fpath.is_file():
                rep.error(f"state {sid}: fixture {fx} missing")
            else:
                fxd = load_json(fpath)
                if not isinstance(fxd, dict) or fxd.get("spec_rev") != rev:
                    rep.error(f"{fx}: not an object carrying spec_rev {rev}")
            for p in [x.strip() for x in plats.split(",")]:
                for th in [x.strip() for x in themes.split(",")]:
                    key = f"{screen}/{sid}--{p}--{th}.png"
                    all_frames.add(key)
                    if (
                        key not in frames["frames"]
                        or not (ROOT / "frames" / key).is_file()
                    ):
                        rep.error(f"missing frame {key}")
        items = load_json(ROOT / "fixtures" / screen / "items.json")
        if not isinstance(items, dict) or items.get("spec_rev") != rev:
            rep.error(f"items.json: not an object carrying spec_rev {rev}")
        rep.note(f"{screen}: {len(rules)} rules, {len(states)} states")
    # global catalogs against all screens together
    for rid in sorted(set(metrics["rules"]) - all_rules):
        rep.error(f"metrics.json has {rid}, which no spec defines")
    listed = set(frames["frames"])
    for extra in sorted(listed - all_frames):
        rep.error(
            f"frame {extra} is listed in frames.json but no state row asks for it"
        )
    on_disk = {
        p.relative_to(ROOT / "frames").as_posix()
        for p in (ROOT / "frames").rglob("*.png")
    }
    for extra in sorted(on_disk - listed):
        rep.error(f"frames/{extra} is on disk but not listed in frames.json")
    for key in sorted(listed):
        path = ROOT / "frames" / key
        if not path.is_file():
            rep.error(f"{key} listed in frames.json but not on disk")
            continue
        data = path.read_bytes()
        f = frames["frames"][key]
        if hashlib.sha256(data).hexdigest() != f["sha256"]:
            rep.error(f"{key}: sha256 differs from frames.json")
        w, h = struct.unpack(">II", data[16:24])
        if (w, h) != (f["width"], f["height"]):
            rep.error(
                f"{key}: size {w}x{h} differs from frames.json {f['width']}x{f['height']}"
            )
        state = f"{f['screen']}/{f['state']}"
        state_sizes = metrics.get("state_frame_sizes", {}).get(state, {})
        want = state_sizes.get(f["platform"], metrics["frame_sizes"].get(f["platform"]))
        if want != [f["width"], f["height"]]:
            rep.error(
                f"{key}: frames.json size {f['width']}x{f['height']} differs from metrics.json reference size {want}"
            )
    rep.note(f"{len(listed)} frames")
    return rep.finish()


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
