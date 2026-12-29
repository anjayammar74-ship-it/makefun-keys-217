#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Look, we clicked the latch shut at 7:42 to dodge the chicken juice leaking "
    "from your two grocery bags — ask the spare under the mat, he's been "
    "rehearsing this rescue all year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
