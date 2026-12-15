"""Combine independent conditional upper envelopes with exact integers."""
from collections import Counter
import csv
import math
from pathlib import Path
import sys
from model import targets,PAIRS,SCALE
from reference import panels


def score(s,forms):
    all_hits = tee = 0
    for j in range(len(s)-3):
        w = s[j:j+4]
        if w in forms:
            all_hits += 1
            tee += w.endswith("tee")
    return all_hits,tee


def threshold(lengths,root,a,b,mode):
    rows = [tuple(map(int,line.split())) for line in (root/f"{a}_{b}_{mode}.bound").read_text().splitlines()]
    den = SCALE**sum(lengths.values())
    for tag,i in (("feedback",1),("notice",3)):
        exp = sum(rows[n-1][i]*k for n,k in lengths.items())
        numerator = math.prod(rows[n-1][i+1]**k for n,k in lengths.items())
        # Smallest integer h giving P(total>=h) <= 1/100.
        k = (100*numerator).bit_length()-den.bit_length()
        k += (den<<k)<100*numerator
        assert den<<(k-1)<100*numerator<=den<<k
        yield tag,exp/SCALE,k


if __name__=="__main__":
    root = Path(sys.argv[1])
    sets = panels()
    u = targets()
    rows = [(h,"".join(parts)) for r in sets.values() for _,h,parts in r]
    lengths = Counter(len(x) for h,x in rows)
    print("stretches",len(rows),"characters",sum(map(lambda z:len(z[1]),rows)))
    for hand in ("1","2","3","4","5","all"):
        s = [x for h,x in rows if hand=="all" or h==hand]
        hits = list(map(sum,zip(*(score(x,u) for x in s))))
        print("hand",hand,len(s),"windows",sum(len(x)-3 for x in s),"hits",*hits)
    assert hits[0]==855
    extra = ["".join(parts) for k,h,parts in sets["additional"]]
    print("additional",sum(len(x)-3 for x in extra),*map(sum,zip(*(score(x,u) for x in extra))))
    print("mode a b observed / feedback mean threshold / notice mean threshold")
    for mode,h in zip(("all","tee"),hits):
        for a,b in PAIRS:
            both = list(threshold(lengths,root,a,b,mode))
            print(mode,a,b,h,*(f"{v:.4f} {k}" for tag,v,k in both))
