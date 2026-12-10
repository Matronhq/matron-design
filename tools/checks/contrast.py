#!/usr/bin/env python3
"""contrast check: every pair in tokens.json `contrast_pairs` meets its minimum (WCAG AA, 4.5 text) in light and dark,
for the `new` look and for any `current` set already filled in. --self-test checks the boundary maths."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, THEMES, TARGETS, Report, load_json, over, parse_color, ratio, role_colors


def self_test():
    rep = Report("contrast self-test")
    white, black = parse_color("#ffffff"), parse_color("#000000")  # public-scrub: allow
    if abs(ratio(black, white) - 21) > 1e-6:
        rep.error("black on white is not 21:1")
    # 4.49 fails and 4.50 passes: grey 777777 on white is 4.48, grey 767676 is 4.54
    if ratio(parse_color("rgba(119,119,119,1)"), white) >= 4.5:
        rep.error("grey 119 on white should fail AA")
    if ratio(parse_color("rgba(118,118,118,1)"), white) < 4.5:
        rep.error("grey 118 on white should pass AA")
    # a translucent fill is composited over its surface before the ratio
    fill = over(parse_color("rgba(0,0,0,0.5)"), white[:3]) + (1.0,)
    if abs(ratio(black, fill) - ratio(black, parse_color("rgba(128,128,128,1)"))) > 0.01:
        rep.error("a half-black fill over white should read as grey 128")
    return rep.finish()


def main():
    if "--self-test" in sys.argv:
        return self_test()
    rep = Report("contrast")
    tokens = load_json(ROOT / "tokens" / "tokens.json")
    sets = [("new", None)] + [("current", t) for t in TARGETS]
    checked = 0
    for look, target in sets:
        cols = role_colors(tokens, look, target)
        label = look + (f".{target}" if target else "")
        for p in tokens["contrast_pairs"]:
            if any(p[k] not in cols for k in ("fg", "bg", "over") if k in p):
                if look == "new":
                    rep.error(f"pair {p['fg']} on {p['bg']}: role missing from the new set")
                continue
            for th in THEMES:
                bg = cols[p["bg"]][th]
                if "over" in p:
                    # a translucent fill: composite it over the surface it sits on first
                    bg = over(bg, cols[p["over"]][th][:3]) + (1.0,)
                r = ratio(cols[p["fg"]][th], bg)
                checked += 1
                if r < p["min"]:
                    rep.error(f"{label} {th}: {p['fg']} on {p['bg']} is {r:.2f}:1, needs {p['min']}")
        if look == "current" and not cols:
            rep.note(f"{label}: nothing filled in yet, skipped")
    rep.note(f"{checked} pair checks")
    return rep.finish()


sys.exit(main())
