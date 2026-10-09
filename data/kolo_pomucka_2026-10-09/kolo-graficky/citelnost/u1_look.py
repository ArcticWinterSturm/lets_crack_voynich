"""
Every unwrapping printed on the first ten lines of f66r and on two paragraphs of the baths and of the recipes,
to be looked at. Nothing is counted.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/u1_look.py
"""

from __future__ import annotations

import cit


def main() -> None:
    lines = cit.read_text_lines()
    leaf = [line for line in lines if line.page == cit.LEAF][:10]
    baths = cit.paragraphs_of(lines, *cit.BATHS)
    recipes = cit.paragraphs_of(lines, *cit.RECIPES)

    print("## the text as written")
    print_written("f66r, lines 1 to 10 (the sign of the column before the line)", leaf, cit.LEAF_SIGNS)
    for name, paragraphs in ((f"baths {cit.BATHS[0]}", baths), (f"recipes {cit.RECIPES[0]}", recipes)):
        for number, paragraph in enumerate(paragraphs, 1):
            print_written(f"{name}, paragraph {number}", paragraph, None)

    for name, unwrap in cit.UNWRAPPINGS.items():
        print(f"\n\n## {name}: {unwrap.__doc__.strip().splitlines()[0]}")
        print_unwrapped("f66r, lines 1 to 10", leaf, unwrap, cit.LEAF_SIGNS)
        for label, paragraphs in ((f"baths {cit.BATHS[0]}", baths), (f"recipes {cit.RECIPES[0]}", recipes)):
            for number, paragraph in enumerate(paragraphs, 1):
                print_unwrapped(f"{label}, paragraph {number}", paragraph, unwrap, None)


def print_written(title: str, lines: list[cit.TextLine], signs: tuple[str, ...] | None) -> None:
    print(f"\n  {title}")
    for number, line in enumerate(lines):
        sign = f"{signs[number]:<4}" if signs else ""
        print(f"    {line.locus:>3} {sign}{' '.join(line.words)}")


def print_unwrapped(title: str, lines: list[cit.TextLine], unwrap, signs: tuple[str, ...] | None) -> None:
    print(f"\n  {title}")
    for number, line in enumerate(lines):
        sign = f"{signs[number]:<4}" if signs else ""
        print(f"    {line.locus:>3} {sign}{cit.shown(cit.unwrapped(line.stems, unwrap))}")


if __name__ == "__main__":
    main()
