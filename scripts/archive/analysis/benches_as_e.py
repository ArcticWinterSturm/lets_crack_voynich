"""
Are the benches `ch` and `sh` runs of `e` (RemoteFox, 12 Oct 2026: `ch` = `ee`, `sh` = `eye`)? The same tests as
scripts/bench_gallows_as_e.py for the gallows in a bench.

1. Twins: every word with `ch` (and no gallows in a bench) spelled out with `ch` -> `ee`, `e`, `eee`, `eye`; every
   word with `sh` spelled out with `sh` -> `eye`, `ee`, `ey`, `ye`, `se`, `e`; how many of the spelled-out words are
   written words of the book (types and tokens).
2. Place in the line (share of the length, inner words of lines of 5+ words) of E = words with `e` and no bench,
   C = words with `ch` and no `e`, no `sh`, S = words with `sh` and no `e`, no `ch`; null the words of every line
   shuffled (DRAWS draws).
3. The first glyph of the next word after E, C, S: total variation distances.
Paragraph text of all hands (label_pages, as written), words with `?` dropped, words with a gallows in a bench
left out of the groups.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/benches_as_e.py > benches_as_e_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402

DRAWS = 50
BENCH_GALLOWS = {"ckh", "cth", "cph", "cfh"}
OPTIONS = {"ch": ["ee", "e", "eee", "eye"], "sh": ["eye", "ee", "ey", "ye", "se", "e"]}


def expand(word: str, bench: str, repl: str) -> str:
    return "".join(repl if g == bench else g for g in GLYPHS.findall(word))


def group(word: str) -> str | None:
    g = GLYPHS.findall(word)
    if any(x in g for x in BENCH_GALLOWS):
        return None
    e, c, s = "e" in g, "ch" in g, "sh" in g
    if e and not c and not s:
        return "E"
    if c and not e and not s:
        return "C"
    if s and not e and not c:
        return "S"
    return None


def places(lines: list) -> dict:
    out: dict = defaultdict(list)
    for ws in lines:
        n = len(ws)
        for i in range(1, n - 1):
            k = group(ws[i])
            if k:
                out[k].append(i / (n - 1))
    return out


def tv(a: Counter, b: Counter) -> float:
    na, nb = sum(a.values()), sum(b.values())
    return sum(abs(a[k] / na - b[k] / nb) for k in set(a) | set(b)) / 2


def main() -> None:
    rng = random.Random(1)
    words: Counter = Counter()
    lines = []
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                ws = ["".join(w) for w in line.words if "?" not in "".join(w)]
                for s in ws:
                    words[s] += 1
                if len(ws) >= 5:
                    lines.append(ws)
    print("== 1. dvojčata: slovo s lavicí rozepsané, a zda rozepsané slovo v knize je")
    for bench, options in OPTIONS.items():
        bw = {w: c for w, c in words.items() if bench in GLYPHS.findall(w) and not any(x in GLYPHS.findall(w) for x in BENCH_GALLOWS)}
        print(f"   {bench}: {len(bw)} typů, {sum(bw.values())} výskytů (bez slov s vysokým v lavici)")
        for r in options:
            types = sum(1 for w in bw if expand(w, bench, r) in words)
            tokens = sum(c for w, c in bw.items() if expand(w, bench, r) in words)
            ex = sorted(bw, key=lambda x: -bw[x])[:5]
            print(f"      {bench}→{r:<4} typů {types:4d}/{len(bw)}, výskytů {tokens:5d}/{sum(bw.values())}   " + " ".join(f"{w}→{expand(w, bench, r)}{'' if expand(w, bench, r) in words else '*'}" for w in ex))
    print()
    print("== 2. místo v řádku: E = e bez lavic, C = ch bez e a sh, S = sh bez e a ch; nula = přeházené řádky")
    p = places(lines)
    nulls = []
    for _ in range(DRAWS):
        sh = []
        for ws in lines:
            x = ws[:]
            rng.shuffle(x)
            sh.append(x)
        nulls.append(places(sh))
    for k in ("E", "C", "S"):
        m = sum(p[k]) / len(p[k])
        nm = [sum(n[k]) / len(n[k]) for n in nulls]
        mu = sum(nm) / DRAWS
        sd = (sum((v - mu) ** 2 for v in nm) / DRAWS) ** 0.5
        print(f"   {k}: {m:.3f} (nula {mu:.3f}, z {(m - mu) / sd if sd else 0:+.1f}; n {len(p[k])})")
    print()
    seam: dict = defaultdict(Counter)
    for ws in lines:
        for a, b in zip(ws, ws[1:]):
            k = group(a)
            g = GLYPHS.findall(b)
            if k and g:
                seam[k][g[0]] += 1
    print(f"== 3. první glyf slova za slovem: E–C {tv(seam['E'], seam['C']):.3f}, E–S {tv(seam['E'], seam['S']):.3f}, C–S {tv(seam['C'], seam['S']):.3f}")
    for k in ("E", "C", "S"):
        print(f"   za {k}: " + " ".join(f"{g}:{v / sum(seam[k].values()):.2f}" for g, v in seam[k].most_common(6)))


if __name__ == "__main__":
    main()
