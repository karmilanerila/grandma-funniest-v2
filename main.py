"""Grandma's funniest one-liner: she gives the bank scammer her late
husband's PIN, he apologises to her, and Sunday dinner is still on.
"""

import os

LINE = (
    "The bank man asked for my PIN, darling, so I gave him your father's. "
    "Dead since 2019. He apologised to ME. Sunday 6. x"
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
