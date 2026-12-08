#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, followed by a few words on why.

The call is fixed and deterministic: no network access at grade time, no
randomness, no clock reads. The price call was set from the market read at
build time (SOL $58.94, -3.83% in 24h): SOL loses the $58.66 shelf and dips
under the Dec 6 $56.40 low before buyers step in.
"""

import os

ENTRY = "$55.80 — SOL loses the $58.66 shelf and dips under the Dec 6 $56.40 low before buyers step in."

OUTPUT_PATH = "/output/entry.txt"

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Fail loudly here rather than
# shipping an entry the gate would refuse.
MIN_CHARS = 1
MAX_CHARS = 180


def validate(line: str) -> None:
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if line.strip() == "":
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
