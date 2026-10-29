"""
Extensions of the ledger for the report prvni_radek and the material for running the procedures by hand:
(a) my own count of 'what the book writes behind a sign stands on the ray of that sign' and of 'a tall glyph
    under a tall place of the row';
(b) the dress on the leaves next to the wheel: first lines against other lines of f66r, f49v, f57r, f66v,
    f86v5, f86v6, line by line for the first lines;
(c) for every start on rings 1 and 3: how many lines of the book carry two and three ring words in order
    (strict rule of stretch2.py), to see whether the bar is the only start with carriers;
(d) counts of single words needed for the hand runs;
(e) the openers of hand 3 down the page with the first paragraph of every page left out;
(f) what opens lines and paragraphs by hand; what opens the paragraphs of hand 4.
"""

from __future__ import annotations

import re
import random
import corpus
from base import TALL
from base import pack
from base import BENCH
from base import glyphs
from stretch2 import normal
from collections import Counter

FOLLOW = {"y": {"ch", "sh", "k", "t"}, "d": {"a", "ch", "sh"}, "o": {"k", "l", "t"}, "t": {"o", "ch", "sh"}, "k": {"o", "ch", "sh"}, "p": {"ch", "sh", "o"}, "f": {"ch", "sh", "o"}}


def stretches(items: list[dict]) -> list[tuple[float, float, str, str]]:
    out = []
    for item in items:
        found = glyphs(item["text"]) if not item["text"].isdigit() else (item["text"],)
        span = (item["end"] - item["start"]) % 360
        for number, glyph in enumerate(found):
            out.append(((item["start"] + span * number / len(found)) % 360, span / len(found), glyph, item["text"]))
    return out


def main() -> None:
    data = pack()
    rng = random.Random(21)
    rings = {name: stretches(data[name]) for name in ("ring1", "ring3", "ring4")}
    row = [r for r in data["row"] if r["sign"] in FOLLOW]

    def hits(turn: dict[str, float], leeway: float) -> list[tuple]:
        out = []
        for sign in row:
            for name, found in rings.items():
                for start, width, glyph, item in found:
                    if glyph in FOLLOW[sign["sign"]] and (sign["middle"] - start - turn[name] + leeway) % 360 <= width + 2 * leeway:
                        out.append((sign["quarter"] + 1, sign["sign"], name, glyph, item))
        return out

    print("(a) on the ray of a front sign of the row a ring carries a glyph the book writes behind that sign")
    for leeway in (0.0, 0.8):
        drawn = hits({name: 0.0 for name in rings}, leeway)
        turned = [len(hits({name: rng.uniform(0, 360) for name in rings}, leeway)) for _ in range(2000)]
        print(f"  leeway {leeway}: as drawn {len(drawn)} hits; rings turned at random each by itself: mean {sum(turned) / 2000:.1f}, as many or more in {sum(t >= len(drawn) for t in turned)} of 2000")
        together = []
        for _ in range(2000):
            inner = rng.uniform(0, 360)
            together.append(len(hits({"ring1": 0.0, "ring3": inner, "ring4": inner}, leeway)))
        print(f"    rings 3 and 4 turned together as one disc, ring 1 left with the row: mean {sum(together) / 2000:.1f}, as many or more in {sum(t >= len(drawn) for t in together)} of 2000")
    print("  a tall glyph of a ring on the ray of a tall place of the row (k, f/p, t; 12 rays):")
    tall_rays = []
    for sign in data["row"]:
        if sign["sign"] in TALL:
            under = [(name, glyph, item) for name, found in rings.items() for start, width, glyph, item in found if glyph in TALL and (sign["middle"] - start) % 360 <= width]
            tall_rays.append((sign["quarter"] + 1, sign["sign"], under))
    for quarter, sign, under in tall_rays:
        print(f"    quarter {quarter} {sign}: {under or '-'}")
    print(f"    rays with a tall glyph under them: {sum(1 for *_, under in tall_rays if under)} of {len(tall_rays)}; with the same tall glyph: {sum(1 for _, sign, under in tall_rays if any(g == sign for _, g, _ in under))}")

    paragraphs = corpus.paragraph_tokens()
    print()
    print("(b) the dress on the leaves next to the wheel: plain tall signs before a bench (p or f of all), and the plume on a word-initial bench (first word of the line left out)")
    for page in ("f66r", "f49v", "f57r", "f66v", "f86v5", "f86v6", "f86v3", "f85r1"):
        said = []
        for name, wanted in (("first lines", True), ("other lines", False)):
            words = [glyphs(t.written) for p in paragraphs if p[0][0].page == page for number, line in enumerate(p) if (number == 0) == wanted for t in line[1:]]
            before = [w[i] for w in words for i in range(len(w) - 1) if w[i] in TALL and w[i + 1] in BENCH]
            bench = Counter(w[0] for w in words if w and w[0] in BENCH)
            said.append(f"{name}: before a bench {sum(g in 'pf' for g in before)} of {len(before)}, plume {bench['sh']} of {bench['sh'] + bench['ch']}")
        print(f"  {page}: " + "; ".join(said))
    print("  the first lines of f66r and f49v word by word (tall sign and what stands behind it):")
    for p in paragraphs:
        if p[0][0].page in ("f66r", "f49v"):
            line = p[0]
            found = []
            for t in line:
                g = glyphs(t.written)
                found += [f"{g[i]}>{g[i + 1] if i + 1 < len(g) else '-'}" for i in range(len(g)) if g[i] in TALL or g[i] in ("ckh", "cth", "cph", "cfh")]
            print(f"    {line[0].page}.{line[0].locus}: {' '.join(t.written for t in line)}   [{' '.join(found)}]")

    print()
    print("(c) for every start on ring 3 and ring 1 (words only): lines of the book that carry the next two / three ring words in order (strict rule)")
    lines: dict[str, list[str]] = {}
    for token in corpus.tokens():
        if token.page != "f57v":
            lines.setdefault(f"{token.page}.{token.locus}", []).append(normal(token.stem if token.place == 1 and token.kind == "P" else token.written))
    first_lines = {f"{p[0][0].page}.{p[0][0].locus}" for p in paragraphs}
    for name in ("ring3", "ring1"):
        words = [i["text"] for i in data[name] if i["kind"] == "word"]
        order = [normal(w) for w in words]
        for start in range(len(order)):
            carried = {2: [], 3: []}
            for locus, line in lines.items():
                at, run = -1, 0
                for word in order[start : start + 3]:
                    later = [p for p, w in enumerate(line) if w == word and p > at]
                    if not later:
                        break
                    at, run = later[0], run + 1
                for size in (2, 3):
                    if run >= size:
                        carried[size].append(locus)
            firsts = sum(1 for locus in carried[2] if locus in first_lines)
            print(f"  {name} from word {start + 1} ({' '.join(words[start:start + 3])}): two in order {len(carried[2])} lines (first lines of paragraphs {firsts}), three in order {len(carried[3])} {carried[3][:6]}")

    print()
    print("(d) single words in the book (all loci), and in first lines of paragraphs")
    counts = Counter(t.written for t in corpus.tokens())
    in_first = Counter(t.written for p in paragraphs for t in p[0])
    for word in ("paiin", "psaly", "psal", "ocpheey", "cpheey", "kshedy", "kshor", "shor", "chof", "sheody", "odeeey", "deeey", "todaram", "odaram", "parairdly", "lkeedal", "tardaly", "chor", "pchor", "tchor", "kchor", "fchor", "kedar", "tedar", "pchedar", "chedar", "karody", "arody", "tarody", "teodar", "eodar", "keodar", "pchchy", "tchchy", "kchchy", "chchy", "fchchy", "opaiin", "okaiin", "otaiin", "ofaiin", "soefchees", "chees", "ofchey", "okchey", "otchey", "chey", "ofol", "okol", "otol", "opol", "defo", "deto", "deko", "tocpheey", "pchof", "psheody", "todeeey", "fchochor", "qotcho"):
        print(f"  {word}: {counts[word]} ({in_first[word]} in first lines)", end=";")
    print()
    starts_psal = [(f"{p[0][0].page}.{p[0][0].locus}", p[0][0].written) for p in paragraphs if p[0][0].written.startswith(("psal", "psol", "paiin", "plk", "pok", "psh", "pch"))]
    print("  paragraphs whose first word begins psal/psol/paiin/plk:", [x for x in starts_psal if x[1].startswith(("psal", "psol", "paiin", "plk"))])

    print()
    print("(e) openers of paragraphs of each hand down the page, the first paragraph of every page left out (place among the text lines of the page)")
    marked = [p for p in paragraphs if p[0][0].opens]
    page_lines: dict[str, list[str]] = {}
    page_first: dict[str, str] = {}
    for p in marked:
        for line in p:
            page_lines.setdefault(line[0].page, []).append(line[0].locus)
        page_first.setdefault(p[0][0].page, p[0][0].locus)
    for hand in "123":
        one, two = [], []
        for p in marked:
            head = p[0][0]
            g = (glyphs(head.written) + ("",))[0]
            if head.hand != hand or g not in TALL or page_first[head.page] == head.locus or len(page_lines[head.page]) < 2:
                continue
            at = page_lines[head.page].index(head.locus) / (len(page_lines[head.page]) - 1)
            (one if g in "kf" else two).append(at)
        gap = sum(two) / len(two) - sum(one) / len(one)
        pooled, larger = one + two, 0
        for _ in range(1000):
            rng.shuffle(pooled)
            larger += sum(pooled[len(one):]) / len(two) - sum(pooled[: len(one)]) / len(one) >= gap
        print(f"  hand {hand}: one loop {sum(one) / len(one):.2f} (n {len(one)}), two loops {sum(two) / len(two):.2f} (n {len(two)}); dealt as large {larger} of 1000")
    first_par = Counter()
    for p in marked:
        head = p[0][0]
        g = (glyphs(head.written) + ("",))[0]
        first_par[(head.hand, page_first[head.page] == head.locus, g if g in TALL else "other")] += 1
    for hand in "123":
        print(f"  hand {hand}: first paragraph of a page opens with " + ", ".join(f"{g} {first_par[(hand, True, g)]}" for g in ("k", "t", "p", "f", "other")) + "; a later paragraph with " + ", ".join(f"{g} {first_par[(hand, False, g)]}" for g in ("k", "t", "p", "f", "other")))

    print()
    print("(f) what opens an ordinary line and a paragraph, by hand (first glyph)")
    for hand in "12345":
        line_firsts = Counter((glyphs(l[0].written) + ("",))[0] for p in marked if p[0][0].hand == hand for l in p[1:])
        par_firsts = Counter((glyphs(p[0][0].written) + ("",))[0] for p in marked if p[0][0].hand == hand)
        n, m = sum(line_firsts.values()), sum(par_firsts.values())
        if not n or not m:
            continue
        print(f"  hand {hand}: lines {n}: d or y {(line_firsts['d'] + line_firsts['y']) / n:.2f}, o {line_firsts['o'] / n:.2f}, s {line_firsts['s'] / n:.2f}, q {line_firsts['q'] / n:.2f}, k or t {(line_firsts['k'] + line_firsts['t']) / n:.2f}; paragraphs {m}: p or f {(par_firsts['p'] + par_firsts['f']) / m:.2f}, k or t {(par_firsts['k'] + par_firsts['t']) / m:.2f}, o {par_firsts['o'] / m:.2f}, d or y {(par_firsts['d'] + par_firsts['y']) / m:.2f}")
    print("  paragraphs of hand 4:", [(f"{p[0][0].page}.{p[0][0].locus}", p[0][0].written) for p in marked if p[0][0].hand == "4"])
    print("  labels of f66r (the column of words) and of f57v, first glyph:", [(t.page, t.locus, t.written) for t in corpus.tokens() if t.kind == "L" and t.page in ("f57v",) and t.place == 1])


if __name__ == "__main__":
    main()
