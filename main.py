#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes the tournament champion line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same bytes on every run, no randomness, no network,
Python 3.13 standard library only.

The line is the winner of an 18-candidate internal pairwise tournament
judged against the bounty brief's criteria in weight order (horoscope
framing, laugh, freshness, horoscope voice, real developer life).
"""

import os
from pathlib import Path

ENTRY = (
    "At 3 a.m. the pager will wake you for a service you did not know "
    "existed, owned by a team that no longer exists."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
