"""The Alarm Clock's Funniest Excuse.

A single line, spoken by the clock itself, explaining why its owner
overslept. The joke lands on blame-shifting: the clock did its job,
the owner snoozed it nine times, and now the clock is done.

The brief caps the line at 100 characters, and the line has to BE the
excuse, not a description of one, so the program stores exactly one
sentence and prints it unchanged.
"""

import os

EXCUSE = "I rang at 7 sharp. You hit snooze nine times, then blamed me. I quit."

MAX_CHARS = 100


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "the entry must be a single line"
    assert line == EXCUSE, "the stored line must need no cleanup at all"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over the {MAX_CHARS} cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
