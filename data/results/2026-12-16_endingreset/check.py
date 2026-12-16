"""Recompute the strict margins from raw layout words and archived line assignments."""
import csv
from collections import defaultdict
from fractions import Fraction as F
import re
from pathlib import Path
import sys
import numpy as np


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def signs(w):
    return re.findall(r"c[ktpf]h|[cs]h|.", w)


def ending(w, options):
    z = signs(w)[-1]
    return z if len(z)==1 and z in options else "other"


root = Path(sys.argv[1])
raw = {(r["page"],r["line"]):r for r in read(Path("results/2026-12-15_g9control/eva.tsv"))}
windows = {}
cells = defaultdict(list)
for row in read(root/"choices.tsv"):
    for pair in ("xy","ab"):
        keys = []
        for side in pair:
            loc = row[side]
            page,line,i = loc.split(".")
            r = raw[page,line]
            words = r["real"].split()
            j = int(i)-1
            g = [c for c in signs(words[j]) if re.fullmatch("c[ktpf]h|[ktpf]",c)]
            assert g == [row["mark"] if side in "xa" else row["mark"][1]]
            keys.append((page,r["odd"],r["start"],r["end"],2*j<len(words),len(signs(words[j])),
                         ending(words[j],"ynrl"),ending(words[j-1],"yn")))
            cuts = [0,len(words)]+[int(x)+1 for x in r["breaks"].split(",") if x!="-"]
            left = sum((signs(w) for w in words[max(x for x in cuts if x<=j):j]),[])[-7:-1]
            right = sum((signs(w) for w in words[j+1:min(x for x in cuts if x>j)]),[])[1:7]
            assert len(left)==len(right)==6
            windows[side] = left,right
        assert keys[0]==keys[1]
    def agreement(a,b):
        return sum(x==y for x in windows[a][0] for y in windows[b][1])
    def delta(a,b):
        return agreement(a,a)+agreement(b,b)-agreement(a,b)-agreement(b,a)
    x,y = delta("x","a"),delta("y","b")
    assert (x,y)==(int(row["bench2"]),int(row["bare2"]))
    cells[row["panel"],row["page"],row["mark"]].append((x,y,int(row["size"])))

scores = read(root/"scores.tsv")
real = scores[0]
values = defaultdict(lambda: [F(0)]*4)
n = 0
for (panel,page,mark), group in cells.items():
    m = group[0][-1]
    n += m
    assert len(group)==m*(m-1)//2
    for a,b,k in group:
        assert k==m
        for i,v in enumerate((a,b,1+(a>0)-(a<0),1+(b>0)-(b<0))):
            values[panel,page][i] += F(v,k-1)
for j,col in enumerate(("bench","bare","bench_win","bare_win")):
    f = sum(v[j] for v in values.values())/n
    assert float(f)==float(real[col+"_all"])
    print(col,f)
swaps = 2*np.random.default_rng(537900+len(values)).integers(2,size=(9999,len(values)))-1
for col in ("p_bare","p_loss"):
    v = [v[1] if col=="p_bare" else v[1]-v[0] for _,v in sorted(values.items())]
    scores = [int(x*120) for x in v]
    assert all(F(z,120)==x for x,z in zip(v,scores))
    wins = int(sum((swaps @ scores)>=sum(scores)))
    assert (1+wins)/10000==float(real[col])
    print(col,wins,"of 9999 at least as large")
