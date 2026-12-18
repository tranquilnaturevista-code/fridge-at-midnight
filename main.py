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

Design notes
------------
The joke is built on attendance. A staff meeting is the one place
where showing up is the whole job, so casting the fridge contents as
employees lets a single sentence carry both halves of the scene: the
condiments, useless on their own, have perfect attendance, while
dinner -- the only attendee anyone actually wanted -- has called in
sick. The word "again" does quiet work too: this is not the first
midnight visit, and the narrator already knows how it ends.

The gate for this bounty is one non-empty line of 1-280 characters,
written to /output/entry.txt. validate_line() enforces that gate
explicitly instead of trusting the constant, so if the line is ever
edited past the limit, or a stray newline creeps in, the program
fails loudly at startup rather than quietly producing an entry the
judge would reject. The chosen line is 113 characters: long enough
for a setup and a punchline, short enough to read in one breath.
"""

import os

LINE = (
    "At midnight I open the fridge again for a staff meeting: "
    "the condiments all showed up, but dinner called in sick."
)

# Bounty gate: a single non-empty line of 1-280 characters.
MIN_CHARS = 1
MAX_CHARS = 280


def validate_line(line):
    """Gate guard: the bounty accepts one non-empty line of 1-280 chars."""
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, without line breaks")
    # Length is the last check: a line can be non-empty and single
    # yet still fall outside the gate on size alone.
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )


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
