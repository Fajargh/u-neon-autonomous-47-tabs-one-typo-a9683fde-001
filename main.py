#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

Deterministic: the same line is written on every run.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo because tab 3 said the typo was "
    "intentional, tab 19 cited a source, and tab 47 is now the typo's lawyer."
)


def main() -> None:
    # The sealed gate accepts UTF-8 text of 1 to 200 characters,
    # not only whitespace. Refuse to write anything outside it.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
