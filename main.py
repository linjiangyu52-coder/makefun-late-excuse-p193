"""The Washing Machine Held the Door.

Writes one funny one-line excuse for being late to /output/entry.txt,
for make.fun's "The Funniest One-Line Excuse for Being Late" bounty.
The line is a single sentence a real person could actually send:
a concrete domestic mishap (a washer vibrating itself across the
floor mid-spin is a real thing) with the twist saved for the end.
"""

import os
import sys

TITLE = "The Washing Machine Held the Door"

EXCUSE = (
    "Sorry I'm late: my washing machine walked itself across the bathroom "
    "mid-spin and pinned the door shut, so I negotiated until it finished."
)

MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly if the entry would break the contest gate."""
    if not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over the {MAX_CHARS} limit")


def main() -> int:
    check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"{TITLE} ({len(EXCUSE)} chars)")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
