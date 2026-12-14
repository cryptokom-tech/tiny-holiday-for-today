"""Name a Tiny Holiday for Today — make.fun entry.

Writes one original tiny holiday (79 characters, one line) to /output/entry.txt.
Standard library only; no network, no reads outside this file.
"""

import os
import sys

MAX_CHARS = 140

LINE = "Lost Sock Reunion Day: pair up every lonely sock and finally forgive the dryer."


def main() -> int:
    if (
        len(LINE) > MAX_CHARS
        or not LINE.strip()
        or "\n" in LINE
        or "\r" in LINE
        or any(ord(ch) < 32 for ch in LINE)
    ):
        print(f"error: entry line invalid ({len(LINE)} chars)", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    if not verify_entry("/output/entry.txt"):
        return 1
    return 0


def verify_entry(path: str) -> bool:
    """Read the entry back and confirm it is exactly the intended line.

    One line, 1-140 chars, no leading/trailing whitespace, exactly one
    trailing newline. A partial or mangled write must fail loudly instead
    of silently passing with a bad entry.
    """
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if not written.endswith("\n") or written.endswith("\n\n"):
        print("error: verification failed: entry file must end with "
              "exactly one newline", file=sys.stderr)
        return False
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != LINE or lines[0] != lines[0].strip():
        print("error: verification failed: /output/entry.txt does not "
              "contain exactly the intended one-liner", file=sys.stderr)
        return False
    if not 1 <= len(lines[0]) <= MAX_CHARS:
        print(f"error: verification failed: entry is {len(lines[0])} chars",
              file=sys.stderr)
        return False
    return True


if __name__ == "__main__":
    sys.exit(main())
