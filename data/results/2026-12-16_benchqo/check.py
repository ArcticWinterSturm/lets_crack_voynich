"""Recompute the original decomposition, primary margin and tail from saved words."""
from collections import Counter
import csv
from fractions import Fraction
from math import sqrt
from pathlib import Path
import sys
import numpy as np


def read(name):
    with (Path(sys.argv[1])/name).open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def end(w):
    return w[-1] if w[-1] in "ynrl" else "other"


def qo(r,arm):
    return int(r[arm+"_next"][:2]=="qo")


raw = [r for r in read("pairs.tsv") if r["name"]=="raw"]
primary = [r for r in read("pairs.tsv") if r["name"]=="primary"]
assert len(raw)==309
score = read("scores.tsv")[0]
assert len(primary)==int(score["pairs"])
excess = sum(qo(r,"bench")-qo(r,"bare") for r in raw)
effects = Fraction(0)
for cls in ("y","n","r","l","other"):
    b,a = [[qo(r,t) for r in raw if end(r[t])==cls] for t in ("bench","bare")]
    effects += Fraction((len(b)-len(a))*sum(b+a),len(b+a))
    print(cls,len(b),len(a),sum(b),sum(a))
assert abs(float(effects)-sum(float(r["contribution"]) for r in read("composition.tsv")))<1e-10
print("raw excess",excess,"pooled ending component",float(effects),"share",float(effects/excess))
sums, n = Counter(), Counter()
for r in primary:
    assert end(r["bare"])==end(r["bench"])
    assert r["bench_mark"][1] == r["bare_mark"]
    assert r["bench_loc"].split(".")[1]!=r["bare_loc"].split(".")[1]
    sums[r["page"]] += qo(r,"bench")-qo(r,"bare")
    n[r["page"]] += 1
g = len(n)
d = Fraction(sum(sums.values()),len(primary))
se = sqrt(sum((sums[p]-d*n[p])**2 for p in n)*Fraction(g,g-1))/len(primary)
assert abs(se-float(score["se"]))<1e-12
rng = np.random.default_rng(542000+g)
draws = rng.integers(2,size=(9999,g))*2-1
wins = sum(sum(int(a)*sums[p] for a,p in zip(flip,sorted(n)))>=sum(sums.values()) for flip in draws)
assert float(score["p"])==(1+wins)/10000
print("primary",d,"flip exceedances",wins,"of 9999 upper",float(d)+1.645*se)
for delta in ("0","0.15"):
    ps = [r for r in read("calibration.tsv") if r["delta"]==delta]
    assert len(ps)==64
    print("extra",delta,"hits",sum(int(r["hit"]) for r in ps))
