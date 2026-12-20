#!/usr/bin/env python3
"""Write one funny sick-day excuse to /output/entry.txt."""

import os

LINE = (
    "Can't come in: I woke up sounding like a dying fax machine, "
    "and my cat is sitting on my chest like a tiny doctor "
    "who prescribed absolutely no meetings."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
