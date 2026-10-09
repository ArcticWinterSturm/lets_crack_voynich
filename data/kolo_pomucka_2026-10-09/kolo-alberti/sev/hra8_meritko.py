"""
Play 8, nothing measured: the scale for play 4. What share of pairs falls into the cells the seam likes
(+, ++), avoids (-, --), or takes as chance (=), for four kinds of pairs in the paragraphs of language B:

  inside   last glyph of a word -> first glyph of the next word on the line (the seam itself; the ceiling)
  break    last glyph of a line -> first glyph of the next line of the paragraph (no seam is known there)
  extra    the extra sign taken off the first word of a line (column letter of the corpus) -> first glyph
           of the rest of that word
  f66r     the sign of the column -> first glyph of the first word of its line (play 4)

Only pairs whose first member is a glyph that ends words often enough to be said (y n l r s o d m) are
counted; the cells are those of language B as written.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import corpus
import sevlib
import hra4_znak_radku as leafs
from lines import GLYPHS
from collections import Counter

ENDS = set("ynlrsodm")


def shares(table, pairs: list[tuple[str, str]]) -> str:
    found = Counter(sevlib.mark(table, last, first)[0] for last, first in pairs if last in ENDS)
    said = found["+"] + found["-"] + found["="]
    if not said:
        return "nothing said"
    return f"liked {found['+'] / said * 100:4.0f} %  avoided {found['-'] / said * 100:4.0f} %  chance {found['='] / said * 100:4.0f} %  (said {said}, not said {found['?']})"


def main() -> None:
    table = sevlib.seam("podoba B")
    rows = [token for token in corpus.tokens() if token.kind == "P" and token.language == "B"]
    lines: dict[tuple[str, str], list] = {}
    for token in rows:
        lines.setdefault((token.page, token.locus), []).append(token)
    ordered = list(lines.values())

    inside, across, extra = [], [], []
    for line in ordered:
        words = [token.written for token in line if token.noise == "-"]
        glyphs = [GLYPHS.findall(word) for word in words]
        inside += [(one[-1], other[0]) for one, other in zip(glyphs, glyphs[1:]) if one and other]
        head = line[0]
        if head.letter not in ("-", "") and head.letter.startswith("L"):
            rest = GLYPHS.findall(head.stem)
            if rest:
                extra.append((head.letter.split(":")[-1], rest[0]))
    for one, other in zip(ordered, ordered[1:]):
        if one[0].page != other[0].page or other[0].opens == 1:
            continue
        last, first = GLYPHS.findall(one[-1].written), GLYPHS.findall(other[0].written)
        if last and first:
            across.append((last[-1], first[0]))

    leaf = leafs.read(leafs.F66R)
    column = [(leafs.AS_END.get(sign, sign) or "?", leafs.first_glyph(words[0])) for sign, words in leaf]
    print(f"inside a line    {shares(table, inside)}")
    print(f"across a break   {shares(table, across)}")
    print(f"extra sign, book {shares(table, extra)}")
    print(f"f66r, column     {shares(table, column)}")
    print()
    print("extra sign -> first glyph of the rest, the commonest pairs of the book (language B):")
    for (last, first), count in Counter(extra).most_common(14):
        print(f"  {last} -> {first}: {count:>3}  {sevlib.mark(table, last, first) if last in ENDS else '?'}")


if __name__ == "__main__":
    main()
