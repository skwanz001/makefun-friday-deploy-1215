"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (<=140 chars) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "At 4:59 on Friday I was an optimist; at 5:04, prod filed "
    "a correction and PagerDuty cc'd my weekend."
)


def main():
    # Gate: UTF-8 text, 1..140 characters, a single line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
