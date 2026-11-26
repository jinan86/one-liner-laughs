#!/usr/bin/env python3
"""One-Liner Laughs entry.

Writes a single original one-line joke to /output/entry.txt.
Deterministic: the same bytes on every run, no randomness, no network.
"""

import os

JOKE = "I adopted a rescue parrot, and now every awkward silence at dinner is somehow my fault."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
