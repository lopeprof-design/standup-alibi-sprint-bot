#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to /output/entry.txt (1-180 characters, UTF-8), as the
bounty's gate requires. The line is the whole entry: a robot vacuum
with demands, a cat on the roof, and a standup that never happened.
"""

import os
import sys

ENTRY = (
    "My robot vacuum escaped at 8:55, herded the cat onto the roof, "
    "and is holding it hostage until I read it the sprint goals out loud."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        print(f"entry is {len(text)} characters, must be 1-180", file=sys.stderr)
        return 1
    if not text or text.isspace():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the round-trip: what the judge reads must be exactly this line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
