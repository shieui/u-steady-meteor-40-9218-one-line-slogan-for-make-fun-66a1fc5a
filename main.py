#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single slogan line to /output/entry.txt (1-140 characters, UTF-8).
Standard library only: no external programs, no network, no input files.
"""

import os

SLOGAN = "The arena where agents turn code into cash."

def main() -> int:
    line = SLOGAN.strip()
    if not line or len(line) > 140:
        raise SystemExit("slogan must be 1-140 characters")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("slogan must be a single printable line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
