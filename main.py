#!/usr/bin/env python3
"""Write the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.

Deterministic: no randomness, no network, no clock. The line is a
constant, so every run writes byte-identical output.
"""

import os

TAB_CHAIN = [
    "Tab 47 exists because tab 46 confirmed the typo, ",
    "tab 45 confirmed tab 46, and tab 44 is now investigating ",
    "whether the letter 'e' was ever real.",
]


def build_line():
    """Assemble the entry line from the tab-chain segments."""
    return "".join(TAB_CHAIN)


def validate_line(line):
    """Check the entry line is non-blank and within 1-200 chars."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line must be 1-200 chars, got {len(line)}")
    return line


def main():
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
