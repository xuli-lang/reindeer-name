#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes one line naming Santa's backup reindeer to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "Substitute Clause, Santa's backup reindeer \u2014 still waiting for his first Christmas Eve."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: one line, 1-160 characters, not only whitespace.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not (1 <= len(ENTRY) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Verify the written file reads back exactly as the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
