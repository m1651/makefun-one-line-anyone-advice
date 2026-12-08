#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt."""

import os

ADVICE = (
    "Tonight, pack one bag with tomorrow's clothes and one thing you love: "
    "starting over is one small, kind choice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
