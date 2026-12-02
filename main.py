#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer, written to /output/entry.txt.

Stdlib only, deterministic, no network. The gate requires /output/entry.txt
to be UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = (
    "Tidak: air hujan gratis, air mineral Rp5 ribu, "
    "air mata tak ternilai \u2014 sama-sama H\u2082O, "
    "bedanya cuma siapa yang menjualnya."
)


def main() -> None:
    line = ENTRY.strip()
    # The gate counts characters of the file content; the trailing newline
    # is a line terminator, so validate the line itself and write it with
    # exactly one trailing newline.
    assert line, "entry must not be empty or whitespace only"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
