"""
Every pair of neighbouring words on a ring of f57v (marks skipped, clockwise, the ring closed into a circle):
how often the same pair stands next to each other in the paragraph text of the book, and on which pages.
A word of the text counts as the word of the ring when, after merging (k/t, p/f, ch/sh, runs of e and i,
edy as ey) and after taking off a start (qo, o, y, d, s, or a gallows before another glyph), the two are the
same. A look with a count, not a test.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""
from __future__ import annotations
import re
from pathlib import Path
from collections import Counter, defaultdict
from q_marker import read_lines

RINGS = {
    "3": "daiin otey ofchey shes o d okeeod l o lkeeol dkedar yf aros s y chedaiin k eeety x deeodal vo tchor sh kedar dal 172 daiin aiin otal daro v".split(),
    "1": "v saly soeos vs ar okees o d soefchees l g sos okey defo f o rkedam sh ofol sar ddal yty s y daiir otey dshdy dkals oty pchchy a r opaiin dal karody v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin".split(),
    "4": "v l r m aiin d 170 c f s y l k x l r 171 ar o r y t l s d y dar teodar otodal sheky oteeody x s l o".split(),
}
MARKS = {"vs", "ar", "yf", "vo", "sh"}
GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|.")
STARTS = ("qo", "o", "y", "d", "s", "p", "k", "")


def core(word: str) -> tuple[str, ...]:
    word = word.replace(",", "")
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    swap = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
    return tuple(swap.get(g, g) for g in GLYPHS.findall(word))


def forms(word: str) -> set[tuple[str, ...]]:
    whole = core(word)
    out = {whole}
    for start in STARTS:
        cut = core(start) if start else ()
        if cut and whole[: len(cut)] == cut and len(whole) - len(cut) >= 2:
            out.add(whole[len(cut):])
    return out


def same(text_word: str, ring_word: str) -> bool:
    return bool(forms(text_word) & forms(ring_word))


def main() -> None:
    lines = [l for l in read_lines(Path("ZL3b-n.txt")) if l.locus_type.startswith("P") and l.words]
    per_page = Counter()
    for l in lines:
        per_page[l.page] += len(l.words)
    hits_by_page = Counter()
    kinds_by_page = defaultdict(set)
    rows = []
    for name, ring in RINGS.items():
        words = [w for w in ring if len(w) > 2 and w not in MARKS and not w.isdigit()]
        for i, first in enumerate(words):
            second = words[(i + 1) % len(words)]
            found = []
            for l in lines:
                w = [x.replace(",", "") for x in l.words]
                for j in range(len(w) - 1):
                    if same(w[j], first) and same(w[j + 1], second):
                        found.append((l.page, l.number, w[j], w[j + 1]))
            rows.append((name, first, second, found))
            for page, *_ in found:
                hits_by_page[page] += 1
                kinds_by_page[page].add((name, first, second))
    print("pair of the ring | times in the book | on f66r")
    for name, first, second, found in rows:
        here = [f"line {n}: {a} {b}" for p, n, a, b in found if p == "f66r"]
        print(f"  ring {name}: {first} {second} | {len(found)} | {'; '.join(here)}")
    print()
    total = sum(len(f) for *_, f in rows)
    words_all = sum(per_page.values())
    print(f"all pairs of the rings found in the book: {total} in {words_all} words")
    ranked = sorted(((len(kinds_by_page[p]), hits_by_page[p], p) for p in per_page if per_page[p] >= 60), reverse=True)
    print("pages by the number of different ring pairs they carry (pairs, hits, page, words):")
    for kinds, hits, page in ranked[:12]:
        print(f"  {kinds:>2} {hits:>3} {page} {per_page[page]}")
    place = [p for *_, p in ranked].index("f66r") + 1
    print(f"f66r is number {place} of {len(ranked)}; its pairs: {sorted(kinds_by_page['f66r'])}")
    rare = [(name, a, b, len(found)) for name, a, b, found in rows if any(p == 'f66r' for p, *_ in found)]
    print("ring pairs on f66r with their count in the whole book:", rare)


if __name__ == "__main__":
    main()
