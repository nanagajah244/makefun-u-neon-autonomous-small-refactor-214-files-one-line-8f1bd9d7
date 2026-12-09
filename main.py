#!/usr/bin/env python3
"""Write the competition entry: one commit message, one line, to /output/entry.txt.

Stdlib only, no network. Deterministic: the entry text is a constant.
"""

import os

ENTRY = (
    "refactor: tiny cleanup \u2014 214 files, +0/-0 lines. "
    "Nothing changed, everything is different. "
    "Tests pass. You're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
