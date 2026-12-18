#!/usr/bin/env python3
"""Emit the day-three status update for the make.fun one-liner bounty."""

import os
import sys

LINE = (
    "Day 3 update: the five-minute task is 89% complete, down from 95% "
    "yesterday, because minute four had three more minutes living in it "
    "rent-free."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        sys.exit("entry length %d outside %d-%d" % (size, MIN_CHARS, MAX_CHARS))
    if not text.strip():
        sys.exit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry must stay on one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        sys.exit("entry must not contain control characters")
    text.encode("utf-8")


def emit():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    tmp = dest + ".part"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, dest)
    return dest


def verify(dest):
    with open(dest, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        sys.exit("round-trip mismatch: file content differs from LINE")
    validate(written.rstrip("\n"))


if __name__ == "__main__":
    path = emit()
    if "--check" in sys.argv[1:]:
        verify(path)
        print("ok: %d chars, stdout-discipline clean" % len(LINE))
