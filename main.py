"""Battery at 12 Percent: The Funniest One-Line Excuse.

make.fun program/v1 entry: prints one funny excuse, 140 characters
or fewer, for a phone dying at 12 percent. The line also goes to
/output/entry.txt when that directory is writable.
"""

import os

LINE = (
    "My phone died at 12% to save energy "
    "for its dramatic comeback at 1%."
)


def write_entry(line: str) -> None:
    """Best-effort copy of the entry to /output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def main() -> None:
    """Validate the one-line constraint, print it, and save a copy."""
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
