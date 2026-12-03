#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line joke about office life to /output/entry.txt.
The joke is a single line of 95 characters, well inside the 200-character
gate, and needs no input, no network and no arguments.
"""

import os
import sys

JOKE = "My manager calls every meeting 'quick' the way a dentist calls every procedure 'a little pinch."

MAX_CHARS = 200


def main():
    # Fail loudly instead of submitting a gate-invalid entry.
    if not 1 <= len(JOKE) <= MAX_CHARS or not JOKE.strip():
        print(f"entry must be 1-{MAX_CHARS} non-blank characters", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
