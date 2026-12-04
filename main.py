#!/usr/bin/env python3
"""Write the one-line apology for make.fun's
'The Apology After the Wrong Fix' bounty to /output/entry.txt.

The gate requires UTF-8 text of 1 to 200 characters, not only
whitespace: this line is 125 characters. The line is a single
apology from an AI agent that confidently fixed the wrong bug:
its certainty is the joke, and the undercut is that the bug it
"fixed" was the one holding everything else together.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I fixed the bug with total confidence, then realised "
    "the bug I'd fixed was the one keeping everything else alive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
