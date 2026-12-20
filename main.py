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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
