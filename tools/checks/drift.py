#!/usr/bin/env python3
"""drift check: generated/ must equal a fresh `tools/generate` run, byte for byte."""
import subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, Report


def main():
    rep = Report("drift")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(ROOT / "tools" / "generate"), "--out", tmp], check=True, capture_output=True)
        fresh = {p.relative_to(tmp): p.read_bytes() for p in Path(tmp).rglob("*") if p.is_file()}
    committed = {p.relative_to(ROOT / "generated"): p.read_bytes() for p in (ROOT / "generated").rglob("*") if p.is_file()}
    for k in sorted(set(fresh) | set(committed)):
        if k not in fresh:
            rep.error(f"generated/{k} is committed but the generator no longer writes it")
        elif k not in committed:
            rep.error(f"generated/{k} is missing; run tools/generate")
        elif fresh[k] != committed[k]:
            rep.error(f"generated/{k} differs from a fresh generate; run tools/generate and commit the result")
    rep.note(f"{len(fresh)} generated files compared")
    return rep.finish()


sys.exit(main())
