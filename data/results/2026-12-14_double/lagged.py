"""Move the optional half-turn trigger one letter later at the sole count fit."""
from collections import defaultdict
from functools import lru_cache
import sys
from pathlib import Path
from excerpts import search, transitions
from alternate import change
from join import corpora, shifted
from double_reader import Y, D


def compare(g,form,seq):
    target=form*2
    n=len(form)
    edges=transitions(g,form)

    @lru_cache(None)
    def step(active,d,turn):
        new=set()
        found=set()
        for state,i,offset in active:
            tag=0 if i==n else offset+1 if offset>=0 else -1
            rest=target[i:]
            for s in (state,(state+68)%136) if turn else (state,):
                for t,w in edges[s,d,i%n]:
                    if w.startswith(rest):
                        found.add(tag)
                    elif rest.startswith(w):
                        new.add((t,i+len(w),tag))
                        if turn:
                            new.add(((t+68)%136,i+len(w),tag))
        return frozenset(new),tuple(found)

    start=frozenset((s,0,-1) for s in g)
    free=frozenset().union(*(step(start,d,d==0)[0] for d in range(17)))
    delta=bytes((b-a)%17 for a,b in zip(seq,seq[1:]))
    normal=bytes(d==0 for d in delta)
    # Rotate the trigger mask over real differences only. Letters, differences
    # and the book itself do not wrap. Keep the same first-input relaxation.
    lagged=normal[-1:]+normal[:-1]
    assert sum(normal)==sum(lagged)
    print(form,"trigger counts normal lagged overlap",sum(normal),sum(lagged),
          sum(x&y for x,y in zip(normal,lagged)))

    def collect(mask):
        result=set()
        for i in range(len(seq)):
            active=free if i==0 else step(start,delta[i-1],mask[i-1])[0]
            j=i+1
            while active and j<len(seq):
                active,hits=step(active,delta[j-1],mask[j-1])
                for tag in hits:
                    assert tag>=0
                    result.add(j-tag)
                j+=1
        return result

    base=collect(normal)
    assert base==search(change(g,3),form,0,seq)[0]
    other=collect(lagged)
    print("centers normal lagged shared",len(base),len(other),len(base&other),
          "gained",len(other-base),"lost",len(base-other))
    step.cache_clear()


if __name__=="__main__":
    col=50+[b.name for b in corpora.texts("latin")].index("latin_herbarium_egerton747")
    seq=[ord(c)-65 for c in (Path(sys.argv[1])/"controls").read_text().splitlines()[340+col]]
    print("latin_herbarium_egerton747 alternate order offsets 4 34, letters",len(seq))
    g=shifted(4,34)
    for form in (Y,D):
        compare(g,form,seq)
