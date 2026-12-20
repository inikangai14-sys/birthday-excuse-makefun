#!/usr/bin/env python3
"""Excuse Forgetting Birthday — one-line entry for make.fun.

The joke: twenty minutes of punctuation paralysis, zero messages sent.
Writes the excuse, exactly and with no trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, otherwise to
/output/entry.txt.
"""

import os

TEXT = (
    "Sorry — yesterday I spent 20 minutes choosing between "
    "'happy birthday!!' and 'happy birthday!' and somehow sent neither."
)


def main() -> None:
    assert len(TEXT) <= 200, "entry must fit the 200-character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
