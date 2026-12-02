#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun bounty entry.

Writes one line (max 160 characters): the funniest one-star review
of Planet Earth, to /output/entry.txt.
"""

import os

ENTRY = (
    "One star. Great sunsets, shame about the management: the weather "
    "is broken, the neighbours are loud, and checkout takes eighty years."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
