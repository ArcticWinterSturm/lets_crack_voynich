"""Recompute exact failing thresholds independently, by inner-slot expansion."""
from collections import defaultdict
import csv
from functools import lru_cache
from pathlib import Path
import random
import re
import sys
import numpy as np
from compare import SHORT
from layers import wheel,suffix,devices
from reference import panels


def recognizer(r,b):
    left,right = defaultdict(int),defaultdict(int)
    whole = defaultdict(lambda:defaultdict(int))
    within = set()
    heads = {w for w,_ in r[1]}
    for s in range(136):
        g,last = divmod(s,2)
        for k in (0,1):
            for j,pair in enumerate(r[3+k]):
                d = (j+(k-last)*g)%68
                t = 2*((g+j*(2*k-1))%68)+k
                for h in [r[1][(d-b)%68][0]] if last else heads:
                    w = h+pair[bool(h)]
                    if last==0 and k and j==11 and h:
                        w += "e"
                    if w and "@" not in w:
                        whole[w][s] |= 1<<t
    limit = max(map(len,whole))
    for w,row in whole.items():
        src = sum(1<<s for s in row)
        dst = 0
        for t in row.values():
            dst |= t
        for i in range(len(w)):
            left[w[i:]] |= dst
            right[w[:i+1]] |= src
            within.update(w[i:j] for j in range(i+1,len(w)+1))
    @lru_cache(maxsize=16384)
    def advance(w,z):
        a = 0
        for s,t in whole[w].items():
            if z>>s&1:
                a |= t
        return a
    @lru_cache(maxsize=65536)
    def accepts(x):
        if not x or x in within:
            return True
        f = [0]*len(x)
        for i in range(1,len(x)):
            f[i] = left.get(x[:i],0)
            for j in range(max(1,i-limit),i):
                if f[j] and x[j:i] in whole:
                    f[i] |= advance(x[j:i],f[j])
            if f[i]&right.get(x[i:],0):
                return True
        return False
    return accepts


if __name__=="__main__":
    root = Path(sys.argv[1])
    keys = {k:"".join(p) for k,h,p in sum(panels().values(),[])}
    with (root/"losses.tsv").open() as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    for name,r in zip(("drawn","deal"),devices()):
        tests = {}
        for v in rows:
            if v["table"]==name:
                x = keys[v["key"]][:int(v["index"])+1].split("m")[-1]
                tests[x] = [int(v[str(b)]) for b in SHORT]
        print(name,"distinct disputed prefixes",len(tests))
        lib = wheel(root,r)
        for key in random.Random(152630).sample(sorted(keys),100):
            for piece in keys[key].split("m"):
                if not piece:
                    continue
                a = suffix(lib,piece)
                for i in range(len(piece)):
                    tests[piece[:i+1]] = a[:,i]
        for j,b in enumerate(SHORT):
            accepts = recognizer(r,b)
            for x,lengths in tests.items():
                n = lengths[j]
                assert accepts(x[len(x)-n:]) and (n==len(x) or not accepts(x[-n-1:])),(name,b,x,n)
        print(name,"prefixes verified at all four settings",len(tests),flush=True)
