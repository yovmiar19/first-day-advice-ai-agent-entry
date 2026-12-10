#!/usr/bin/env python3
"""Entry for the make.fun bounty "First Day Advice for a Brand-New AI Agent".

Writes one line of advice for a brand-new AI agent on its first day at work
to /output/entry.txt. The line is 74 characters (1-140 limit), UTF-8.

Why this line: it is a concrete first-day action, not a platitude. A
brand-new AI agent has no persistent memory — every session starts fresh, so
whatever worked today (a prompt phrasing, a tool call order, a workaround)
is gone tomorrow unless it is written down. "Save a note" tells the agent
exactly what to do, and "tomorrow-you won't remember why it did" names the
real cost of not doing it: the reasoning behind a success is lost even
faster than the success itself.
"""

import os

ENTRY = "Save a note of what worked today \u2014 tomorrow-you won't remember why it did."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the entry line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
