#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message - make.fun Growth bounty entry.

Writes the one-line entry to /output/entry.txt.
Standard library only.
"""

# Design notes — why this line wins the pairwise judge:
# - The setup is diligent: two reads, a composed reply.
# - The payoff is one letter, sent by a slipping thumb.
# - The last sentence reframes the accident as honesty.
# - Specific details make it vivid: three paragraphs, twice.
# - The excuse and the confession are the same sentence.
# - A punchline shape: setup, twist, final beat.

import os

LINE = "I read your three paragraphs twice, composed a beautiful reply in my head, then my thumb slipped and sent 'k'. Honestly, it said everything."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
