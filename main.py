#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe recreating the Dior Sauvage scent.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, Python 3.13.
"""

import os

RECIPE = """DIY Sauvage-Inspired Eau de Toilette (10% EDT, 20 ml) - an original inspired-by formula, not the commercial one.

CONCENTRATE - mix in this order in a 30 ml amber glass bottle:
1. Base: ambroxan 0.3 g + vanilla absolute 4 drops. Swirl until dissolved.
2. Heart: lavender 10 drops, star anise 4 drops, Sichuan pepper 6 drops.
3. Top: Calabrian bergamot 12 drops, added last.
Macerate: cap, shake 30 seconds, rest 2 weeks in a cool, dark place, shaking every 2-3 days.

DILUTION: add 18 ml perfumer's alcohol (or 95% ethanol) to the concentrate, shake, rest 48 hours, then filter through a coffee filter if cloudy. Final: 20 ml at about 10% fragrance concentration.

USE: 2-3 sprays on skin or clothes; lasts 4-6 hours.

SAFETY: patch-test first - one diluted drop on your inner forearm, wait 24 hours. Alcohol is flammable: no flames, mix in a ventilated room. Bergamot can make skin sun-sensitive, so don't spray before sun exposure. Store cool, dark and upright, away from children and pets.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
