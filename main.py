#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
as funny and as painful as possible.
"""

import os

LINE = (
    "Your session has expired. Please log in again. "
    "Your unsaved work trusted you to save it, and look how that turned out."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify exactly what the judge will gate on:
    # one line, 1-199 chars, not only whitespace.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "output differs from the entry line"
    assert written.strip(), "output must not be only whitespace"


if __name__ == "__main__":
    main()
