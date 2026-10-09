"""
What the eye sees in the unwrapped lines of u1_look and u2_disk_and_set, said as "k of n": for every unwrapping,
over the first ten lines of f66r and two paragraphs each of f78r and f103r, how many different units there are,
how many of the units are the most written one, and the longest run of one unit written again and again. For
the unwrappings of one unit a word the same is said of as many letters of a Latin herbal, and of as many of its
forced syllables: what a text carried one letter (or one syllable) a word would show.

Nothing is tested; these are the numbers of the sample the eye looked at.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u8_look_counts.py
"""

from __future__ import annotations

import cit
import cit2
import wrap
from collections import Counter
from lm_gain import read_text

TEXT = "latin_herbarium_egerton747"


def main() -> None:
    lines = cit.read_text_lines()
    sample = [line for line in lines if line.page == cit.LEAF][:10]
    for page, count in (cit.BATHS, cit.RECIPES):
        sample += [line for paragraph in cit.paragraphs_of(lines, page, count) for line in paragraph]
    words = [word for line in sample for word in line.stems]
    print(f"the sample: {len(sample)} lines, {len(words)} words")
    print(f"  {'unwrapping':<36} units  different  most written (how many)   longest run of one unit")
    for name, unwrap in cit2.unwrappings().items():
        said(name, [unit for word in words for unit in unwrap(cit.glyphs_of(word))])

    latin = read_text(TEXT)
    half = len(latin) // 2
    said("Latin, a letter for a word", wrap.spelled_stream(latin[half:])[: len(words)])
    said("Latin, a syllable for a word", [consonant + vowel for word in latin[half:] for consonant, vowel in wrap.syllables(word)][: len(words)])
    said("Latin, two letters for a word", wrap.spelled_stream(latin[half:])[: 2 * len(words)])


def said(name: str, stream: list[str]) -> None:
    most, written = Counter(stream).most_common(1)[0]
    longest = run = 1
    for before, after in zip(stream, stream[1:]):
        run = run + 1 if before == after else 1
        longest = max(longest, run)
    print(f"  {name:<36} {len(stream):>5}  {len(set(stream)):>9}  {most:>8} ({written} of {len(stream)}){'':<6} {longest}")


if __name__ == "__main__":
    main()
