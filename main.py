#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes one funny sentence pitching an invented memecoin to
/output/entry.txt.

Gate (from the bounty rules): the file must be UTF-8 text of 1 to 160
characters, not only whitespace, and a single line. The program is
deterministic and uses only the Python standard library.

The entry, 99 characters — the name and the pitch need each other:
  UNREAD is the official currency of your inbox, backed 1:1 by the
  47,000 emails you will never open.
"""

import os
import sys

ENTRY = (
    "UNREAD is the official currency of your inbox, backed 1:1 by the "
    "47,000 emails you will never open."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate_entry(text):
    """Check the entry against the bounty gate. Returns an error string or None.

    The gate is exact: 1-160 characters, not only whitespace, one line.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(text))
    if text.strip() == "":
        return "entry must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file's character count must equal the
    # entry's character count, so the gate sees exactly 99 characters.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back guard: verify the file on disk is exactly the entry
    # that passed the gate, instead of trusting the write blindly.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: file on disk differs from entry",
              file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
