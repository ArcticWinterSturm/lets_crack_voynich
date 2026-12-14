"""Summarize cut support, including alternatives inside a multi-character move."""
from collections import Counter
import csv
from pathlib import Path
import sys
from inputs import stretches, read_atlas, plants, order
from estep import original


def panel(text,atlas):
    for low in (10,15,20,25):
        eligible=[k for k,x in text.items() if low<=len(x)<low+5 and atlas[k] is not None]
        yield from sorted(eligible,key=order)[:4]


def summary(rows):
    n=len(rows)
    print("internal positions",n)
    for off,label in [(0,"full"),(5,"six each side")]:
        forced=[r[off:off+5] for r in rows if not r[off]]
        print(label,"mandatory",len(forced),"optional",sum(bool(r[off] and r[off+1]) for r in rows),
              "inside only",sum(not r[off+1] for r in rows))
        print("unique state, delta, advance, edge",*[sum(test(r) for r in forced) for test in (
            lambda r:r[1]==1,lambda r:r[2].bit_count()==1,lambda r:r[3]==1,lambda r:r[4]==1)])
        print("false singleton states if crossing ignored",sum(r[off] and r[off+1]==1 for r in rows))
        print("mandatory by state count 1,2,3-5,6-10,11-25,26-68,69-136",
              *[sum(a<=r[1]<=b for r in forced) for a,b in [(1,1),(2,2),(3,5),(6,10),(11,25),(26,68),(69,136)]])
    print("new in full, cut state delta",
          sum(not c and l for c,s,d,a,e,l,*_ in rows),
          sum(not r[0] and r[1]==1 and (r[5] or r[6]>1) for r in rows),
          sum(not r[0] and r[2].bit_count()==1 and (r[5] or r[7].bit_count()>1) for r in rows))


def inspect(path,dest):
    text=dict(stretches())
    atlas=dict(read_atlas(path))
    assert len(atlas)==len(text)+100
    n=sum(map(len,text.values()))
    assert n==sum(len(x) for k,x in original())
    keep={k:v for k,v in atlas.items() if k in text and v is not None}
    print("runs, loci, pages, raw",len(text),len({k.rsplit(".",1)[0] for k in text}),
          len({k.split(".")[0] for k in text}),n)
    print("admitted runs, loci, pages, raw",len(keep),len({k.rsplit(".",1)[0] for k in keep}),
          len({k.split(".")[0] for k in keep}),sum(len(text[k]) for k in keep))
    for lo,hi in [(1,9),(10,29),(30,99),(100,99999)]:
        names=[k for k,x in text.items() if lo<=len(x)<=hi]
        print("length",lo,hi,"admitted of",sum(k in keep for k in names),len(names))
    rows=[r for v in keep.values() for r in v]
    summary(rows)
    singles=Counter()
    deltas=Counter()
    either=set()
    with Path(dest).open("w") as f:
        out=csv.writer(f,delimiter="\t",lineterminator="\n")
        out.writerow(["run","cut","state_count","state_if_unique","delta_count","delta_if_unique","advance_count","advance_if_unique","edges","local_crossing","local_states","local_deltas"])
        for k,v in keep.items():
            for i,r in enumerate(v,1):
                c,s,d,a,e,l,ls,ld,la,le,ms,ma=r
                assert s==ms.bit_count() and a==ma.bit_count()
                if c or (s!=1 and d.bit_count()!=1):
                    continue
                either.add(k)
                if s==1:
                    singles[ms.bit_length()-1]+=1
                if d.bit_count()==1:
                    deltas[d.bit_length()-1]+=1
                out.writerow([k,i,s,ms.bit_length()-1 if s==1 else "",d.bit_count(),
                    d.bit_length()-1 if d.bit_count()==1 else "",a,ma.bit_length()-1 if a==1 else "",
                    e,l,ls,ld.bit_count()])
    print("runs with a forced state or delta",len(either),"top states",singles.most_common(10))
    print("forced deltas",sorted(deltas.items()))
    print("candidate panel",*panel(text,atlas))
    for k in ["f108v.40.1"]:
        print(k,"text",text[k])
        summary(keep[k])
    planted=[]
    truth=[]
    for k,start,walk in plants():
        run=atlas[k]
        assert run is not None
        pos=0
        for s,t,d,w,_ in walk:
            if pos:
                r=run[pos-1]
                assert (r[10]>>s)&1 and (r[11]>>d)&1 and (r[2]>>(d%17))&1
                truth.append(r)
            for i in range(pos+1,pos+len(w)):
                assert run[i-1][0]
            pos+=len(w)
        assert pos==len(run)+1
        planted.extend(run)
    print("planted walks 100 actual internal cuts retained",len(truth))
    summary(planted)


if __name__=="__main__":
    inspect(*sys.argv[1:])
