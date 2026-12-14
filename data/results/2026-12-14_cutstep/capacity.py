"""Measure the best joint literal spelling surplus possible with fixed input."""

import re
import subprocess
import sys
from collections import Counter

import numpy as np
from cutstep import arcs, cut, slots
from estep import ABC, corpora, latin17, original, paths, targets
from plain import letters
from repair import differences

FORMS = ("qokeey", "qokeedy")
SECOND = "adourgnmfstblcehi"


def compact(w):
    return re.sub("ch|sh|aiin", "X", w)


def inventory(weights):
    raw = Counter(w for _, w in original())
    clean = Counter(w for _, _, _, words in targets() for w in words)
    for label, cnt in (("literal", raw), ("cleaned", clean)):
        print(label, "groups", sum(cnt.values()), "characters", sum(len(w)*n for w,n in cnt.items()),
              "units", sum(len(compact(w))*n for w,n in cnt.items()),
              "hits", [sum(w.count(x)*n for w,n in cnt.items()) for x in FORMS])
    return sum(ww*w.count(x)*n for w,n in raw.items() for ww,x in zip(weights, FORMS)), clean


def brute(g, s, seq, den, num, weights):
    # Enumerate outputs outright, with no suffix states or pruning.
    def walk(s, i, w):
        if i == len(seq):
            return sum(ww*w.count(f) for ww,f in zip(weights,FORMS))*den - len(w)*num, -len(w)
        return max(walk(t, i+1, w+v) for _, t, d, v, _ in g[s] if d % 17 == seq[i])
    return walk(s, 0, "")


def verify(g, rng):
    for form in FORMS:
        path = next(p for p in paths(g, form) if len(p) <= 5)
        yield path[0][0], [e[2] % 17 for e in path]
    for _ in range(24):
        yield int(rng.integers(136)), rng.integers(17, size=5).tolist()


def main():
    exe, mode = sys.argv[1:]
    assert mode in ("plain", "runs", "shuffle", "units", "second", "ey", "edy")
    weights = {"ey": (1,0), "edy": (0,1)}.get(mode,(1,1))
    num, clean = inventory(weights)
    transform = compact if mode == "units" else lambda w: w
    den = sum(len(transform(w))*n for w,n in clean.items())
    print(mode, "target hits and length", num, den)
    g = arcs(slots(cut.UNIT, mode == "runs", False))
    for row in g.values():
        for _, _, _, w, _ in row:
            # ch, sh and aiin cannot straddle two moves here.
            assert not w.startswith("h") and "i" not in w.replace("aiin", "")
    g = {s: [(s,t,d,transform(w),m) for _,t,d,w,m in row] for s,row in g.items()}
    text = [f"{sum(map(len,g.values()))} {den} {num} {weights[0]} {weights[1]}"]
    for row in g.values():
        text.extend(f"{s} {t} {d} {w}" for s,t,d,w,_ in row)
    checks = []
    for i, (s, seq) in enumerate(verify(g, np.random.default_rng(140631))):
        checks.append(brute(g,s,seq,den,num,weights))
        text.append(f"check{i} {letters(seq)} {s} 0")
    assert all(v[0] > 0 for v,weight in zip(checks[:2],weights) if weight)
    order = SECOND if mode == "second" else ABC
    assert sorted(order) == sorted(ABC)
    print("order", order)
    recode = np.array([order.index(x) for x in ABC], dtype=np.int8)
    rng = np.random.default_rng(140632)
    for book in corpora.texts("latin"):
        raw = [i for line in corpora.words("latin",tokenizer="model",only=book.name)
               for word in line for i in latin17.fold(word)]
        data = recode[raw]
        if mode == "shuffle":
            rng.shuffle(data)
        seq = letters(differences(np.r_[np.int8(0),data]))
        text.append(f"{book.name} {seq} -1 1")
    out = subprocess.run([exe], input="\n".join(text)+"\n", text=True, capture_output=True, check=True)
    total = np.zeros(4,dtype=np.int64)
    passed = []
    for i,line in enumerate(out.stdout.splitlines()):
        name, *vals = line.split()
        length, score, size, hits = map(int,vals)
        assert score == hits*den - size*num
        if i < len(checks):
            assert name == f"check{i}" and checks[i] == (score,-size)
            continue
        if i == len(checks):
            print("exhaustive checks including both spellings",len(checks))
            print("book input surplus output hits")
        print(line)
        total += [length,score,size,hits]
        passed.append(score>=0)
    assert len(passed)==len(corpora.texts("latin"))
    print("total", *total)
    print("at least target",sum(passed),"below",len(passed)-sum(passed),"of",len(passed))


if __name__ == "__main__":
    main()
