"""
Where does the colour of a line come from? (RemoteFox, 12 Oct 2026 night, after I110: lines differ in their
share of two-loop gallows and in their count of e beyond what shuffling words across lines gives.)

Colour of a line: three numbers over its inner words: the share of two loops among the gallows (`t`, `p` against
`k`, `f`, bench gallows by their letter), the mean count of `e` (benches as two), the share of words of class A
(family of `a`, no `e`). Candidates for what sets it: the first glyph of the line's first word; the length of
the line (words, in bins); the place of the line in its paragraph (first, second, inside, last); the colour of the
line above (same paragraph), also after the page's mean colour is taken off; the paragraph; the page; the section. Measure: the share of the variance of the colour between the
groups a candidate makes (variance of group means / total variance, R squared), minus the same with the candidate's
values permuted among the lines (DRAWS draws); for the line above, the correlation of the colour with the colour
of the line above, against the lines of the paragraph permuted. Lines of 5+ words, hands 1, 2, 3 and all
(label_pages, as written).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_colour_sources.py > line_colour_sources_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from quarter_walk import klass  # noqa: E402

DRAWS = 200
BENCH_GALLOWS = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}


def colour(words: list) -> tuple | None:
    inner = words[1:-1]
    two = tot = 0
    es = []
    a_cls = 0
    for w in inner:
        g = GLYPHS.findall(w)
        for x in g:
            letter = BENCH_GALLOWS.get(x, x)
            if letter in ("k", "t", "p", "f"):
                tot += 1
                two += letter in ("t", "p")
                break
        es.append(sum(1 if x == "e" else 2 if x in ("ch", "sh") or x in BENCH_GALLOWS else 0 for x in g))
        a_cls += klass(w, True) == "A"
    if not inner:
        return None
    return ((two / tot) if tot else None, sum(es) / len(es), a_cls / len(inner))


def r_squared(groups: dict) -> float:
    vals = [v for vs in groups.values() for v in vs]
    mean = sum(vals) / len(vals)
    total = sum((v - mean) ** 2 for v in vals)
    between = sum(len(vs) * (sum(vs) / len(vs) - mean) ** 2 for vs in groups.values() if vs)
    return between / total if total else 0.0


def corr(xs: list, ys: list) -> float:
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sx = (sum((x - mx) ** 2 for x in xs)) ** 0.5
    sy = (sum((y - my) ** 2 for y in ys)) ** 0.5
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else 0.0


def main() -> None:
    rng = random.Random(7)
    rows: dict = defaultdict(list)
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        prev_kind, idx, par_lines = None, 0, []
        plines = [l for l in page.lines if l.kind.startswith("P")]
        for li, line in enumerate(plines):
            words = ["".join(w) for w in line.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))]
            if line.kind != prev_kind:
                idx = 0
            idx += 1
            last = li + 1 == len(plines) or plines[li + 1].kind != line.kind
            prev_kind = line.kind
            if len(words) < 5:
                continue
            c = colour(words)
            if c is None:
                continue
            place = "první" if idx == 1 else "poslední" if last else "druhý" if idx == 2 else "uvnitř"
            rec = {"colour": c, "first": GLYPHS.findall(words[0])[0], "len": min(len(words) // 3, 5), "place": place,
                   "page": page.name, "section": page.section, "par": (page.name, line.kind), "idx": idx}
            rows[page.hand].append(rec)
            rows["all"].append(rec)
    names = ("podíl dvou smyček", "průměr počtu e", "podíl slov A")
    for hand in ("1", "2", "3", "all"):
        recs = rows[hand]
        print(f"== ruka {hand}: {len(recs)} řádků; podíl rozptylu barvy řádku vysvětlený kandidátem (R²), minus nula s přeházenými hodnotami kandidáta ({DRAWS}×)")
        print(f"   {'kandidát':<22} " + " ".join(f"{n:>26}" for n in names))
        for cand in ("first", "len", "place", "par", "page", "section"):
            cells = []
            for k in range(3):
                pairs = [(r[cand], r["colour"][k]) for r in recs if r["colour"][k] is not None]
                groups: dict = defaultdict(list)
                for key, v in pairs:
                    groups[key].append(v)
                obs = r_squared(groups)
                keys = [key for key, _ in pairs]
                nulls = []
                for _ in range(DRAWS):
                    rng.shuffle(keys)
                    g2: dict = defaultdict(list)
                    for key, (_, v) in zip(keys, pairs):
                        g2[key].append(v)
                    nulls.append(r_squared(g2))
                m = sum(nulls) / DRAWS
                sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
                cells.append(f"{obs:.3f} (nula {m:.3f}, z {(obs - m) / sd if sd else 0:+.1f})")
            print(f"   {cand:<22} " + " ".join(f"{c:>26}" for c in cells))
        for label, residual in (("řádek nad ním", False), ("řádek nad ním, bez stránky", True)):
            cells = []
            for k in range(3):
                page_mean: dict = defaultdict(list)
                for r in recs:
                    if r["colour"][k] is not None:
                        page_mean[r["page"]].append(r["colour"][k])
                page_mean = {pg: sum(v) / len(v) for pg, v in page_mean.items()}
                xs, ys = [], []
                by_par: dict = defaultdict(list)
                for r in recs:
                    by_par[r["par"]].append(r)
                for par in by_par.values():
                    par.sort(key=lambda r: r["idx"])
                    for a, b in zip(par, par[1:]):
                        if a["colour"][k] is not None and b["colour"][k] is not None and b["idx"] == a["idx"] + 1:
                            off = page_mean[a["page"]] if residual else 0.0
                            xs.append(a["colour"][k] - off)
                            ys.append(b["colour"][k] - off)
                obs = corr(xs, ys)
                nulls = []
                for _ in range(DRAWS):
                    xs2 = xs[:]
                    rng.shuffle(xs2)
                    nulls.append(corr(xs2, ys))
                m = sum(nulls) / DRAWS
                sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
                cells.append(f"r {obs:+.3f} (nula {m:+.3f}, z {(obs - m) / sd if sd else 0:+.1f}; {len(xs)} dvojic)")
            print(f"   {label:<22} " + " ".join(f"{c:>26}" for c in cells))
        print()


if __name__ == "__main__":
    main()
