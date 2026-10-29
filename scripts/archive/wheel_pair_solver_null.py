"""
The second null of scripts/wheel_pair_solver.py for the theories that scored on the book pairs: the items of the
ring that is read are shuffled among their places (100 draws) and the theory is scored again. If the wheel as
drawn is no better than a wheel with the same items in random order, the score came from the known table of
the extra letter (E14: `s` before `a`/`o`, `d` before `a`, `y` before `k`/`t`) met by whichever item happens to
start with the right glyph, not from the setting. Per sign: hits, pairs, the item most often read.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_pair_solver_null.py > wheel_pair_solver_null_run.txt
"""

from __future__ import annotations

import random, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from collections import Counter, defaultdict
import wheel_pair_solver as S
rng = random.Random(4)
geo = S.Geometry()
sources = S.book_pairs(rng)
THEORIES = [("prstenec 4", "čára", "prstenec 1 pod v4", "nejbližší", "první glyf"),
            ("prstenec 4", "bez otočení", "prstenec 1 proti A", "nejbližší", "první glyf"),
            ("řada 4", "vo", "prstenec 3 pod čárou", "nejbližší", "první glyf"),
            ("řada 3", "v4", "prstenec 1 pod v4", "okno", "první glyf jádra")]
for t in THEORIES:
    print("==", " | ".join(t))
    for name in ("navíc A", "navíc B", "šev B"):
        pairs = sources[name]
        by_a = defaultdict(lambda: [0, 0, Counter()])
        for a, w in pairs:
            p = S.predict(geo, a, t)
            if not p: continue
            st = S.feature_set(p, t[4]); f = S.feature(w, t[4])
            by_a[a][1] += 1; by_a[a][0] += f in st; by_a[a][2][tuple(p)[:3]] += 1
        real = sum(v[0] for v in by_a.values()); n = sum(v[1] for v in by_a.values())
        # null: shuffle the texts of the read ring among its positions
        ring = 1 if "prstenec 1" in t[2] else 3
        saved = geo.ring[ring]
        nulls = []
        for _ in range(100):
            texts = [x for _, x in saved]; rng.shuffle(texts)
            geo.ring[ring] = [(a_, x) for (a_, _), x in zip(saved, texts)]
            h = 0
            for a, w in pairs:
                p = S.predict(geo, a, t)
                if p and S.feature(w, t[4]) in S.feature_set(p, t[4]): h += 1
            nulls.append(h)
        geo.ring[ring] = saved
        m = sum(nulls) / 100; sd = (sum((v - m) ** 2 for v in nulls) / 100) ** 0.5
        print(f"   {name}: {real}/{n} tref; nula s přeházenými položkami prstence {ring}: {m:.1f} ± {sd:.1f}, z {(real - m) / sd if sd else 0:+.1f}")
        for a, (h, k, items) in sorted(by_a.items(), key=lambda kv: -kv[1][1])[:6]:
            print(f"      {a:>4}: {h}/{k}  čte {items.most_common(1)[0][0]}")
