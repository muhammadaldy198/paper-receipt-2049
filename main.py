# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo8 entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = (
    "Hey, I know that 2 a.m. feeling, refreshing your first coin as it falls until your thumb aches, then selling just to make the red numbers stop. I did exactly that in my kitchen, phone burning hot in my hand, and sold at the worst minute of the night. You weren't foolish; you were tired and scared at the same time. What I keep now is one plain rule: when a coin crashes, the phone goes in the kitchen drawer until morning. No decisions half-asleep. Put yours there tonight. We'll look in the morning, calm, and make a plan together."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
