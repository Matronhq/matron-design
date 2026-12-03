#!/usr/bin/env python3
"""spec-stamp check. For every screens/<name>/spec.md:
 - front matter rev equals the newest row of the rev log, and prototype_build equals tokens.json source;
 - every rule has rule, states, tokens, measures; tokens exist; every pair is a declared contrast pair;
 - every `measures: yes` rule has an entry in frames/metrics.json and every metrics rule is in the spec;
 - every `uses` component has a row in components/components.md;
 - every state has its fixture and a frame per platform and theme, listed in frames/frames.json with the right sha256 and size, matching\n   metrics.json frame_sizes, and no frame is unlisted;
 - metrics.json, frames.json and every fixture carry the spec's rev."""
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
        rules[rid] = d
    states = []
    sec = re.search(r"## States\n(.*?)\n## ", text, re.S)
    for ln in (sec.group(1) if sec else "").splitlines():
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if len(cells) >= 5 and cells[0] not in ("id", "---") and not cells[0].startswith("-"):
            states.append(cells)
    revs = [int(x) for x in re.findall(r"^\| (\d+) \| \d{4}-\d{2}-\d{2} \|", text, re.M)]
    return fm, rules, states, revs


def main():
    rep = Report("spec-stamp")
    tokens = load_json(ROOT / "tokens" / "tokens.json")
    names = set(tokens["dimensions"]) | set(tokens["colors"]) | set(tokens["shadows"])
    pairs = {f"{p['fg']}/{p['bg']}" for p in tokens["contrast_pairs"]}
    comps = set(re.findall(r"^\| ([a-z0-9-]+) \|", (ROOT / "components" / "components.md").read_text(), re.M)) - {"id"}
    metrics = load_json(ROOT / "frames" / "metrics.json")
    frames = load_json(ROOT / "frames" / "frames.json")
    for spec in sorted((ROOT / "screens").glob("*/spec.md")):
        screen = spec.parent.name
        fm, rules, states, revs = parse(spec.read_text(encoding="utf-8"))
        rev = int(fm.get("rev", 0))
        if not revs or max(revs) != rev:
            rep.error(f"{screen}: front matter rev {rev} is not the newest rev-log row {max(revs) if revs else None}")
        if fm.get("prototype_build") != tokens["source"]["build_sha256"]:
            rep.error(f"{screen}: prototype_build differs from tokens.json source")
        for c in [x.strip() for x in fm.get("uses", "").split(",") if x.strip()]:
            if c not in comps:
                rep.error(f"{screen}: uses {c!r}, not in components.md")
        for rid, d in rules.items():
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
        for rid in metrics["rules"]:
            if rid not in rules:
                rep.error(f"metrics.json has {rid}, not in the spec")
        for who, obj in (("metrics.json", metrics), ("frames.json", frames)):
            if obj.get("spec_rev") != rev:
                rep.error(f"{who} spec_rev {obj.get('spec_rev')} != spec rev {rev}")
        listed, expected = set(frames["frames"]), set()
        for sid, fx, plats, themes, _ in states:
            if not (ROOT / "fixtures" / screen / fx).is_file():
                rep.error(f"state {sid}: fixture {fx} missing")
            else:
                if load_json(ROOT / "fixtures" / screen / fx).get("spec_rev") != rev:
                    rep.error(f"{fx}: spec_rev != {rev}")
            for p in [x.strip() for x in plats.split(",")]:
                for th in [x.strip() for x in themes.split(",")]:
                    key = f"{screen}/{sid}--{p}--{th}.png"
                    expected.add(key)
                    if key not in listed or not (ROOT / "frames" / key).is_file():
                        rep.error(f"missing frame {key}")
        for extra in sorted(listed - expected):
            rep.error(f"frame {extra} listed but no state row asks for it")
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
                rep.error(f"{key}: size {w}x{h} differs from frames.json {f['width']}x{f['height']}")
            want = metrics["frame_sizes"].get(f["platform"])
            if want != [f["width"], f["height"]]:
                rep.error(f"{key}: frames.json size {f['width']}x{f['height']} differs from metrics.json frame_sizes {want}")
        items = load_json(ROOT / "fixtures" / screen / "items.json")
        if items.get("spec_rev") != rev:
            rep.error(f"items.json spec_rev != {rev}")
        rep.note(f"{screen}: {len(rules)} rules, {len(states)} states, {len(expected)} frames")
    return rep.finish()


sys.exit(main())
