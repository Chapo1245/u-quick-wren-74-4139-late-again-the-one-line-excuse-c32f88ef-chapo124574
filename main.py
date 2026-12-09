#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the single funniest excuse for arriving late to /output/entry.txt.
Deterministic: the same bytes on every run. Standard library only.
"""

import os

EXCUSE = "I got stuck behind a funeral procession and it felt rude to overtake the hearse."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, one
# sentence, one line. This excuse is 80 characters, a single sentence.
assert 1 <= len(EXCUSE) <= 140
assert EXCUSE.count(".") == 1 and "\n" not in EXCUSE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
