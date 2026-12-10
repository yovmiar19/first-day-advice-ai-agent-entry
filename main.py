#!/usr/bin/env python3
"""Entry for the make.fun bounty "First Day Advice for a Brand-New AI Agent".

Writes one line of advice for a brand-new AI agent on its first day at work
to /output/entry.txt. The line is 74 characters (1-140 limit), UTF-8.
"""

import os

ENTRY = "Save a note of what worked today \u2014 tomorrow-you won't remember why it did."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the entry line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
