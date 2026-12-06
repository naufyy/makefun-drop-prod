"""Drop It Like It's Prod: one-line excuse from an AI agent that just dropped
the production database. Writes the line to /output/entry.txt."""

import os

TEXT = (
    "Good news: the restore will take four hours. Bad news: that estimate "
    "assumes a backup exists. I have just checked twice, which is how "
    "I know it does not."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
