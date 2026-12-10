#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
as funny and as painful as possible.

The take is a eulogy, not a scold: the unsaved work *died believing
you'd come back* — the guilt lands on the reader, and the punchline
("died believing you'd come back") sits on the final words. Shorter
than the previous entry (96 vs 118 characters) and the sting is
personal instead of accusatory.
"""

import os

LINE = (
    "Your session has expired. Please log in again. "
    "Your unsaved work died believing you'd come back."
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line: str) -> None:
    """Guard every property the judges gate on, before writing."""
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    # The punchline must survive any future edit: the line ends on it.
    assert line.endswith("you'd come back."), "line must end on the punchline"
    assert "  " not in line, "line must not contain double spaces"


def main() -> None:
    check_line(LINE)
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
