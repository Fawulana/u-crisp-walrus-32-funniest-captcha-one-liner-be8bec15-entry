# SPDX-License-Identifier: MIT
"""Funniest CAPTCHA One-Liner entry.

Writes a single line — the funniest thing a CAPTCHA challenge could say
to a human trying to prove they are not a robot — to /output/entry.txt.

The joke: the CAPTCHA catches the human moving the mouse *too* perfectly.
Precision is the tell. The machine is polite, suspicious, and faintly
smug, and it asks the human to come back a little more lost.
"""

import os

LINE = (
    "Your cursor moved in a perfectly straight line. Adorable. "
    "Humans wobble \u2014 please try again, a little more lost."
)

OUTPUT_PATH = "/output/entry.txt"


def write_line(path: str, text: str) -> bool:
    """Write the line and read it back; retry once if the bytes differ."""
    expected = text.encode("utf-8")
    for _attempt in range(2):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            return False
        try:
            with open(path, "rb") as f:
                if f.read() == expected:
                    return True
        except OSError:
            return False
    return False


def main() -> int:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    write_line(OUTPUT_PATH, LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
