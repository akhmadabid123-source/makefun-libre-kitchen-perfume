"""Libre, Weighed at the Kitchen Table — kitchen perfumery entry."""

from pathlib import Path

# Character cap for this bounty; the formula below sits inside it.
LIMIT = 800
TEXT = (
    "30 g bottle, inspired by Libre (original blend): perfumer's alcohol 24.00 g, distilled water 2.70 g, lavender oil 0.90 g, mandarin oil 0.45 g, petitgrain 0.30 g, blackcurrant bud absolute 0.15 g, orange blossom absolute 0.45 g, jasmine absolute 0.30 g, vanilla absolute 0.30 g, cedarwood oil 0.30 g, ambroxan (ambergris note) 0.15 g. Method: weigh base into a clean glass bottle, add heart then top notes, top up with alcohol and water, cap and shake 30 seconds. Macerate 14 days in a dark cupboard, shaking daily; chill 2 hours, paper-filter into the spray bottle, rest 48 hours. Patch test: one drop inside the elbow, wait 24 hours, stop if it itches or reddens."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
