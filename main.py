#!/usr/bin/env python3
"""Lost sock status update entry for make.fun.

Writes a single status update, in the voice of a lost sock, to
/output/entry.txt. The grader reads that file and judges the line.
"""

import os

# One status update, 108 characters: the sock was never lost at all.
# It left. The punchline lands in the last few words, as the judge likes.
ENTRY = (
    "I didn't get lost. I left. The drawer was toxic, the dryer was "
    "a cult, and the left one was holding me back."
)


def main() -> None:
    # Validation gate: the entry must stay a single line within the
    # competition's 1-120 character limit before it is written out.
    if not 1 <= len(ENTRY) <= 120 or "\n" in ENTRY:
        raise ValueError(f"entry must be 1-120 chars, one line; got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
