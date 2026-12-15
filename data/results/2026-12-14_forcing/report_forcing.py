"""Reproduce the contrasts, checking each full run against I497's forced cuts."""
import csv
from collections import Counter
import math
from pathlib import Path
import sys
import numpy as np

I497=Path(__file__).resolve().parent.parent/"2026-12-14_anchors"
LABELS=["positions","state","delta11","step11","away","joint","anydelta","cut"]


def load(root):
    counts=Counter()
    for row in csv.DictReader((I497/"forced.tsv").open(),delimiter="\t"):
        k=row["run"]
        counts[k,"state"]+=int(row["state_count"]=="1")
        counts[k,"delta11"]+=int(row["delta_if_unique"]=="11")
        counts[k,"step11"]+=int(row["advance_if_unique"]=="11")
        counts[k,"joint"]+=int(row["state_count"]=="1" and row["delta_if_unique"]=="11")
    data={}
    for line in (root/"local.txt").read_text().splitlines():
        name,*values=line.split()
        row=list(map(int,values))
        assert len(row)==19
        data[name]=row
        for label in ("state","delta11","step11","joint"):
            assert row[3+LABELS.index(label)]==counts[name,label]
    assert len(data)==5886
    return data


def comparison(data,root):
    a=np.asarray(list(data.values()))
    observed=a[:,3:11].sum(axis=0)
    print("full runs",len(a),"accepted",a[:,1].sum())
    print(*LABELS)
    print("observed",*observed)
    assert list(observed[[0,1,2,6,7]])==[57024,185,531,932,14815]
    print("singleton rate I497 plants and raw ratio",round(1000/8514,5),round(185*8514/57024,5))
    for mode in ("uniform","weighted"):
        samples=[]
        for i,line in enumerate((root/f"{mode}.txt").read_text().splitlines()):
            name,rep,runs,*values=line.split()
            assert name==mode and int(rep)==i and int(runs)==a[:,1].sum()
            samples.append(list(map(int,values)))
        v=np.asarray(samples)
        assert v.shape==(40,8) and np.all(v[:,0]==observed[0])
        print(mode,"panels",len(v),"positions",v[:,0].sum(),"totals",*v.sum(axis=0)[1:])
        print("metric observed per 1000, simulated mean low high per 1000, pooled ratio, panels at least observed")
        for j in range(1,len(LABELS)):
            rates=v[:,j]*1000/observed[0]
            vals=[1000*observed[j]/observed[0],rates.mean(),rates.min(),rates.max(),
                  observed[j]/v[:,j].mean() if rates.sum() else math.inf]
            print(LABELS[j],*[round(x,5) for x in vals],int((v[:,j]>=observed[j]).sum()))
    print("local band admitted runs internal locally_writable singleton delta11 step11 singleton_per1000 delta11_per1000")
    for band,label in enumerate(["1-9","10-29","30-99","100+","any"]):
        for flag in (1,0):
            rows=a[(a[:,1]==flag) & ((a[:,0]==band) if band<4 else True)]
            local=rows[:,11:].sum(axis=0)
            print(label,flag,len(rows),sum(rows[:,2]-1),*local[:4],
                  *[round(v*1000/local[0],5) for v in local[1:3]])
    assert list(a[a[:,1]==1,11:].sum(axis=0)[[0,1,6,7]])==[57024,99,753,14026]


def shuffle(data,root,mode):
    pool={}
    for line in (root/f"{mode}.txt").read_text().splitlines():
        name,*fields=line.split()
        k,n,valid,changed,*v=map(int,fields)
        orig=np.array(v[:4])
        rows=np.array(v[4:]).reshape(-1,5)
        assert rows[:,4].sum()==valid+1
        assert np.array_equal(orig,np.array(data[name])[[4,5,7,6]])
        assert n==data[name][3] and changed<=valid<=63
        assert (rows[:,:4]==orig).all(axis=1).any()
        pool[name]=(n,valid,changed,orig,rows)
    assert set(pool)=={k for k,v in data.items() if v[1]}
    print(mode,"pools",len(pool),"attempts",63*len(pool),"admitted",sum(r[1] for r in pool.values()),
          "admitted changed",sum(r[2] for r in pool.values()),"pools with changes",sum(r[2]>0 for r in pool.values()))
    print("metric varying_pools positions actual expected actual_varying mean_varying lower upper first_reject null_size power_at_2")
    for c,label in enumerate(["state","delta11","away","step11"]):
        dist=np.ones(1)
        fixed=0
        actual=0
        positions=0
        varying=0
        for n,_,_,orig,rows in pool.values():
            values=rows[:,c]
            actual+=orig[c]
            if values.max()==values.min():
                fixed+=orig[c]
                continue
            varying+=1
            positions+=n
            p=np.bincount(values,weights=rows[:,4])
            dist=np.convolve(dist,p/p.sum())
        assert np.isclose(dist.sum(),1)
        counts=np.arange(len(dist))
        mean=counts@dist
        lower=np.cumsum(dist)
        upper=np.cumsum(dist[::-1])[::-1]
        cut=next((i for i,p in enumerate(upper) if p<=.05),len(dist))
        # Conditional tilting by a factor two per additional counted event.
        alt=np.exp2(counts-counts.max())*dist
        alt/=alt.sum()
        i=actual-fixed
        print(label,varying,positions,actual,round(fixed+mean,5),i,round(mean,5),
              f"{lower[i]:.8g}",f"{upper[i]:.8g}",cut+fixed,
              round(dist[cut:].sum(),7),round(alt[cut:].sum(),7))


if __name__=="__main__":
    root=Path(sys.argv[1])
    data=load(root)
    comparison(data,root)
    for mode in ("all","middle"):
        shuffle(data,root,mode)
