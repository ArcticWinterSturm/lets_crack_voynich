"""
Is a ring of text written the way a first line of a paragraph is written? Share of p and f among the plain
tall signs by kind of locus (raw EVA), and before a bench / before e. The wheel f57v is left out of the
circles and shown apart (project reading from the pack).
Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import json
import label_pages
from lines import GLYPHS
from pathlib import Path
from collections import Counter
from collections import defaultdict

TALL = ("p", "f", "t", "k")
PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"


def main() -> None:
    pages = label_pages.read()
    counts: dict[str, Counter] = defaultdict(Counter)
    first: dict[str, Counter] = defaultdict(Counter)
    per_locus: dict[str, list] = defaultdict(list)
    for name, page in pages.items():
        if name == "f57v":
            continue
        for line in page.lines:
            kind = line.kind[0]
            here = Counter()
            for index, word in enumerate(line.words):
                g = GLYPHS.findall(word) if isinstance(word, str) else list(word)
                tally(counts[kind], g)
                tally(here, g)
                if index == 0:
                    first[kind][g[0] if g else "?"] += 1
                    first[kind]["n"] += 1
            per_locus[kind].append((name, line.locus, here, len(line.words)))
    print("kind   words   p    f    t    k   share p+f | before bench: p+f / all | before e: p+f / all | first word of the locus begins with p f t k (of n)")
    for kind in ("P", "C", "R", "L"):
        c = counts[kind]
        print(f"{kind:>4} {c['words']:>7} {c['p']:>4} {c['f']:>4} {c['t']:>4} {c['k']:>5}   {share(c):.2f}     | {c['bench_pf']:>4} / {c['bench']:<5} {c['bench_pf'] / max(1, c['bench']):.2f} | {c['e_pf']:>3} / {c['e']:<5} | p {first[kind]['p']} f {first[kind]['f']} t {first[kind]['t']} k {first[kind]['k']} of {first[kind]['n']}")

    print("\ncircles (C) with 15 words and more: p+f share and per word, sorted")
    rows = [(name, locus, here, n) for name, locus, here, n in per_locus["C"] if n >= 15]
    for name, locus, here, n in sorted(rows, key=lambda row: -share(row[2])):
        print(f"  {locus:<10} words {n:>3}  p {here['p']:>2} f {here['f']:>2} t {here['t']:>2} k {here['k']:>2}  share {share(here):.2f}  bench {here['bench_pf']}/{here['bench']}")
    shares = sorted(share(here) for _, _, here, n in rows)
    print(f"  {len(rows)} circles; median share {shares[len(shares) // 2]:.2f}; with share 0.19 and more: {sum(s >= 0.19 for s in shares)}")

    pack = json.loads(PACK.read_text())
    wheel = Counter()
    for ring in ("ring1", "ring3", "ring4"):
        for item in pack[ring]:
            if item["kind"] == "word":
                tally(wheel, GLYPHS.findall(item["text"]))
    print(f"\nwheel f57v, words of rings 1, 3, 4: words {wheel['words']} p {wheel['p']} f {wheel['f']} t {wheel['t']} k {wheel['k']} share {share(wheel):.2f}; before bench {wheel['bench_pf']}/{wheel['bench']}; before e {wheel['e_pf']}/{wheel['e']}")


def tally(c: Counter, g: list[str]) -> None:
    c["words"] += 1
    for i, glyph in enumerate(g):
        if glyph in TALL:
            c[glyph] += 1
            behind = g[i + 1] if i + 1 < len(g) else None
            if behind in ("ch", "sh"):
                c["bench"] += 1
                c["bench_pf"] += glyph in ("p", "f")
            if behind == "e":
                c["e"] += 1
                c["e_pf"] += glyph in ("p", "f")


def share(c: Counter) -> float:
    return (c["p"] + c["f"]) / max(1, sum(c[g] for g in TALL))


if __name__ == "__main__":
    main()
