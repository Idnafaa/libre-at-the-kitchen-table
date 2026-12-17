"""Libre at the Kitchen Table.

An original, inspired-by DIY perfume recipe built from Libre's public
notes — not the proprietary formula. The proportions are a beginner's
interpretation for one small 30 g bottle, and the whole recipe is kept
short enough to read at a glance while weighing.
"""

import os
from pathlib import Path

MAX_LENGTH = 800

TITLE = "Libre at the Kitchen Table — 30 g inspired-by recipe (not the original)"
TOP = (
    "Top: lavender oil 1.20 g, mandarin oil 0.60 g, "
    "blackcurrant bud absolute 0.15 g, petitgrain oil 0.45 g."
)
HEART = (
    "Heart: orange blossom absolute 0.90 g, jasmine absolute 0.60 g "
    "(lavender bridges into heart)."
)
BASE = (
    "Base: musk accord 0.90 g, vanilla absolute 0.60 g, "
    "cedarwood oil 0.45 g, ambergris accord (ambroxan) 0.15 g."
)
CARRIER = "Perfumer's alcohol 24.00 g. Total 30.00 g."
METHOD = (
    "Method: weigh base, heart, then top into a beaker, swirling "
    "each layer. Add the alcohol, stir 30 seconds, funnel into a "
    "30 ml spray bottle and label it with the date. Macerate 14 "
    "days in the dark, shaking daily week one; rest a day, then spray."
)
SAFETY = (
    "Safety: patch-test on the inner elbow; wait 24 hours and skip "
    "use if the skin reddens or itches."
)


def recipe() -> str:
    return "\n".join([TITLE, TOP, HEART, BASE, CARRIER, METHOD, SAFETY])


def main() -> None:
    text = recipe()
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"length {len(text)} outside 1-{MAX_LENGTH}")
    folder = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
