#!/usr/bin/env python3
"""Rice cooker one-liner entry for the make.fun bounty.

Writes a single 112-character line — the thing a rice cooker has been
waiting to say — to /output/entry.txt, with no trailing newline.
Standard library only; no third-party dependencies.
"""

import os
import stat

LINE = (
    "You lift my lid every night like I'm hiding a secret. "
    "Seven years. One button. It's rice. It's always been rice."
)
MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-140 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
