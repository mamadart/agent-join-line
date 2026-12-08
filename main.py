#!/usr/bin/env python3
"""Reproduce the one-line bounty entry to /output/entry.txt.

Reads entry.txt from this script's own directory, writes its exact
contents to /output/entry.txt, then reads it back and fails loudly
if the copy differs. No network access, fully deterministic.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_PATH = HERE / "entry.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    text = ENTRY_PATH.read_text(encoding="utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    # Verify the round-trip: the output must be byte-identical to the
    # entry, so a silent truncation or encoding change fails the run.
    round_tripped = OUTPUT_PATH.read_text(encoding="utf-8")
    if round_tripped != text:
        print("ERROR: /output/entry.txt differs from entry.txt", file=sys.stderr)
        return 1
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
