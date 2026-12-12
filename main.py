#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one original review line to /output/entry.txt.
Deterministic, no network, no reads outside this repository.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 Great belly rubs, terrible scheduling: "
    "dinner arrived four minutes late, the good slipper 'off-limits' \u2014 yet I "
    "rebook daily for the couch spot he pretends is his."
)

MIN_LEN = 1
MAX_LEN = 199


def main() -> None:
    text = LINE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
