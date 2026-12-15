"""Small independent check of the stored per-type certificates. Standard library only."""
import csv
from collections import Counter
from pathlib import Path
from fractions import Fraction
import sys


def load(root,name):
    with (root/name).open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def audit(root):
    orders="1234 1243 1324 1342 1423 1432".split()
    ids=list(range(-1,200))
    tables=load(root,"deals.tsv")
    assert [int(r["id"]) for r in tables]==ids
    for j,r in zip(ids,tables):
        assert int(r["seed"])==({-1:0,0:151511}.get(j,527000+j))
        for ring,n in [(1,51),(3,31),(4,36)]:
            indices=list(map(int,r["ring"+str(ring)].split(",")))
            assert sorted(indices)==list(range(n))
    types=load(root,"words.tsv")
    flags=load(root,"type_scores.tsv")
    assert [r["type"] for r in types]==[r["type"] for r in flags]
    masks=[bytes.fromhex(r["bits_hex"]) for r in flags]
    assert len(set(r["type"] for r in flags))==len(masks)==3332
    assert all(len(x)==len(ids) for x in masks)
    weights={p:[int(row[p]) for row in types] for p in ["real","shuffle","free","clock"]}
    weights["types"]=[int(v>0) for v in weights["real"]]
    data={(int(r["id"]),r["panel"]):r for r in load(root,"scores.tsv")}
    assert len(data)==5*len(ids)
    win=Counter()
    for i,j in enumerate(ids):
        col=[x[i] for x in masks]
        assert all(not x or x&1 for x in col)
        for p,w in weights.items():
            r=data[j,p]
            counts=Counter()
            for a,b in zip(w,col):
                if a:
                    counts[b]+=a
            vals=[sum(n for v,n in counts.items() if v&(1<<bit)) for bit in range(8)]
            assert vals[0]==int(r["B"]) and max(vals[1:7])==int(r["C"])
            assert vals[1:7]==[int(r[o]) for o in orders]
            assert vals[0]-max(vals[1:7])==int(r["lost"])
            assert [o for o in orders if int(r[o])==int(r["C"])]==r["ties"].split(',')
            if p=='real':
                assert vals[7]==int(r["map_kept"])
                common=[(v,x[0],x[i]) for v,x in zip(w,masks) if v and x[0]&x[i]&1]
                assert sum(v for v,l,h in common)==int(r["shared"])
                for side,name in [(1,"drawn_kept"),(2,"other_kept")]:
                    best=max(sum(t[0] for t in common if t[side]&(1<<k)) for k in range(1,7))
                    assert best==int(r[name])
                if j>0:
                    diff=int(r["drawn_kept"])-int(r["other_kept"])
                    win[(diff>0)-(diff<0)]+=1
    def loss(j):
        r=data[j,"real"]
        return Fraction(int(r["lost"]),int(r["B"])) if int(r["B"]) else Fraction(1)
    print("Verified",len(data),"rows including per-cycle counts from",len(types),"types")
    print("Primary rank numerator",1+sum(loss(j)<=loss(-1) for j in range(1,200)),"of 200")
    print("Common site W/T/L",win[1],win[0],win[-1])


if __name__=="__main__":
    audit(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent)
