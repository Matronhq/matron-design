#!/usr/bin/env python3
"""leak check: scan tracked files (or the files changed against --base) for secrets and private data.
Secrets: private keys, cloud and API token shapes, bearer tokens, password assignments.
Private data: email addresses, IPv4 addresses, internal hostnames (.internal, .local, .lan, .corp, .ts.net), home-directory paths (including home-relative ones that start with a tilde and a slash).
A line containing `leak-check: allow` is skipped. Exit 1 on any hit. PNG images are skipped (byte scanning gives false hits on compressed data); every other file is read as text, ignoring bytes that do not decode."""
import argparse, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, tracked_files

RULES = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("aws access key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("api key shape", re.compile(r"\b(?:sk|pk|rk)[-_](?:live|test|ant|proj)?[-_]?[A-Za-z0-9]{24,}\b")),
    ("bearer token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{24,}")),
    ("password assignment", re.compile(r"(?i)[\"']?\b(?:password|passwd|secret|api[_-]?key|token)\b[\"']?\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")),
    ("ipv4 address", re.compile(r"(?<![\d.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\d.])")),
    ("internal hostname", re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:internal|local|lan|corp|intranet|ts\.net)\b")),
    ("home path", re.compile(r"(?:/home/[a-z_][\w-]*|/Users/[A-Za-z_][\w-]*|/opt/[a-z][\w-]*|C:\\Users\\|(?<![\w./~])~/[\w.-])")),
]
ALLOW = "leak-check: allow"
# Public no-reply addresses (co-author trailers, GitHub no-reply) are not private data.
NOREPLY = re.compile(r"(?i)^(?:no-?reply@|[^@]*@users\.noreply\.github\.com$)")
SKIP_SUFFIX = ()


def files(base):
    if base:
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", "-z", "--diff-filter=d", f"{base}...HEAD"], capture_output=True, text=True, check=True).stdout
        return [p for p in out.split("\0") if p]  # -z: git does not quote non-ASCII paths
    return tracked_files()


def scan_text(text, where, hits):
    for n, line in enumerate(text.splitlines(), 1):
        if ALLOW in line:
            continue
        for name, rx in RULES:
            for m in rx.finditer(line):
                if name == "email address" and NOREPLY.search(m.group(0)):
                    continue
                hits.append(f"{where}:{n}: {name}: {m.group(0)[:60]}")


def self_test():
    hits = []
    scan_text("mail me at someone@example.org from 10.1.2.3 on host.internal in /home/x/y and ~/work/x; password = 'hunter2hunter2'", "t", hits)  # leak-check: allow
    kinds = {h.split(": ")[1] for h in hits}
    want = {"email address", "ipv4 address", "internal hostname", "home path", "password assignment"}
    json_style = []
    scan_text('{"password":"hunter2hunter2"}', "t", json_style)  # leak-check: allow
    scan_text("{'api_key': 'abcdefgh12345678'}", "t", json_style)  # leak-check: allow
    if len(json_style) < 2:
        print("leak-check self-test FAILED, missed a JSON-style secret")
        return 1
    tilde = []
    scan_text("open ~/projects/notes", "t", tilde)  # leak-check: allow
    if not tilde:
        print("leak-check self-test FAILED, missed a home-relative path")
        return 1
    if not want <= kinds:
        print("leak-check self-test FAILED, missed", want - kinds)
        return 1
    clean = []
    scan_text("colour #0a606d, 1.4 ratio, version 1.2.3", "t", clean)
    scan_text("Co-Authored-By: Bot <noreply@anthropic.com>, 123+someone@users.noreply.github.com", "t", clean)
    if clean:
        print("leak-check self-test FAILED, false positive", clean)
        return 1
    print("leak-check self-test: ok")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", help="scan only files changed against this ref")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    hits = []
    for f in files(a.base):
        p = ROOT / f
        if p.suffix == ".png":
            continue  # images: their visible text is checked by eye and by the frame sanitiser, not by byte scanning
        if p.is_file():
            scan_text(p.read_bytes().decode("utf-8", "ignore"), f, hits)
    for h in hits:
        print("leak-check: FAIL: " + h)
    print(f"leak-check: {'%d hit(s)' % len(hits) if hits else 'ok'}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
