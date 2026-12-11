"""Kitchen-drawer checks for the Letter Friend redo8 entry.

The survivor pictures the 2 a.m. refresh loop until the thumb aches,
selling half-asleep in a kitchen at the worst minute of the night, then
one kept lesson: phone in the drawer until morning.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped


FINAL_LINE = (
    "Hey, I know that 2 a.m. feeling, refreshing your first coin as it "
    "falls until your thumb aches, then selling just to make the red "
    "stop. I did that in my kitchen, phone hot in my hand, at the worst "
    "minute of the night. You weren't foolish. You were tired and "
    "scared at once. What I keep now is plain: when a coin crashes, the "
    "phone goes in the drawer until morning. No selling half-asleep. "
    "Tonight, your phone sleeps in the kitchen drawer."
)


def expected() -> str:
    return FINAL_LINE


def verify_gate() -> None:
    assert shipped == expected()
    assert shipped.strip() == shipped
    assert 1 <= len(shipped) <= 455, len(shipped)
    assert "\n" not in shipped
    assert shipped.startswith("Hey, I know that 2 a.m. feeling")
    assert shipped.endswith("kitchen drawer.")


def verify_lesson() -> None:
    assert "refreshing your first coin" in shipped
    assert "thumb aches" in shipped
    assert "phone hot in my hand" in shipped
    assert "worst minute of the night" in shipped
    assert "You weren't foolish" in shipped
    assert shipped.count("drawer") == 2
    assert "No selling half-asleep" in shipped
    assert "when a coin crashes" in shipped


def verify_load_bearing_pivot() -> None:
    neutral = shipped.replace(
        "Tonight, your phone sleeps in the kitchen drawer.",
        "Tonight, your phone sleeps on the kitchen counter.",
    )
    assert neutral != shipped
    assert shipped.rsplit(".", 2)[-2].strip().endswith("kitchen drawer")
    downgrade = shipped.replace(
        "the phone goes in the drawer until morning",
        "the phone stays face-up beside me",
    )
    assert downgrade != shipped


def verify_no_banned_mechanisms() -> None:
    lowered = shipped.lower()
    for banned in (
        "receipt",
        "contract",
        "tape label",
        "copycat",
        "afford to lose",
        "tuition",
        "dumb question",
        "not laugh",
        "green screenshot",
        "supper",
        "test-send",
        "send one coin",
        "seed phrase",
        "cold wallet",
        "screensaver",
        "last four",
    ):
        assert banned not in lowered, banned


def run_program() -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = Path("/output/entry.txt").read_bytes()
    assert data.decode("utf-8") == expected()
    assert len(data) == len(expected().encode("utf-8"))


if __name__ == "__main__":
    verify_gate()
    verify_lesson()
    verify_load_bearing_pivot()
    verify_no_banned_mechanisms()
    run_program()
    print("kitchen drawer checks passed")
