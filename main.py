#!/usr/bin/env python3
"""Vibe Check entry.

Writes one sentence naming the vibe this tiny codebase gives off
to /output/entry.txt. The entry must follow the bounty rules: a single
line of 1-199 UTF-8 characters containing exactly one period, the
trailing one that ends the sentence. This file's sentence is 144
characters long, well inside the limit.
"""

import os

SENTENCE = (
    "This repo is one tiny Python file whose entire job is to print "
    "this sentence, while its README works three times harder than "
    "the code ever will."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
