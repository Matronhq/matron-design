#!/usr/bin/env python3
"""schema check: tokens.json against tokens/schema.json, every fixture against its schema.
Reports how many `current` values are still TODO (a note, not a failure)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, Report, load_json, validate


def main():
    rep = Report("schema")
    tokens = load_json(ROOT / "tokens" / "tokens.json")
    for e in validate(tokens, load_json(ROOT / "tokens" / "schema.json")):
        rep.error("tokens/tokens.json " + e)
    todo = 0
    for sec in ("dimensions", "colors", "shadows"):
        for e in tokens.get(sec, {}).values():
            cur = e.get("current", {})
            todo += sum(1 for v in cur.values() if v == "TODO" or (isinstance(v, dict) and "TODO" in v.values()))
    rep.note(f"{todo} current-value slots are TODO (each app team fills its own target)")
    # fixtures: <name>.json is checked against fixtures/schema/<kind>.schema.json named by its "kind"
    fdir = ROOT / "fixtures"
    for p in sorted(fdir.glob("*/*.json")):
        if p.parent.name == "schema":
            continue
        data = load_json(p)
        kind = data.get("kind") if isinstance(data, dict) else None
        sp = fdir / "schema" / f"{kind}.schema.json"
        if not kind or not sp.is_file():
            rep.error(f"{p.relative_to(ROOT)}: unknown or missing kind {kind!r}")
            continue
        for e in validate(data, load_json(sp)):
            rep.error(f"{p.relative_to(ROOT)} {e}")
    # a state fixture must resolve every item id against the entity file next to it
    for p in sorted(fdir.glob("*/state-*.json")):
        data = load_json(p)
        ents = load_json(p.parent / "items.json")
        ids = {i["id"] for i in ents["items"]}
        for r in data.get("expect", {}).get("rows", []):
            if r["id"] not in ids:
                rep.error(f"{p.relative_to(ROOT)}: row id {r['id']} not in items.json")
        for i in data.get("item_ids", []):
            if i not in ids:
                rep.error(f"{p.relative_to(ROOT)}: item id {i} not in items.json")
    return rep.finish()


sys.exit(main())
