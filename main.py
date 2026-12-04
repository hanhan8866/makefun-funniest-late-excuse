#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the single funniest late excuse to /output/entry.txt,
exactly as written, no trailing newline, UTF-8.
"""
import os

LINE = "My alarm went off, but my bed filed an appeal and I slept through the hearing."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space. Refuse to write an entry that would be invalid.
if not (1 <= len(LINE) <= 199 and LINE.strip()):
    raise SystemExit("entry line fails the 1-199 character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
