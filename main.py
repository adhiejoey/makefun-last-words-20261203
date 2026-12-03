#!/usr/bin/env python3
"""Last Words at One Percent — emit the phone's dying words.

Reads the single-line entry from entry.txt next to this script, checks it
against the bounty gate, and copies it byte-for-byte into the output
directory make.fun expects. Standard library only.
"""

import os
import sys

MAX_CHARS = 200


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        fail(f"cannot read entry.txt: {exc}")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        fail("entry.txt is not valid UTF-8")
    if text.encode("utf-8") != raw:
        fail("entry.txt is not canonical UTF-8")
    return raw, text


def check_gate(text):
    if not text:
        fail("entry is empty")
    if len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, over the 200 limit")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")


def main():
    raw, text = load_entry()
    check_gate(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    try:
        with open(target, "wb") as handle:
            handle.write(raw)
    except OSError as exc:
        fail(f"cannot write {target}: {exc}")

    try:
        with open(target, "rb") as handle:
            back = handle.read()
    except OSError as exc:
        fail(f"cannot read back {target}: {exc}")
    if back != raw:
        fail("round-trip mismatch: output differs from entry.txt")

    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
