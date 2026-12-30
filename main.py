#!/usr/bin/env python3
"""Writes the entry line to entry.txt in the output directory."""
import os

LINE = ("Sorry, I saw you waving, but the lady in the front seat had "
        "just pulled the cord three stops early and I was too "
        "embarrassed to admit I no longer knew which of you I was "
        "stopping for.")


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-30: line checked at 183 characters, one sentence.
