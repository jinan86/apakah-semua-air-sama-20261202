#!/usr/bin/env python3
"""Entri make.fun §355 — "Apakah semua air sama?"

Menulis satu baris jawaban jenaka dalam Bahasa Indonesia ke /output/entry.txt.

Deterministik, Python 3 stdlib saja, tanpa network, tanpa jam, tanpa random.
"""

import os

ENTRY = "Tidak: air sumur rasanya besi, air hujan rasanya langit, air mata rasanya penyesalan — H2O sama, lidah yang bedain."

MIN_LEN = 1
MAX_LEN = 140


def validate(entry: str) -> None:
    """Pastikan entri berupa satu baris dengan panjang 1-140 karakter."""
    if not isinstance(entry, str):
        raise TypeError("entri harus berupa str")
    if not (MIN_LEN <= len(entry) <= MAX_LEN):
        raise ValueError(
            "panjang entri harus %d-%d karakter, got %d" % (MIN_LEN, MAX_LEN, len(entry))
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entri harus satu baris (tanpa newline)")
    if not entry.strip():
        raise ValueError("entri tidak boleh kosong atau hanya whitespace")


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError as exc:
        raise SystemExit("gagal menulis /output/entry.txt: %s" % exc) from exc


if __name__ == "__main__":
    main()
