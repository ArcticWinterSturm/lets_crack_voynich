"""
The table 'extra sign x start of the word behind it' from the corpus (FAKTA A21, A23), whole.

Rows are the first glyph of the stem (the word without the glyph the layer letters takes off), columns the glyph
taken off. Printed for the first words of lines and of paragraphs, for all hands and by hand, and next to it what
the first word of a line starts with when nothing is taken off. Nothing is merged; glyphs as lines.GLYPHS.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import corpus
from lines import GLYPHS
from collections import Counter


def first(word: str) -> str:
    return GLYPHS.match(word).group()


def table(rows, label: str) -> None:
    pairs = Counter((row.letter[2:], first(row.stem)) for row in rows)
    signs = [s for s, _ in Counter(row.letter[2:] for row in rows).most_common()]
    starts = [s for s, _ in Counter(first(row.stem) for row in rows).most_common()]
    print(f"\n{label}: {len(rows)} words with a glyph taken off")
    print("  start    " + "".join(f"{s:>9}" for s in signs) + "      n")
    for start in starts:
        n = sum(pairs[s, start] for s in signs)
        if n < 3:
            continue
        print(f"  {start:<8} " + "".join(f"{pairs[s, start]:>4} {pairs[s, start] / n:>4.0%}" for s in signs) + f"  {n:>5}")
    print("  all      " + "".join(f"{sum(pairs[s, st] for st in starts):>9}" for s in signs))


def main() -> None:
    text = [t for t in corpus.tokens() if t.kind == "P" and t.noise == "-" and t.length > 1]
    line = [t for t in text if t.place == 1 and not t.opens]
    paragraph = [t for t in text if t.place == 1 and t.opens]
    for hands in ("12345", "1", "2", "3", "5"):
        table([t for t in line if t.letter.startswith("L:") and t.hand in hands], f"LINE, hands {hands}")
    table([t for t in paragraph if t.letter.startswith("P:")], "PARAGRAPH, all hands")

    print("\nfirst word of a line, nothing taken off: first glyph (share), against words inside lines")
    bare = Counter(first(t.written) for t in line if t.letter == "-")
    inside = Counter(first(t.written) for t in text if t.place > 1)
    for g, n in bare.most_common(14):
        print(f"  {g:<4} {n:>5} {n / sum(bare.values()):>6.1%}   inside {inside[g] / sum(inside.values()):>6.1%}")

    print("\nfirst word of a line as written: first glyph, all lines (taken off or not)")
    every = Counter(first(t.written) for t in line)
    for g, n in every.most_common(14):
        print(f"  {g:<4} {n:>5} {n / sum(every.values()):>6.1%}   inside {inside[g] / sum(inside.values()):>6.1%}")

    print("\nsecond glyph of the first word of a line by its first glyph (as written), top pairs")
    two = Counter((first(t.written), first(t.written[len(first(t.written)):]) if len(t.written) > len(first(t.written)) else "-") for t in line)
    for a in ("y", "d", "s", "t", "p", "o", "q", "k", "l", "r", "f", "ch", "sh"):
        n = sum(v for (x, _), v in two.items() if x == a)
        if not n:
            continue
        print(f"  {a:<3} {n:>5}: " + ", ".join(f"{b} {v} ({v / n:.0%})" for (x, b), v in two.most_common() if x == a and v / n >= 0.04))
    print("\nthe same inside lines")
    two_in = Counter((first(t.written), first(t.written[len(first(t.written)):]) if len(t.written) > len(first(t.written)) else "-") for t in text if t.place > 1)
    for a in ("y", "d", "s", "t", "p", "o", "q", "k", "l", "r", "f", "ch", "sh"):
        n = sum(v for (x, _), v in two_in.items() if x == a)
        if not n:
            continue
        print(f"  {a:<3} {n:>5}: " + ", ".join(f"{b} {v} ({v / n:.0%})" for (x, b), v in two_in.most_common() if x == a and v / n >= 0.04))


main()
