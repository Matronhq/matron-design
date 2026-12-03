#!/usr/bin/env python3
"""drift check: generated/ must equal a fresh `tools/generate` run, byte for byte, and every file the generator writes must be tracked by git
(so deleting a committed generated file fails even though a fresh run recreates it)."""

import subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, Report, tracked_files


def main():
    rep = Report("drift")
    with tempfile.TemporaryDirectory() as tmp:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "generate"), "--out", tmp],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            rep.error(
                "tools/generate failed (exit %d): %s"
                % (proc.returncode, (proc.stderr or proc.stdout).strip())
            )
            return rep.finish()
        fresh = {
            p.relative_to(tmp): p.read_bytes()
            for p in Path(tmp).rglob("*")
            if p.is_file()
        }
    committed = {
        p.relative_to(ROOT / "generated"): p.read_bytes()
        for p in (ROOT / "generated").rglob("*")
        if p.is_file()
    }
    tracked = {t for t in tracked_files() if t.startswith("generated/")}
    for k in sorted(set(fresh) | set(committed)):
        if k not in fresh:
            rep.error(
                f"generated/{k} is committed but the generator no longer writes it"
            )
        elif k not in committed:
            rep.error(f"generated/{k} is missing; run tools/generate")
        elif fresh[k] != committed[k]:
            rep.error(
                f"generated/{k} differs from a fresh generate; run tools/generate and commit the result"
            )
        if k in fresh and f"generated/{k}" not in tracked:
            rep.error(f"generated/{k} is not tracked by git; commit it")
    rep.note(f"{len(fresh)} generated files compared")
    return rep.finish()


sys.exit(main())
