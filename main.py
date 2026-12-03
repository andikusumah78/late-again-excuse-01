#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

One line, the funniest excuse for turning up late to work: the washing
machine took the work shirt hostage and only released it for a ransom in
fabric softener. Reads like a real excuse given to a boss, lands its laugh
on its own, and uses a premise the rest of the field will not be using.
Pure Python stdlib: main.py writes the line to /output/entry.txt
(1-159 characters, one line) and reads it back to confirm what landed.
"""

import os

ENTRY = "Sorry I'm late \u2014 my washing machine took my work shirt hostage and wouldn't release it until I paid a ransom in fabric softener."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 159:
        raise SystemExit("entry line must be 1-159 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if line != line.strip():
        raise SystemExit("entry line must not have leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in line):
        raise SystemExit("entry line must not hold control characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()
