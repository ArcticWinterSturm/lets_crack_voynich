"""Descriptive cross-check after both m-free tests, without splitting at m."""
from collections import Counter
from pathlib import Path
import sys
import numpy as np
from matrix import table,code
from reference import panels
from layers import wheel,devices,suffix
from compare import SHORT

root = Path(sys.argv[1])
t = table(root,"drawn")[:,SHORT]
lib = wheel(root,devices()[0])
z,lost = Counter(),Counter()
total = endpoints = 0
affected = set()
for key,h,p in sum(panels().values(),[]):
    x = "".join(p)
    endpoints += len(x)
    if "m" not in x:
        continue
    for j in range(len(x)-3):
        v = x[j:j+4]
        if "m" not in v:
            continue
        q = t[code(v)]
        total += 1
        if q.min()!=q.max():
            z[v,tuple(map(int,q))] += 1
    a = suffix(lib,x)
    for j in np.flatnonzero(a.min(0)!=a.max(0)):
        affected.add(key)
        k = int(a[:,j].min())
        lost[tuple(int(v==a[:,j].max()) for v in a[:,j])] += 1
        if not j or a[:,j-1].min()>=k:
            print(key,j,x[j-k:j+1],*a[:,j])
print("four-character windows with m",total,"disagreements",sorted(z.items()))
print("all endpoints",endpoints,"affected stretches",sorted(affected))
print("endpoint disagreements by longest settings",sorted(lost.items()))
