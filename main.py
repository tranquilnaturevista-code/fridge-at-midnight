#!/usr/bin/env python3
"""The Fridge at Midnight -- one line about the late-night fridge run.

Everyone knows the scene: you open the fridge again at midnight,
hoping dinner has somehow materialised since the last look. It has
not. The condiments are all present and accounted for, but dinner
itself never showed up -- so the visit becomes a staff meeting with
perfect attendance from the sauces and one conspicuous absence.

Pure standard library, fully deterministic: every run writes the same
single line to /output/entry.txt. Set ENTRY_OUT to write somewhere
else for a local preview.
"""

import os

LINE = (
    "At midnight I open the fridge again for a staff meeting: "
    "the condiments all showed up, but dinner called in sick."
)


def validate_line(line):
    """Gate guard: the bounty accepts one non-empty line of 1-280 chars."""
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, without line breaks")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")


def main():
    validate_line(LINE)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
