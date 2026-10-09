"""
Opponent's check of candidate K1 (the sign of the column of f66r does to the first word of its line what the
last glyph of the word before does inside a line).

1  The count of the seeker again, with my own reader and my own seam table: for every line of f66r the pair
   (sign of the column, first glyph of the first word) and how the seam of the text takes it.
2  The same under other thresholds, other bodies of text, uncertain spaces joined.
3  The signs dealt anew among the lines (random orders, not only the 31 shifts of the seeker), the whole leaf
   and inside paragraphs; without the first lines of paragraphs.
4  Other ways of laying the 34 signs against the 32 lines (which two signs have no line).
5  The steps of the candidate taken by the letter: what the rule says to write before the stem of the first
   word given the sign as the key, against what is written; the same rule inside the lines of the leaf.
6  f49v the same way (T5).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import op_lib
import itertools
import word_parts
from collections import Counter

SIGNS = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
ALONE = (17, 24)
OPENING = (0, 7, 13, 17, 20)
AS_END = {"air": "r"}
ENDS = set("ynlrsodm")
TALL = set("ktpf") | {"ckh", "cth", "cph", "cfh"}
ORDERS = 400


def laid(alone: tuple[int, ...]) -> list[str]:
    return [sign for at, sign in enumerate(SIGNS) if at not in alone]


def key_of(sign: str) -> str | None:
    sign = AS_END.get(sign, sign)
    return sign if sign in ENDS else None


def judged(table: op_lib.Seam, signs: list[str], firsts: list[str], liked: float = 1.3, avoided: float = 0.7, lines: tuple[int, ...] | None = None) -> Counter:
    found: Counter[str] = Counter()
    for at, (sign, first) in enumerate(zip(signs, firsts)):
        if lines is not None and at not in lines:
            continue
        key = key_of(sign)
        found[op_lib.mark(table.times(key, first), liked, avoided) if key else "?"] += 1
    return found


def dealt(table: op_lib.Seam, signs: list[str], firsts: list[str], rng: random.Random, groups: list[list[int]], lines: tuple[int, ...] | None = None, liked: float = 1.3) -> list[int]:
    """
    The count of liked pairs with the signs dealt anew inside every group of lines, ORDERS times.
    """
    out = []
    for _ in range(ORDERS):
        moved = list(signs)
        for group in groups:
            taken = [signs[at] for at in group]
            rng.shuffle(taken)
            for at, sign in zip(group, taken):
                moved[at] = sign
        out.append(judged(table, moved, firsts, liked, lines=lines)["+"])
    return out


def said(found: list[int], own: int) -> str:
    ordered = sorted(found)
    return f"dealt anew: {ordered[0]} to {ordered[-1]}, middle {ordered[len(ordered) // 2]}, mean {sum(ordered) / len(ordered):.1f}; at least {own}: {sum(1 for one in ordered if one >= own)} of {len(ordered)}"


def stem_of(word: str, strip_tall: bool) -> tuple[str, str]:
    """
    What is written before the stem (qo, o, q, d, y, s or nothing) and the first glyph of the stem.
    """
    signs = op_lib.glyphs(word)
    if strip_tall and signs[0] in "ptkf" and len(signs) > 1:
        signs = signs[1:]
    start, core, ending = word_parts.split(signs)
    rest = core + ending
    return "".join(start), rest[0] if rest else ""


def ruled(key: str, first: str) -> str | None:
    """
    Steps 2 to 4 of K1 by the letter: what to write before a stem starting with `first` after the key; None
    where the steps say nothing.
    """
    if first in ("ch", "sh"):
        return ""
    if first in TALL or first in ("l", "r", "d"):
        if key in "nrsm":
            return "o"
        if key in "yd":
            return "" if first in ("l", "r") else "qo"
        if key == "o":
            return ""
        return None
    if first == "a":
        if key == "y":
            return "d"
        if key in "rs":
            return ""
        return None
    return None


def by_the_letter(pairs: list[tuple[str | None, str, bool]]) -> tuple[Counter, list[str]]:
    """
    pairs: the key, the word after it, whether a tall sign of a paragraph is to be taken off first.
    """
    found: Counter[str] = Counter()
    shown = []
    for key, word, strip in pairs:
        if key is None:
            found["no key"] += 1
            shown.append(f"{'-':<3} {word:<14} no key")
            continue
        before, first = stem_of(word, strip)
        wanted = ruled(key, first)
        if wanted is None:
            found["rule silent"] += 1
            shown.append(f"{key:<3} {word:<14} written '{before}' before {first or '-'}: the steps say nothing")
            continue
        kind = "any key" if first in ("ch", "sh") else "by key"
        hit = "fits" if wanted == before else "FAILS"
        found[f"{kind} {hit}"] += 1
        shown.append(f"{key:<3} {word:<14} written '{before}' before {first}: steps want '{wanted}' ({kind}) {hit}")
    return found, shown


def main() -> None:
    rng = random.Random(57)
    found = op_lib.rows()
    leaf = op_lib.lines_of(found, pages=("f66r",))
    firsts_words = [row.words[0] for row in leaf]
    firsts = [op_lib.glyphs(word)[0] for word in firsts_words]
    signs = laid(ALONE)
    print(f"f66r: {len(leaf)} lines, {len(signs)} signs laid against them; paragraphs open at lines {[at + 1 for at, row in enumerate(leaf) if row.opens]}")
    assert tuple(at for at, row in enumerate(leaf) if row.opens) == OPENING

    table = op_lib.seam_of(found, language="B")
    print(f"\n# 1 the count again: seam of language B as written, {table.total} pairs")
    for at, (sign, word) in enumerate(zip(signs, firsts_words)):
        key = key_of(sign)
        times = table.times(key, firsts[at]) if key else None
        print(f"  {at + 1:>2} {sign:<4} {word:<12} {key or '-':<2}> {firsts[at]:<3} {'' if times is None else f'{times:4.1f}x':<6} {op_lib.mark(times) if key else '?'}  ({table.pairs[key, firsts[at]] if key else 0} pairs){'  paragraph' if at in OPENING else ''}")
    own = judged(table, signs, firsts)
    print(f"  liked {own['+']}, avoided {own['-']}, about chance {own['=']}, not said {own['?']}; signs that end words: {sum(1 for sign in signs if key_of(sign))}")

    print("\n# 2 other thresholds (liked at least, avoided at most)")
    for liked, avoided in ((1.0001, 0.9999), (1.1, 0.9), (1.2, 0.8), (1.3, 0.7), (1.5, 0.67), (2.0, 0.5)):
        here = judged(table, signs, firsts, liked, avoided)
        print(f"  {liked:.1f} / {avoided:.1f}: liked {here['+']}, avoided {here['-']}, chance {here['=']}, not said {here['?']}   {said(dealt(table, signs, firsts, rng, [list(range(32))], liked=liked), here['+'])}")

    print("\n# 2 other bodies of text (threshold 1.3 / 0.7)")
    bodies = {"language B": {"language": "B"}, "hand 2": {"hands": "2"}, "hand 3": {"hands": "3"}, "hand 5": {"hands": "5"}, "language A": {"language": "A"}, "hand 1": {"hands": "1"}, "whole book": {}}
    for name, chosen in bodies.items():
        other = op_lib.seam_of(found, **chosen)
        here = judged(other, signs, firsts)
        print(f"  {name:<11} {other.total:>6} pairs: liked {here['+']}, avoided {here['-']}, chance {here['=']}, not said {here['?']}   {said(dealt(other, signs, firsts, rng, [list(range(32))]), here['+'])}")
    joined = op_lib.rows(joined=True)
    other = op_lib.seam_of(joined, language="B")
    joined_firsts = [op_lib.glyphs(row.words[0])[0] for row in op_lib.lines_of(joined, pages=("f66r",))]
    here = judged(other, signs, joined_firsts)
    print(f"  language B, uncertain spaces joined, {other.total} pairs: liked {here['+']}, avoided {here['-']}, chance {here['=']}, not said {here['?']}")

    print("\n# 2 the six forms of the corpus (corpus.lines, metrics.STACKS), language B")
    import corpus
    import metrics
    for form, layers in metrics.STACKS.items():
        other = op_lib.Seam([tuple(line) for line in corpus.lines(layers, kind="P", language="B")])
        here = judged(other, signs, firsts)
        print(f"  {form:<9} {other.total:>6} pairs: liked {here['+']}, avoided {here['-']}, chance {here['=']}, not said {here['?']}   {said(dealt(other, signs, firsts, rng, [list(range(32))]), here['+'])}")

    print("\n# 3 the signs dealt anew (language B, 1.3 / 0.7)")
    whole = [list(range(32))]
    paragraphs = [list(range(start, end)) for start, end in zip(OPENING, OPENING[1:] + (32,))]
    print(f"  whole leaf:        own {own['+']}; {said(dealt(table, signs, firsts, rng, whole), own['+'])}")
    print(f"  inside paragraphs: own {own['+']}; {said(dealt(table, signs, firsts, rng, paragraphs), own['+'])}")
    inner = tuple(at for at in range(32) if at not in OPENING)
    inside = judged(table, signs, firsts, lines=inner)
    print(f"  without the first lines of paragraphs: liked {inside['+']}, avoided {inside['-']}, chance {inside['=']}, not said {inside['?']}; {said(dealt(table, signs, firsts, rng, [list(inner)], lines=inner), inside['+'])}")
    stripped = [op_lib.glyphs(word)[1] if at in OPENING and op_lib.glyphs(word)[0] in "ptkf" else firsts[at] for at, word in enumerate(firsts_words)]
    bare = judged(table, signs, stripped)
    print(f"  tall sign of the paragraph taken off: liked {bare['+']}, avoided {bare['-']}, chance {bare['=']}, not said {bare['?']}; {said(dealt(table, signs, stripped, rng, whole), bare['+'])}")
    shifts = [judged(table, signs[-shift:] + signs[:-shift], firsts)["+"] for shift in range(1, 32)]
    print(f"  the 31 shifts of the seeker: {sorted(shifts)}")

    print("\n# 3 which signs carry it: liked of lines with that sign, and the share of all 32 first glyphs the seam likes after it")
    for key in ("y", "o", "d", "s", "r", "l"):
        mine = [at for at, sign in enumerate(signs) if key_of(sign) == key]
        hits = sum(1 for at in mine if op_lib.mark(table.times(key, firsts[at])) == "+")
        base = sum(1 for first in firsts if op_lib.mark(table.times(key, first)) == "+")
        print(f"  -{key}: {hits} of {len(mine)} lines liked; the seam likes {base} of the 32 first glyphs after -{key} (expect {len(mine) * base / 32:.1f})")

    print("\n# 4 other ways of laying 34 signs against 32 lines (which two have no line), language B")
    counts = Counter()
    best = []
    for alone in itertools.combinations(range(34), 2):
        here = judged(table, laid(alone), firsts)
        counts[here["+"]] += 1
        best.append((here["+"], here["-"], alone))
    print("  liked -> how many of the 561 ways: " + ", ".join(f"{liked}: {count}" for liked, count in sorted(counts.items())))
    for name, alone in (("as the page has it (o before paragraph 4 and the t under doly alone)", ALONE), ("d alone instead of o (o with psheody)", (18, 24)), ("o alone instead of t (t with ysheeod)", (17, 25)), ("195 alone (t with ysheeod, o with ydaiin)", (17, 26))):
        here = judged(table, laid(alone), firsts)
        print(f"  {name}: liked {here['+']}, avoided {here['-']}, chance {here['=']}, not said {here['?']}")

    print("\n# 5 the steps of K1 by the letter, the sign of the column as the key")
    pairs = [(key_of(sign), word, at in OPENING) for at, (sign, word) in enumerate(zip(signs, firsts_words))]
    counted, shown = by_the_letter(pairs)
    for at, line in enumerate(shown):
        print(f"  {at + 1:>2} {signs[at]:<4} {line}")
    print("  " + ", ".join(f"{name}: {count}" for name, count in sorted(counted.items())))

    def fits(pairs_here) -> tuple[int, int, int, int]:
        counted_here, _ = by_the_letter(pairs_here)
        return counted_here["by key fits"], counted_here["by key FAILS"], counted_here["any key fits"], counted_here["any key FAILS"]

    own_fit = fits(pairs)
    moved = []
    for _ in range(ORDERS):
        order = list(signs)
        rng.shuffle(order)
        moved.append(fits([(key_of(sign), word, at in OPENING) for at, (sign, word) in enumerate(zip(order, firsts_words))]))
    by_key = sorted(one[0] for one in moved)
    share = sorted(one[0] / (one[0] + one[1]) if one[0] + one[1] else 0 for one in moved)
    print(f"  own: by key {own_fit[0]} fit of {own_fit[0] + own_fit[1]}; whatever the key {own_fit[2]} fit of {own_fit[2] + own_fit[3]}")
    print(f"  signs dealt anew: by key fits {by_key[0]} to {by_key[-1]}, middle {by_key[len(by_key) // 2]}; share fitting middle {share[len(share) // 2]:.2f}; at least {own_fit[0]} fits: {sum(1 for one in by_key if one >= own_fit[0])} of {ORDERS}")

    inside_pairs = []
    for row in leaf:
        words = [word for word in row.words if "?" not in word]
        inside_pairs += [(op_lib.glyphs(one)[-1] if op_lib.glyphs(one)[-1] in ENDS else None, other, False) for one, other in zip(words, words[1:])]
    counted, _ = by_the_letter(inside_pairs)
    print(f"  the same steps inside the lines of f66r ({len(inside_pairs)} pairs of words): " + ", ".join(f"{name}: {count}" for name, count in sorted(counted.items())))
    book_pairs = []
    for row in op_lib.lines_of(found, language="B"):
        words = [word for word in row.words if "?" not in word]
        book_pairs += [(op_lib.glyphs(one)[-1] if op_lib.glyphs(one)[-1] in ENDS else None, other, False) for one, other in zip(words, words[1:])]
    counted, _ = by_the_letter(book_pairs)
    print(f"  the same steps inside the lines of language B ({len(book_pairs)} pairs): " + ", ".join(f"{name}: {count}" for name, count in sorted(counted.items())))

    print("\n# 6 f49v the same way (seam of hand 1; the sign 192 tried as r and as s; 140 and 164 say nothing)")
    marks = [row.words[0] if row.words else "?" for row in found if row.page == "f49v" and row.kind == "L" and row.number <= 51]
    text = op_lib.lines_of(found, pages=("f49v",))
    print(f"  {len(marks)} signs, {len(text)} lines: {' '.join(marks)}")
    hand = op_lib.seam_of(found, hands="1")
    for two in ("r", "s"):
        keys = [two if sign == "?" and at in (10, 17) else sign for at, sign in enumerate(marks)]
        firsts_49 = [op_lib.glyphs(row.words[0])[0] for row in text]
        here = judged(hand, keys, firsts_49)
        print(f"  192 as {two}: liked {here['+']}, avoided {here['-']}, chance {here['=']}, not said {here['?']}   {said(dealt(hand, keys, firsts_49, rng, [list(range(len(text)))]), here['+'])}")
        counted, shown = by_the_letter([(key_of(sign), row.words[0], row.opens) for sign, row in zip(keys, text)])
        print("    steps by the letter: " + ", ".join(f"{name}: {count}" for name, count in sorted(counted.items())))


if __name__ == "__main__":
    main()
