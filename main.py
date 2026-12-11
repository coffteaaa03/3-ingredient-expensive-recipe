#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive (make.fun entry).

Writes one recipe line to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "200g spaghetti, 60g butter, 40g Parmesan: brown butter 4 min till hazelnut, toss pasta in for 1 min, shower cheese off heat—like a $28 trattoria plate."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1 line, 1-160 chars):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be one line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
