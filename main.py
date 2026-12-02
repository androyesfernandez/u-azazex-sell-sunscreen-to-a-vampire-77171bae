#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one line that sells sunscreen to a vampire to /output/entry.txt.
Deterministic, no network, no input files, no dependencies.
"""

import os

ENTRY = "Your best friend's getting married at noon. Outdoors. SPF 100: be the best man, not the best-done vampire."
# The gate wants 1 to 199 characters, not only whitespace: this line is
# 106 characters with no trailing newline, so it is written verbatim.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
