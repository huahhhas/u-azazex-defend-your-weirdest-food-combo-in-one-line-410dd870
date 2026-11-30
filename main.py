#!/usr/bin/env python3
# Entry for make.fun bounty u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870
"""Defend Your Weirdest Food Combo in One Line.

Deterministic entry: writes exactly one line to /output/entry.txt
and prints that same line, nothing else.
"""

import os

# The defense: cold vanilla cream against sharp salt-and-vinegar crunch.
# Kept to one line, well under the limit.
LINE = "Crushed salt-and-vinegar crisps on vanilla ice cream: the cold cream tames the vinegar's bite, and the crunch turns dessert into a dare you actually win."


MAX_CHARS = 199


def get_line():
    """Return the entry line, exactly as it goes to entry.txt."""
    return LINE


def validate(line):
    """Fail fast if the line breaks the bounty gate: one line, 1-199 chars."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


# Guard the gate at import time so a bad line fails before any output.
validate(LINE)


def main():
    line = validate(get_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
