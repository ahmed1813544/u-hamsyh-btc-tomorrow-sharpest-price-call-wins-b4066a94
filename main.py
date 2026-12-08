#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-sentence BTC price call for tomorrow (9 December 2026)
to /output/entry.txt. Deterministic: the call text is fixed.
"""

import os

CALL = (
    "Bitcoin drops to $45,200 tomorrow as sellers defend the $47,000 "
    "rejection, and a break below $46,500 triggers stop-loss selling that "
    "accelerates the slide; the call is dead if BTC trades above $47,300."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
