"""
Is the first word of a line an ordinary word with something added in front?

Line-initial words (not in the first line of a paragraph) are looked up in the
vocabulary of words from the middle of lines, as they are and with their first glyph
cut off. Control: middle-of-line words from the first half of the text, looked up in
the middle-of-line vocabulary of the second half, treated the same way.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_start.py
"""

from __future__ import annotations

from collections import Counter
from lines import voynich_paragraphs

Word = tuple[str, ...]


def main() -> None:
    for language in ("A", "B"):
        paragraphs = voynich_paragraphs(language)
        starts = [line[0] for p in paragraphs for line in p[1:] if len(line) > 2]
        middles = [w for p in paragraphs for line in p for w in line[1:-1]]
        half = len(middles) // 2
        first_half, vocabulary = middles[:half], Counter(middles[half:])
        full_vocabulary = Counter(middles)

        print(f"\n== Voynich {language}: {len(starts)} line starts, {len(middles)} middle words")
        print(f"  {'':<22}{'as is':>8}{'minus 1st glyph':>17}")
        for name, words, lookup in (("line starts", starts, full_vocabulary), ("middle (control)", first_half, vocabulary)):
            as_is = found(words, lookup)
            cut = found([w[1:] for w in words if len(w) > 1], lookup)
            print(f"  {name:<22}{as_is:8.0%}{cut:17.0%}")

        report_first_glyphs(starts, first_half, full_vocabulary)


def found(words: list[Word], vocabulary: Counter) -> float:
    return sum(1 for w in words if vocabulary[w] > 0) / len(words)


def report_first_glyphs(starts: list[Word], middles: list[Word], vocabulary: Counter) -> None:
    """
    Which first glyphs are over-represented at line start, and does cutting them off leave a known word?
    """
    at_start = Counter(w[0] for w in starts)
    in_middle = Counter(w[0] for w in middles)
    print("  first glyph   start  middle   ratio   start word known / known after cut")
    for glyph, count in at_start.most_common(10):
        with_glyph = [w for w in starts if w[0] == glyph]
        start_share = count / len(starts)
        middle_share = in_middle[glyph] / len(middles)
        print(
            f"  {glyph:<12}{start_share:7.0%}{middle_share:8.0%}{start_share / max(middle_share, 1e-9):8.1f}"
            f"   {found(with_glyph, vocabulary):6.0%} / {found([w[1:] for w in with_glyph if len(w) > 1], vocabulary):6.0%}"
        )


if __name__ == "__main__":
    main()
