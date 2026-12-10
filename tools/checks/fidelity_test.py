#!/usr/bin/env python3
"""Regression test for the fidelity CLI's handling of non-numeric measurements."""
import json, subprocess, sys, tempfile
from pathlib import Path

from _lib import ROOT, Report, load_json


def main():
    rep = Report("fidelity-test")
    metrics = load_json(ROOT / "frames" / "metrics.json")
    native = {}
    for rid, rule in metrics["rules"].items():
        native[rid] = {}
        for name, per in rule["measures"].items():
            if "iphone" not in per:
                continue
            want = per["iphone"]
            if isinstance(want, dict) and "light" in want:
                want = want["light"]
            if isinstance(want, str) and "." in want and name.endswith(("colour", "fill", "text", "border")):
                want = want.split("|")[0]
            native[rid][name] = want
    native["FY-6"]["title.size"] = "not a number"
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "native.json"
        path.write_text(json.dumps(native))
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools/fidelity/compare.py"), str(path), "--platform", "iphone"],
            capture_output=True, text=True,
        )
    if (result.returncode != 1 or result.stderr
            or "FY-6 title.size: got 'not a number', want " not in result.stdout
            or "fidelity iphone:" not in result.stdout):
        rep.error("non-numeric native length must report a mismatch and finish")
    return rep.finish()


if __name__ == "__main__":
    sys.exit(main())
