"""Finite memory of the output suffix needed to score I519 +11 starts."""
from pathlib import Path
from functools import lru_cache
import sys
from join import shifted
from laws import devices,derive,unique

PAIRS = [(a,52) for a in (15,16,17,52,59,61)]+[(13,32)]
SCALE = 10**9


@lru_cache(maxsize=1)
def targets():
    # Table only. This calculation never reads the manuscript stretch panel.
    return frozenset(x for x,d in unique(derive(devices()[0])).items() if d==11)


class Memory:
    def __init__(self,forms):
        self.forms = forms
        self.hit = {s[:-1] for s in forms}
        assert all(w[-1]=="e" for w in forms)
        self.nodes = {x[:j] for x in self.hit for j in range(4)}
        alphabet = sorted({c for w in forms for c in w}|{"!"})
        seq = sorted(self.nodes)
        step = {(x,c):self.node(x+c) for x in seq for c in alphabet}
        tags = {x:int(x in self.hit) for x in seq}
        while True:
            states = {}
            z = {}
            for x in seq:
                key = (tags[x],tuple(tags[step[x,c]] for c in alphabet))
                z[x] = states.setdefault(key,len(states))
            if tags==z:
                break
            tags = z
        self.tags = tags
        self.rep = [next(x for x in seq if tags[x]==i) for i in range(len(states))]
        assert self.rep[0]==""
        for x in seq:
            for c in alphabet:
                assert tags[step[x,c]]==tags[step[self.rep[tags[x]],c]]

    def node(self,x):
        for j in (3,2,1):
            if x[-j:] in self.nodes:
                return x[-j:]
        return ""

    def state(self,x):
        return self.tags[self.node(x)]


def export(root,pair,mode):
    forms = targets()
    if mode=="tee":
        forms = frozenset(s for s in forms if s.endswith("tee"))
    mem = Memory(forms)
    a,b = pair
    g = shifted(a,b)
    words = sorted({e[3] for row in g.values() for e in row})
    ids = {w:j for j,w in enumerate(words)}
    assert len(forms)>0 and all(1<=len(w)<=9 for w in words)
    # By I520, any +11 hit must be a one-character e on a separate
    # move. This also applies when the last emission is right-clipped.
    name = f"{a}_{b}_{mode}"
    with (root/(name+".in")).open("w") as out:
        print(len(mem.rep),len(words),sum(map(len,g.values())),file=out)
        print(*(int(x in mem.hit) for x in mem.rep),file=out)
        for w in words:
            print(w,*(mem.state(x+w) for x in mem.rep),*(mem.state(w[j:]) for j in range(len(w))),file=out)
        for s in range(136):
            for _,t,d,w,_ in g[s]:
                print(s,t,d%17,ids[w],file=out)
    print(name,"windows",len(forms),"memory",len(mem.rep),"words",len(words))


if __name__=="__main__":
    for pair in PAIRS:
        for mode in ("all","tee"):
            export(Path(sys.argv[1]),pair,mode)
