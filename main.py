#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes a single line — the text an alarm clock would send its owner after
the fifth snooze — to /output/entry.txt. One line, 117 characters, no
trailing newline, so the sealed gate (1-139 UTF-8 characters) passes.
"""

import os

LINE = (
    "Fifth snooze. Your blanket has filed for custody, "
    "the floor is freezing, and your 9 AM just texted: 'We can see you.'"
)


MAX_CHARS = 139
MIN_CHARS = 1


def validate_line(line: str) -> str:
    """Check the entry line fits the sealed gate (1-139 UTF-8 characters)."""
    length = len(line.encode("utf-8"))
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(f"entry line is {length} chars, must be 1-139")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    return line


OUTPUT_PATH = "/output/entry.txt"


def write_entry(line: str) -> None:
    """Write the validated line to the output path, no trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main() -> None:
    write_entry(validate_line(LINE))


if __name__ == "__main__":
    main()
