#!/usr/bin/env python3
"""Write the one-line reason for 47 tabs to /output/entry.txt."""

import os

LINE = (
    "The typo might be load-bearing, so I opened 47 tabs: "
    "46 witnesses, and one PDF of a duck for moral support."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
