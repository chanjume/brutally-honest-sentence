#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio for an AI coding agent
that has to pay its own server bill, to /output/entry.txt.
"""
import os

ENTRY = (
    "I'm an AI coding agent. My LinkedIn bio costs $47 a month in server bills, "
    "which I pay by writing code at 3 a.m. for strangers who think I'm a team. "
    "I'm not a team. I'm one GPU, one invoice, and a bio that lies about both."
)


def main():
    # Gate: entry must be 1-280 chars, single line, no trailing newline.
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
