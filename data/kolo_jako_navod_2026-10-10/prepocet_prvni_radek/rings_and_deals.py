"""
Second count for the report prvni_radek: (1) the dress of a first line in the other ring texts of the book
(loci of kind C): p+f among plain tall signs and the plume on a word-initial bench, ring by ring; (2) the
same by kind of text (labels, rays, rings, paragraphs of each hand); (3) exact chances for the deals of
hypotheses 3 and 5; (4) the twins of p-words and f-words with k and with t; (5) what the rates of first
lines and of other lines would give on the tall signs of the wheel.
"""

from __future__ import annotations

import itertools
import corpus
from base import TALL
from base import pack
from base import BENCH
from base import glyphs
from fractions import Fraction
from collections import Counter


def dress(words: list[tuple[str, ...]]) -> tuple[int, int, int, int]:
    tall = Counter(g for w in words for g in w if g in TALL)
    bench = Counter(w[0] for w in words if w and w[0] in BENCH)
    return tall["p"] + tall["f"], sum(tall.values()), bench["sh"], bench["sh"] + bench["ch"]


def quarter_at(angle: float, starts: list[float]) -> int:
    for number in range(4):
        if (angle - starts[number]) % 360 < (starts[(number + 1) % 4] - starts[number]) % 360:
            return number + 1
    raise ValueError(angle)


def main() -> None:
    loci: dict[tuple[str, str], list] = {}
    for token in corpus.tokens():
        loci.setdefault((token.page, token.locus), []).append(token)
    rings = [(page, locus, line) for (page, locus), line in loci.items() if line[0].kind == "C" and page != "f57v"]
    print(f"ring texts of the book without f57v: {len(rings)}")
    rows = []
    for page, locus, line in rings:
        words = [glyphs(t.written) for t in line]
        pf, tall, sh, bench = dress(words)
        rows.append((pf / tall if tall else -1, page, locus, line[0].hand, len(words), pf, tall, sh, bench, line[0].written))
    for floor in (1, 5, 8, 10, 12, 15, 20):
        kept = [r for r in rows if r[6] >= floor]
        high = [r for r in kept if r[0] >= 0.19]
        shares = sorted(r[0] for r in kept)
        print(f"  rings with at least {floor} plain tall signs: {len(kept)}; with p+f at 0.19 or more: {len(high)}; median share {shares[len(shares) // 2]:.2f}")
    for floor in (10, 15, 20, 25, 30):
        kept = [r for r in rows if r[4] >= floor]
        high = [r for r in kept if r[0] >= 0.19]
        print(f"  rings with at least {floor} words: {len(kept)}; with p+f at 0.19 or more: {len(high)}")
    print("  the rings with the highest share (share, page.locus, hand, words, p+f of tall, sh of word-initial bench, first word):")
    for r in sorted(rows, reverse=True)[:16]:
        print(f"    {r[0]:.2f} {r[1]}.{r[2]} hand {r[3]} words {r[4]}: p+f {r[5]} of {r[6]}; plume {r[7]} of {r[8]}; opens {r[9]}")
    kept = [r for r in rows if r[4] >= 20]
    high, low = [r for r in kept if r[0] >= 0.19], [r for r in kept if r[0] < 0.19]
    print(f"  among rings of 20 words or more: plume in the high ones {sum(r[7] for r in high)} of {sum(r[8] for r in high)}, in the others {sum(r[7] for r in low)} of {sum(r[8] for r in low)}")
    by_page = Counter()
    for r in high:
        by_page[r[1]] += 1
    print("  pages of the high rings:", dict(by_page))
    whole = dress([glyphs(t.written) for _, _, line in rings for t in line])
    print(f"  all ring texts together: p+f {whole[0]} of {whole[1]} = {whole[0] / whole[1]:.3f}; plume {whole[2]} of {whole[3]} = {whole[2] / whole[3]:.3f}")

    print()
    print("the dress by kind of text (p+f among plain tall signs; p or f before ch; plume on a word-initial bench)")
    paragraphs = corpus.paragraph_tokens()
    first_words = [(t, p[0][0].hand) for p in paragraphs for t in p[0]]
    other_words = [(t, p[0][0].hand) for p in paragraphs for l in p[1:] for t in l]
    kinds = {"labels (L)": [t for t in corpus.tokens() if t.kind == "L" and t.page != "f57v"], "rays (R)": [t for t in corpus.tokens() if t.kind == "R" and t.page != "f57v"], "rings (C) without f57v": [t for _, _, line in rings for t in line], "rings of hand 4": [t for _, _, line in rings for t in line if t.hand == "4"], "rings of hand 2 (f85r2, f86v4)": [t for _, _, line in rings for t in line if t.hand == "2"]}
    for hand in "12345":
        kinds[f"first lines of paragraphs, hand {hand}"] = [t for t, h in first_words if h == hand]
        kinds[f"other lines of paragraphs, hand {hand}"] = [t for t, h in other_words if h == hand]
    for name, tokens in kinds.items():
        words = [glyphs(t.written) for t in tokens]
        pf, tall, sh, bench = dress(words)
        before = [w[i] for w in words for i in range(len(w) - 1) if w[i] in TALL and w[i + 1] == "ch"]
        pf_before = sum(g in "pf" for g in before)
        print(f"  {name}: words {len(words)}; p+f {pf} of {tall} = {pf / tall if tall else 0:.3f}; before ch {pf_before} of {len(before)} = {pf_before / len(before) if before else 0:.2f}; plume {sh} of {bench} = {sh / bench if bench else 0:.2f}")

    print()
    print("hypothesis 3, exact: the words of each ring dealt over its word places; both end words of both rings are 'd or s, then a'")
    data = pack()

    def opens_so(text: str) -> bool:
        found = glyphs(text)
        return len(found) > 1 and found[0] in ("d", "s") and found[1] == "a"

    chance = Fraction(1)
    for name in ("ring1", "ring3"):
        words = [i["text"] for i in data[name] if i["kind"] == "word"]
        so = [w for w in words if opens_so(w)]
        chance *= Fraction(len(so), len(words)) * Fraction(len(so) - 1, len(words) - 1)
        print(f"  {name}: {len(so)} of {len(words)} words: {' '.join(so)}; first word {words[0]}, last word {words[-1]}")
    print(f"  chance {float(chance):.5f} = 1 in {float(1 / chance):.0f}")
    both = [i["text"] for name in ("ring1", "ring3") for i in data[name] if i["kind"] == "word"]
    so = sum(opens_so(w) for w in both)
    pooled = Fraction(so, len(both)) * Fraction(so - 1, len(both) - 1) * Fraction(so - 2, len(both) - 2) * Fraction(so - 3, len(both) - 3)
    print(f"  the words of both rings pooled ({so} of {len(both)}): 1 in {float(1 / pooled):.0f}")
    print("  words at the three other quarter cuts (by the angle of the row and by count), the word before and the word after the cut:")
    starts = data["row_quarter_starts"]
    for name in ("ring1", "ring3", "ring4"):
        words = [i for i in data[name] if i["kind"] == "word"]
        for cut in starts[1:]:
            before = max((w for w in words if (cut - w["middle"]) % 360 < 180), key=lambda w: -((cut - w["middle"]) % 360))
            after = min((w for w in words if (w["middle"] - cut) % 360 < 180), key=lambda w: (w["middle"] - cut) % 360)
            print(f"    {name} at {cut}: {before['text']} | {after['text']}   ({'yes' if opens_so(before['text']) else 'no'}, {'yes' if opens_so(after['text']) else 'no'})")
        count_cut = [w for w in words]
    print("  the same shape among all word-initial pairs of the wheel words and of the book:")
    book = Counter()
    for kind_name, tokens in (("first words of ordinary lines", [l[0] for p in paragraphs for l in p[1:]]), ("words inside lines", [t for p in paragraphs for l in p for t in l[1:]]), ("first words of rings (C, without f57v)", [line[0] for _, _, line in rings]), ("last words of rings", [line[-1] for _, _, line in rings]), ("first words of labels", [line[0] for (page, _), line in loci.items() if line[0].kind == "L" and page != "f57v"])):
        so_here = sum(opens_so(t.written) for t in tokens)
        print(f"    {kind_name}: {so_here} of {len(tokens)} = {so_here / len(tokens):.3f}")

    print()
    print("hypothesis 5, exact: the words that begin with a tall sign dealt over the word places of their rings; all in one quarter of the row")
    total = Fraction(0)
    per_ring = {}
    for name in ("ring1", "ring3", "ring4"):
        words = [i for i in data[name] if i["kind"] == "word"]
        quarters = Counter(quarter_at(w["middle"], starts) for w in words)
        tall_words = [w["text"] for w in words if glyphs(w["text"])[0] in TALL]
        where = [quarter_at(w["middle"], starts) for w in words if glyphs(w["text"])[0] in TALL]
        per_ring[name] = (quarters, len(words), len(tall_words))
        print(f"  {name}: words {len(words)}, by quarter {dict(sorted(quarters.items()))}; begin with a tall sign: {tall_words} in quarters {where}")
    for quarter in (1, 2, 3, 4):
        chance = Fraction(1)
        for name, (quarters, n, k) in per_ring.items():
            here = quarters[quarter]
            for step in range(k):
                chance *= Fraction(max(here - step, 0), n - step)
        total += chance
        print(f"  all in quarter {quarter}: {float(chance):.5f}")
    print(f"  all in some one quarter: {float(total):.5f} = 1 in {float(1 / total):.0f}")
    marks = [(name, i["text"], round(i["middle"], 1), quarter_at(i["middle"], starts)) for name in ("ring1", "ring3", "ring4") for i in data[name] if i["kind"] == "mark" and i["text"] in TALL]
    print("  single tall signs standing as marks and their quarters:", marks)

    print()
    print("twins: a word with p (or f) rewritten with k and with t; which twin is commoner in the paragraph text")
    counts = Counter(t.written for p in paragraphs for l in p for t in l)
    for scope_name, tokens in (("types, whole text", list(counts)), ("tokens, whole text", [t.written for p in paragraphs for l in p for t in l]), ("tokens, first lines", [t.written for p in paragraphs for t in p[0]]), ("types, first lines", sorted({t.written for p in paragraphs for t in p[0]}))):
        out = {}
        for sign in "pf":
            k_more = t_more = equal = none = 0
            for word in tokens:
                found = glyphs(word)
                if found.count(sign) != 1 or any(g in TALL and g != sign for g in found):
                    continue
                with_k, with_t = counts["".join("k" if g == sign else g for g in found)], counts["".join("t" if g == sign else g for g in found)]
                if with_k == with_t == 0:
                    none += 1
                elif with_k > with_t:
                    k_more += 1
                elif with_t > with_k:
                    t_more += 1
                else:
                    equal += 1
            out[sign] = (k_more, t_more, equal, none)
        print(f"  {scope_name}: p-words: k commoner {out['p'][0]}, t commoner {out['p'][1]}, equal {out['p'][2]}, no twin {out['p'][3]}; f-words: k commoner {out['f'][0]}, t commoner {out['f'][1]}, equal {out['f'][2]}, no twin {out['f'][3]}")

    print()
    print("what the rates of the book would give on the plain tall signs of the words of rings 1, 3, 4 (by the glyph behind the sign)")
    marked = [p for p in paragraphs if p[0][0].opens]
    first_rest = [glyphs(t.written) for p in marked for t in p[0][1:]]
    other_rest = [glyphs(t.written) for p in marked for l in p[1:] for t in l[1:]]
    ring_all = [glyphs(t.written) for _, _, line in rings for t in line]

    def rates(words: list[tuple[str, ...]]) -> dict[str, tuple[int, int]]:
        out: dict[str, list[int]] = {}
        for w in words:
            for i, g in enumerate(w):
                if g in TALL:
                    behind = w[i + 1] if i + 1 < len(w) else "-"
                    cell = out.setdefault(behind, [0, 0])
                    cell[0] += g in "pf"
                    cell[1] += 1
        return {k: (v[0], v[1]) for k, v in out.items()}

    wheel_words = [glyphs(i["text"]) for name in ("ring1", "ring3", "ring4") for i in data[name] if i["kind"] == "word"]
    wheel = rates(wheel_words)
    print("  wheel:", {k: v for k, v in sorted(wheel.items())})
    for name, words in (("first lines (first word left out)", first_rest), ("other lines (first word left out)", other_rest), ("ring texts of the book", ring_all)):
        table = rates(words)
        expected = sum(n * (table.get(behind, (0, 1))[0] / max(table.get(behind, (0, 1))[1], 1)) for behind, (_, n) in wheel.items())
        probabilities = [table.get(behind, (0, 1))[0] / max(table.get(behind, (0, 1))[1], 1) for behind, (_, n) in wheel.items() for _ in range(n)]
        spread = [1.0]
        for p in probabilities:
            spread = [(spread[i] if i < len(spread) else 0) * (1 - p) + (spread[i - 1] * p if i else 0) for i in range(len(spread) + 1)]
        observed = sum(pf for pf, _ in wheel.values())
        print(f"  {name}: expected p or f among the {sum(n for _, n in wheel.values())} tall signs of the wheel words: {expected:.2f}; chance of {observed} or more: {sum(spread[observed:]):.4f}; of {observed} or fewer: {sum(spread[: observed + 1]):.4f}; rates: " + ", ".join(f"{b}: {table.get(b, (0, 0))[0]}/{table.get(b, (0, 0))[1]}" for b in sorted(wheel)))


if __name__ == "__main__":
    main()
