#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - a make.fun program/v1 entry.

Writes one sales line that pitches ice to a penguin to
/output/entry.txt, and prints the same text to stdout.
"""

import os
import sys

ENTRY = (
    "Every suitor on this beach will bring her a pebble. Bring her "
    "the only one that sparkles: a hand-polished ice gem, clear as "
    "glass. But propose fast — it melts by spring, and so might she."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not only white space.
GATE_MAX_CHARS = 199


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{GATE_MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
