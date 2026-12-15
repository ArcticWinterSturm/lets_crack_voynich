"""Scalar forward and backward sums over all explicitly clipped placements."""
from collections import Counter
from pathlib import Path
import random
import re
import sys
import numpy as np
from join import shifted
from plain import rings
from moves import COLS, SOURCES, groups
from score_icount import eligible


def scalar(x,p,table,r,a,b):
    n = len(x)
    spans = [[] for _ in x]
    for s,row in table.items():
        counts = Counter(d%17 for _,_,d,_,_ in row)
        for _,t,d,w,_ in row:
            weight = 1/(counts[d%17]*17)
            for start in range(1-len(w),n):
                i,j = max(start,0),min(start+len(w),n)
                if x[i:j]==w[i-start:j-start]:
                    spans[i].append((s,t,d,j,weight if i else weight/(136*len(w))))
    f = [[0.]*136 for _ in range(n+1)]
    f[0] = [1.]*136
    for i,edges in enumerate(spans):
        for s,t,d,j,q in edges:
            f[j][t] += q*f[i][s]
    back = [[0.]*136 for _ in range(n+1)]
    back[n] = [1.]*136
    out = np.zeros(COLS[-1])
    for i in reversed(range(n)):
        for s,t,d,j,q in spans[i]:
            back[i][s] += q*back[j][t]
            if i<=p+1<j:
                gap,last = divmod(s,2)
                pos = (gap*last+d)%68
                k = t%2
                slot = (pos-k*gap)%68
                head = bool(r[1][(d-[a,b][last])%68][0])
                for col,v in zip(COLS,[SOURCES.index((3+k,slot)),last*2+k,int(head),d%17,d//17,gap%17]):
                    out[col+v] += f[i][s]*q*back[j][t]
    return out/sum(f[n]) if sum(f[n]) else out


if __name__=="__main__":
    rows = eligible()
    raw = {name:"".join(parts) for name,parts in groups()}
    for key,_,_,left,right,count,_ in rows:
        name,z = key.split("@")
        s = raw[name]
        i = int(z)
        assert s[i:i+count+2]=="a"+"i"*count+"n"
        assert re.sub("ai+n","aiin",s[:i])[-8:]==left
        assert re.sub("ai+n","aiin",s[i+count+2:])[:8]==right
    print("verified masked contexts",len(rows))
    r = next(rings())
    for a,b in [(13,32),(15,52)]:
        m = np.load(Path(sys.argv[1])/f"m{a}.npy")
        table = shifted(a,b)
        rng = random.Random(151513)
        ids = rng.sample(range(len(rows)),24)
        for col in (3,4):
            ids.extend(rng.sample([j for j,x in enumerate(rows) if not x[col]],4))
        for i in ids:
            l,h = rows[i][3:5]
            v = scalar(l+"aiin"+h,len(l),table,r,a,b)
            assert np.allclose(v,m[i],rtol=1e-10,atol=1e-12)
        print(a,b,"matched",len(ids),"vectors of",m.shape[1],"including blocked",sum(not m[j].any() for j in ids))
