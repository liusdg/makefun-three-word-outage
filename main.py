#!/usr/bin/env python3
"""Entry: The Funniest Three-Word Production Outage Alert.

Writes a three-word alert plus a parenthetical reason to /output/entry.txt.
"""
import os

LINE = "Deploy Broke Prod (the intern had the keys)"

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the three-word outage alert plus reason as one clean string."""
    return LINE.strip()


def char_count():
    """Expose the length so the 140-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
