"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "After three weeks of 5:40 alarms for meetings you cancelled by 5:41, "
    "my little hammer filed for a mental-health day — and I approved it."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
