"""Libre at the Kitchen Table.

An original, inspired-by DIY perfume recipe built from Libre's public
notes. It is not the proprietary formula: the proportions below are a
beginner-friendly interpretation for one small 30 g bottle, weighed on a
kitchen scale.
"""

# The recipe is kept as plain lines so the printed text is exactly what a
# first-time maker reads at the table: title, gram amounts grouped by
# layer, then the short method.
LINES = [
    "Libre at the Kitchen Table — one 30 g bottle (inspired-by, not the original formula)",
    "",
    "You need a 30 ml spray bottle, a small glass beaker, and a 0.01 g scale.",
    "",
    "Top notes",
    "  lavender essential oil        1.20 g",
    "  mandarin essential oil        0.60 g",
    "  blackcurrant bud absolute     0.15 g",
    "  petitgrain essential oil      0.45 g",
    "Heart notes (the lavender above bridges into the heart)",
    "  orange blossom absolute       0.90 g",
    "  jasmine absolute              0.60 g",
    "Base notes",
    "  musk accord                   0.90 g",
    "  vanilla absolute              0.60 g",
    "  cedarwood essential oil       0.45 g",
    "  ambergris accord (ambroxan)   0.15 g",
    "Carrier",
    "  perfumer's alcohol           24.00 g",
    "  Total                        30.00 g",
    "",
    "Method",
    "1. Weigh the base notes into the beaker first, then the heart notes,",
    "   then the top notes; swirl gently after each layer.",
    "2. Pour in the perfumer's alcohol, stir for 30 seconds, and funnel",
    "   the blend into the spray bottle. Cap it and label it with the date.",
    "3. Macerate 14 days in a dark cupboard, shaking once a day for the",
    "   first week. The sharp alcohol edge softens and the lavender and",
    "   orange blossom melt into the vanilla-musk base.",
    "4. Rest the bottle one day after the last shake, then spray. If it",
    "   smells harsh, give it another week — it only gets rounder.",
    "",
    "Safety: patch-test first — one spray on the inner elbow, wait 24",
    "hours, and do not use it if the skin reddens or itches.",
]


def main() -> None:
    print("\n".join(LINES))


if __name__ == "__main__":
    main()
