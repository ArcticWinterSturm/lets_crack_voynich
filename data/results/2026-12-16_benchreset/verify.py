"""Recompute all manuscript margins from I536 strings and archived assignment identities."""
from pathlib import Path
from collections import defaultdict, Counter
from fractions import Fraction as F
import csv
from math import lcm
import numpy as np
import sys


def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


root = Path(sys.argv[1])
archive = rows(Path("results/2026-12-16_benchshift/pairs.tsv"))
windows = {}
for r in archive:
    if r["name"] != "real":
        continue
    for side in ("x_", "y_"):
        w = tuple(r[side+part].split() for part in ("left","right"))
        assert len(w[0]) == len(w[1]) == 6 and r[side+"loc"] not in windows
        windows[r[side+"loc"]] = w


def count(x,y):
    return sum(a == b for a in windows[x][0] for b in windows[y][1])


def margin(x,y):
    return count(x,x)+count(y,y)-count(x,y)-count(y,x)


def win(m):
    return int(m>0)+F(m==0,2)


for wanted in rows(root / "scores.tsv")[:5]:
    sums = defaultdict(lambda: [F(0)]*5)
    groups = defaultdict(list)
    for r in rows(root/"choices.tsv"):
        if wanted["name"] not in (r["mark"],"real"):
            continue
        page = r["page"]
        x,a,y,b = (r[k] for k in ("x","a","y","b"))
        assert len({loc.split(".")[1] for loc in (x,a,y,b)}) == 4
        assert all(loc.split(".")[0] == page for loc in (x,a,y,b))
        dx,dy = margin(x,a), margin(y,b)
        assert dx == int(r["bench2"]) and dy == int(r["bare2"])
        groups[r["panel"],page,r["mark"]].append((dx,dy,int(r["size"])))
    if not groups:
        assert int(wanted["sites"]) == 0
        continue
    for (panel,page,mark), c in groups.items():
        n = c[0][2]
        assert len(c) == n*(n-1)//2 and all(z==n for a,b,z in c)
        s = sums[panel,page]
        s[0] += n
        for a,b,_ in c:
            for j,v in enumerate((F(a,2),F(b,2),win(a),win(b)),1):
                s[j] += v*F(n,len(c))
    for label in ("0","1","all"):
        block = [s for (z,p),s in sums.items() if label == "all" or z == label]
        n,x,y,u,v = (sum(c) for c in zip(*block))
        assert n == int(wanted["sites_"+label])
        for k,r in zip(("bench","bare","loss_margin","bench_win","bare_win"),(x,y,y-x,u,v)):
            assert float(r/n) == float(wanted[k+"_"+label])
        if label == "all":
            print(wanted["name"], n, "bare and bench margins", y/n,x/n,"win rates",v/n,u/n)
    rng = np.random.default_rng(537900+len(sums))
    swaps = rng.integers(2,size=(9999,len(sums)))*2-1
    for k in ("p_bare","p_loss"):
        vals = [s[2] if k=="p_bare" else s[2]-s[1] for _,s in sorted(sums.items())]
        den = lcm(*(r.denominator for r in vals))
        ints = [int(v*den) for v in vals]
        assert sum(map(abs,ints)) < 2**62
        draws = sum(x*sg for x,sg in zip(ints,swaps.T))
        n = sum(draws >= sum(ints))
        assert (n+1)/10000 == float(wanted[k])
        print(k,n,"of 9999 at least as large")
