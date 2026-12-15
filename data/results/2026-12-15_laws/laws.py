"""Enumerate forced starts using just the two ring labels, then audit with 136 states."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys
from plain import rings
from deal import dealt

ANY = (1<<17)-1


def devices():
    return next(rings()),dealt()[1]


def dictionary(r):
    # The gap remains free: for each source and slot the next gap
    # is the old gap plus or minus slot, a bijection modulo 68.
    entries = defaultdict(int)
    for h in sorted({p[0] for p in r[1]}):
        for last in (0,1):
            for k in (0,1):
                for slot,pair in enumerate(r[k+3]):
                    w = h+pair[bool(h)]
                    if last==0 and k==1 and slot==11 and h:
                        w += "e"
                    if w and "@" not in w:
                        entries[last,k,w] |= ANY if last!=k else 1<<(slot%17)
    return entries


def derive(r):
    entries = dictionary(r)
    # Suffixes of paths ending at a move boundary in the given ring.
    suffix = [[{""},{""}]]
    for size in range(1,4):
        result = [set(),set()]
        for last,k,w in entries:
            if len(w)>=size:
                result[k].add(w[-size:])
            else:
                result[k].update(prefix+w for prefix in suffix[size-len(w)][last])
        suffix.append(result)
    blocked = set()
    masks = defaultdict(int)
    for (last,k,w),d in entries.items():
        for prefix in suffix[3][last]:
            masks[prefix+w[0]] |= d
        # The fourth character could lie strictly inside the last emission.
        for n in (1,2):
            if len(w)>=4-n:
                blocked.update(prefix+w[:4-n] for prefix in suffix[n][last])
        blocked.update(w[i:i+4] for i in range(len(w)-3))
    return {s:0 if s in blocked else masks[s] for s in blocked|masks.keys()}


def explicit(r,table):
    # Independent state expansion. Bits encode entire incoming/outgoing sets.
    heads = {w for w,_ in r[1]}
    left = defaultdict(int)
    steps = defaultdict(lambda:defaultdict(int))
    starts = defaultdict(lambda:defaultdict(int))
    for s in range(136):
        gap,last = divmod(s,2)
        for d in range(68):
            p = (d+last*gap)%68
            for k in range(2):
                j = (p-k*gap)%68
                t = 2*(p if k else (gap-p)%68)+k
                for h in heads:
                    w = h+r[3+k][j][int(bool(h))]
                    if h and not last and k and j==11:
                        w += "e"
                    if not w or "@" in w:
                        continue
                    steps[w][s] |= 1<<t
                    starts[w[0]][s] |= 1<<(d%17)
                    for n in range(1,min(3,len(w))+1):
                        left[w[-n:]] |= 1<<t
    @lru_cache(maxsize=None)
    def end(x):
        z = left.get(x,0)
        for j in range(1,len(x)):
            before = end(x[:j])
            for s,t in steps.get(x[j:],{}).items():
                if before>>s&1:
                    z |= t
        return z
    # A crossing might start before the window, or after a short prefix.
    inside = {w[i:i+4] for w in steps for i in range(len(w)-3)}
    cross = defaultdict(int)
    for w,edges in steps.items():
        for n in (2,3):
            if len(w)>=n:
                cross[w[:n]] |= sum(1<<s for s in edges)
    for x,value in table.items():
        bad = x in inside or any(end(x[:j])&cross[x[j:]] for j in (1,2))
        if bad:
            assert value==0
        else:
            before = end(x[:-1])
            actual = 0
            for s,m in starts[x[-1]].items():
                if before>>s&1:
                    actual |= m
            assert value==actual!=0
    return len(heads),len(steps)


def unique(t):
    return {w:m.bit_length()-1 for w,m in t.items() if m.bit_count()==1}


if __name__=="__main__":
    tables = []
    for name,r in zip(("drawn","deal"),devices()):
        t = derive(r)
        heads,words = explicit(r,t)
        u = unique(t)
        print(name,"heads",heads,"emissions",words,"reachable",len(t),"forced starts",sum(map(bool,t.values())),
              "singletons",len(u),"explicit checks",len(t))
        print("by residue",*[sum(d==i for d in u.values()) for i in range(17)])
        tables.append(u)
    a,b = tables
    print("trigger overlap",len(a.keys()&b.keys()),"same law",len(a.items()&b.items()),
          "drawn only laws",len(a.items()-b.items()))
    with (Path(sys.argv[1])/"laws.tsv").open("w") as out:
        print("trigger","drawn","deal",sep="\t",file=out)
        for w in sorted(a.keys()|b.keys()):
            print(w,a.get(w,"-"),b.get(w,"-"),sep="\t",file=out)
