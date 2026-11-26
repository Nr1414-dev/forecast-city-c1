#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — one-line weather forecast (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 104 characters, no
trailing newline).
"""

import os

ENTRY = "Today in Freemium Falls: grey skies, 14°C. Sunshine is a premium feature; the free trial ended in March."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
