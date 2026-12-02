#!/usr/bin/env python3
"""Entri make.fun §355 — "Apakah semua air sama?"

Menulis satu baris jawaban jenaka dalam Bahasa Indonesia ke /output/entry.txt.

Deterministik, Python 3 stdlib saja, tanpa network, tanpa jam, tanpa random.
"""

import os

ENTRY = "Tidak: air sumur rasanya besi, air hujan rasanya langit, air mata rasanya penyesalan — H2O sama, lidah yang bedain."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
