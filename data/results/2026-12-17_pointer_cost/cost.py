"""Minimum outside signs for every eligible I585 setting in parallel."""
import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import re
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-17_pointer_reset'))
from corpus_reset import groups
from screen import read,prepare,save,domain,flexible,FAM
from scan import selected
from verify import KEY

EXAMPLE=('clip','follow',3,1,1079)
FIELDS=('start','schedule','offset','direction','tenths')


@lru_cache(None)
def lines(src,bench='literal'):
    result=[]
    for loc,words in groups(src,read(src)):
        if loc.startswith(('f108v.','fRos.')):
            continue
        if bench!='literal':
            repl={'X':r'\1','Xch':r'\1ch','chX':r'ch\1'}[bench]
            words=[re.sub('c([ktpf])h',repl,w) for w in words]
        text,edges=prepare(words)
        fold=int(re.match(r'f(\d+)',loc)[1])%2
        assert len(text)<250
        result.append((loc,fold,text,set(edges)))
    return result


@lru_cache(None)
def geometries():
    settings=[]
    for rule in ('pair','clip'):
        for g,o in FAM:
            valid,_=flexible(rule,g,o)
            for d in (1,-1):
                settings.extend((rule,g,o,d,h) for h in selected(valid))
    assert len(settings)==11148
    return settings


def menu(key,kind):
    rule,g,o,d,h=key
    if kind=='frozen':
        assert key==EXAMPLE
        return KEY
    dom=domain(rule,g,o,h)
    if kind=='short':
        return [[pool[0] for pool in arm] for arm in dom]
    assert kind=='relax'
    return [[w for pool in arm for w in pool] for arm in dom]


def arrays(settings,kind):
    # Reorder arms so every column steps forward, even for the reverse walk.
    n=len(settings)
    labels=defaultdict(lambda:np.full((4,n),255,dtype=np.uint8))
    for j,key in enumerate(settings):
        for p,row in enumerate(menu(key,kind)):
            for piece in row:
                labels[piece][p*key[3]%4,j]=0
    return labels


def costs(rows,labels,mode):
    n=next(iter(labels.values())).shape[1]
    if mode=='any':
        lookup={w:v.min(axis=0,keepdims=True) for w,v in labels.items()}
        k=1
    else:
        lookup=labels
        k=4
    costs=np.empty((len(rows),n),dtype=np.uint8)
    # Ring buffer. Row 0 duplicates the last arm to rotate by one with a view.
    trail=np.empty((4,k+1,n),dtype=np.uint8)
    scratch=np.empty((k,n),dtype=np.uint8)
    low=np.empty(n,dtype=np.uint8)
    for r,(_,_,text,edges) in enumerate(rows):
        trail[0].fill(0)
        low.fill(0)
        for i in range(1,len(text)+1):
            dest=trail[i%4]
            dest[1:]=low+1
            for length in range(1,min(3,i)+1):
                mask=lookup.get(text[i-length:i])
                if mask is None:
                    continue
                np.maximum(trail[(i-length)%4,:k],mask,out=scratch)
                np.minimum(dest[1:],scratch,out=dest[1:])
            np.minimum.reduce(dest[1:],axis=0,out=low)
            if mode=='word' and i in edges:
                dest[1:]=low
            dest[0]=dest[-1]
        costs[r]=low
    return costs


def report(rows,values,settings,kind,mode):
    odd=np.array([f for l,f,t,e in rows],dtype=bool)
    train=values[odd].sum(axis=0)
    j=int(train.argmin())
    old=settings.index(EXAMPLE)
    chosen=settings[j]
    summary=[]
    for name,pick in [('odd',odd),('even',~odd)]:
        data=values[pick]
        signs=sum(len(t) for (_,_,t,_),ok in zip(rows,pick) if ok)
        total=data.sum(axis=0)
        floor=data.min(axis=1)
        row=dict(table=kind,mode=mode,fold=name,lines=len(data),signs=signs,
                 **dict(zip(FIELDS,chosen)),chosen=int(total[j]),full=int((data[:,j]==0).sum()),
                 previous=int(total[old]),refit=int(total.min()),per_line=int(floor.sum()),
                 possible=int((floor==0).sum()),ties=int((train==train[j]).sum()))
        summary.append(row)
        print(*row.values(),flush=True)
    return summary,train,values[~odd].sum(axis=0)


def run(out):
    rows=lines('zl')
    settings=geometries()
    summary=[]
    ledger=[dict(zip(FIELDS,key)) for key in settings]
    for kind in ('relax','short'):
        labels=arrays(settings,kind)
        for mode in ('word','any'):
            values=costs(rows,labels,mode)
            scores,train,test=report(rows,values,settings,kind,mode)
            summary.extend(scores)
            for item,a,b in zip(ledger,train,test):
                item[kind+'_'+mode+'_odd']=int(a)
                item[kind+'_'+mode+'_even']=int(b)
    save(out/'scores.tsv',ledger)
    save(out/'summary.tsv',summary)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
