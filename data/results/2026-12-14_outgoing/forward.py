"""Independent forward test of both long repeats, including absolute witnesses."""

from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

from plain import rings, corpora, latin17
from repair import differences
from route import read_book

SLOTS=next(rings())


def emit(p3,p4,last,d,k):
    prev = (p3,p4)[last]
    p = (prev+d)%68
    h = SLOTS[1][(p-prev-(13,32)[last])%68][0]
    j = (p-(p3,p4)[k])%68
    v = SLOTS[3+k][j][bool(h)]
    if last==0 and k==1 and j==11 and h:
        v *= 2
    return ((p3,p,1) if k else (p,p4,0)),h+v


def machine():
    g = defaultdict(list)
    for s in range(136):
        gap,last = divmod(s,2)
        for d in range(68):
            for k in (0,1):
                (a,b,j),w = emit(23,(23+gap)%68,last,d,k)
                if w and "@" not in w:
                    g[s,d%17].append((2*((b-a)%68)+j,w,d,k))
    return g


def search(g,x):
    initial = frozenset((s,0,-1) for s in range(136))
    # q starts a move, so a first match always begins at its left edge.
    @lru_cache(None)
    def step(state,r):
        out=set()
        found=set()
        for s,i,q in state:
            rest=x[i:]
            for t,w,d,k in g[s,r]:
                if not (rest.startswith(w) or w.startswith(rest)):
                    continue
                tag = 0 if i*2==len(x) else (q+1 if q>=0 else -1)
                if len(w)>=len(rest):
                    assert tag>=0
                    found.add(tag)
                else:
                    out.add((t,i+len(w),tag))
        return frozenset(out), tuple(found)
    def match(diffs):
        solutions = {}
        for i in range(len(diffs)):
            for first in (range(17) if not i else (diffs[i],)):
                st,hits=step(initial,first)
                assert not hits
                j=i+1
                while st and j<len(diffs):
                    st,hits=step(st,diffs[j])
                    for tag in hits:
                        solutions.setdefault(j-tag,(i,j,first))
                    j+=1
        return solutions
    return match


def witness(g,x,seq,start,end,q,first):
    def follow(s,i,z):
        if not z:
            if i==end+1:
                return []
            return None
        if i>end or (i==q)!=(len(z)*2==len(x)):
            return None
        r = first if i==start else (seq[i]-seq[i-1])%17
        for t,w,d,k in g[s,r]:
            if z.startswith(w) or w.startswith(z):
                rest=follow(t,i+1,z[len(w):])
                if rest is not None:
                    return [(d,k,w)]+rest
        return None
    for s in range(136):
        route=follow(s,start,x)
        if route:
            gap,last=divmod(s,2)
            prev=(seq[start]-first)%17
            pos=((prev-last*gap)%68,(prev+(1-last)*gap)%68,last)
            print("start state",s,"absolute",pos,"steps",route)
            for i,(d,k,w) in enumerate(route,start):
                pos,v=emit(*pos,d,k)
                assert w==v and pos[k]%17==seq[i]
            return
    raise AssertionError("no witness")


def main():
    g=machine()
    plants={"qokeey":[16,7,0,11,11,7],"qokeedy":[16,7,5,16,5]}
    tests={x:search(g,x*2) for x in plants}
    for x,d in plants.items():
        data=[0]
        for j in d:
            data.append((data[-1]+j)%17)
        sol=tests[x](bytes([0]+d))
        print("plant",x,"deltas",d,"results",sol)
        assert sol
        q,(i,j,f)=next(iter(sol.items()))
        witness(g,x*2,data,i,j,q,f)
    observed={x:0 for x in plants}
    for book in corpora.texts("latin"):
        raw=read_book(book.name)
        delta=differences([0]+raw)
        for x,test in tests.items():
            sol=test(delta)
            observed[x]+=len(sol)
            for q,(i,j,f) in sorted(sol.items()):
                word="".join(latin17.LETTERS17[a] for a in raw[i:j+1])
                print("book",book.name,x,"input indices",i,q,j,"fragment",word)
                witness(g,x*2,raw,i,j,q,f)
    print("totals",observed)


if __name__=="__main__":
    main()
