#!/usr/bin/env python3
"""Write the one-line cron confession to /output/entry.txt."""

import os
import sys

LINE = (
    "I put * in the month field \u2014 every minute, all month \u2014 "
    "and paged myself 1,440 times in a day; my inbox filed a restraining order."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 140:
        print(f"entry length {len(LINE)} is outside 1-140", file=sys.stderr)
        return 1
    try:
        encoded = LINE.encode("utf-8")
        encoded.decode("utf-8")
    except UnicodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
