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


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
