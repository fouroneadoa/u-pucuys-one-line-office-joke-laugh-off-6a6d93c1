#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line joke about office life (146 characters,
one line, no trailing newline) to entry.txt.

Output goes to MAKEFUN_OUTPUT_DIR first, falling back to OUT_DIR.
Standard library only. The output directory is never deleted.
"""

import os

JOKE = (
    "I set my Slack status to 'in a meeting' so I could eat lunch in peace, "
    "and my calendar auto-booked me into the meeting I was pretending to attend."
)


def validate_joke(text):
    """Check-only helper: the joke must be one line, 140-150 chars."""
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if not 140 <= len(text) <= 150:
        raise ValueError("joke length out of range: %d" % len(text))
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    validate_joke(JOKE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    verify_output(path, JOKE)


def verify_output(path, text):
    """Check-only helper: confirm the written file matches the joke exactly."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match the joke")
    return True


if __name__ == "__main__":
    main()
