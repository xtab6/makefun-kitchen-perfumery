"""Write one short DIY perfume recipe to /output/entry.txt.

Original inspired-by blend built only from the public notes of
La Vie Est Belle; not the proprietary formula. Deterministic,
self-contained, no network.
"""

from pathlib import Path

# (note, grams) grouped as the public notes are published.
TOP = [("blackcurrant", 0.30), ("pear", 0.40)]
HEART = [("iris", 0.50), ("jasmine", 0.60), ("orange blossom", 0.40)]
BASE = [
    ("praline", 0.80),
    ("vanilla", 0.70),
    ("patchouli", 0.30),
    ("tonka bean", 0.50),
]
ALCOHOL_G = 25.50  # perfumer's alcohol
TOTAL_G = 30.00


def fmt(group):
    return ", ".join(f"{name} {grams:.2f}g" for name, grams in group)


def build_recipe():
    oils_g = round(sum(g for _, g in TOP + HEART + BASE), 2)
    assert oils_g == 4.50, oils_g
    assert round(oils_g + ALCOHOL_G, 2) == TOTAL_G
    concentration = oils_g / TOTAL_G * 100
    assert concentration == 15.0
    # Every amount must be weighable on a 0.1 g kitchen scale.
    for _, grams in TOP + HEART + BASE + [("alcohol", ALCOHOL_G)]:
        assert round(grams * 10) == grams * 10 and grams >= 0.30

    lines = [
        "Sweet Iris, Inspired by La Vie Est Belle",
        "Original sweet iris-praline blend from its public notes "
        "only, not the "
        f"proprietary formula. Makes {TOTAL_G:.2f}g at "
        f"{concentration:.0f}% fragrance. 0.1g scale; notes are "
        "fragrance oils/accords.",
        f"Top: {fmt(TOP)}",
        f"Heart: {fmt(HEART)}",
        f"Base: {fmt(BASE)}",
        f"Perfumer's alcohol {ALCOHOL_G:.2f}g "
        f"(oils {oils_g:.2f}g + alcohol {ALCOHOL_G:.2f}g = {TOTAL_G:.2f}g)",
        "1. Weigh base, heart, then top oils into a clean dark bottle, "
        "taring the scale between additions.",
        "2. Add alcohol, cap, swirl 1 minute until clear.",
        "3. Macerate 14 days in a cool dark cupboard; swirl daily "
        "for the first 7 days.",
        "4. Rest 2 days, then pour into a spray bottle.",
        "Patch test first: dab inner elbow, wait 24 hours; "
        "do not wear if it irritates.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    for note in (
        "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
        "praline", "vanilla", "patchouli", "tonka bean",
    ):
        assert note in text
    return text


def main():
    text = build_recipe()
    out = Path("/output/entry.txt")
    if not out.parent.is_dir():
        out = Path("output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
