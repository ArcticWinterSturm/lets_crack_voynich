"""
Every word of the wheel laid on the table of the line start: do the words of the wheel that have no mark before
them stand in the form a word has at the start of a line?

For a word with first glyph g1 and second glyph g2: how many words of the text of paragraphs begin g1 g2 as the
first word of a line and how many inside lines (share first; all words 11.9 %), and the rank of g1 among the
first glyphs of first words of lines whose second glyph is g2. Listed by what stands before the word on its ring:
a group of marks (last mark a sign the book writes), a lone sign the book does not write (v, x, 172, vo), a
word, or the start bar. Also the fifteen words of the word column of f66r, which stand alone.

Free variants merged for the lookup: t as k, f as p (both noted), sh kept apart from ch. No null except the
same count on the words of the ring dealt anew over its places.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import json
import random
import corpus
from pathlib import Path
from lines import GLYPHS
from collections import Counter

PACK = json.loads((Path(__file__).parent.parent.parent / "isolog" / "pack.json").read_text())
UNWRITTEN = {"v", "x", "172", "vo", "169", "170", "171"}
LINE_SIGNS = {"d", "y", "s", "t", "p", "f", "k", "q"}
COLUMN = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()


def glyphs(word: str) -> list[str]:
    return GLYPHS.findall(word)


def main() -> None:
    text = [t for t in corpus.tokens() if t.kind == "P" and t.noise == "-" and t.length > 1]
    first = Counter()
    inside = Counter()
    whole_first = Counter()
    whole_inside = Counter()
    for t in text:
        g = glyphs(t.written)
        key = (g[0], g[1] if len(g) > 1 else "-")
        if t.place == 1 and not t.opens:
            first[key] += 1
            whole_first[t.written] += 1
        elif t.place > 1:
            inside[key] += 1
            whole_inside[t.written] += 1
    base = sum(first.values()) / (sum(first.values()) + sum(inside.values()))
    print(f"text of paragraphs: {sum(first.values())} first words of lines (not of paragraphs), {sum(inside.values())} words inside lines; share first {base:.1%}")

    def lookup(word: str) -> tuple[str, float, int, int, str]:
        g = glyphs(word)
        key = (g[0], g[1] if len(g) > 1 else "-")
        a, b = first[key], inside[key]
        rivals = Counter({g1: n for (g1, g2), n in first.items() if g2 == key[1]})
        rank = [g1 for g1, _ in rivals.most_common()].index(key[0]) + 1 if key[0] in rivals else 0
        top = ", ".join(f"{g1} {n}" for g1, n in rivals.most_common(4))
        return f"{key[0]}+{key[1]}", (a / (a + b) if a + b else float("nan")), a, b, f"rank {rank or '-'} of the line-first glyphs before {key[1]}: {top}"

    print("\nglyphs before a second glyph, first words of lines (the table as written, whole)")
    for g2 in ("ch", "sh", "o", "a", "k", "t", "d", "y", "e", "l", "r"):
        rivals = Counter({g1: n for (g1, x), n in first.items() if x == g2})
        inner = Counter({g1: n for (g1, x), n in inside.items() if x == g2})
        total, total_in = sum(rivals.values()), sum(inner.values())
        print(f"  before {g2:<3} line-first {total:>4}: " + ", ".join(f"{g1} {n / total:.0%}" for g1, n in rivals.most_common(6)) + f"   | inside {total_in:>5}: " + ", ".join(f"{g1} {n / total_in:.0%}" for g1, n in inner.most_common(5)))

    rows = []
    for ring in ("ring1", "ring3", "ring4"):
        items = PACK[ring]
        for i, item in enumerate(items):
            if item["kind"] != "word" or len(glyphs(item["text"])) < 2:
                continue
            before = items[i - 1]
            if i == 0:
                context = "bar"
            elif before["kind"] == "word":
                context = "word"
            elif before["text"] in UNWRITTEN or (i == 1 and before["text"] == "v"):
                context = "unwritten"
            else:
                context = "mark"
            rows.append((ring, context, before["text"], item["text"], item["middle"]))
    rows.append(("outside", "bar", "-", "dairal", 312.5))

    for context in ("bar", "unwritten", "word", "mark"):
        chosen = [r for r in rows if r[1] == context]
        print(f"\nwords of the wheel standing after: {context}  ({len(chosen)})")
        signs = 0
        for ring, _, before, word, angle in chosen:
            pair, share, a, b, rank = lookup(word)
            sign = glyphs(word)[0] in LINE_SIGNS
            signs += sign
            whole = whole_first[word] + whole_inside[word]
            alone = f"the word itself {whole_first[word]} of {whole} first" if whole else "the word itself not in the text"
            print(f"  {ring:<7} {angle:5.0f}°  {before:>9} > {word:<10} {pair:<6} first {a:>4}, inside {b:>5}, share first {share:>4.0%}  {'LINE SIGN' if sign else '         '}  {rank}; {alone}")
        print(f"  begin with d, y, s, t, p, f, k or q: {signs} of {len(chosen)}")

    print("\nthe word column of f66r (every word stands alone)")
    signs = 0
    for word in COLUMN:
        pair, share, a, b, rank = lookup(word)
        sign = glyphs(word)[0] in LINE_SIGNS
        signs += sign
        print(f"  {word:<8} {pair:<6} first {a:>4}, inside {b:>5}, share first {share:>4.0%}  {'LINE SIGN' if sign else '         '}  {rank}")
    print(f"  begin with d, y, s, t, p, f, k or q: {signs} of {len(COLUMN)}")

    every_first = sum(n for (g1, _), n in first.items() if g1 in LINE_SIGNS) / sum(first.values())
    every_inside = sum(n for (g1, _), n in inside.items() if g1 in LINE_SIGNS) / sum(inside.values())
    print(f"\nin the text a word begins with one of those glyphs: first word of a line {every_first:.1%}, inside a line {every_inside:.1%}")
    for kind in ("C", "R", "L"):
        other = [t for t in corpus.tokens() if t.kind == kind and t.noise == "-" and t.length > 1 and t.page != "f57v"]
        if other:
            share = sum(glyphs(t.written)[0] in LINE_SIGNS for t in other) / len(other)
            print(f"  loci of kind {kind} outside f57v: {share:.1%} of {len(other)} words")

    rng = random.Random(3)
    ring1 = [r for r in rows if r[0] == "ring1"]
    real = sum(glyphs(r[3])[0] in LINE_SIGNS for r in ring1 if r[1] in ("word", "bar", "unwritten")), sum(glyphs(r[3])[0] in LINE_SIGNS for r in ring1 if r[1] == "mark")
    words = [r[3] for r in ring1]
    as_good = 0
    for _ in range(20000):
        rng.shuffle(words)
        free = sum(glyphs(w)[0] in LINE_SIGNS for w, r in zip(words, ring1) if r[1] in ("word", "bar", "unwritten"))
        as_good += free >= real[0]
    print(f"\nring 1: words with no written mark before them that begin with a line sign: {real[0]} of {sum(r[1] in ('word', 'bar', 'unwritten') for r in ring1)}; after a written mark {real[1]} of {sum(r[1] == 'mark' for r in ring1)}; the words of the ring dealt anew over its places give as many or more in {as_good} of 20000")


main()
