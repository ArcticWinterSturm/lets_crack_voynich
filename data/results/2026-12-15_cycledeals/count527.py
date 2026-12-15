"""Refit schedules and retain compact per-type results for every deal."""
from pathlib import Path
from collections import Counter
import csv
import numpy as np
import sys
import re
from check527 import ORDERS,digit
from fractions import Fraction

PANELS=["real","shuffle","free","clock"]
COL=[digit(o) for o in ORDERS]


def masks(root,j):
    b=[]
    a=bytearray()
    for line in (root/f"{j}.fits").read_text().splitlines():
        bit,val=line.split()
        b.append(int(bit))
        a.extend(bytes.fromhex(val)[::-1])
    hits=np.unpackbits(np.frombuffer(a,dtype=np.uint8),bitorder="little").reshape(len(b),256)
    base=np.array(b,dtype=np.int32)
    assert (hits<=base[:,None]).all()
    return base,hits


def successor(m):
    return "".join(str(1+((m>>(2*i))&3)) for i in range(4))


def load(root):
    words=(root/"types").read_text().splitlines()
    data={n:Counter() for n in PANELS}
    for line in (root/"sites").read_text().splitlines():
        name,key,pos,w,internal=line.split()
        data[name][w]+=1
    weights={p:np.array([data[p][w] for w in words],dtype=np.int32) for p in PANELS}
    weights["types"]=(weights["real"]>0).astype(np.int32)
    assert [int(w.sum()) for w in weights.values()]==[4667,4546,1000,1000,1198]
    bench=np.array([bool(re.search("c[ktpf]h",w)) for w in words],dtype=np.int32)
    assert bench@weights["real"]==108
    return words,weights,bench


def best(totals):
    maximum=max(totals)
    return int(maximum),",".join(o for o,v in zip(ORDERS,totals) if v==maximum)


def old_scores():
    p=Path(__file__).resolve().parent.parent/"2026-12-15_quadrants"/"scores.tsv"
    return {(int(r['a']),r['panel'],r['family']):(int(r['readable']),int(r['kept']))
            for r in csv.DictReader(p.open(),delimiter='\t')}


def score(root):
    ref=old_scores()
    words,weights,bench=load(root)
    with (root/"words.tsv").open('w') as f:
        print("type",*PANELS,sep='\t',file=f)
        for i,w in enumerate(words):
            print(w,*(weights[p][i] for p in PANELS),sep='\t',file=f)
    rows=[]
    perms=["id\tseed\ttrials\tring1\tring3\tring4"]
    # One byte per type: unrestricted, six cycles, best single successor on real sites.
    bits=np.empty((len(words),201),dtype=np.uint8)
    for j in range(-1,200):
        perms.append((root/f"{j}.perm").read_text().strip())
        b,m=masks(root,j)
        c=m[:,COL]
        assert (c[:,1:5]==c[:,1:2]).all()
        if j==-1:
            b0,c0=b,c
        for p,w in weights.items():
            n=int(b@w)
            totals=w@c
            k,orders=best(totals)
            r=dict(id=j,panel=p,B=n,C=k,lost=n-k,
                   loss=f"{(n-k)/n if n else 1:.8f}",ties=orders,
                   bench=int((bench*w)@b))
            r.update({o:int(v) for o,v in zip(ORDERS,totals)})
            if p=='real':
                z=w@m
                v=int(z.argmax())
                shared=w*b*b0
                x,ox=best(shared@c0)
                y,oy=best(shared@c)
                r.update(map_kept=int(z[v]),map_rule=successor(v),map_ties=int((z==z[v]).sum()),
                         shared=int(shared.sum()),drawn_kept=x,other_kept=y,
                         drawn_orders=ox,other_orders=oy)
                bits[:,j+1]=np.packbits(np.column_stack((b,c,m[:,v])).astype('uint8'),axis=1,bitorder="little")[:,0]
            if j in (-1,0) and p!='types' and (j==-1 or p=='real'):
                a=15 if j==-1 else 0
                for o in ORDERS+['cycle']:
                    assert ref[a,p,o]==(n,k if o=='cycle' else r[o]),(a,p,o,r)
                if p=='real':
                    assert ref[a,p,'map']==(n,r['map_kept'])
            if j==-1 and p=='clock':
                assert orders=="1234" and k==1000
            rows.append(r)
    (root/'deals.tsv').write_text('\n'.join(perms)+'\n')
    assert len(set(s.split('\t',3)[-1] for s in perms[1:]))==201
    with (root/'type_scores.tsv').open('w') as out:
        print("type\tbits_hex",file=out)
        for w,line in zip(words,bits):
            print(w,line.tobytes().hex(),file=out,sep='\t')
    with (root/'scores.tsv').open('w') as out:
        writer=csv.DictWriter(out,restval="-",fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    return rows


def loss(r,key="C"):
    return Fraction(r['B']-r[key],r['B']) if r['B'] else Fraction(1)


def report(title,values):
    x=values[-1]
    controls=sorted(values[j] for j in range(1,200))
    better=sum(z<x for z in controls)
    ties=controls.count(x)
    print(title,"drawn first",float(x),float(values[0]),"fresh better tie",better,ties,
          "plus-one",(1+better+ties)/200,
          "first >=controls",sum(z<=values[0] for z in controls))
    print("  fresh order 1 10 50 100 150 190 199",*(round(float(controls[i-1]),7) for i in [1,10,50,100,150,190,199]))
    return (1+better+ties)/200


def summary(rows):
    by={p:{r['id']:r for r in rows if r['panel']==p} for p in PANELS+['types']}
    real=by['real']
    print("I525 and plant checks passed")
    print("site denominators, complete bench baselines, cycle winners")
    for p,data in by.items():
        fresh=[data[i] for i in range(1,200)]
        print(p,"B=0",sum(r["B"]==0 for r in fresh),"bench baseline range",
            min(r['bench'] for r in fresh),max(r['bench'] for r in fresh),
            "winners",sorted(Counter(r['ties'] for r in fresh).items()))
        val=report(p+" loss",{j:loss(r) for j,r in data.items()})
        if p=='clock':
            plant=val
    for field in ('1234','map_kept'):
        report(field+" loss",{j:loss(r,field) for j,r in real.items()})
    for field in ('B','C'):
        report("4667 minus "+field,{j:4667-r[field] for j,r in real.items()})
    report("loss(real) minus loss(shuffle)",{j:loss(r)-loss(by['shuffle'][j]) for j,r in real.items()})
    fresh=[real[i] for i in range(1,200)]
    delta=sorted(r['drawn_kept']-r['other_kept'] for r in fresh)
    print("common B range",min(r['shared'] for r in fresh),max(r['shared'] for r in fresh))
    print("common W/T/L",sum(d>0 for d in delta),delta.count(0),sum(d<0 for d in delta),"median gain",delta[99])
    hold=(1+sum(loss(r)<=loss(fresh[0]) for r in fresh[1:]))/199
    print("deal 1 reference",hold,"calibration passed",plant<=.05 and hold>.05)


if __name__=="__main__":
    summary(score(Path(sys.argv[1])))
