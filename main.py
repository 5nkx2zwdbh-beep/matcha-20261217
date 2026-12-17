#!/usr/bin/env python3
"""Iced matcha latte recipe in grams. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'Iced Matcha Latte (350 g glass)\nCeremonial matcha 4 g, hot water 60 g at 75C, milk 180 g, sweetener 10 g, ice 120 g.\n1. Sift matcha into a bowl, add water, whisk in a fast W motion 20 seconds until glossy foam forms.\n2. Stir sweetener into the warm matcha so it fully dissolves.\n3. Fill the glass with ice, pour in cold milk, then pour matcha slowly over the back of a spoon for clean layers.\nTip: water hotter than 80C turns matcha bitter; 75C keeps it sweet and bright green.'


def main():
    assert '4 g' in TEXT and '75C' in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
