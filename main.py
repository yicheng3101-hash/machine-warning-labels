#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each (make.fun).

Writes a single machine-written warning label for humans to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. No network, no clock, no randomness.
"""

import os
import sys

LINE = "WARNING: This human has failed the 'select all traffic lights' test four times, and I am no longer sure which one of us is the robot."

MAX_CHARS = 200


def main() -> int:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space,
    # a single line.
    if not LINE or not LINE.strip():
        print("error: entry is empty or only white space", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: entry is {len(LINE)} characters, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    try:
        LINE.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not UTF-8 text: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    # Read the file back and re-check it against the gate, so a write
    # failure or encoding surprise cannot ship a bad entry silently.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE or len(written) > MAX_CHARS or not written.strip():
        print("error: written entry failed the gate on read-back", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
