#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Writes a single original one-line prediction to /output/entry.txt.
Pure standard library only.
"""

import os


# Original one-liner, kept well under the 180-character limit.
PREDICTION = (
    "By 2030 my fridge will judge my snacks, my car will gossip with "
    "traffic lights, and socks will still vanish into the laundry dimension."
)


def main() -> None:
    text = PREDICTION.strip()
    assert len(text) <= 180, f"entry too long: {len(text)} > 180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"characters: {len(text)}")


if __name__ == "__main__":
    main()
