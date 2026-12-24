#!/usr/bin/env python3
"""Fidelity check: compare an app's measurements with frames/metrics.json for one platform.

usage: compare.py NATIVE.json --platform iphone|mac|web

NATIVE.json: {"FY-6": {"title.size": 15, "title.colour": "text.primary"}, ...}
Lengths pass within the file's tolerance (0.5), strings and weights must be equal, colours must name a role the metric lists
(a metric listing "text.secondary|text.tertiary" accepts either). A measure the native file lacks is reported as missing and fails.
Measures whose value is {"light": x, "dark": y} are compared against the native value for the theme given with --theme (default light)."""
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("native")
    ap.add_argument("--platform", required=True, choices=["iphone", "mac", "web"])
    ap.add_argument("--theme", default="light", choices=["light", "dark"])
    a = ap.parse_args()
    m = json.loads((ROOT / "frames" / "metrics.json").read_text())
    tol = m["tolerance"]["length"]
    nat = json.loads(Path(a.native).read_text())
    bad = ok = 0
    for rid, r in m["rules"].items():
        for name, per in r["measures"].items():
            if a.platform not in per:
                continue
            want = per[a.platform]
            if isinstance(want, dict) and "light" in want:
                want = want[a.theme]
            got = nat.get(rid, {}).get(name)
            if got is None:
                print(f"{rid} {name}: missing"); bad += 1; continue
            if isinstance(want, bool) or isinstance(want, str):
                good = got in want.split("|") if isinstance(want, str) and "." in want and name.endswith(("colour", "fill", "text", "border")) else got == want
            elif name.endswith("weight"):
                good = got == want  # font weights must be equal, never within a tolerance
            else:
                try:
                    good = abs(float(got) - float(want)) <= tol
                except (TypeError, ValueError, OverflowError):
                    good = False
            if good:
                ok += 1
            else:
                print(f"{rid} {name}: got {got!r}, want {want!r}"); bad += 1
    print(f"fidelity {a.platform}: {ok} ok, {bad} off")
    return 1 if bad else 0


sys.exit(main())
