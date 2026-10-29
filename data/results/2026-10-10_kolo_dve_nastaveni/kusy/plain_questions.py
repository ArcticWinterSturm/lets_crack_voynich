"""
Three plain questions about the lines of one column word of f66r, with counts and nulls (cracker 'kusy').

Q1  Is the gallows of a line fixed? For every line: how many of its words with a gallows carry the commonest
    gallows of the line (k, t, p, f kept apart). Sum over lines against the gallows dealt anew among the words
    that have one (the first lines of paragraphs, f66r.50 and f66r.63, kept out of the deal and of the sum).
    Second lines of blocks against first lines.
Q2  Are the starts of the words given by the seam inside the line? Rule fixed beforehand from what is known of the
    book: after -y the next word starts qo; after -n, -l, -r, -m it starts o. Counted on every word that has a
    word before it in its line; null: the words of every line shuffled inside the line.
    A second count learns the table (last glyph -> commonest start) on the design lines and applies it to the rest.
Q3  Start and gallows set aside: what is left (bench-and-e group + ending) in the two lines of a block, column by
    column. Is it a consistent substitution? Measure: pairs of columns that hold the same piece in line 1 AND the
    same piece in line 2 (co-repetition), for the residue and for its parts; and a graded form (likeness of the
    two words of line 1 times likeness of the two words of line 2, likeness = 1 - edit distance / longer length).
    Null (a): the cells of the second line shuffled among the columns; a stricter null keeps the first and the
    last column in place.

Merged: t>k, f>p, sh>ch, cth>ckh, cfh>cph, runs of i (so ain = aiin), except in Q1 where gallows are kept apart.
Run: python3 plain_questions.py design|heldout|all
"""

from __future__ import annotations

import sys
import random
import kusy_common as kc
from collections import Counter

DRAWS = 2000
PARAGRAPH_FIRST = ("f66r.50", "f66r.63")
RULE = {"y": "qo", "n": "o", "l": "o", "r": "o", "m": "o"}
UNITS = ("residue", "group", "ending", "e", "front0", "body", "start", "gallows")
GRADED = ("residue", "body", "word")


def main() -> None:
    scope = sys.argv[1] if len(sys.argv) > 1 else "design"
    rng = random.Random(57)
    blocks = chosen(scope)
    print(f"scope: {scope}; blocks: " + ", ".join(f"{b.word}[{b.source}]({'/'.join(l.sign for l in b.lines)})" for b in blocks))
    gallows_fixed(blocks, rng)
    seam_starts(blocks, rng)
    residue(blocks, rng)


def chosen(scope: str) -> list[kc.Block]:
    blocks = kc.transcript_blocks() + kc.project_blocks()
    if scope == "design":
        return [b for b in blocks if b.design]
    if scope == "heldout":
        return [b for b in blocks if not b.design]
    if scope == "heldout_transcript":
        return [b for b in blocks if not b.design and b.source == "transcript"]
    if scope == "heldout_project":
        return [b for b in blocks if b.source == "project"]
    return blocks


def raw_gallows(word: str) -> str:
    return kc.cut(word, False).gallows


def gallows_fixed(blocks: list[kc.Block], rng: random.Random) -> None:
    print("\nQ1  IS THE GALLOWS OF A LINE FIXED?")
    lines = [(block, at, line) for block in blocks for at, line in enumerate(block.lines)]
    for block, at, line in lines:
        seen = Counter(g for g in map(raw_gallows, line.cells) if g != kc.EMPTY)
        top = seen.most_common(1)[0] if seen else ("-", 0)
        note = " (first line of a paragraph)" if line.locus in PARAGRAPH_FIRST else ""
        print(f"    {block.word:<7} line {at + 1} {line.locus} sign {line.sign:<4} words {len(line.cells):>2}  with gallows {sum(seen.values()):>2}  " + " ".join(f"{g}{n}" for g, n in seen.most_common()) + f"   commonest {top[0]} in {top[1]} of {sum(seen.values())}{note}")
    usable = [(block, at, line) for block, at, line in lines if line.locus not in PARAGRAPH_FIRST]
    pool = [g for _, _, line in usable for g in map(raw_gallows, line.cells) if g != kc.EMPTY]
    sizes = [sum(raw_gallows(c) != kc.EMPTY for c in line.cells) for _, _, line in usable]
    print(f"    all gallows outside first lines of paragraphs: {len(pool)}: " + " ".join(f"{g} {n} ({n / len(pool):.0%})" for g, n in Counter(pool).most_common()))

    def purity(deal: list[str], which) -> int:
        total, at = 0, 0
        for (block, line_at, _), size in zip(usable, sizes):
            part = deal[at : at + size]
            at += size
            if which(line_at) and part:
                total += Counter(part).most_common(1)[0][1]
        return total

    for name, which in (("all lines", lambda at: True), ("first lines of blocks", lambda at: at == 0), ("second and third lines of blocks", lambda at: at > 0)):
        real = purity(pool, which)
        count = sum(size for (_, at, _), size in zip(usable, sizes) if which(at))
        found = []
        for _ in range(DRAWS):
            deal = pool[:]
            rng.shuffle(deal)
            found.append(purity(deal, which))
        print(f"    {name}: words carrying the commonest gallows of their line {real} of {count}; dealt anew mean {sum(found) / DRAWS:.1f}, share of deals at least as high {share(found, real)}")
    all_k = [(block.word, line.locus, sum(g == "k" for g in map(raw_gallows, line.cells)), sum(g != kc.EMPTY for g in map(raw_gallows, line.cells))) for block, at, line in usable]
    pure = [f"{w} {l} ({k}/{n})" for w, l, k, n in all_k if n >= 4 and k == n]
    print(f"    lines (outside first lines of paragraphs) with at least 4 gallows, all of them k: {len(pure)} of {sum(n >= 4 for _, _, _, n in all_k)}: " + ", ".join(pure))
    share_k = Counter(pool)["k"] / len(pool)
    print(f"    share of k among gallows {share_k:.2f}; a line with 8 gallows is all k by chance with probability {share_k ** 8:.3f}")


def start_of(word: str) -> str:
    return kc.cut(word).start


def seam_starts(blocks: list[kc.Block], rng: random.Random) -> None:
    print("\nQ2  ARE THE STARTS OF THE WORDS GIVEN BY THE SEAM INSIDE THE LINE?")
    lines = [line for block in blocks for line in block.lines]
    table: Counter = Counter()
    for line in lines:
        words = [w for w in line.cells]
        for before, after in zip(words, words[1:]):
            table[(kc.cut(before).last, start_of(after))] += 1
    lasts = sorted({last for last, _ in table}, key=lambda last: -sum(n for (l, _), n in table.items() if l == last))
    starts = sorted({start for _, start in table}, key=lambda start: -sum(n for (_, s), n in table.items() if s == start))
    print("    last glyph of the word before (rows) against start of the word (columns)")
    print("        " + "".join(f"{s:>5}" for s in starts) + "   all")
    for last in lasts:
        row = [table[(last, s)] for s in starts]
        print(f"    {last:>4}" + "".join(f"{n:>5}" for n in row) + f"{sum(row):>6}")

    def by_rule(text: list[list[str]]) -> tuple[int, int]:
        hit = tried = 0
        for words in text:
            for before, after in zip(words, words[1:]):
                want = RULE.get(kc.cut(before).last)
                if want:
                    tried += 1
                    hit += start_of(after) == want
        return hit, tried

    text = [list(line.cells) for line in lines]
    hit, tried = by_rule(text)
    found = []
    tries = []
    for _ in range(DRAWS):
        dealt = [rng.sample(words, len(words)) for words in text]
        h, t = by_rule(dealt)
        found.append(h)
        tries.append(t)
    print(f"    rule (after -y: qo; after -n -l -r -m: o): right in {hit} of {tried} seams; words shuffled inside the line: mean {sum(found) / DRAWS:.1f} of {sum(tries) / DRAWS:.1f}, share of shuffles at least as high {share(found, hit)}")
    for locus in ("f66r.51",):
        for line in lines:
            if line.locus == locus:
                seams = [(b, a, RULE.get(kc.cut(b).last), start_of(a)) for b, a in zip(line.cells, line.cells[1:])]
                print(f"    {locus}: " + "; ".join(f"{b}>{a} wants {want or 'nothing'} has {has}" for b, a, want, has in seams))
    qo = sum(n for (last, start), n in table.items() if last == "y" and start == "qo")
    after_y = sum(n for (last, _), n in table.items() if last == "y")
    o = sum(n for (last, start), n in table.items() if last in "nlrm" and start == "o")
    after_o = sum(n for (last, _), n in table.items() if last in "nlrm")
    print(f"    after -y the next word starts qo in {qo} of {after_y}; after -n -l -r -m it starts o in {o} of {after_o}")
    words = [w for line in lines for w in line.cells[1:]]
    base = Counter(map(start_of, words))
    print("    starts of all words that have a word before them: " + " ".join(f"{s} {n} ({n / len(words):.0%})" for s, n in base.most_common()))
    firsts = Counter(start_of(line.cells[0]) for line in lines)
    print("    starts of the first words of lines: " + " ".join(f"{s} {n}" for s, n in firsts.most_common()))


def residue(blocks: list[kc.Block], rng: random.Random) -> None:
    print("\nQ3  START AND GALLOWS SET ASIDE: WHAT IS LEFT, AND IS IT A CONSISTENT SUBSTITUTION?")
    pairs = [(block, first, second) for block in blocks for first, second in kc.line_pairs(block)]
    for block, first, second in pairs:
        cols = kc.columns(first, second)
        same = sum(kc.unit(a, "residue") == kc.unit(b, "residue") for a, b in cols)
        print(f"    {block.word} {first.sign}>{second.sign} ({first.locus}, {second.locus}): residue equal in {same} of {len(cols)} columns: " + "  ".join(f"{kc.unit(a, 'residue')}>{kc.unit(b, 'residue')}" for a, b in cols))
    print("    co-repetition: pairs of columns with the same piece in line 1 and the same piece in line 2")
    print(f"    {'piece':<9}{'same in 1':>10}{'same in 2':>10}{'both':>6}{'null mean':>11}{'share>=':>9}{'inner null':>12}{'same piece in both lines (columns)':>38}")
    for name in UNITS:
        report(name, pairs, rng, lambda a, b: float(a == b), exact=True)
    print("    graded form: likeness of two words of line 1 times likeness of the two words of line 2, summed over pairs of columns")
    for name in GRADED:
        report(name, pairs, rng, likeness, exact=False)


def report(name: str, pairs: list, rng: random.Random, alike, exact: bool) -> None:
    data = []
    for block, first, second in pairs:
        width = max(len(first.cells), len(second.cells))
        a = [kc.unit(c, name) for c in first.cells] + [None] * (width - len(first.cells))
        b = [kc.unit(c, name) for c in second.cells] + [None] * (width - len(second.cells))
        data.append((a, b))

    def both(a: list, b: list) -> float:
        total = 0.0
        for i in range(len(a)):
            for j in range(i + 1, len(a)):
                if a[i] is None or a[j] is None or b[i] is None or b[j] is None:
                    continue
                total += alike(a[i], a[j]) * alike(b[i], b[j])
        return total

    def one(a: list) -> float:
        return sum(alike(a[i], a[j]) for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] is not None and a[j] is not None)

    real = sum(both(a, b) for a, b in data)
    found, inner = [], []
    for _ in range(DRAWS):
        total = total_inner = 0.0
        for a, b in data:
            total += both(a, rng.sample(b, len(b)))
            middle = b[1:-1]
            rng.shuffle(middle)
            total_inner += both(a, b[:1] + middle + b[-1:])
        found.append(total)
        inner.append(total_inner)
    fixed = sum(x == y for a, b in data for x, y in zip(a, b) if x is not None and y is not None)
    columns = sum(x is not None and y is not None for a, b in data for x, y in zip(a, b))
    fixed_null = []
    for _ in range(DRAWS):
        total = 0
        for a, b in data:
            dealt = rng.sample(b, len(b))
            total += sum(x == y for x, y in zip(a, dealt) if x is not None and y is not None)
        fixed_null.append(total)
    if exact:
        print(f"    {name:<9}{sum(one(a) for a, _ in data):>10.0f}{sum(one(b) for _, b in data):>10.0f}{real:>6.0f}{sum(found) / DRAWS:>11.2f}{share(found, real):>9}{share(inner, real):>12}      {fixed} of {columns}, null mean {sum(fixed_null) / DRAWS:.1f}, share>= {share(fixed_null, fixed)}")
    else:
        print(f"    {name:<9} sum {real:.2f}; null mean {sum(found) / DRAWS:.2f}, share of shuffles at least as high {share(found, real)}; first and last column kept in place: {share(inner, real)}")


def likeness(a: str, b: str) -> float:
    x, y = kc.glyphs(a), kc.glyphs(b)
    return 1 - distance(x, y) / max(len(x), len(y), 1)


def distance(x: tuple, y: tuple) -> int:
    row = list(range(len(y) + 1))
    for i, gx in enumerate(x, 1):
        new = [i]
        for j, gy in enumerate(y, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (gx != gy)))
        row = new
    return row[-1]


def share(found: list, real: float) -> str:
    return f"{sum(f >= real - 1e-9 for f in found) / len(found):.3f}"


if __name__ == "__main__":
    main()
