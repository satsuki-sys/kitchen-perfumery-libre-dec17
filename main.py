"""Kitchen Perfumery: an original Libre-inspired DIY perfume recipe.

Blend structure (from Libre's public notes):
- Top: lavender, mandarin, blackcurrant, petitgrain — the bright opening.
- Heart: lavender, orange blossom, jasmine — the floral core.
- Base: musk, vanilla, cedar, ambergris-style ambroxan — the warm dry-down.

This is an original inspired-by interpretation using beginner-buyable
essential oils, absolutes, and aroma materials — not the proprietary
formula. Amounts make one ~10 g bottle at about 15% fragrance strength:
1.50 g of fragrance materials plus 8.50 g of perfumer's alcohol.

Revision: tightened the recipe text to fit the 800-character cap while
keeping every ingredient in grams, clarifying that vanillin carries the
vanilla note and ambroxan the ambergris-style note, and shortening the
mixing/maceration steps so a first-time maker can follow them at a
kitchen table.
"""

import os

ENTRY = """Libre-Inspired Kitchen Perfume (10g bottle)
Original inspired-by recipe, not the proprietary formula.
Top: lavender oil 0.25g, mandarin oil 0.20g, blackcurrant bud absolute 0.03g, petitgrain oil 0.12g
Heart: lavender absolute 0.15g, orange blossom absolute 0.15g, jasmine absolute 0.10g
Base: white musk 0.20g, vanillin (vanilla) 0.08g, cedarwood oil 0.12g, ambroxan (ambergris-style) 0.10g
Perfumer's alcohol 8.50g
1. On a 0.01g scale, weigh base, heart, then top into a clean glass vial.
2. Add alcohol, cap, shake 1 minute until powders dissolve.
3. Macerate 14 days in a dark cupboard; shake gently daily.
4. Rest 2 days, coffee-filter into a spray bottle, label with date.
Safety: patch-test inner elbow, wait 24 hours; stop if irritated. Avoid eyes/flames."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
