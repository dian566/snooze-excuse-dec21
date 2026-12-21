#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sentence in English to /output/entry.txt: the excuse a sleepy
person gives their alarm while asking for five more minutes of sleep.
"""

import os

# The joke: a sleepy bargain, not a pun. The dream was about to pay off
# in the most adult way possible (cheaper rent), so waking up now would
# be financially irresponsible — that is the excuse.
ENTRY = (
    "Please, five more minutes — my dream landlord was just about to "
    "lower the rent, and you cannot interrupt a negotiation like that."
)


MAX_LEN = 200


def validate(entry):
    """The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace; the brief asks for exactly one sentence on one line."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    if "five more minutes" not in entry:
        raise ValueError("entry must ask the alarm for five more minutes")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
