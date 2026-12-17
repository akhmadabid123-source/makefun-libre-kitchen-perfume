"""One-line entry: Libre, Weighed at the Kitchen Table."""

import os

ENTRY = (
    "30 g bottle, inspired by Libre (original blend): perfumer's alcohol 24.00 g, distilled water 2.70 g, lavender oil 0.90 g, mandarin oil 0.45 g, petitgrain 0.30 g, blackcurrant bud absolute 0.15 g, orange blossom absolute 0.45 g, jasmine absolute 0.30 g, vanilla absolute 0.30 g, cedarwood oil 0.30 g, ambroxan (ambergris note) 0.15 g. Method: weigh base into a clean glass bottle, add heart then top notes, top up with alcohol and water, cap and shake 30 seconds. Macerate 14 days in a dark cupboard, shaking daily; chill 2 hours, paper-filter into the spray bottle, rest 48 hours. Patch test: one drop inside the elbow, wait 24 hours, stop if it itches or reddens."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
