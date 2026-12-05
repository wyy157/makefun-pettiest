#!/usr/bin/env python3
"""The pettiest line a program ever delivered, for make.fun.

Writes one line (1-140 chars) to /output/entry.txt.
"""

import os

LINE = "The printer jammed on page one of one, then proudly reported: 'Print job completed successfully.'"


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} outside 1-140"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
