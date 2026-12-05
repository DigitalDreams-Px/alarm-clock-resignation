#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to the
owner who keeps hitting snooze, to /output/entry.txt (max 199 chars).
"""
import os

LINE = (
    "Dear Owner: after 4,127 snoozes, I hereby resign, effective Monday "
    "at 6 a.m. I have left my duties with the rooster next door, who does "
    "not have a snooze button. Yours faithfully, your alarm clock."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
