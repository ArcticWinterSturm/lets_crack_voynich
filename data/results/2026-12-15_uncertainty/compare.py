"""Measure fixed failure sets. Exact conditional count distribution, no model selection."""
from pathlib import Path
import math
from collections import Counter,defaultdict
import sys
from windows import model
from sites526 import local,qsites,planted,BENCH
from readability import Reader,GRAPHS


def tail(rows,title):
    # Number of failures on marked anchors under uniform reassignment per stratum.
    strata=defaultdict(list)
    for k,m,f in rows:
        strata[k].append((m,f))
    counts=[1]
    obs=0
    mean=0.
    variable=0
    mixed=0
    informative=0
    for pairs in strata.values():
        n=len(pairs)
        h=sum(m for m,f in pairs)
        b=sum(f for m,f in pairs)
        obs+=sum(f*m for m,f in pairs)
        mean+=b*h/n
        mixed+=h*int(h<n)
        if not (0<h<n and 0<b<n):
            variable+=h*int(b==n)
            continue
        informative+=h
        weights=[math.comb(b,j)*math.comb(n-b,h-j) for j in range(h+1)]
        out=[0]*(len(counts)+h)
        for i,v in enumerate(counts):
            for j,z in enumerate(weights):
                out[i+j]+=z*v
        counts=out
    prob=sum(counts[obs-variable:])/sum(counts)
    print(title,"anchors",len(rows),"marked",sum(m for k,m,f in rows),"failures",sum(f for k,m,f in rows),
          "marked failures",obs,"expected",round(mean,4),"matched marks",mixed,"varying marks",informative,
          "varying strata",sum(len(set(m for m,f in pairs))==2 and len(set(f for m,f in pairs))==2 for pairs in strata.values()),"upper tail",f"{prob:.8g}")
    return prob


def qcheck(a,r,sites,out):
    counts=Counter()
    for panel,key,i,w,v,h,marked in sites:
        assert {w}<=v<=h
        bench=int(bool(BENCH.search(w)))
        for m in GRAPHS:
            if m!=65535 and not r.fits(w):
                continue
            flags=[int(any(r.fits(z,m) for z in sorted(choices))) for choices in ({w},v,h)]
            assert flags==sorted(flags)
            k=panel,m
            c=counts
            for field,val in zip(("n","bench","base","defined","hook","eligible","marked","markedfail","benchgain"),
                                 (1,bench,*flags,len(h)>len(v),marked,marked*(1-flags[0]),bench*(flags[2]-flags[0]))):
                c[k,field]+=val
            if marked or flags[-1]>flags[0]:
                best=next((z for options in ({w},v,h) for z in sorted(options) if r.fits(z,m)),"-")
                print(a,panel,key,i,w,m,bench,int(marked),*flags,best,sep="\t",file=out)
    for panel in ("manual","I525"):
        for m in GRAPHS:
            k=panel,m
            print(a,panel,m," ".join(str(c[k,z]) for z in ("n","bench","base","defined","hook","eligible","marked","markedfail","benchgain")))
    expected={15:(4088,4087,3946),0:(4057,None,2849)}[a]
    for m,b in zip(GRAPHS,expected):
        if b is not None:
            assert counts[("I525",m),"base"]==b
    assert counts[("I525",65535),"n"]==4667
    if a==15:
        assert counts[("I525",65535),"bench"]==108 and not counts[("I525",4426),"bench"]
    if a==15:
        assert r.fits("qokeeeyqopasaiin",4426)


def localcheck(a,r,anchors,out):
    rows=[]
    c=Counter()
    for locus,group,position,k,hook,mark,v,span in anchors:
        ok=[int(r.fits(z)) for z in span]
        if hook:
            rows.append((k,int(mark),1-ok[0]))
        if len(v)>1:
            for tag in ["all"]+(["rs"] if mark else [])+(["bench"] if k[3] else []):
                c[tag,"n"]+=1
                c[tag,"failed"]+=1-ok[0]
                c[tag,"recover"]+=max(ok)-ok[0]
                c[tag,"lost"]+=ok[0]-min(ok)
            print(a,locus,group,position,'/'.join(v),'/'.join(span),'/'.join(map(str,ok)),k[3],sep='\t',file=out)
    for tag in ("all","rs","bench"):
        print(a,"local",tag,"n failures recovered lost-if-changed",*(c[tag,x] for x in ("n","failed","recover","lost")))
    assert c["all","n"]==47 and c["rs","n"]==16
    tail(rows,str(a)+" r/s")


def main(root):
    sites=list(qsites())
    anchors=list(local())
    with (root/"changes.tsv").open('w') as out,(root/"anchors.tsv").open('w') as detail:
        print("table panel stretch index original graph bench marked exact recorded tolerant example".replace(" ","\t"),file=out)
        print("table locus group index options windows readable bench".replace(" ","\t"),file=detail)
        print("table panel graph n bench base defined hook extra-eligible marked markedfail benchgain")
        for a in (15,0):
            g=model(a)
            r=Reader(g)
            qcheck(a,r,sites,out)
            localcheck(a,r,anchors,detail)
            if a==15:
                trials=[]
                for j,(orig,x,y) in enumerate(planted(g)):
                    assert r.fits(orig) and r.fits(y) and x[3]==y[3] and x[3]!=orig[3]
                    trials.extend([(j,1,int(not r.fits(x))),(j,0,0)])
                tail(trials,"plant")


if __name__=="__main__":
    main(Path(sys.argv[1]))
