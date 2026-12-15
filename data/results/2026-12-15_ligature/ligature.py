"""Possible input differences at gallows on complete paths."""
from collections import Counter,defaultdict
import csv
from functools import lru_cache
from pathlib import Path
import random
import re
import sys
from bounds import accepts
from join import shifted
from panel import panel, LOCUS
from source_runs import groups

RULES = ("X","Xe","eX","eXe")
PAIRS = ((13,32),(15,52))
MARK = re.compile("c([ktpf])h")
ALL = (1<<136)-1


def convert(x,rule):
    # Uppercase distinguishes the observed bench from ordinary gallows.
    return MARK.sub(lambda m:rule.replace("X",m[1].upper()),x)


def sites(x):
    return [i for i,c in enumerate(x) if c.lower() in "ktpf"]


def corpus():
    path = Path(__file__).parent.parent/"2026-12-14_intersection"/"blockers.tsv"
    with path.open() as f:
        forms = [r["text"] for r in csv.DictReader(f,delimiter="\t")]
    words = dict(groups())
    regular = set()
    for raw in Path("ZL3b-n.txt").read_text().splitlines():
        p = LOCUS.match(raw)
        if p and p[4]=="P":
            regular.add(p[1]+"."+p[2])
    for key,folio,hand,x,mixed in panel():
        parts = words[key]
        assert len(list(MARK.finditer(x)))==sum(len(list(MARK.finditer(w))) for w in parts)
        inside = {m.start()+d for m in MARK.finditer(x) for d in (0,1)}
        flags = set()
        for w in forms:
            for m in re.finditer("(?="+w+")",x):
                if len(w)==2 and m.start() in inside:
                    flags.add("B")
                elif w in ("ain","iii"):
                    flags.add("I")
                else:
                    flags.add("O")
        yield key,hand,key.rsplit(".",1)[0] in regular,parts,mixed,"".join(sorted(flags))


class Paths:
    def __init__(self,a,b):
        self.edges = defaultdict(lambda:defaultdict(list))
        self.left = defaultdict(int)
        self.right = defaultdict(int)
        self.whole = defaultdict(dict)
        for s,row in shifted(a,b).items():
            for _,t,d,w,_ in row:
                f = self.whole[w]
                f[s] = f.get(s,0)|(1<<t)
                for j in range(len(w)):
                    self.left[w[j:]] |= 1<<t
                    self.right[w[:j+1]] |= 1<<s
                    if w[j] in "ktpf":
                        self.edges[w[j]][w[:j],w[j+1:]].append((1<<s,1<<t,1<<(d%17)))
        self.limit = max(map(len,self.whole))

    @lru_cache(maxsize=32768)
    def advance(self,active,w):
        out = 0
        for s,z in self.whole[w].items():
            if (active>>s)&1:
                out |= z
        return out

    @lru_cache(maxsize=32768)
    def reverse(self,active,w):
        out = 0
        for s,z in self.whole[w].items():
            if active&z:
                out |= 1<<s
        return out

    def flanks(self,x):
        n = len(x)
        f,b = [ALL]+[0]*n,[0]*n+[ALL]
        for j in range(1,n+1):
            f[j] = self.left.get(x[:j],0)
            for i in range(max(1,j-self.limit),j):
                w = x[i:j]
                if f[i] and w in self.whole:
                    f[j] |= self.advance(f[i],w)
        for i in reversed(range(n)):
            b[i] = self.right.get(x[i:],0)
            for j in range(i+1,min(n,i+self.limit+1)):
                w = x[i:j]
                if b[j] and w in self.whole:
                    b[i] |= self.reverse(b[j],w)
        return f,b

    def crossing(self,left,c,right):
        for (u,v),rows in self.edges[c].items():
            if not (u.endswith(left) or left.endswith(u)):
                continue
            if not (v.startswith(right) or right.startswith(v)):
                continue
            yield len(u),len(v),rows

    def masks(self,text):
        x = text.lower()
        f,b = self.flanks(x)
        masks = []
        for i in sites(text):
            val = 0
            for l,r,rows in self.crossing(x[max(0,i-self.limit):i],x[i],x[i+1:i+self.limit+1]):
                a,z = f[max(i-l,0)],b[min(i+1+r,len(x))]
                if a and z:
                    for s,t,d in rows:
                        if a&s and z&t:
                            val |= d
            masks.append(val)
        assert not masks or len(set(map(bool,masks)))==1
        return masks

    def admits(self,text):
        x = text.lower()
        if len(x)<=self.limit and any(x in w for w in self.whole):
            return True
        f,b = self.flanks(x)
        return any(f[i]&b[i] for i in range(1,len(x)))


def selection():
    rows = list(corpus())
    z = Counter(r[-1] for r in rows)
    assert (z["B"],z["BI"],z[""])==(417,252,746),z
    return rows


if __name__=="__main__":
    rows = selection()
    print(Counter(r[-1] for r in rows))
    for offsets in PAIRS:
        rd = Paths(*offsets)
        print(offsets,"edges",[(c,len(rd.edges[c])) for c in "ktpf"])
