"""
Does the extra letter at the start of a line set the first word, or is it only chosen by it? (RemoteFox, 3 Oct 2026)

The first word of a paragraph line is read as "letter + base" by the criterion of scripts/extra_letter.py (letter
y, d, s or o; the base is more frequent inside lines than the whole word, and occurs there at least MIN_BASE
times). Hands 1, 2, 3 apart. Every word compared below must itself occur inside lines at least MIN_BASE times,
because the criterion already demands that of the base.

1. Base against words inside the line (not first, not last) that begin the same way, in what the letter does not
   foretell: the ending (scripts/word_parts.py), the count of e, the length. Two ways of "the same beginning":
   (i) the inside word begins with the first glyph of the base; (ii) the inside word is qo- or o- + a rest that
   begins with the first glyph of the base. Strata = first glyph of the base; labels dealt again inside page and
   stratum. Checks: first words of lines that begin with q, ch, sh against inside words with the same first glyph;
   bases of inside words that the same criterion reads as letter + base (the criterion itself picks by ending:
   daiin is common, so d + aiin is never read, s + aiin is). Planted signal: endings of the bases turned by a key from the letter, for all bases and for a quarter of them.
2. Same first glyph of the base: do bases after y, d, s, o differ in ending, count of e, length? Letters dealt
   again among the lines with the same first glyph of the base, inside the page and inside the hand. Check: the
   same for inside words read as letter + base.
3. Direction: bits the letter shares, beyond the first glyph of the base, with the whole base, the first two
   glyphs of the base, the first glyph of the line above, the last glyph of the line above, the page; and how
   often two lines with the same base carry the same letter. Null: letters dealt again among lines with the same
   first glyph of the base. Planted: a fixed letter per base, a fixed letter per page and first glyph.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_letter.py
"""

from __future__ import annotations

import math
import numpy
import random
import statistics
from label_pages import read
from word_parts import parts
from word_parts import split
from collections import Counter

MIN_BASE = 3
DEALS = 1000
LETTERS = ("y", "d", "s", "o")
CONTROL = ("q", "ch", "sh")
ENDINGS = ("y", "dy", "edy", "eedy", "ey", "eey", "aiin", "ain", "ol", "or", "al", "ar", "-")
PROPERTIES = ("ending", "count of e", "length")

Word = tuple[str, ...]


def main() -> None:
    pages = read()
    inside = Counter(w for page in pages.values() for line in page.lines if line.kind.startswith("P") for w in line.words[1:])
    for hand in "123":
        text = [(page.name, [line.words for line in page.lines if line.kind.startswith("P") and line.words]) for page in pages.values() if page.hand == hand]
        print(f"\n================ hand {hand} ================")
        first(text, inside, random.Random(1))
        second(text, inside, random.Random(2))
        third(text, inside, random.Random(3))


def letter_of(word: Word, inside: Counter, own: int = 0) -> str | None:
    base = word[1:]
    if word[0] in LETTERS and len(word) > 2 and inside[base] >= MIN_BASE and inside[base] > inside[word] - own:
        return word[0]
    return None


def inside_readings(text, inside: Counter) -> list[tuple[str, str, Word]]:
    """
    Words inside the line (not first, not last) that the same criterion reads as letter + base: (page, letter, base).
    """
    out = []
    for page, w in middles(text):
        letter = letter_of(w, inside, 1)
        if letter:
            out.append((page, letter, w[1:]))
    return out


def tvd(items: list[tuple[str, str, int, Word]], labels: list[int] | None = None) -> float:
    """
    Distance between the ending shares of label 0 and of label 1 reweighted to the strata of label 0.
    """
    labels = labels if labels is not None else [l for _, _, l, _ in items]
    first_words, others = {}, {}
    for (_, s, _, w), l in zip(items, labels):
        (first_words if l == 0 else others).setdefault(s, Counter())[category("ending", w)] += 1
    total = sum(sum(c.values()) for s, c in first_words.items() if s in others)
    a, b = Counter(), Counter()
    for s, c in first_words.items():
        if s not in others:
            continue
        n, m = sum(c.values()), sum(others[s].values())
        for k, v in c.items():
            a[k] += v / total
        for k, v in others[s].items():
            b[k] += n / total * v / m
    return 0.5 * sum(abs(a[k] - b[k]) for k in set(a) | set(b))


def ending(word: Word) -> str:
    return parts(word)[2]


def category(prop: str, word: Word) -> int:
    if prop == "ending":
        e = ending(word)
        return ENDINGS.index(e) if e in ENDINGS else len(ENDINGS)
    if prop == "count of e":
        return min(word.count("e"), 3)
    return min(len(word), 8)


SIZES = {"ending": len(ENDINGS) + 1, "count of e": 4, "length": 9}


def turned(word: Word, letter: str) -> Word:
    prefix, core, end = split(word)
    e = "".join(end) or "-"
    if e not in ENDINGS:
        return word
    new = ENDINGS[(ENDINGS.index(e) + 1 + LETTERS.index(letter) * 3) % len(ENDINGS)]
    return prefix + core + tuple(new.strip("-"))


def spread(strata: numpy.ndarray, labels: numpy.ndarray, cats: numpy.ndarray, nl: int, nc: int) -> float:
    ns = int(strata.max()) + 1
    counts = numpy.bincount((strata * nl + labels) * nc + cats, minlength=ns * nl * nc).reshape(ns, nl, nc).astype(float)
    total = counts.sum(axis=1, keepdims=True)
    n = counts.sum(axis=2, keepdims=True)
    big = total.sum(axis=2, keepdims=True)
    rest = total - counts
    nrest = big - n
    ok = (n > 0) & (nrest > 0)
    p = numpy.divide(counts, n, out=numpy.zeros_like(counts), where=n > 0)
    q = numpy.divide(rest, nrest, out=numpy.zeros_like(rest), where=nrest > 0)
    weight = numpy.divide(n * nrest, big, out=numpy.zeros_like(n), where=big > 0)
    return float((weight * ok * (p - q) ** 2).sum())


def dealt(blocks: numpy.ndarray, labels: numpy.ndarray, rng: numpy.random.Generator) -> numpy.ndarray:
    place = numpy.argsort(blocks, kind="stable")
    order = numpy.lexsort((rng.random(len(blocks)), blocks))
    out = numpy.empty_like(labels)
    out[place] = labels[order]
    return out


def test(items: list[tuple[str, str, int, Word]], nl: int, prop: str, seed: int, blocks_by=("page", "stratum")) -> tuple[float, float, int]:
    """
    items: (page, stratum, label, word). Returns the spread, the mean spread over deals, and how many deals reach it.
    """
    strata_names = {s: k for k, s in enumerate(sorted({s for _, s, _, _ in items}))}
    strata = numpy.array([strata_names[s] for _, s, _, _ in items])
    labels = numpy.array([l for _, _, l, _ in items])
    cats = numpy.array([category(prop, w) for *_, w in items])
    keys = {}
    blocks = numpy.array([keys.setdefault((p if "page" in blocks_by else "", s), len(keys)) for p, s, _, _ in items])
    real = spread(strata, labels, cats, nl, SIZES[prop])
    rng = numpy.random.default_rng(seed)
    nulls = [spread(strata, dealt(blocks, labels, rng), cats, nl, SIZES[prop]) for _ in range(DEALS)]
    return real, statistics.fmean(nulls), sum(v >= real for v in nulls)


def profile(items: list[tuple[str, str, int, Word]]) -> list[str]:
    """
    Shares for label 0 against label 1 reweighted to the strata of label 0.
    """
    mine = [w for _, _, l, w in items if l == 0]
    by_stratum = {}
    for _, s, l, w in items:
        by_stratum.setdefault(s, ([], []))[l].append(w)
    weights = {s: len(a) / len(mine) for s, (a, b) in by_stratum.items() if a and b}

    def share(test_fn, group: int) -> float:
        if group == 0:
            return sum(test_fn(w) for s, (a, b) in by_stratum.items() if s in weights for w in a) / sum(len(by_stratum[s][0]) for s in weights)
        total = sum(weights.values())
        return sum(weights[s] * statistics.fmean(test_fn(w) for w in by_stratum[s][1]) for s in weights) / total

    out = []
    for name, fn in (
        ("-y", lambda w: ending(w) == "y"),
        ("-dy", lambda w: ending(w) == "dy"),
        ("-edy/-eedy", lambda w: ending(w) in ("edy", "eedy")),
        ("-aiin/-ain", lambda w: ending(w) in ("aiin", "ain")),
        ("-ol/-or", lambda w: ending(w) in ("ol", "or")),
        ("-al/-ar", lambda w: ending(w) in ("al", "ar")),
        ("bez koncovky", lambda w: ending(w) == "-"),
        ("aspoň jedno e", lambda w: w.count("e") > 0),
    ):
        out.append(f"{name} {share(fn, 0):.0%}/{share(fn, 1):.0%}")
    out.append(f"délka {share(len, 0):.2f}/{share(len, 1):.2f}")
    return out


def middles(text) -> list[tuple[str, Word]]:
    return [(page, w) for page, lines in text for words in lines if len(words) >= 3 for w in words[1:-1]]


def rest_after_prefix(word: Word) -> tuple[Word, Word]:
    prefix = split(word)[0]
    return prefix, word[len(prefix) :]


def first(text, inside: Counter, rng: random.Random) -> None:
    print("\n  1. base of the first word against words inside the line with the same beginning")
    lines = [(page, words) for page, ls in text for words in ls if len(words) >= 3]
    bases = [(page, letter_of(words[0], inside), words[0][1:]) for page, words in lines]
    bases = [(page, letter, base) for page, letter, base in bases if letter]
    controls = [(page, words[0]) for page, words in lines if words[0][0] in CONTROL and inside[words[0]] >= MIN_BASE]
    middle = [(page, w) for page, w in middles(text) if inside[w] >= MIN_BASE]
    print(f"     lines of 3+ words: {len(lines)}; first word read as letter + base: {len(bases)} ({Counter(l for _, l, _ in bases)}); control first words (q, ch, sh, attested inside): {len(controls)}; inside words attested: {len(middle)}")
    plain = [(page, w[0], 1, w) for page, w in middle]
    prefixed = []
    for page, w in middle:
        prefix, rest = rest_after_prefix(w)
        if prefix in (("q", "o"), ("o",)) and rest:
            prefixed.append((page, rest[0], 1, rest))
    planted_all = [(page, base[0], 0, turned(base, letter)) for page, letter, base in bases]
    planted_quarter = [(page, base[0], 0, turned(base, letter) if rng.random() < 0.25 else base) for page, letter, base in bases]
    real = [(page, base[0], 0, base) for page, letter, base in bases]
    readings = inside_readings(text, inside)
    print(f"     inside words read by the same criterion as letter + base: {len(readings)} ({Counter(l for _, l, _ in readings)})")
    cases = (
        ("(i) base vs inside words beginning with its first glyph", real + plain),
        ("(ii) base vs inside qo-/o- + rest beginning with its first glyph", real + prefixed),
        ("CHECK: first words q/ch/sh vs inside words with the same first glyph", [(page, w[0], 0, w) for page, w in controls] + [x for x in plain if x[1] in CONTROL]),
        ("CHECK: bases of inside words read as letter + base, vs inside words as (i)", [(page, base[0], 0, base) for page, _, base in readings] + plain),
        ("PLANTED: (i) with endings of all bases turned by the letter", planted_all + plain),
        ("PLANTED: (i) with endings of a quarter of the bases turned", planted_quarter + plain),
        ("(iii) base at the line start vs base of inside readings, same letter and first glyph", [(p, (l, b[0]), 0, b) for p, l, b in bases] + [(p, (l, b[0]), 1, b) for p, l, b in readings]),
        ("PLANTED: (iii) with endings of all line-start bases turned", [(p, (l, b[0]), 0, turned(b, l)) for p, l, b in bases] + [(p, (l, b[0]), 1, b) for p, l, b in readings]),
        ("PLANTED: (iii) with endings of a quarter of the line-start bases turned", [(p, (l, b[0]), 0, w) for (p, l, b), (_, _, _, w) in zip(bases, planted_quarter)] + [(p, (l, b[0]), 1, b) for p, l, b in readings]),
    )
    for k, (title, items) in enumerate(cases):
        used = {s for _, s, l, _ in items if l == 0} & {s for _, s, l, _ in items if l == 1}
        items = [x for x in items if x[1] in used]
        print(f"     {title}: {sum(x[2] == 0 for x in items)} first words, {sum(x[2] == 1 for x in items)} inside")
        print("        shares first / inside (reweighted): " + "; ".join(profile(items)))
        keys = {}
        blocks = numpy.array([keys.setdefault((p, s), len(keys)) for p, s, _, _ in items])
        labels = numpy.array([l for _, _, l, _ in items])
        gen = numpy.random.default_rng(40 + k)
        nulls = [tvd(items, list(dealt(blocks, labels, gen))) for _ in range(200)]
        real_tvd = tvd(items)
        print(f"        endings, distance first vs inside: {real_tvd:.3f}; dealt {statistics.fmean(nulls):.3f}; above chance {real_tvd - statistics.fmean(nulls):+.3f}")
        for prop in PROPERTIES:
            value, mean, beaten = test(items, 2, prop, 10 + k)
            print(f"        {prop:<11} spread {value:.2f}, dealt inside page and first glyph {mean:.2f}, as much or more in {beaten} of {DEALS}; above per first word {(value - mean) / sum(x[2] == 0 for x in items):.3f}", flush=True)
    for letter in LETTERS:
        starts = Counter(base[0] for _, l, base in bases if l == letter)
        print(f"     after {letter}: first glyphs of the base " + " ".join(f"{g} {n}" for g, n in starts.most_common(6)))


def second(text, inside: Counter, rng: random.Random) -> None:
    print("\n  2. same first glyph of the base: do the bases after y, d, s, o differ?")
    items = []
    for page, lines in text:
        for words in lines:
            letter = letter_of(words[0], inside)
            if letter:
                items.append((page, words[0][1], LETTERS.index(letter), words[0][1:]))
    mixed = Counter(s for _, s, _, _ in items)
    shared = {s for s in mixed if len({l for _, t, l, _ in items if t == s}) > 1}
    items = [x for x in items if x[1] in shared]
    print(f"     {len(items)} bases in strata where more than one letter occurs: " + ", ".join(f"{s} {mixed[s]}" for s in sorted(shared, key=lambda s: -mixed[s])))
    for s in sorted(shared, key=lambda s: -mixed[s])[:4]:
        row = []
        for letter in LETTERS:
            ws = [w for _, t, l, w in items if t == s and l == LETTERS.index(letter)]
            if len(ws) >= 5:
                top = Counter(ending(w) for w in ws).most_common(3)
                row.append(f"after {letter} ({len(ws)}): " + " ".join(f"-{e} {n / len(ws):.0%}" for e, n in top) + f", e {sum(w.count('e') > 0 for w in ws) / len(ws):.0%}, length {statistics.fmean(len(w) for w in ws):.1f}")
        print(f"     base on {s}: " + "; ".join(row))
    planted_all = [(p, s, l, turned(w, LETTERS[l])) for p, s, l, w in items]
    planted_quarter = [(p, s, l, turned(w, LETTERS[l]) if rng.random() < 0.25 else w) for p, s, l, w in items]
    readings = [(p, base[0], LETTERS.index(l), base) for p, l, base in inside_readings(text, inside)]
    seen = {}
    for _, s, l, _ in readings:
        seen.setdefault(s, set()).add(l)
    readings = [x for x in readings if len(seen[x[1]]) > 1]
    for s in ("a", "o", "ch", "sh"):
        row = []
        for letter in LETTERS:
            ws = [w for _, t, l, w in readings if t == s and l == LETTERS.index(letter)]
            if len(ws) >= 5:
                top = Counter(ending(w) for w in ws).most_common(3)
                row.append(f"after {letter} ({len(ws)}): " + " ".join(f"-{e} {n / len(ws):.0%}" for e, n in top))
        print(f"     CHECK, inside readings, base on {s}: " + "; ".join(row))
    cases = (
        ("manuscript", items),
        ("CHECK: inside words read as letter + base by the same criterion", readings),
        ("PLANTED: endings turned by the letter, all", planted_all),
        ("PLANTED: endings turned by the letter, a quarter", planted_quarter),
    )
    for k, (title, data) in enumerate(cases):
        print(f"     {title} ({len(data)} bases)")
        for prop in PROPERTIES:
            a = test(data, 4, prop, 20 + k)
            b = test(data, 4, prop, 30 + k, blocks_by=("stratum",))
            print(f"        {prop:<11} spread {a[0]:.2f}; letters dealt inside page {a[1]:.2f}, as much or more in {a[2]} of {DEALS}; dealt inside the hand {b[1]:.2f}, {b[2]} of {DEALS}; above the hand deal per base {(a[0] - b[1]) / len(data):.4f}", flush=True)


def entropy(values) -> float:
    seen = Counter(values)
    total = sum(seen.values())
    return -sum(n / total * math.log2(n / total) for n in seen.values())


def cmi(x: list, y: list, z: list) -> float:
    return entropy(zip(x, z)) + entropy(zip(y, z)) - entropy(zip(x, y, z)) - entropy(z)


def third(text, inside: Counter, rng: random.Random) -> None:
    print("\n  3. direction: what else the letter goes with, beyond the first glyph of the base")
    rows = []
    for page, lines in text:
        for above, words in zip([None] + lines, lines):
            letter = letter_of(words[0], inside)
            if letter and above:
                base = words[0][1:]
                upper = letter_of(above[0], inside) or above[0][0]
                rows.append({"letter": letter, "start": base[0], "two": base[:2], "base": base, "above": upper, "end above": above[-1][-1], "page": page})
    print(f"     {len(rows)} lines with a letter and a line above on the page; {len({r['base'] for r in rows})} different bases")
    groups = {}
    for k, r in enumerate(rows):
        groups.setdefault(r["start"], []).append(k)

    def deal(letters: list[str]) -> list[str]:
        out = letters[:]
        for idx in groups.values():
            vals = [letters[i] for i in idx]
            rng.shuffle(vals)
            for i, v in zip(idx, vals):
                out[i] = v
        return out

    def same_base(letters: list[str]) -> tuple[float, int]:
        by = {}
        for r, l in zip(rows, letters):
            by.setdefault(r["base"], []).append(l)
        pairs = [(a == b) for ls in by.values() for i, a in enumerate(ls) for b in ls[i + 1 :]]
        return sum(pairs) / max(len(pairs), 1), len(pairs)

    starts = [r["start"] for r in rows]
    planted_base = {}
    planted_page = {}
    real = [r["letter"] for r in rows]
    for r in rows:
        planted_base.setdefault(r["base"], rng.choice([x["letter"] for x in rows if x["start"] == r["start"]]))
        planted_page.setdefault((r["page"], r["start"]), rng.choice([x["letter"] for x in rows if x["start"] == r["start"]]))
    versions = (
        ("manuscript", real),
        ("PLANTED: a fixed letter per base", [planted_base[r["base"]] for r in rows]),
        ("PLANTED: a fixed letter per page and first glyph", [planted_page[(r["page"], r["start"])] for r in rows]),
    )
    print(f"     letter given the first glyph of the base: {entropy(real) - cmi(real, starts, [0] * len(rows)):.3f} bits left of {entropy(real):.3f}")
    for title, letters in versions:
        nulls = [deal(letters) for _ in range(200)]
        out = []
        for key in ("base", "two", "above", "end above", "page"):
            values = [r[key] for r in rows]
            v = cmi(letters, values, starts)
            null = [cmi(n, values, starts) for n in nulls]
            out.append(f"{key} {v:.3f} (dealt {statistics.fmean(null):.3f}, above {v - statistics.fmean(null):+.3f}, as high {sum(x >= v for x in null)}/200)")
        share, n = same_base(letters)
        null = [same_base(x)[0] for x in nulls]
        print(f"     {title}: same base, same letter {share:.0%} of {n} pairs (dealt {statistics.fmean(null):.0%}, as high {sum(x >= share for x in null)}/200)")
        print("        bits beyond the first glyph of the base: " + "; ".join(out), flush=True)


if __name__ == "__main__":
    main()
