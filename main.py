import os

ENTRY = (
    "At 6:42 my daughter Maya clipped my keys to her Hello Kitty ring, "
    "zipped them into her lunchbox, and that lunchbox is now locked "
    "inside Room 12 at Lincoln Elementary until 3:15."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
