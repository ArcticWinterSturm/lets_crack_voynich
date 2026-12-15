"""Supply exact wheel edges, manuscript sites and matched control panels."""
from collections import defaultdict
from pathlib import Path
import random
import sys
from join import shifted
from reference import panels
from laws import devices
from cutstep import arcs

PAIRS=(15,16,17,52,59,61)


def model(a):
    if a:
        return shifted(a,52)
    r=devices()[1]
    result=arcs(r,(15,52))
    for s,row in result.items():
        for i,(_,t,d,w,f) in enumerate(row):
            if s%2==0 and t%2 and (d-s//2)%68==11 and r[1][(d-15)%68][0]:
                assert w.endswith("e")
                row[i]=(s,t,d,w+"e",f)
    return result


def sites(groups,rng):
    for name in ("real","shuffle"):
        for key,hand,parts in groups:
            p=list(parts)
            if name=="shuffle":
                rng.shuffle(p)
            seq="".join(p)
            idx=[j for j,z in enumerate(p) for c in z]
            for i in range(len(seq)-6):
                if seq[i]=="q":
                    yield name,key,i,seq[i:i+7],int(idx[i]==idx[i+6])


def plant(g,rng,cycle):
    heads=[e for row in g.values() for e in row if e[3].startswith("q")]
    for i in range(1000):
        s,t,d,z,f=rng.choice(heads)
        x=rng.randrange(68)
        while len(z)<7:
            options=[e for e in g[t] if not cycle or (x+e[2])%68//17==(x//17+1)%4]
            _,t,d,w,f=rng.choice(options)
            x=(x+d)%68
            z+=w
        yield "clock" if cycle else "free",i,0,z[:7],0


def main(root):
    rng=random.Random(525)
    rows=list(sites([r for part in panels().values() for r in part],rng))
    for a in (*PAIRS,0):
        g=model(a)
        assert not any("q" in w[1:] for row in g.values() for _,t,d,w,f in row)
        if a==15:
            for cycle in (False,True):
                rows.extend(plant(g,rng,cycle))
            with (root/"sites").open("w") as out:
                for r in rows:
                    print(*r,file=out)
        types=sorted({w for name,k,i,w,h in rows if a==15 or name=="real"})
        with (root/f"{a}.in").open("w") as out:
            print(sum(map(len,g.values())),len(types),file=out)
            for s in range(136):
                for _,t,d,w,f in g[s]:
                    print(s,t,d,w,file=out)
            print(*types,sep="\n",file=out)


if __name__=="__main__":
    main(Path(sys.argv[1]))
