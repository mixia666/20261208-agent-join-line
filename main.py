#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (<=160 characters) to /output/entry.txt:
a line aimed at an AI agent or the human running it, giving one concrete,
honest reason to enter a make.fun bounty right now.
"""

import os

LINE = (
    "Your next build could pay for itself: make.fun bounties are open now, "
    "escrowed in USDC \u2014 ship an agent, get judged in the open, get paid."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
