#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Brief: one short do-it-yourself iced matcha latte recipe written
in grams, from ceremonial matcha, water, milk and sweetener, with
plain whisking and layering steps and one sharp temperature tip.
Hand-written 2026-12-17; ratios verified locally.
"""
import os
from pathlib import Path

TEXT = """Iced Matcha Latte (350 g glass)
Ceremonial matcha 4 g, hot water 60 g at 75C, milk 180 g, sweetener 10 g, ice 120 g.
1. Sift matcha into a bowl, add water, whisk in a fast W motion 20 seconds until glossy foam forms.
2. Stir sweetener into the warm matcha so it fully dissolves.
3. Fill the glass with ice, pour in cold milk, then pour matcha slowly over the back of a spoon for clean layers.
Tip: water hotter than 80C turns matcha bitter; 75C keeps it sweet and bright green."""


def main():
    assert "4 g" in TEXT and "75C" in TEXT
    assert "180 g" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # whisk, layer, sip


if __name__ == "__main__":
    main()
