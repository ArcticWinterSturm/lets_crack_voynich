"""
Opponent's second look at K1.

A  Two readings of "the sign of the column goes with the first glyph of its line": the sign as the end of a
   word before (the seam across a space), or the sign as the first glyph of the same word written apart
   (two glyphs side by side at the start of a word). For every line of f66r both ratios.
B  The same pair counted on the items "marks and a word" of rings 1 and 3 of the wheel (T2): the last mark
   before the word against the first glyph of the word; marks dealt anew among the words beside.
C  The break of a line on f66r: last glyph of the line above against the first glyph (what the seeker gives
   as 8 liked and 9 avoided of 27).
D  Whether the first words of the lines of f66r look like first words of lines of the book or like words
   inside a line: how many carry a glyph in front that the corpus takes off as the letter of the line.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import op_k1
import op_lib
from collections import Counter

T2 = (
    ("3", ("o", "d"), "okeeod"), ("3", ("l", "o"), "lkeeol"), ("3", ("yf",), "aros"), ("3", ("s", "y"), "chedaiin"), ("3", ("k",), "eeety"),
    ("3", ("x",), "deeodal"), ("3", ("vo",), "tchor"), ("3", ("sh",), "kedar"), ("3", ("172",), "daiin"),
    ("1", ("v",), "saly"), ("1", ("vs", "ar"), "okees"), ("1", ("o", "d"), "soefchees"), ("1", ("l", "g"), "sos"), ("1", ("f", "o"), "rkedam"),
    ("1", ("sh",), "ofol"), ("1", ("s", "y"), "daiir"), ("1", ("a", "r"), "opaiin"), ("1", ("v", "r"), "okeey"), ("1", ("d", "o", "l"), "shkeal"), ("1", ("o", "k"), "sher"),
)
ORDERS = 400


class Inside:
    """
    The first two glyphs of a word: how many times more often the pair opens a word than the counts of the
    first and of the second glyph give.
    """

    def __init__(self, words: list[tuple[str, ...]]) -> None:
        self.pairs: Counter[tuple[str, str]] = Counter()
        self.firsts: Counter[str] = Counter()
        self.seconds: Counter[str] = Counter()
        for word in words:
            if len(word) < 2:
                continue
            self.pairs[word[0], word[1]] += 1
            self.firsts[word[0]] += 1
            self.seconds[word[1]] += 1
        self.total = sum(self.pairs.values())

    def times(self, first: str, second: str) -> float | None:
        expected = self.firsts[first] * self.seconds[second] / self.total
        return self.pairs[first, second] / expected if expected >= op_lib.LEAST else None


def main() -> None:
    rng = random.Random(66)
    found = op_lib.rows()
    leaf = op_lib.lines_of(found, pages=("f66r",))
    signs = op_k1.laid(op_k1.ALONE)
    book = op_lib.lines_of(found, language="B")
    seam = op_lib.seam_of(found, language="B")
    inside = Inside([op_lib.glyphs(word) for row in book for word in row.words if "?" not in word])

    print("# A the sign as the end of a word before (seam) or as the first glyph of the same word written apart (inside)")
    counts = Counter()
    for at, (sign, row) in enumerate(zip(signs, leaf)):
        key = op_k1.key_of(sign)
        first = op_lib.glyphs(row.words[0])[0]
        glyph = op_k1.AS_END.get(sign, sign)
        across = seam.times(key, first) if key else None
        within = inside.times(glyph, first) if not glyph[0].isdigit() else None
        if key:
            counts["seam " + op_lib.mark(across)] += 1
            counts["inside " + op_lib.mark(within)] += 1
        print(f"  {at + 1:>2} {sign:<4} {row.words[0]:<12} seam {'' if across is None else f'{across:4.1f}x':<6}{op_lib.mark(across) if key else '?'}   inside a word {glyph}{first}: {'' if within is None else f'{within:4.1f}x':<6}{op_lib.mark(within)}  ({inside.pairs[glyph, first]} words open so)")
    print("  on the 17 lines whose sign ends words: " + ", ".join(f"{name}: {count}" for name, count in sorted(counts.items())))

    print("\n# B the items 'marks and a word' of the wheel (T2): last mark -> first glyph of the word")
    for name, table in (("language B", seam), ("hand 1", op_lib.seam_of(found, hands="1"))):
        pairs = []
        for ring, marks, word in T2:
            last = op_lib.glyphs(marks[-1])[-1] if not marks[-1][0].isdigit() else None
            key = last if last in op_k1.ENDS else None
            first = op_lib.glyphs(word)[0]
            pairs.append((key, first))
            times = table.times(key, first) if key else None
            print(f"  {name:<10} ring {ring} ({' '.join(marks)}) {word:<10} {key or '-'} > {first:<3} {'' if times is None else f'{times:4.1f}x':<6} {op_lib.mark(times) if key else '?'}")
        own = Counter(op_lib.mark(table.times(key, first)) if key else "?" for key, first in pairs)
        moved = []
        for _ in range(ORDERS):
            keys = [key for key, _ in pairs]
            rng.shuffle(keys)
            moved.append(sum(1 for key, (_, first) in zip(keys, pairs) if key and op_lib.mark(table.times(key, first)) == "+"))
        moved.sort()
        print(f"  {name}: liked {own['+']}, avoided {own['-']}, chance {own['=']}, not said {own['?']} (of {len(pairs)}); marks dealt anew: {moved[0]} to {moved[-1]}, middle {moved[len(moved) // 2]}; at least {own['+']}: {sum(1 for one in moved if one >= own['+'])} of {ORDERS}")

    print("\n# C the break of a line on f66r: last glyph of the line above -> first glyph (not across a paragraph)")
    own = Counter()
    for at in range(1, len(leaf)):
        if at in op_k1.OPENING:
            continue
        last = op_lib.glyphs(leaf[at - 1].words[-1])[-1]
        first = op_lib.glyphs(leaf[at].words[0])[0]
        own[op_lib.mark(seam.times(last, first))] += 1
    print(f"  liked {own['+']}, avoided {own['-']}, chance {own['=']}, not said {own['?']} (of {sum(own.values())})")

    print("\n# D do the first words of the lines of f66r carry the letter of the line (as first words do in the book)?")
    import corpus
    first_tokens = [token for token in corpus.tokens() if token.page == "f66r" and token.kind == "P" and token.place == 1]
    with_letter = [token for token in first_tokens if token.letter not in ("-", "")]
    print(f"  f66r: {len(with_letter)} of {len(first_tokens)} first words have a letter taken off by the corpus: " + " ".join(f"{token.written}[{token.letter}]" for token in with_letter))
    everything = [token for token in corpus.tokens() if token.kind == "P" and token.language == "B" and token.place == 1]
    print(f"  language B: {sum(1 for token in everything if token.letter not in ('-', ''))} of {len(everything)} first words of lines have one")
    inner = [token for token in corpus.tokens() if token.kind == "P" and token.language == "B" and token.place > 1]
    print(f"  language B, words inside a line: {sum(1 for token in inner if token.letter not in ('-', ''))} of {len(inner)}")
    starts = Counter(op_lib.glyphs(row.words[0])[0] for row in leaf)
    print("  first glyphs of the 32 lines of f66r: " + " ".join(f"{glyph} {count}" for glyph, count in starts.most_common()))
    mid = Counter(op_lib.glyphs(word)[0] for row in leaf for word in row.words[1:] if "?" not in word)
    total = sum(mid.values())
    print("  first glyphs of the other words of f66r (%): " + " ".join(f"{glyph} {count / total * 100:.0f}" for glyph, count in mid.most_common(10)))


if __name__ == "__main__":
    main()
