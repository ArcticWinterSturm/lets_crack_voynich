"""
Second count of the text numbers of hypothesis 4 and of the 'readings tried' of the report prvni_radek:
k before t among neighbouring tall signs, the share of k along the line, the frames ok/ot and qok/qot, the
cycle k, f/p, t in first lines, f before p, the openers of paragraphs down the page, the sign of a
paragraph after the last glyph and after the sign of the paragraph before, the mean place in the line of
the words that hold a letter of the row. Paragraphs with the mark of the transliteration (740); raw EVA.
"""

from __future__ import annotations

import random
import corpus
from base import TALL
from base import glyphs
from collections import Counter

ROW_ORDER = {"k": 0, "p": 1, "f": 1, "t": 2}


def main() -> None:
    found = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    lines = [(line, number == 0, number, len(p)) for p in found for number, line in enumerate(p)]
    rng = random.Random(7)

    print("k before t among neighbouring tall signs of a line")
    for name, wanted in (("other lines", False), ("first lines", True)):
        for variant in ("only k and t kept, neighbours in that run", "all plain tall signs kept, neighbours that are k and t", "one tall sign per word (its first), words next to each other in the run of words with k or t"):
            k_first = t_first = 0
            for line, first, *_ in lines:
                if first != wanted:
                    continue
                if variant.startswith("only"):
                    run = [g for t in line for g in glyphs(t.written) if g in "kt"]
                elif variant.startswith("all"):
                    run = [g for t in line for g in glyphs(t.written) if g in TALL]
                else:
                    run = [next(g for g in glyphs(t.written) if g in "kt") for t in line if any(g in "kt" for g in glyphs(t.written))]
                for a, b in zip(run, run[1:]):
                    k_first += (a, b) == ("k", "t")
                    t_first += (a, b) == ("t", "k")
            print(f"  {name}: {variant}: k first {k_first}, t first {t_first}, pairs {k_first + t_first}")
    print("  reordering the words inside each ordinary line (200 times): how often k first is as large as written (only k and t kept)")
    written = 0
    packs = []
    for line, first, *_ in lines:
        if not first:
            words = [[g for g in glyphs(t.written) if g in "kt"] for t in line]
            packs.append(words)
            run = [g for w in words for g in w]
            written += sum((a, b) == ("k", "t") for a, b in zip(run, run[1:])) - sum((a, b) == ("t", "k") for a, b in zip(run, run[1:]))
    as_large, sums = 0, []
    for _ in range(200):
        total = 0
        for words in packs:
            order = words[:]
            rng.shuffle(order)
            run = [g for w in order for g in w]
            total += sum((a, b) == ("k", "t") for a, b in zip(run, run[1:])) - sum((a, b) == ("t", "k") for a, b in zip(run, run[1:]))
        sums.append(total)
        as_large += total >= written
    print(f"    written k first minus t first {written}; reordered mean {sum(sums) / len(sums):.1f}, largest {max(sums)}; as large {as_large} of 200")
    print("  the same, the first word of the line kept in its place and the others reordered (200 times)")
    as_large, sums = 0, []
    for _ in range(200):
        total = 0
        for words in packs:
            order = words[1:]
            rng.shuffle(order)
            run = [g for w in words[:1] + order for g in w]
            total += sum((a, b) == ("k", "t") for a, b in zip(run, run[1:])) - sum((a, b) == ("t", "k") for a, b in zip(run, run[1:]))
        sums.append(total)
        as_large += total >= written
    print(f"    reordered mean {sum(sums) / len(sums):.1f}, largest {max(sums)}; as large {as_large} of 200")

    print()
    print("share of k among k+t by fifths of the line (place of the word)")
    for scope_name, hands in (("all hands", None), ("hand 1", "1"), ("hand 2", "2"), ("hand 3", "3")):
        for variant in ("every word, ordinary lines", "first word left out, ordinary lines", "first word left out, all lines"):
            counts = [[0, 0] for _ in range(5)]
            for line, first, *_ in lines:
                if hands and line[0].hand != hands:
                    continue
                if first and "ordinary" in variant:
                    continue
                words = line if variant.startswith("every") else line[1:]
                offset = 0 if variant.startswith("every") else 1
                for place, token in enumerate(words):
                    fifth = min(4, int(5 * (place + offset) / len(line)))
                    for g in glyphs(token.written):
                        if g in "kt":
                            counts[fifth][0] += g == "k"
                            counts[fifth][1] += 1
            print(f"  {scope_name}, {variant}: " + ", ".join(f"{k / n:.2f}" if n else "-" for k, n in counts) + "   n " + ", ".join(str(n) for _, n in counts))
    print("frames along the line, ordinary lines, first word left out, by fifths: share of the k form")
    for one, other in (("ok", "ot"), ("qok", "qot"), ("k", "t"), ("yk", "yt"), ("chk", "cht")):
        counts = [[0, 0] for _ in range(5)]
        for line, first, *_ in lines:
            if first:
                continue
            for place, token in enumerate(line):
                if place == 0:
                    continue
                fifth = min(4, int(5 * place / len(line)))
                if token.written.startswith(one):
                    counts[fifth][0] += 1
                    counts[fifth][1] += 1
                elif token.written.startswith(other):
                    counts[fifth][1] += 1
        print(f"  {one}/{other}: " + ", ".join(f"{k / n:.2f}" if n else "-" for k, n in counts) + "   n " + ", ".join(str(n) for _, n in counts))
    print("t among k+t by the place of the word in the line (all lines / ordinary lines / first lines)")
    for place in range(4):
        said = []
        for wanted in (None, False, True):
            tall = Counter(g for line, first, *_ in lines if (wanted is None or first == wanted) and len(line) > place for g in glyphs(line[place].written) if g in "kt")
            said.append(f"{tall['t']} of {tall['t'] + tall['k']} = {tall['t'] / (tall['t'] + tall['k']):.2f}")
        print(f"  word {place + 1}: " + "; ".join(said))

    print()
    print("first lines: neighbouring plain tall signs of different kinds (k, f/p, t), forward in the cycle k -> f/p -> t -> k")
    forward = backward = 0
    f_then_p = p_then_f = 0
    for line, first, *_ in lines:
        if not first:
            continue
        run = [g for t in line for g in glyphs(t.written) if g in TALL]
        for a, b in zip(run, run[1:]):
            if ROW_ORDER[a] != ROW_ORDER[b]:
                forward += (ROW_ORDER[b] - ROW_ORDER[a]) % 3 == 1
                backward += (ROW_ORDER[b] - ROW_ORDER[a]) % 3 == 2
        only = [g for g in run if g in "pf"]
        for a, b in zip(only, only[1:]):
            f_then_p += (a, b) == ("f", "p")
            p_then_f += (a, b) == ("p", "f")
    print(f"  forward {forward} of {forward + backward} = {forward / (forward + backward):.3f}")
    print(f"  f before p among neighbouring p and f of a first line (only p and f kept): f then p {f_then_p}, p then f {p_then_f}")
    f_then_p = p_then_f = 0
    for line, first, *_ in lines:
        if not first:
            continue
        run = [g for t in line for g in glyphs(t.written) if g in TALL]
        for a, b in zip(run, run[1:]):
            f_then_p += (a, b) == ("f", "p")
            p_then_f += (a, b) == ("p", "f")
    print(f"  the same among neighbours in the run of all plain tall signs: f then p {f_then_p}, p then f {p_then_f}")
    same = different = 0
    for p in found:
        run = [g for t in p[0] for g in glyphs(t.written) if g in "pf"]
        for a, b in zip(run, run[1:]):
            same += a == b
            different += a != b
    print(f"  neighbouring p/f of a first line that are the same sign: {same} of {same + different} = {same / (same + different):.3f}")

    print()
    print("openers of paragraphs down the page: mean place (0 top, 1 bottom, by the number of the line among the text lines of the page)")
    page_lines: dict[str, list[str]] = {}
    for line, *_ in lines:
        page_lines.setdefault(line[0].page, []).append(line[0].locus)
    for hand in "123":
        places = {"one loop (k, f)": [], "two loops (t, p)": []}
        single = {g: [] for g in "ktpf"}
        for p in found:
            head = p[0][0]
            if head.hand != hand:
                continue
            g = (glyphs(head.written) + ("",))[0]
            if g in TALL and len(page_lines[head.page]) > 1:
                at = page_lines[head.page].index(head.locus) / (len(page_lines[head.page]) - 1)
                places["one loop (k, f)" if g in "kf" else "two loops (t, p)"].append(at)
                single[g].append(at)
        one, two = places["one loop (k, f)"], places["two loops (t, p)"]
        gap = sum(two) / len(two) - sum(one) / len(one)
        pooled = one + two
        larger = 0
        for _ in range(1000):
            rng.shuffle(pooled)
            a, b = pooled[: len(one)], pooled[len(one) :]
            larger += sum(b) / len(b) - sum(a) / len(a) >= gap
        print(f"  hand {hand}: one loop {sum(one) / len(one):.2f} (n {len(one)}), two loops {sum(two) / len(two):.2f} (n {len(two)}); dealt as large {larger} of 1000; by sign: " + ", ".join(f"{g} {sum(v) / len(v):.2f} (n {len(v)})" for g, v in single.items() if v))
        firsts = Counter()
        for p in found:
            head = p[0][0]
            g = (glyphs(head.written) + ("",))[0]
            if head.hand == hand and g in TALL:
                firsts[(page_lines[head.page].index(head.locus) == 0, g)] += 1
        print(f"    of them the first paragraph of a page: " + ", ".join(f"{g}: {firsts[(True, g)]} of {firsts[(True, g)] + firsts[(False, g)]}" for g in "ktpf"))

    print()
    print("sign of a paragraph after the paragraph before it on the same page")
    pairs = []
    for a, b in zip(found, found[1:]):
        if a[0][0].page == b[0][0].page:
            pairs.append((a, b))
    print(f"  pairs of paragraphs next to each other on a page: {len(pairs)}")
    by_last: dict[str, list[int]] = {}
    for a, b in pairs:
        last = (glyphs(a[-1][-1].written) or ("?",))[-1]
        opening = (glyphs(b[0][0].written) + ("",))[0]
        cell = by_last.setdefault(last, [0, 0])
        cell[0] += opening == "p"
        cell[1] += 1
    whole = sum(c[0] for c in by_last.values()), sum(c[1] for c in by_last.values())
    print(f"  p opens after anything: {whole[0]} of {whole[1]} = {whole[0] / whole[1]:.2f}; by the last glyph of the paragraph before: " + ", ".join(f"-{g}: {c[0]} of {c[1]} = {c[0] / c[1]:.2f}" for g, c in sorted(by_last.items(), key=lambda x: -x[1][1])[:8]))
    signs = [((glyphs(a[0][0].written) + ("",))[0], (glyphs(b[0][0].written) + ("",))[0]) for a, b in pairs]
    tall_pairs = [(a, b) for a, b in signs if a in TALL and b in TALL]
    same = sum(a == b for a, b in tall_pairs)
    kinds = [(ROW_ORDER[a], ROW_ORDER[b]) for a, b in tall_pairs if ROW_ORDER[a] != ROW_ORDER[b]]
    forward = sum((b - a) % 3 == 1 for a, b in kinds)
    print(f"  both open with a tall sign: {len(tall_pairs)}; the same sign {same}; different kinds (k, f/p, t) {len(kinds)}, forward in the order of the row {forward}")
    ordered = [(a, b) for a, b in tall_pairs if a != b]
    index = {"k": 0, "f": 1, "p": 1, "t": 2}
    up = sum(index[b] > index[a] for a, b in ordered if index[a] != index[b])
    print(f"  different signs {len(ordered)}; of those of different kinds, later in the row (k < f/p < t) {up} of {sum(1 for a, b in ordered if index[a] != index[b])}")
    by_page: dict[str, list[str]] = {}
    for p in found:
        by_page.setdefault(p[0][0].page, []).append((glyphs(p[0][0].written) + ("",))[0])
    written_same = sum(a == b for signs_ in by_page.values() for a, b in zip(signs_, signs_[1:]))
    dealt = []
    for _ in range(1000):
        total = 0
        for signs_ in by_page.values():
            order = signs_[:]
            rng.shuffle(order)
            total += sum(a == b for a, b in zip(order, order[1:]))
        dealt.append(total)
    print(f"  the same first glyph twice in a row (any glyph): written {written_same}; signs of a page dealt within the page: mean {sum(dealt) / len(dealt):.1f}")
    written_tall = sum(a == b and a in TALL for signs_ in by_page.values() for a, b in zip(signs_, signs_[1:]))
    print(f"  the same tall sign twice in a row: {written_tall}")

    print()
    print("mean place in the line (0 first word, 1 last) of the words holding a letter of the row, ordinary lines and all lines")
    for letter in ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y", "x", "s", "q"):
        said = []
        for wanted in (None, False):
            places = [place / (len(line) - 1) for line, first, *_ in lines if (wanted is None or first == wanted) and len(line) > 1 for place, token in enumerate(line) if letter in glyphs(token.written)]
            said.append(f"{sum(places) / len(places):.2f} (n {len(places)})" if places else "-")
        print(f"  {letter}: all lines {said[0]}; ordinary lines {said[1]}")


if __name__ == "__main__":
    main()
