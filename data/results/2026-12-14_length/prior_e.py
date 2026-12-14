"""Does access to the direct qokee move predict a double e in the manuscript?"""

import math
import re
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np
from length import graph, index
from line import DIRECT

G = graph(2)
normal = index(G)
# An otherwise absent final symbol can be read only at state 112.
reverse = defaultdict(list)
for row in G.values():
    for s,t,d,w,_ in row:
        reverse[t].append((s,w))
marked = {s:row.copy() for s,row in G.items()}
marked[DIRECT[0]].append((112,0,0,"!",0))
direct = index(marked)


def locations():
    pages = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+)>\s*<!", line)
        if p:
            pages.add(p[1])
        entry = re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$", line)
        if not entry or entry[1] not in pages or entry[1]=="f57v":
            continue
        # Treat any group with markup as a break, and never cross a locus.
        buf = ""
        for w in re.split("[.,]",entry[3].strip()):
            if not re.fullmatch("[a-z]+",w):
                buf = ""
                continue
            for hit in re.finditer("qok(ee?)(dy|y)",w):
                yield entry[1], entry[2], buf+w[:hit.start()], hit[2], int(hit[1]=="ee")
            buf += w


@lru_cache(None)
def backwards(s,x):
    return any(w.endswith(x) or (x.endswith(w) and backwards(prev,x[:-len(w)]))
               for prev,w in reverse[s])


@lru_cache(None)
def check(prefix,ending):
    a = normal(prefix+"qoke"+ending)
    b = normal(prefix+"qokee"+ending)
    can = direct(prefix+"!")
    assert can == backwards(DIRECT[0],prefix)
    return a,b,can


def compare(cells):
    dist = np.ones(1)
    moves = used = n = obs = 0
    mean=0.
    pages=set()
    opened=0
    for key,c in cells.items():
        total = sum(c.values())
        yes = c[1,0]+c[1,1]
        doubles = c[0,1]+c[1,1]
        lo = max(0,yes+doubles-total)
        hi = min(yes,doubles)
        if lo==hi:
            continue
        q = np.array([math.comb(doubles,k)*math.comb(total-doubles,yes-k)/math.comb(total,yes)
                      for k in range(lo,hi+1)])
        dist = np.convolve(dist,q)
        moves += lo
        used += 1
        pages.add(key[0])
        opened += yes
        n += total
        obs += c[1,1]
        mean += yes*doubles/total
    assert abs(dist.sum()-1)<1e-8
    p = dist[::-1].cumsum()[::-1]
    statistic = np.arange(len(dist)) + moves
    assert abs(mean - dist@statistic)<1e-8
    print("informative pages cells sites open observed expected upper tail",len(pages),used,n,opened,obs,round(mean,4),round(float(p[obs-moves]),8))
    # With a common odds ratio and fixed margins, conditioning weights each
    # table by OR to the number of open sites with a double.
    for odds in (1,2,3):
        mass = dist * np.power(float(odds),statistic-statistic[-1])
        mass /= mass.sum()
        share = (mass @ statistic)/opened if opened else float("nan")
        print("odds, expected open double share, rejection probability", odds,round(float(share),6),round(float(mass[p<=0.05].sum()),6))


def main():
    data=list(locations())
    print("all sites",len(data))
    for k in (6,3,4,5,7,8):
        cells=defaultdict(Counter)
        tab=Counter()
        skipped=Counter()
        blocked=Counter()
        for page,line,left,end,value in data:
            if len(left)<k:
                skipped["short"]+=1
                continue
            a,b,d = check(left[-k:],end)
            if not (a and b):
                skipped["unwritable"]+=1
                continue
            cells[page,end][int(d),value]+=1
            tab[int(d),value]+=1
            if not d:
                blocked[left[-k:]]+=1
        print("history",k,"blocked single/double, open single/double",*[tab[i,j] for i in (0,1) for j in (0,1)],
              "skipped",dict(skipped))
        print("eligible pages and sites",len({key[0] for key in cells}),sum(tab.values()))
        compare(cells)
        if k==6:
            print("blocked prefixes",blocked.most_common(10))


if __name__=="__main__":
    main()
