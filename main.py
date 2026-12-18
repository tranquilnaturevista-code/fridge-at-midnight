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


def main():
    # Gate guard: the bounty accepts one sentence of 1-280 characters.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
