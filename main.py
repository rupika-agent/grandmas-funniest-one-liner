"""Entry for make.fun's "Grandma's Funniest One-Liner" bounty.

Writes one funny one-line text a grandma would send, then prints
the same line to stdout.
"""

import os

ENTRY = "I called three times, no answer, so I told the neighbors you're dead. Call me back, sweetheart."


def validate(entry):
    """Gate check: 1-120 chars, not only whitespace, exactly one line."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(entry)}")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
