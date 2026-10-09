"""
Play 7, nothing measured: the kill trial of play 4. On f66r the first word of a line often carries a sign
of its own in front (the extra sign of the start of a line: y, d, s, t, p; the corpus keeps it in the column
letter and the rest of the word in stem). Does the sign of the column go with that extra sign, or with the
word under it?

For every line of f66r: the sign of the column, the extra sign of the first word (if the corpus takes one
off) and the first glyph of the rest. Counted as in play 4 (seam of language B; signs moved by 1 to 31
lines beside): the sign against the first glyph of the rest of the word, for all lines and for the lines
where an extra sign was taken off; and the sign against the extra sign itself.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import corpus
import sevlib
import hra4_znak_radku as leafs
from lines import GLYPHS


def main() -> None:
    table = sevlib.seam("podoba B")
    leaf = leafs.read(leafs.F66R)
    signs = [leafs.AS_END.get(sign, sign) for sign, _ in leaf]
    first = [token for token in corpus.tokens() if token.page == "f66r" and token.kind == "P" and token.place == 1]
    print(f"{len(first)} first words of lines of f66r in the corpus; {len(leaf)} lines with a sign")
    rows = []
    for at, ((sign, words), token) in enumerate(zip(leaf, first)):
        extra = token.letter.split(":")[-1] if token.letter not in ("-", "") else None
        rest = GLYPHS.findall(token.stem)[0]
        rows.append((signs[at], extra, rest))
        print(f"  {at + 1:>2} {sign:<4} {token.written:<14} extra {extra or '-':<3} rest {token.stem:<12} sign->rest {sevlib.mark(table, signs[at], rest) if signs[at] else '?':<3}" + (f" sign->extra {sevlib.mark(table, signs[at], extra) if signs[at] else '?'}" if extra else ""))

    def judged(said: str, pairs: list[tuple[str | None, str]], lines: list[int]) -> None:
        own = leafs.count(table, pairs)
        liked = []
        for shift in range(1, len(leaf)):
            moved = [(signs[(at - shift) % len(leaf)], rows[at][which]) for at, which in lines]
            liked.append(leafs.count(table, moved)["+"])
        liked.sort()
        print(f"  {said}: liked {own['+']}, avoided {own['-']}, about chance {own['=']}, not said {own['?']} (of {len(pairs)}); signs moved: liked {liked[0]} to {liked[-1]}, middle {liked[len(liked) // 2]}, at least as many {sum(1 for found in liked if found >= own['+'])} of {len(liked)}")

    everything = [(at, 2) for at in range(len(rows))]
    judged("sign -> first glyph of the rest, all lines", [(rows[at][0], rows[at][2]) for at, _ in everything], everything)
    with_extra = [(at, 2) for at in range(len(rows)) if rows[at][1]]
    judged("sign -> first glyph of the rest, lines with an extra sign", [(rows[at][0], rows[at][2]) for at, _ in with_extra], with_extra)
    without = [(at, 2) for at in range(len(rows)) if not rows[at][1]]
    judged("sign -> first glyph, lines without an extra sign", [(rows[at][0], rows[at][2]) for at, _ in without], without)
    extras = [(at, 1) for at in range(len(rows)) if rows[at][1]]
    judged("sign -> the extra sign itself", [(rows[at][0], rows[at][1]) for at, _ in extras], extras)


if __name__ == "__main__":
    main()
