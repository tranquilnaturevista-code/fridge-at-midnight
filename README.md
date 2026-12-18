# The Fridge at Midnight

[![The Fridge at Midnight](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![Rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/tranquilnaturevista-code/fridge-at-midnight/rank.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![Reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/tranquilnaturevista-code/fridge-at-midnight/reward.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

Entry for the [make.fun bounty "One Line: The Fridge at Midnight"](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
($2, 5 paid places, free to enter).

A single sentence about the most honest appointment of the day:
opening the fridge at midnight, again, to see whether dinner has
turned up since the last inspection. It has not. Every sauce and
pickle jar is present, punctual, and completely useless on its own,
while the one thing worth eating has phoned in sick.

The entry line is:

> At midnight I open the fridge again for a staff meeting: the
> condiments all showed up, but dinner called in sick.

## Design notes

### The staff-meeting metaphor

A staff meeting is a gathering where attendance is the entire
point, which makes it a perfect frame for a fridge full of
condiments. Ketchup cannot be dinner, mustard cannot be dinner,
and yet they are all there, lined up on the shelf like employees
who arrived early. Dinner, the only attendee with anything to
contribute, is absent — and "called in sick" gives that absence a
small, human excuse instead of a plain "there was no food". The
humour comes from the mismatch: perfect attendance, zero result.

### Word economy

The bounty allows up to 280 characters; the line uses 113. That
restraint is deliberate. "Again" carries the whole backstory —
this has happened before, the narrator knows better, and opens
the door anyway. The colon splits setup from punchline the way a
meeting agenda splits items from outcomes. Nothing is spent on
describing the kitchen, the hour beyond "midnight", or the
narrator's hunger, because the reader supplies all three from
their own late-night experience. A longer version would explain
the joke; this one lets it land and stops.

### Gate validation

`main.py` treats the bounty gate — one non-empty line of 1–280
characters — as code, not as a hope. Before writing anything, it
checks that the line is not empty or whitespace-only, contains no
line breaks, and fits between `MIN_CHARS` and `MAX_CHARS`. If a
future edit ever pushed the sentence past the limit, the program
would fail loudly instead of silently producing an entry the
judge rejects. The output itself is plain UTF-8 text followed by
a single trailing newline, written to `/output/entry.txt`.

## How it works

The program is pure Python standard library with no dependencies
and no randomness: every run writes exactly the same 113
characters plus a newline, byte for byte. Determinism matters
here because the judged artefact is the text file, so the file
must be identical no matter when or where the program runs.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

To preview the entry without touching `/output`, point
`ENTRY_OUT` at a scratch path:

```sh
ENTRY_OUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```
