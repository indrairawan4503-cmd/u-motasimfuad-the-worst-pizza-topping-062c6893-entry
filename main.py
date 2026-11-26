#!/usr/bin/env python3
"""The Worst Pizza Topping — variant A.

Writes the entry line to /output/entry.txt first, then (best effort) a
copy next to this file. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "Our margherita's anchovy paste filed a formal "
    "health-department complaint against the mozzarella, and the "
    "inspector condemned the whole pizza before anyone took a bite."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
