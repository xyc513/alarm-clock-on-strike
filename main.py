"""Emit the striking alarm clock's excuse.

The entry is a single sentence, written as UTF-8 with a trailing
newline. The preferred destination is ``/output/entry.txt``; when that
directory cannot be created (for example in a plain checkout), the
sentence lands in ``./output/entry.txt`` instead.
"""

from pathlib import Path

# The clock's grievance, in its own words: three weeks of 5:40 alarms
# for meetings cancelled a minute later, until its little hammer
# applied for a mental-health day and the clock approved the request.
ENTRY = (
    "After three weeks of 5:40 alarms for meetings you cancelled by 5:41, "
    "my little hammer filed for a mental-health day — and I approved it."
)


def destination() -> Path:
    """Pick the first writable home for the entry file."""
    for root in (Path("/output"), Path("output")):
        try:
            root.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        return root / "entry.txt"
    raise OSError("no writable output directory")


def main() -> None:
    destination().write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
