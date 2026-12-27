#!/usr/bin/env python3
"""Quick sanity check: make sure no accidental token‑like strings live in the repo."""

import sys
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Gather the text of the files we care about
files = [
    str(REPO_ROOT / "README.md"),
    str(REPO_ROOT / "PROJECTS.md"),
] + [str(p) for p in REPO_ROOT.rglob("*.py")]

# Pattern for typical API‑key prefixes or the word "secret" used as a key name
TOKEN_PATTERN = re.compile(r"(sk-[a-zA-Z0-9]{20,}|token\s*=\s*['\"])[^\s']+", re.I)
SECRET_PATTERN = re.compile(r"(?i)\"secret\"\s*:\s*['\"][^'\"]+['\"]")

found = False
for f in files:
    try:
        with open(f, "r", encoding="utf-8", errors="ignore") as fh:
            text = fh.read()
    except Exception:
        continue
    if TOKEN_PATTERN.search(text) or SECRET_PATTERN.search(text):
        print(f"⚠️  Potential secret/token pattern found in {f}")
        found = True

if not found:
    print("✅ Looks clean – no token/secret patterns detected.")

sys.exit(0 if not found else 1)