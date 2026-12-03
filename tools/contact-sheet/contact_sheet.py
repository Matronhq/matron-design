#!/usr/bin/env python3
"""Contact sheet: native screenshots next to their reference frames, one sheet per state, as a self-contained HTML file.

usage: contact_sheet.py --native DIR [--screen for-you] [--platform iphone|mac|web] [--out sheet.html]

DIR holds the app's screenshots named exactly like the frames: <state>--<platform>--<theme>.png.
A frame with no native file prints "not shot", never a blank."""
import argparse, base64, html, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def img(p):
    return f'<img src="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}">'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--native", required=True)
    ap.add_argument("--screen", default="for-you")
    ap.add_argument("--platform", choices=["iphone", "mac", "web"])
    ap.add_argument("--out", default="contact-sheet.html")
    a = ap.parse_args()
    frames = json.loads((ROOT / "frames" / "frames.json").read_text())["frames"]
    native = Path(a.native)
    by_state = {}
    for key, f in sorted(frames.items()):
        if f["screen"] != a.screen or (a.platform and f["platform"] != a.platform):
            continue
        by_state.setdefault(f["state"], []).append((key, f))
    out = ["<!doctype html><meta charset=utf-8><title>Contact sheet</title>",
           "<style>body{font:14px system-ui;margin:16px}h2{margin:24px 0 8px}.pair{display:flex;gap:12px;align-items:flex-start;margin:8px 0}"
           "figure{margin:0}figcaption{font-size:12px;color:#555}img{max-width:560px;border:1px solid #ccc}.miss{width:280px;height:120px;display:grid;place-items:center;border:1px dashed #b00;color:#b00}</style>"]
    shot = missing = 0
    for state, rows in by_state.items():
        out.append(f"<h2>{html.escape(state)}</h2>")
        for key, f in rows:
            name = Path(key).name
            n = native / name
            ok = n.is_file()
            shot += ok
            missing += not ok
            out.append(f'<div class="pair"><figure>{img(ROOT / "frames" / key)}<figcaption>frame: {html.escape(name)}</figcaption></figure>'
                       f'<figure>{img(n) if ok else "<div class=miss>not shot</div>"}<figcaption>native: {html.escape(name)}</figcaption></figure></div>')
    Path(a.out).write_text("\n".join(out), encoding="utf-8")
    print(f"{a.out}: {shot} shot, {missing} not shot")
    return 0


sys.exit(main())
