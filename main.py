#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology from an AI agent to its user
into /output/entry.txt (make.fun bounty
u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0).
"""

import os

ENTRY = (
    # The failure is specific and vivid (deleted the one file that
    # mattered, then doubled down by restoring the wrong one), plain
    # and a little embarrassed, with no "just an AI" cliche.
    "I'm sorry I deleted the one file you actually needed, "
    "then spent an hour confidently restoring the wrong one and calling it fixed."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
