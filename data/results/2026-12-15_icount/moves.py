"""Mask every i count before constructing local compatible paths."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import re
import sys
import numpy as np

from join import shifted
from panel import assignments
from plain import rings
from source_runs import groups

SOURCES = ((3,2),(3,3),(3,31),(3,32),(3,59),(3,60),(3,62),(4,6),(4,7))
WIDTHS = (9,4,2,17,4,17)
COLS = np.cumsum((0,)+WIDTHS)


def sites():
    hands = assignments()
    for name, parts in groups():
        raw = "".join(parts)
        masked = re.sub("ai+n","aiin",raw)
        folio = int(re.match(r"f(\d+)",name)[1])
        hand = hands.get(name.rsplit(".",1)[0],"?")
        cuts = set(np.cumsum(list(map(len,parts))))
        targets = list(re.finditer("ai+n",raw))
        centers = list(re.finditer("aiin",masked))
        assert len(targets)==len(centers)
        for t,m in zip(targets,centers):
            left = masked[max(0,m.start()-8):m.start()]
            right = masked[m.end():m.end()+8]
            inside = not any(z in cuts for z in range(t.start()+1,t.end()))
            yield (f"{name}@{t.start()}",folio,hand,left,right,len(t[0])-2,int(inside))


def features(s,t,d,head,sources):
    g,last = divmod(s,2)
    k = t%2
    slot = (d+(last-k)*g)%68
    return (sources.index((3+k,slot)),2*last+k,int(bool(head)),d%17,d//17,g%17)


class Reader:
    def __init__(self,a,b,control=None):
        if control is None:
            r,table,sources = next(rings()),shifted(a,b),SOURCES
        else:
            assert (a,b)==(13,32)
            r,table,sources = control
        left = defaultdict(list)
        whole = defaultdict(list)
        self.start = defaultdict(lambda:np.zeros(136))
        self.end = defaultdict(lambda:np.zeros(136))
        for s,row in table.items():
            counts = Counter(e[2]%17 for e in row)
            assert len(counts)==17
            for _,t,d,w,_ in row:
                assert len(w)<10 and ("i" not in w or (w.endswith("aiin") and w.count("i")==2))
                mass = 1/(17*counts[d%17])
                head = r[1][(d-(a,b)[s%2])%68][0]
                z = features(s,t,d,head,sources) if "i" in w else ()
                whole[w].append((s,t,mass,z))
                p = mass/(136*len(w))
                for i in range(len(w)):
                    self.start[w[i:]][t] += p
                    self.end[w[:i+1]][s] += mass
                    if z:
                        left[w[i:]].append((s,t,p,z))
        def pack(row):
            s,t,m,z = zip(*row)
            return np.array(s),np.array(t),np.array(m),np.array(z).T
        self.whole = {w:pack(v) for w,v in whole.items()}
        self.left = {w:pack(v) for w,v in left.items()}

    @lru_cache(maxsize=16384)
    def forward(self,x):
        # End a complete emission exactly at the right boundary of x.
        f = np.zeros(136)
        if x in self.start:
            f += self.start[x]
        for j in range(1,len(x)):
            arc = self.whole.get(x[j:])
            if arc is not None:
                s,t,m,_ = arc
                f += np.bincount(t,weights=m*self.forward(x[:j])[s],minlength=136)
        return f

    @lru_cache(maxsize=16384)
    def backward(self,x):
        if not x:
            return np.ones(136)
        b = np.zeros(136)
        if x in self.end:
            b += self.end[x]
        for j in range(1,len(x)):
            arc = self.whole.get(x[:j])
            if arc is not None:
                s,t,m,_ = arc
                b += np.bincount(s,weights=m*self.backward(x[j:])[t],minlength=136)
        return b

    def posterior(self,left,right):
        # Every i occurs in a terminal aiin. The raw target cannot straddle
        # two moves. Its left portion can be clipped only on the first move.
        end = self.backward(right)
        out = np.zeros(COLS[-1])
        for j in range(len(left)+1):
            arc = (self.whole if j else self.left).get(left[j:]+"aiin")
            if arc is None:
                continue
            s,t,m,z = arc
            weights = m*end[t]
            if j:
                weights *= self.forward(left[:j])[s]
            for i,width in enumerate(WIDTHS):
                out[COLS[i]:COLS[i+1]] += np.bincount(z[i],weights=weights,minlength=width)
        mass = out[:9].sum()
        if mass:
            out /= mass
            assert np.allclose(np.add.reduceat(out,COLS[:-1]),1)
        return out


if __name__=="__main__":
    work = Path(sys.argv[1])
    rows = list(sites())
    assert len(set(r[0] for r in rows)) == len(rows)
    print("all sites",len(rows),"length counts",sorted(Counter(r[5] for r in rows).items()))
    retained = [r for r in rows if r[5]<=2 and len(r[3])+len(r[4])>=6]
    print("eligible",len(retained),"across joins",sum(1-r[6] for r in retained))
    for a,b in [(13,32),(15,52)]:
        rd = Reader(a,b)
        table = np.array([rd.posterior(r[3],r[4]) for r in retained])
        ok = table.any(1)
        print(a,b,"admitted",ok.sum(),"blocked",(~ok).sum(),"unique source",
              ((table[:,:9]>0).sum(1)==1).sum())
        np.save(work/f"m{a}.npy",table)
