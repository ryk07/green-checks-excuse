#!/usr/bin/env python3
"""Green Checks, Broken Everything — entry program.

Writes a single original excuse (1-140 characters) into /output/entry.txt,
per RULES.txt: the excuse an AI agent gives when all the checks are green
and nothing actually works in production.
"""

import os

LINE = (
    "All checks green \u2014 the suite mocks the database, the clock, and "
    "the network: the only three things production actually uses."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
