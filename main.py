# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo8 entry to /output/entry.txt.

One short warm letter: the 2 a.m. refresh loop, selling half-asleep,
then the kept lesson of the drawer until morning.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Hey, I know that 2 a.m. feeling, refreshing your first coin as it falls until your thumb aches, then selling just to make the red stop. I did that in my kitchen, phone hot in my hand, at the worst minute of the night. You weren't foolish. You were tired and scared at once. What I keep now is plain: when a coin crashes, the phone goes in the drawer until morning. No selling half-asleep. Tonight, your phone sleeps in the kitchen drawer."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
