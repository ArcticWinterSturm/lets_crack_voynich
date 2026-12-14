"""Can the unused outer tail restore ir at the place where it is drawn?"""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import re
import sys

from bounds import blockers, trans
from join import shifted
from panel import panel
from plain import Discs, cut, rings

R = next(rings())
POS = 29
assert R[1][POS] == ("d","aiir")
hit = Discs.drawn().standing(0, "drawn").on_spoke(POS)[1]
assert [a.text for a in cut.ring_atoms(1,cut.UNIT)[hit.item]] == ["d","aiir"]


def extra(heads, position, offsets):
    for s in range(136):
        gap,last = divmod(s,2)
        d = (position+offsets[last])%68
        p = (last*gap+d)%68
        for k in (0,1):
            slot = (p-k*gap)%68
            tail = R[3+k][slot][1]
            if "@" in tail:
                continue
            if not last and k and slot==11:
                tail += "e"
            t = 2*(p if k else (gap-p)%68)+k
            for h in heads:
                yield s,t,h+tail


class Table:
    def __init__(self, arcs):
        self.left = defaultdict(int)
        self.right = defaultdict(int)
        self.edges = defaultdict(lambda:defaultdict(int))
        for s,t,w in arcs:
            self.edges[w][s] |= 1<<t
        for w,row in self.edges.items():
            for i in range(len(w)):
                for s,t in row.items():
                    self.left[w[i:]] |= t
                    self.right[w[:i+1]] |= 1<<s
        self.step = lru_cache(maxsize=16384)(self.advance)

    def advance(self, w, active):
        bits = 0
        for s,t in self.edges[w].items():
            if active & (1<<s):
                bits |= t
        return bits


def compile_text(x, vocabulary):
    width = max(map(len,vocabulary))
    assert len(x)>width
    left = {w[i:] for w in vocabulary for i in range(len(w))}
    right = {w[:i+1] for w in vocabulary for i in range(len(w))}
    return [[(j,x[i:j]) for j in range(i+1,min(len(x),i+width)+1)
             if x[i:j] in (left if not i else right if j==len(x) else vocabulary)]
            for i in range(len(x))]


def accepts(spans, tables):
    n = len(spans)
    active = [0]*n
    for i,options in enumerate(spans):
        if i and not active[i]:
            continue
        for j,w in options:
            for table in tables:
                if not i:
                    active[j] |= table.left.get(w,0)
                elif j==n:
                    if active[i] & table.right.get(w,0):
                        return True
                elif w in table.edges:
                    active[j] |= table.step(w,active[i])
    return False


def main(work):
    rows = [r for r in panel() if {w for i,j,w in blockers(r[3])}=={"ir"}]
    n = len(rows)
    assert n == 161
    print("spoke",POS,"item",hit.item,"split",R[1][POS],"runs",n)
    print("ir endings",sorted(Counter(m[0] for r in rows for m in re.finditer("i+r",r[3])).items()))
    x = [r[k] for k in (3,4) for r in rows]
    configs = {tag+style:tuple(prefix+"a"+"i"*v+"r" for v in ns)
               for tag,prefix in (("tail",""),("whole","d"))
               for style,ns in (("_literal",(2,)),("_variable",(1,2,3)))}
    # With a free offset, a fixed added reading can accompany every inner slot.
    # Enumerating positions at one pair visits every (state,advance) combination.
    words = {tag: set(trans)|{w for i in range(68) for _,_,w in extra(h,i,(13,32))}
             for tag,h in configs.items()}
    vocabulary = set.union(*words.values())
    spans = [compile_text(y,vocabulary) for y in x]
    ceilings = {}
    detail = {}
    for tag,v in words.items():
        table = Table((0,0,w) for w in v)
        ceilings[tag] = [accepts(y,[table]) for y in spans]
        print(tag, "dictionary",sum(ceilings[tag][:n]),sum(ceilings[tag][n:]))
    with (work/"positions.tsv").open("w") as out:
        print("a","b","rule","position","original","shuffle","excess",sep="\t",file=out)
        for offsets in ((13,32),(15,52)):
            a,b = offsets
            base = Table((s,t,w) for row in shifted(a,b).values() for s,t,d,w,_ in row)
            assert not any(accepts(y,[base]) for y in spans)
            for tag,h in configs.items():
                scores = []
                for i in range(68):
                    add = Table(extra(h,i,offsets))
                    flags = [accepts(y,[base,add]) for y in spans]
                    assert all(not ok or limit for ok,limit in zip(flags,ceilings[tag]))
                    u,v = sum(flags[:n]),sum(flags[n:])
                    scores.append((u,v,u-v))
                    print(a,b,tag,i,u,v,u-v,sep="\t",file=out)
                    if i == POS:
                        detail[f"{a}_{b}_{tag}"] = flags[:n]
                    add.step.cache_clear()
                real,control,diff = zip(*scores)
                print(offsets,tag,"at29",scores[POS],"range",min(real),max(real),
                      "at least observed",sum(j>=real[POS] for j in real),
                      "excess at least observed",sum(j>=diff[POS] for j in diff))
            base.step.cache_clear()
    with (work/"examples.tsv").open("w") as out:
        print("name","endings",*ceilings,*detail,sep="\t",file=out)
        for j,r in enumerate(rows):
            print(r[0],",".join(re.findall("i+r",r[3])),
                  *(int(arr[j]) for arr in [*ceilings.values(),*detail.values()]),sep="\t",file=out)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
