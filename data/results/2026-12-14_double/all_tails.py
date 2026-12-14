"""Enumerate every move count at each Y center in the alternate-order fit."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
from alternate import change
from join import shifted, corpora
from excerpts import search
from exits import sites
from double_reader import Y


def all_tails(g,edges,seq,center):
    # Split on the second q. Neither half can take over six inputs.
    counts=Counter()
    def step(state,i,start,j):
        if (i<center)!=(j<len(Y)) or (i==center and j!=len(Y)):
            return
        d=(seq[i]-seq[i-1])%17
        rest=(Y*2)[j:]
        for t,w in edges[state,d,rest[0]]:
            if w.startswith(rest):
                if i>=center:
                    counts[center-start,i-center+1,w[len(rest):]]+=1
            elif rest.startswith(w):
                step(t,i+1,start,j+len(w))
    assert center>len(Y) and center+len(Y)<=len(seq)
    for start in range(center-len(Y),center):
        for state in g:
            step(state,start,start,0)
    return counts


if __name__=="__main__":
    names=[b.name for b in corpora.texts("latin")]
    col=names.index("latin_herbarium_egerton747")+50
    seq=[ord(c)-65 for c in (Path(sys.argv[1])/"controls").read_text().splitlines()[340+col]]
    g=change(shifted(4,34),3)
    edges=defaultdict(list)
    for s,row in g.items():
        for _,t,d,w,_ in row:
            assert "q" not in w[1:]
            edges[s,d%17,w[0]].append((t,w))
    centers=search(g,Y,0,seq)[0]
    totals=Counter()
    for center in sorted(centers):
        paths=all_tails(g,edges,seq,center)
        assert paths
        totals.update(paths)
    print("centers",len(centers),"paths by first and second move counts and tail",sorted(totals.items()))
    endings={tail for a,b,tail in totals}
    counts=Counter()
    for page,line,left,end,d,right in sites():
        if not (d and end=="y" and left.endswith(Y)):
            continue
        compatible=any(right.startswith(t) or t.startswith(right) for t in endings)
        print(page,line,right[:4] or "?",compatible)
        counts[bool(right),compatible]+=1
    print("right known and compatible",sorted(counts.items()))
    raw=next(s for s in Path("ZL3b-n.txt").read_text().splitlines() if s.startswith("<f111r.20,"))
    assert raw.split()[1].startswith("qokeey.qokeey.l[ch:a]edy.")
    print("f111r.20 common prefix l of marked next group compatible",
          any("l".startswith(t) or t.startswith("l") for t in endings))
