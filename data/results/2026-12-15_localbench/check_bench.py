"""Recount raw groups, check every rotation and compare two post hoc controls."""
from collections import defaultdict
from pathlib import Path
import math
import re
import numpy as np
from localbench import panels,tail,excess,compare


def checked(q,words):
    e,t = [],[]
    for i,line in enumerate(q.lines):
        groups = words[line]
        ch,sh = [sum(a in w for w in groups) for a in ("ch","sh")]
        assert q.c[i]==ch and q.t[i]==ch+sh
        assert q.k[i]==sum(w.endswith("aiin") for w in groups)
        assert q.n[i]==sum(w.endswith(("aiin","ain")) for w in groups)
        r = [m for w in groups for m in re.findall("e+",w) if len(m)<=2]
        e.append(r.count("ee"))
        t.append(len(r))
    m = len(q.n)
    scores = q.results()
    for r in range(m//2):
        total = 0
        for i,k in enumerate(q.k):
            ref = list(range(1-i%2,m,2))
            src = [(j+2*r)%m for j in ref if abs(i-j)<=4]
            assert i not in src and i not in ref
            b = sum(q.c[ref])/max(1,sum(q.t[ref]))
            u = (sum(q.c[src])-sum(q.t[src])*b)/(sum(q.t[src])+4)
            assert abs(q.u[r,i]-u)<1e-10
            a = (sum(q.k)-k+.5)/(sum(q.n)-q.n[i]+1)
            p = 1/(1+(1-a)/a*math.exp(-u))
            total += k*math.log2(p/a)+(q.n[i]-k)*math.log2((1-p)/(1-a))
        assert abs(scores[r,0]-total)<1e-9
    return excess(np.array(e),np.array(t))


def mapped(src,dst):
    profile = src.u[0]
    j = np.arange(len(dst.n))
    k = np.rint((j//2)*(len(src.n)//2-1)/(len(dst.n)//2-1)).astype(int)
    return profile[2*k+j%2]


if __name__=="__main__":
    words = defaultdict(list)
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+\.\d+),.P.>\s+(.+)$",line)
        if p:
            words[p[1]].extend(w for w in re.split("[.,]",p[2].strip()) if re.fullmatch("[a-z]+",w))
    for hand,sets in panels()[0].items():
        rng = np.random.default_rng(151900+int(hand))
        controls = np.zeros(10000)
        matrix = []
        for q in sets:
            u = checked(q,words)
            g = compare(q.k[None,:],q.n,u)[0][0]
            controls += g[np.r_[0,rng.integers(len(g),size=9999)]]
            profiles = np.stack([mapped(p,q) for p in sets])
            matrix.append(compare(q.k[None,:],q.n,profiles)[0][0])
        m = np.arange(len(sets))
        idx = rng.permuted(np.broadcast_to(m,(9999,len(m))),axis=1)
        pages = np.array(matrix)[m,np.vstack([m,idx])].sum(1)
        assert abs(pages[0]-sum(q.results()[0,0] for q in sets))<1e-9
        print("hand",hand,"checked lines",sum(len(q.n) for q in sets),"all rotations")
        for label,s in (("e",controls),("source pages",pages)):
            v = s/sum(q.n.sum() for q in sets)
            print(label,"observed %+.7f null %+.7f upper %.4f"%(v[0],v[1:].mean(),tail(v[1:],v[0])))
