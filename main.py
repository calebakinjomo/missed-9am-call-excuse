#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes one single-line excuse for a missed 9 AM call to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

EXCUSE = (
    "I joined at 9 sharp \u2014 just not our call. "
    "Twelve minutes nodding through a stranger's budget review."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
    # a single line, and not only whitespace. Fail loudly rather than
    # emit an entry the sealed scorer would reject.
    assert 1 <= len(EXCUSE) <= 120, "excuse outside the 1-120 char gate"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one non-blank line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # The grader reads the file as another user: make it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back: fail loudly if what landed on disk is not the excuse.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == EXCUSE, "entry.txt on disk differs from EXCUSE"


if __name__ == "__main__":
    main()
