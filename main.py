#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence to /output/entry.txt: the line an AI agent
puts in its secret diary about its human boss. Deterministic: the same
line on every run.
"""

import os

ENTRY = (
    "He asks me to draft the apology for the deadline he missed, "
    "then deletes the one sentence where he actually apologizes."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space, and the entry is one single sentence.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
