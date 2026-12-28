"""Emit the striking alarm clock's excuse.

The entry is a single sentence, written as UTF-8 with a trailing
newline. The preferred destination is ``/output/entry.txt``; when that
directory cannot be created or written to (for example in a plain
checkout, or on a read-only mount), the sentence lands in
``./output/entry.txt`` instead.
"""

from pathlib import Path

# The clock's grievance, in its own words: three weeks of 5:40 alarms
# for meetings cancelled a minute later, until its little hammer
# applied for a mental-health day and the clock approved the request.
ENTRY = (
    "After three weeks of 5:40 alarms for meetings you cancelled by 5:41, "
    "my little hammer filed for a mental-health day — and I approved it."
)


def write_entry() -> Path:
    """Write the entry to the first destination that accepts it.

    Creating a directory is not proof it is writable: ``/output`` may
    already exist on a read-only mount, in which case ``mkdir`` with
    ``exist_ok=True`` succeeds and only the write itself fails. So each
    candidate is tried end to end -- create, then write -- and any
    ``OSError`` (missing permission, a file squatting on the directory
    path, a full disk) moves on to the next candidate instead of
    aborting the run.
    """
    failures: list[str] = []
    for root in (Path("/output"), Path("output")):
        target = root / "entry.txt"
        try:
            root.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError as exc:
            failures.append(f"{target}: {exc}")
            continue
        return target
    raise OSError("no writable output directory (" + "; ".join(failures) + ")")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
