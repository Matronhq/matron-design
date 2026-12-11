#!/usr/bin/env python3
"""schema check: tokens.json against tokens/schema.json, every fixture against its schema, then the fixture rules that follow from the data:
 - tab counts, header count and item ids of a state follow from items.json (Needs you = needs-you and read, All open = those plus
   with-agent and open, Done = done, Spare = spare; a search keeps the rows whose title or body contains the query);
 - the time label of each row follows from created_at and the fixture clock (minutes under an hour, hours under a day, then days);
 - every closed item carries a resolution.
The `empty` state models an account with no items and is exempt from the membership rules.
Reports how many `current` values are still TODO (a note, not a failure)."""

import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, Report, load_json, validate

MEMBERS = {
    "needs-you": {"needs-you", "read"},
    "all-open": {"needs-you", "read", "with-agent", "open"},
    "done": {"done"},
    "spare": {"spare"},
}


def label(created, now):
    t = datetime.datetime.strptime(created, "%Y-%m-%dT%H:%M:%SZ")
    n = datetime.datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ")
    s = int((n - t).total_seconds())
    if s < 60:
        return "now"
    if s < 3600:
        return f"{s // 60} min"
    if s < 86400:
        return f"{s // 3600} h"
    return f"{s // 86400} d"


def read(path, rep):
    try:
        return load_json(path)
    except ValueError as e:
        rep.error(f"{path.relative_to(ROOT)}: not valid JSON ({e})")
        return None


def main():
    rep = Report("schema")
    tokens = read(ROOT / "tokens" / "tokens.json", rep)
    if tokens is not None:
        for e in validate(tokens, load_json(ROOT / "tokens" / "schema.json")):
            rep.error("tokens/tokens.json " + e)
        todo = 0
        for sec in ("dimensions", "colors", "shadows"):
            for e in (
                tokens.get(sec, {}).values()
                if isinstance(tokens.get(sec), dict)
                else []
            ):
                cur = e.get("current", {})
                todo += sum(
                    1
                    for v in cur.values()
                    if v == "TODO" or (isinstance(v, dict) and "TODO" in v.values())
                )
        rep.note(
            f"{todo} current-value slots are TODO (each app team fills its own target)"
        )
    # fixtures: each file is checked against fixtures/schema/<kind>.schema.json named by its "kind"
    check_fixtures(ROOT / "fixtures", rep)
    return rep.finish()


def check_fixtures(fdir, rep):
    root = fdir.parent
    valid = {}  # path -> data, only for files that passed structural validation
    for p in sorted(fdir.glob("*/*.json")):
        if p.parent.name == "schema":
            continue
        rel = p.relative_to(root)
        data = read(p, rep)
        if data is None:
            continue
        if not isinstance(data, dict):
            rep.error(f"{rel}: a fixture must be a JSON object")
            continue
        kind = data.get("kind")
        sp = fdir / "schema" / f"{kind}.schema.json"
        if not kind or not sp.is_file():
            rep.error(f"{rel}: unknown or missing kind {kind!r}")
            continue
        errs = validate(data, load_json(sp))
        for e in errs:
            rep.error(f"{rel} {e}")
        if not errs:
            valid[p] = data
    for p, data in list(valid.items()):
        family = "for-you" if p.parent.name == "for-you" else "screen"
        want = family + "-items" if p.name == "items.json" else family + "-state" if p.name.startswith("state-") else None
        if want and data["kind"] != want:
            rep.error(f"{p.relative_to(root)}: kind is {data['kind']!r} but a file with this name must be {want!r}")
            del valid[p]
    seen_states = {}
    for p, data in valid.items():
        if data["kind"] not in ("screen-state", "for-you-state"):
            continue
        key = (p.parent, data["state"])
        if key in seen_states:
            rep.error(f"{p.relative_to(root)}: duplicate state ID {data['state']!r} (also in {seen_states[key].relative_to(root)})")
        else:
            seen_states[key] = p
    # Every new screen's catalog must match the actual fixture state files and
    # reproduce their canonical phone content.
    for p, data in valid.items():
        if data["kind"] != "screen-items":
            continue
        states = {v["state"]: v for f, v in valid.items()
                  if f.parent == p.parent and v["kind"] == "screen-state"}
        if set(data["states"]) != set(states) or set(data["items"]) != set(states):
            rep.error(f"{p.relative_to(root)}: state catalog differs from state fixtures")
        for name, state in states.items():
            if data["items"].get(name) != state["elements"]["iphone"]:
                rep.error(f"{p.relative_to(root)}: {name} canonical content differs from fixture")
    # reference and membership rules, only for fixtures that are structurally sound
    for p, data in valid.items():
        if data["kind"] != "for-you-state":
            continue
        rel = p.relative_to(root)
        ents = valid.get(p.parent / "items.json")
        if ents is None:
            rep.error(f"{rel}: items.json next to it is missing or invalid")
            continue
        by_id = {i["id"]: i for i in ents["items"]}
        for r in data["expect"]["rows"]:
            if r["id"] not in by_id:
                rep.error(f"{rel}: row id {r['id']} not in items.json")
        for i in data["item_ids"]:
            if i not in by_id:
                rep.error(f"{rel}: item id {i} not in items.json")
        if data["state"] == "empty":
            if any(data["tab_counts"].values()) or data["item_ids"]:
                rep.error(f"{rel}: the empty state must have zero counts and no items")
            continue
        for tab, statuses in MEMBERS.items():
            want = sum(1 for i in ents["items"] if i["status"] in statuses)
            if data["tab_counts"][tab] != want:
                rep.error(
                    f"{rel}: tab_counts.{tab} is {data['tab_counts'][tab]}, items.json gives {want}"
                )
        if "header_count" in data and data["header_count"] != sum(
            1 for i in ents["items"] if i["status"] in MEMBERS["needs-you"]
        ):
            rep.error(f"{rel}: header_count does not equal the Needs you count")
        members = {
            i["id"] for i in ents["items"] if i["status"] in MEMBERS[data["tab"]]
        }
        q = data["query"].lower()
        if q:
            members = {
                i
                for i in members
                if q in (by_id[i]["title"] + " " + by_id[i]["body"]).lower()
            }
        if set(data["item_ids"]) != members:
            rep.error(
                f"{rel}: item_ids differ from the rows items.json gives for tab {data['tab']!r} and query {data['query']!r}"
            )
        for r in data["expect"]["rows"]:
            it = by_id.get(r["id"])
            if it is None:
                continue
            if it.get("row_action") == "open-detail" and (r["button"] is not None or r["button_filled"]):
                rep.error(f"{rel}: detail-only item {r['id']} has a row button")
            want = (
                "queued"
                if it["status"] == "spare"
                else label(it["created_at"], data["clock"]["now"])
                if it["created_at"]
                else None
            )
            if want and r["time"] != want:
                rep.error(
                    f"{rel}: row {r['id']} time {r['time']!r}, created_at gives {want!r}"
                )
    for p, data in valid.items():
        if data["kind"] == "for-you-items":
            for i in data["items"]:
                if data["spec_rev"] >= 3 and i["kind"] in ("question", "decision") and i.get("row_action") != "open-detail":
                    rep.error(f"{p.relative_to(root)}: question or decision {i['id']} must open detail")
                if i["status"] == "done" and "resolution" not in i:
                    rep.error(
                        f"{p.relative_to(root)}: closed item {i['id']} has no resolution"
                    )


def self_test():
    """Report wrong-kind, non-object and duplicate-state fixtures."""
    import shutil, tempfile
    rep = Report("schema self-test")
    with tempfile.TemporaryDirectory() as tmp:
        fdir = Path(tmp) / "fixtures"
        shutil.copytree(ROOT / "fixtures", fdir)
        shutil.copy(fdir / "for-you" / "state-list.json", fdir / "for-you" / "items.json")  # wrong kind in items.json
        (fdir / "for-you" / "state-search.json").write_text("[]")  # not an object
        shutil.copy(fdir / "for-you" / "state-list.json", fdir / "for-you" / "state-duplicate.json")
        inner = Report("inner")
        try:
            check_fixtures(fdir, inner)
        except Exception as e:  # noqa: BLE001
            rep.error(f"check_fixtures raised {type(e).__name__}: {e}")
        else:
            if not any("items.json" in e and "must be" in e for e in inner.errors):
                rep.error("a state fixture in items.json was not reported")
            if not any("state-search.json" in e and "JSON object" in e for e in inner.errors):
                rep.error("a non-object fixture was not reported")
            if not any("duplicate state ID" in e and "state-duplicate.json" in e and "state-list.json" in e for e in inner.errors):
                rep.error("a duplicate state ID was not reported")
    return rep.finish()


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
