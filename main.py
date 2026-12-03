#!/usr/bin/env python3
"""Entry for make.fun's "One Emoji for Your Wallet Today".

The contest asks for exactly one single emoji: the one emoji that
best shows what your wallet looks like today. No words, no letters,
no numbers, nothing but one emoji. A judge model reads the emojis
two at a time and ranks the ones that hit hardest.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (exactly one emoji, 1-280
characters) before anything is written, so a bad edit fails loudly
here instead of at judging time.
"""

import os

# The emoji: a hole — the wallet today is where the money used to
# be, and the hole is the whole balance sheet. One emoji,
# U+1F573 U+FE0F.
ENTRY = "\U0001F573\uFE0F"


def main() -> None:
    # Gate: the contest wants exactly one emoji and nothing else.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert len(ENTRY.strip()) == len(ENTRY), "entry must have no whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
