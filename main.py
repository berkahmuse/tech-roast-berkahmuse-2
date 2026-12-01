#!/usr/bin/env python3
"""One-Line Tech Roast — @berkahmuse-2 entry.

Writes one roast line to /output/entry.txt.
Deterministic: no clock, no network, no randomness, no secrets.
Run: python3 main.py  (Python 3.13)
"""
import os
import sys

# The joke is built in two beats so the twist lands in one breath:
#   setup    — a password manager, the one tool whose entire job is
#               remembering passwords, forgets the password it guards.
#   punchline — it then emails the user to ask whether *they*
#               remember it, flipping the job back onto the human.
# The setup creates the expectation ("it remembers so I don't have
# to"); the punchline snaps it ("it forgot, so now I have to").
SETUP = "My password manager forgot my password, "
PUNCHLINE = "then emailed me to ask if I remembered it."

LINE = SETUP + PUNCHLINE


def validate(line: str) -> None:
    """Gate (RULES.txt): 1-160 UTF-8 chars, a single line, not only
    whitespace. Fail loudly instead of writing an invalid entry."""
    if not line or line.strip() == "":
        sys.exit("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if not 1 <= len(line) <= 160:
        sys.exit(f"entry is {len(line)} chars, must be 1-160")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    # newline="" and no trailing "\n": the file holds exactly the line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
