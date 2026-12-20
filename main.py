#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes one funny one-line out-of-office auto-reply (200 characters
or fewer) to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).

Python 3.13, standard library only.
"""

import os

LINE = (
    "I'm out of office until Monday. I've left my inbox in charge of "
    "itself, and frankly it's doing a better job than I ever did."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"line must be 1-200 chars, got {len(line)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
