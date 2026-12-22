"""Mosquito 3 A.M. one-liner entry.

Writes one line, at most 100 characters, spoken by the mosquito:
the time, the place in the room, and the bite spot are all named.
The pick and the criterion-sliced gate are in CANDIDATES.md.
"""

import os

# Gate winner: exact time, mattress-by-the-fan place, dangling-ankle
# bite, hotel-review turn last (see CANDIDATES.md for the full gate).
LINE = (
    "3:41 a.m., ankle dangling off the mattress by the fan: "
    "I bit it, five stars, would stay again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
