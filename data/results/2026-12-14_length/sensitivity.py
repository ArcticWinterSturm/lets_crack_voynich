"""Exploratory dependence checks following the six-character context test."""

import math
from collections import Counter, defaultdict
from functools import lru_cache

from prior_e import G, check, compare, locations, reverse


@lru_cache(None)
def possible(x):
    # All states after a left-clipped fragment with the right edge aligned.
    found = {t for s in G for _,t,d,w,f in G[s] if w.endswith(x)}
    for j in range(1,len(x)):
        for s in possible(x[:j]):
            found.update(t for _,t,d,w,f in G[s] if x[j:]==w)
    return found


def zscore(cells):
    n = 0
    diff = var = 0.
    for c in cells.values():
        u = c[1,0]+c[1,1]
        v = c[0,1]+c[1,1]
        t = sum(c.values())
        if min(u,t-u,v,t-v)==0:
            continue
        n+=t
        diff += c[1,1]-u*v/t
        var += u*(t-u)*v*(t-v)/(t*t*(t-1))
    return n,diff/math.sqrt(var) if var else float("-inf")


def main():
    data = list(locations())
    seen = set()
    rows = []
    for page,line,left,end,value in data:
        first=(page,line) not in seen
        seen.add((page,line))
        if len(left)<6:
            continue
        x=left[-6:]
        a,b,d = check(x,end)
        if not (a and b):
            continue
        states = possible(x)
        assert (112 in states)==d
        rows.append((page,line,x,end,value,first,states))
    for label in ("first","no qok in history","ending y","ending dy","previous sign","previous two"):
        cells = defaultdict(Counter)
        for page,line,x,end,value,first,states in rows:
            if label=="first" and not first:
                continue
            if label=="no qok in history" and "qok" in x:
                continue
            if label.startswith("ending") and label!="ending "+end:
                continue
            key = page,end
            if label.startswith("previous"):
                key += (x[-1:] if label=="previous sign" else x[-2:],)
            cells[key][int(112 in states),value]+=1
        print(label,"sites",sum(sum(c.values()) for c in cells.values()))
        compare(cells)
    ranks = {}
    for s in G:
        cells = defaultdict(Counter)
        for page,line,x,end,value,first,states in rows:
            cells[page,end][int(s in states),value]+=1
        ranks[s] = zscore(cells)
    for name,pool in (("all",list(G)),("last 3",list(range(0,136,2)))):
        valid=[s for s in pool if ranks[s][0]>0]
        print(name, "informative states",len(valid),"state 112 sites z",ranks[112],
              "at least as high",sum(ranks[s][1]>=ranks[112][1] for s in valid),
              "top",sorted(valid,key=lambda s:-ranks[s][1])[:6])


if __name__=="__main__":
    main()
