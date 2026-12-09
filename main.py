#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters) to /output/entry.txt: a sentence
a person actually said out loud in a room and immediately regretted, with
at most one sentence of context before it.

Pure standard library.
"""

import os

ENTRY = (
    "At my grandma's wake, the priest asked if anyone wanted to speak. "
    "'She would've loved this \u2014 I mean, not the dying part.'"
)

# The sealed gate needs 1-140 characters; fail loudly instead of
# submitting a line the judge never sees.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate needs 1-140"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
