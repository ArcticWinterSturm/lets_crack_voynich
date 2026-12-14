"""Check the C++ state supports by recursive search on absolute-pointer moves."""
from collections import Counter, defaultdict
from functools import lru_cache
import sys

from forward import emit, machine
from inputs import G, stretches, order, plants, read_atlas

FIRST=defaultdict(list)
NEXT=defaultdict(list)
edges=set()
for (s,_),row in machine().items():
    for t,w,d,k in row:
        edge=(s,t,d,w)
        edges.add(edge)
        NEXT[s,w[0]].append(edge)
        for j,c in enumerate(w):
            FIRST[c].append((edge,w[j:]))
assert edges=={e[:4] for row in G.values() for e in row}


def solve(x):
    live=[set() for _ in x]
    skipped=set()

    def take(i,e,w):
        j=i+len(w)
        if j>len(x):
            if not w.startswith(x[i:]):
                return False
        elif not x.startswith(w,i) or (j<len(x) and not suffix(j,e[1])):
            return False
        live[i].add(e)
        skipped.update(range(i+1,min(j,len(x))))
        return True

    @lru_cache(None)
    def suffix(i,s):
        good=False
        for e in NEXT[s,x[i]]:
            good |= take(i,e,e[3])
        return good

    for e,w in FIRST[x[0]]:
        take(0,e,w)
    suffix.cache_clear()
    return (live,skipped) if live[0] else None


def mask(values):
    return sum(1<<v for v in set(values))


def verify(x,rows):
    result=solve(x)
    assert (rows is None)==(result is None)
    if result is None:
        return
    live,skipped=result
    for i,r in enumerate(rows,1):
        m=mask(e[0] for e in live[i])
        a=mask(e[2] for e in live[i])
        d=mask(e[2]%17 for e in live[i])
        assert (i in skipped,m.bit_count(),d,a.bit_count(),len(live[i]))==r[:5]
        assert (m,a)==r[10:]


def examples(text,atlas):
    chains=[]
    for name,x in text.items():
        rows=atlas[name]
        if rows is None or not any(not r[0] and r[4]==1 for r in rows):
            continue
        live,skipped=solve(x)
        for i in range(1,len(x)):
            if i in skipped or len(live[i])!=1:
                continue
            j=i
            moves=[]
            while j<len(x) and j not in skipped and len(live[j])==1:
                s,t,d,w=next(iter(live[j]))
                if j+len(w)>len(x):
                    break
                moves.append((s,t,d,w))
                j+=len(w)
            if moves:
                chains.append((len(moves),name,i,x[i:j],moves))
    print("uninterrupted forced whole moves by length, nested starts included",
          sorted(Counter(a[0] for a in chains).items()))
    for item in sorted(chains,reverse=True)[:6]:
        print(*item)
    x=text["f108v.40.1"]
    live,skipped=solve(x)
    print("f108v.40 cut 9",x[:9],"|",x[9:17],"crossed",9 in skipped,
          "possible step and output",sorted({(d,w) for s,t,d,w in live[9]}))


if __name__=="__main__":
    text=dict(stretches())
    atlas=dict(read_atlas(sys.argv[1]))
    print("absolute and relative graphs agree on",len(edges),"edges")
    for valid in (True,False):
        names=sorted((k for k in text if (atlas[k] is not None)==valid),key=order)[:100]
        for k in names:
            verify(text[k],atlas[k])
        print("admitted",valid,"verified",len(names),"runs",sum(len(text[k])-1 for k in names),"internal sites")
    count=0
    for k,start,walk in plants():
        s=walk[0][0]
        p3,p4,last=7,(7+s//2)%68,s%2
        x=""
        for s,t,d,w,_ in walk:
            assert 2*((p4-p3)%68)+last==s
            (p3,p4,last),out=emit(p3,p4,last,d,t%2)
            assert w==out and 2*((p4-p3)%68)+last==t
            x+=w
            count+=1
        verify(x,atlas[k])
    print("verified planted moves",count)
    examples(text,atlas)
