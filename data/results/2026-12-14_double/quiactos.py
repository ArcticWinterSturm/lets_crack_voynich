"""One-character flanks of the six-letter alternate-order witness."""
from collections import Counter
from exits import sites
from join import shifted
from double_reader import Y

ORDER="adourgnmfstblcehi"
G=shifted(4,34)
TARGET=Y*2


def paths(text):
    indices=[ORDER.index(c) for c in text]
    delta=[(b-a)%17 for a,b in zip(indices,indices[1:])]

    def step(state,i,output,path):
        if i==6:
            if output.startswith(TARGET):
                yield path
            return
        if not TARGET.startswith(output) or len(output)==len(TARGET):
            return
        for e in G[state]:
            if e[2]%17==delta[i]:
                yield from step(e[1],i+1,output+e[3],path+(e,))

    for s in G:
        yield from step(s,0,"",())


if __name__=="__main__":
    # Initial q folds to c in Latin17. There is no doubled input inside
    # cuiactos. The preceding q may itself follow a folded c, so give the
    # previous move arbitrary incoming difference and an optional final turn.
    witnesses=list(paths("cuiacto"))
    print("six-move paths",len(witnesses))
    tails=Counter()
    flanks=set()
    for p in witnesses:
        z="".join(e[3] for e in p)
        tails[z[len(TARGET):]]+=1
        left={w[-1] for row in G.values() for _,t,d,w,_ in row
              if t==p[0][0] or (d%17==0 and (t+68)%136==p[0][0])}
        after=(ORDER.index("s")-ORDER.index("o"))%17
        right={(z[len(TARGET):]+w)[0] for _,t,d,w,_ in G[p[-1][1]] if d%17==after}
        flanks.update((x,y) for x in left for y in right)
    for p in witnesses:
        print("path (state, step, output)",[(e[0],e[2],e[3]) for e in p])
    print("output beyond pair",tails.most_common(10))
    print("left","".join(sorted({x for x,y in flanks})),
          "right","".join(sorted({y for x,y in flanks})), "combinations",len(flanks))
    observed=Counter()
    full=Counter()
    for page,line,left,end,d,right in sites():
        if not (d and end=="y" and left.endswith(Y)):
            continue
        x,y=left[:-len(Y)][-1:],right[:1]
        ok=any((not x or a==x) and (not y or b==y) for a,b in flanks)
        possible=[tail for tail in tails if right.startswith(tail) or tail.startswith(right)]
        full["complete" if any(right.startswith(t) for t in possible)
             else "unknown" if possible else "excluded"]+=1
        print(page,line,x or "?",right[:4] or "?",ok,possible)
        observed[bool(x),bool(y),ok]+=1
    print("tail check",dict(full))
    print("left known, right known, admitted",sorted(observed.items()))
    print("total",sum(observed.values()),"admitted including missing",
          sum(v for (_,_,ok),v in observed.items() if ok))
