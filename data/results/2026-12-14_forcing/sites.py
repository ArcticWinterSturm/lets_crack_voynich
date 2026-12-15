"""Measure persistence at the original character occurrences and long-chain counts."""
from pathlib import Path
import sys
import csv
from collections import Counter
import numpy as np


def main(root,mode):
    atlas=Path(__file__).resolve().parent.parent/"2026-12-14_anchors"/"forced.tsv"
    wanted=set()
    for r in csv.DictReader(atlas.open(),delimiter="\t"):
        s=int(r["state_if_unique"] or -1)
        d=int(r["delta_if_unique"]=="11")
        if s>=0 or d:
            wanted.add((r["run"],int(r["cut"]),s,d))
    totals={}
    for line in (root/f"{mode}.txt").read_text().splitlines():
        name,k,n,v,c,*counts=line.split()
        totals[name]=(int(v),int(c))
    records=[]
    run={}
    for line in (root/f"track_{mode}.txt").read_text().splitlines():
        kind,name,*parts=line.split()
        if kind=="run":
            valid,changed,longest,c7,c9,*series=map(int,parts)
            assert totals[name]==(valid,changed)
            hist=Counter(dict(zip(series[::2],series[1::2])))
            assert sum(hist.values())==valid
            hist[longest]+=1
            run[name]=(longest,hist)
            if name in ("f111r.17.1","f70v1.12.1"):
                print(mode,name,"longest",longest,"changed",changed,"ge7 ge9",c7,c9)
        else:
            cut,offset,state,d,same,any_state,delta,*local=map(int,parts)
            wanted.remove((name,cut,state,d))
            records.append([offset,state,d,same,any_state,delta,totals[name][1],*local])
    assert not wanted and len(run)==2951
    rows=np.array(records)
    for label,group,j,k in [("state",rows[rows[:,1]>=0],3,7),
                              ("delta11",rows[rows[:,2]==1],5,8)]:
        print(mode,label,"original",len(group),"group initial",sum(group[:,0]==0),
              "group alone, radius 1, 2",*group[:,k::2].sum(axis=0))
        v=group[group[:,6]>0]
        print("testable",len(v),"site-draw pairs",v[:,6].sum(),"same",v[:,j].sum(),
              "mean rate",round((v[:,j]/v[:,6]).mean(),6),"never",sum(v[:,j]==0),
              "always",sum(v[:,j]==v[:,6]))
        assert (v[v[:,k]>0,j]==v[v[:,k]>0,6]).all()
        w=v[v[:,k]==0]
        print("outside group-alone protection",len(w),"same of site-draw pairs",
              w[:,j].sum(),w[:,6].sum(),"mean rate",round((w[:,j]/w[:,6]).mean(),6))
        if label=="state":
            print("any singleton",v[:,4].sum(),"mean rate",round((v[:,4]/v[:,6]).mean(),6))
    for threshold in (7,9):
        dist=np.ones(1)
        obs=0
        for orig,h in run.values():
            obs+=orig>=threshold
            p=sum(v for k,v in h.items() if k>=threshold)/sum(h.values())
            if p:
                dist=np.convolve(dist,[1-p,p])
        print(mode,"chain threshold",threshold,"observed",obs,
              "conditional expected",round(np.arange(len(dist))@dist,6),
              "upper",round(dist[obs:].sum(),7))


if __name__=="__main__":
    for m in ("all","middle"):
        main(Path(sys.argv[1]),m)
