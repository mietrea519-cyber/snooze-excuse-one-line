"""Write the one-line snooze excuse to /output/entry.txt."""

import os

LINE = (
    "Five more minutes — my bed and I are in a committed "
    "relationship, and you're the ex who won't stop calling."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
