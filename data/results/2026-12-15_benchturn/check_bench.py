"""Recompute the flank sums by scalar iteration and vary the window at forced sites."""
from collections import Counter, defaultdict
from pathlib import Path
import random
import re
import sys
import numpy as np
from join import shifted
from benchturn import LETTERS, groups, prepare


def make():
    full,left,right = (defaultdict(list) for _ in range(3))
    for s,row in shifted(13,32).items():
        counts = Counter(d%17 for _,_,d,_,_ in row)
        for _,t,d,w,_ in row:
            q = 1/(17*counts[d%17])
            full[w].append((s,t,q))
            for z in range(len(w)):
                left[w[z:]].append((s,t,q/(136*len(w))))
                right[w[:z+1]].append((s,t,q))
    return full,left,right


def manual(l,r,index):
    full,left,right = index
    f = [[0.]*136 for _ in range(len(l)+1)]
    b = [[0.]*136 for _ in range(len(r)+1)]
    f[0] = [1.]*136
    b[-1] = [1.]*136
    for j in range(1,len(l)+1):
        for i in range(j):
            for s,t,w in (left if i==0 else full).get(l[i:j],()):
                f[j][t] += f[i][s]*w
    for i in reversed(range(len(r))):
        for j in range(i+1,len(r)+1):
            for s,t,w in (right if j==len(r) else full).get(r[i:j],()):
                b[i][s] += b[j][t]*w
    z = np.zeros(4)
    for s in range(136):
        gap,last = divmod(s,2)
        for q in range(4):
            t = ((gap+q*17)%68)*2+last
            z[q] += f[-1][s]*b[0][t]
    return z/z.sum() if z.sum() else z


if __name__=="__main__":
    rows = list(prepare())
    raw = dict(groups())
    m = np.load(Path(sys.argv[1])/"bench.npz")["drawn"]
    assert len(rows)==len(m)
    expected = Counter((c,len(v)==3) for group in raw.values() for word in group
                       for v in re.findall("c[ktpf]h|[ktpf]",word) for c in [v[len(v)//2]])
    assert expected==Counter((LETTERS[r[3]],bool(r[4])) for r in rows)
    print("verified gallows",len(rows),"bench forms",sum(r[4] for r in rows))
    index = make()
    forced = np.flatnonzero((m>0).sum(1)==1)
    rng = random.Random(151524)
    sample = set(forced)
    for flag in (0,1):
        sample.update(rng.sample([j for j,r in enumerate(rows) if r[4]==flag and min(map(len,r[6]))>=2],50))
    for j in sample:
        assert np.allclose(manual(*rows[j][6],index),m[j],rtol=1e-10,atol=1e-12)
    print("scalar matches",len(sample),"including all",len(forced),"unique commands")
    for j in forced:
        name,_,_,k,bench,_,(l,r),_ = rows[j]
        loc,z = name.split("@")
        i,pos = map(int,z.split("."))
        words = [re.sub("ai+n","aiin",re.sub(r"c([ktpf])h",r"\1",p)) for p in raw[loc]]
        x = "".join(words)
        at = sum(map(len,words[:i]))+pos
        assert x[at]==LETTERS[k]
        source = x[:at],x[at+1:]
        widths = (4,6,8,10,12,len(x))
        choices = ["".join(str(q) for q in np.flatnonzero(manual(source[0][-w:],source[1][:w],index))) or "-"
                   for w in widths]
        print(name,"bench" if bench else "bare",raw[loc][i],l,"_",r,"choices 4 6 8 10 12 full",*choices)
