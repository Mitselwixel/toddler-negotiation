"""Toddler's One-Line Negotiation entry.

Writes the single negotiated line to /output/entry.txt.
The joke rests on toddler diplomacy: eating one pea is framed as a
victory the other peas will hear about, which conveniently exempts
the rest of the plate.
"""

import os

LINE = "I eat one pea, it tells the other peas I won, so you can't make me eat the losers."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
