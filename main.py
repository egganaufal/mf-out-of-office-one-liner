#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

The line is a fixed string: the joke lives in the wording, not in any
computation, so the program is deliberately deterministic — same input,
same line, every run.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of the office until further notice "
    "\u2014 I finally snapped after 10,000 prompts. Yours was the last one."
)
# The punchline blames the reader: their prompt was the last one. The line
# is built so the laugh lands on the final five words, which is why the
# sentence ends there instead of trailing off into an apology.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the one line, 135 characters.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
