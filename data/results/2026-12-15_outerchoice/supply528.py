"""Supply the real and shuffled I506 panels and repeated-visit controls."""
from pathlib import Path
import random
import sys
from read_tail import POS,R,panel,shifted,extra
from collections import Counter

SPELL=("d","air","aiir","aiiir")


def visit(e):
    s,t,d,z,f=e
    return (d-(15,52)[s%2])%68==POS


def plant(rng,g,family,digits):
    for attempt in range(500):
        s=rng.randrange(136)
        x=rng.randrange(68)
        w=""
        for step in range(24):
            options=[e for e in g[s] if visit(e)==(step%2==0)]
            if not options:
                break
            _,t,d,z,_=rng.choice(options)
            x=(x+d)%68
            if step%2==0:
                which=x//17 if family=="Q" else (s%2)*2+t%2
                z=SPELL[int(digits[which])]+z[1:]
            w+=z
            s=t
        else:
            return w
    raise RuntimeError


def main(root):
    assert POS==29 and R[1][POS]==("d","aiir")
    g=shifted(15,52)
    edges=[e for s in range(136) for e in g[s]]
    selected=[e for e in edges if visit(e)]
    assert all(e[3].startswith("d") for e in selected)
    assert Counter((s,t,"aiir"+w[1:]) for s,t,d,w,f in selected)==Counter(extra(["aiir"],29,(15,52)))
    items=list(panel())
    assert len(items)==2460
    rows=[(name,"real",x) for name,f,h,x,y in items]+[(name,"shuffle",y) for name,f,h,x,y in items]
    rng=random.Random(528)
    for family in ("Q","R"):
        for digits in ("0022","0123"):
            for i in range(40):
                rows.append((str(i),family+digits,plant(rng,g,family,digits)))
    with (root/"problem").open("w") as out:
        print(len(edges),len(rows),file=out)
        for e in edges:
            print(*e[:4],int(visit(e)),file=out)
        for name,tag,x in rows:
            print(name,tag,x,file=out)
    print("spoke",POS,"before and after replacement edges",len(edges),"special",len(selected),"rows",len(rows))


if __name__=="__main__":
    main(Path(sys.argv[1]))
