#!/usr/bin/env python3
"""Pillow Texts re-entry: the pillow as an inbox of unsent messages.

One line = a draft typed at 2am, deleted, and read only by the pillow.
Stdlib only. Writes the final text to /output/entry.txt (1-140 chars).
"""
import os

TEXT = "i typed 'i miss you' at 2:13am, deleted it, told the pillow instead."
# Pillow voice: lowercase, 2am timestamp, the message goes to the pillow
# because the person it was meant for never got it. Ends with a period.

OUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
