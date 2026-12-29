#!/usr/bin/env python3
"""Run every check in order; exit 1 if any fails."""
import subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
rc = 0
for name in ("schema", "contrast", "drift", "generate_test", "fidelity_test", "spec_stamp", "ownership", "leak_check"):
    rc |= subprocess.run([sys.executable, str(here / f"{name}.py")]).returncode
rc |= subprocess.run([sys.executable, str(here / "schema.py"), "--self-test"]).returncode
rc |= subprocess.run([sys.executable, str(here / "spec_stamp.py"), "--self-test"]).returncode
sys.exit(1 if rc else 0)
