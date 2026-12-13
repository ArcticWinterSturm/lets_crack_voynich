import ctypes as ct
from collections import defaultdict
import sys
import numpy as np
from box.battery import edit_digits as ed
from box.battery import stem_runs as sr
from data_astra import ROOT,ABC,SIGNS,get_lines,lat,message
from delta_vm import verify
lib=ct.CDLL(str(ROOT/'allkeys.so'))
I=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
D=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.scores.argtypes=[ct.c_int,I,I,D,D]
lib.scores.restype=None
un,bi,tri=lat()
cost=np.zeros((18,18,17))
cost[:17,:17]=tri
cost[17,:17]=bi
cost[17,17]=un

def vector(x,rule):
    a=sr.anchor(ed.stem(x),rule)
    edit=ed.edit(x)
    between=int(any(x[i:i+3]==('e','o','d') for i in range(len(x)-2)))
    return a,x.count('e'),between,int(edit.ending=='dy')

def dataset(hand,rule):
    rows=[]
    words=[]
    ids={}
    tags=[]
    total=0
    for page,locus,line in get_lines(hand):
        total+=len(line)-1
        run=[]
        for w,x in line:
            if vector(x,rule)[0]<0:
                if len(run)>1:
                    tags.append((page,locus))
                    rows.append(run)
                run=[]
                continue
            if x not in ids:
                ids[x]=len(words)
                words.append(x)
            run.append(ids[x])
        if len(run)>1:
            tags.append((page,locus))
            rows.append(run)
    return np.array([vector(x,rule) for x in words],dtype=np.int32),rows,tags,words,total

def prepare(v,rows):
    x=np.ascontiguousarray(np.vstack([np.diff(v[r],axis=0) for r in rows]),dtype=np.int32)
    starts=np.zeros(len(x),dtype=np.int32)
    starts[np.cumsum([0]+[len(r)-1 for r in rows[:-1]])]=1
    return x,starts

def read(x,s,key):
    a,e,o,d,z=key
    y=(x@np.array([a,e,o,d])+z)%17
    b=np.where(s,17,np.roll(y,1))
    prev=np.where(s,17,np.roll(b,1))
    return cost[prev,b,y].mean(),y

def fit(data):
    x,s=data
    out=np.empty(17**4)
    lib.scores(len(x),x,s,cost,out)
    idx=int(out.argmax())
    key=(1,idx//4913,idx//289%17,idx//17%17,idx%17)
    assert abs(read(x,s,key)[0]-out[idx])<1e-8
    return key

def control(v,rows,rng,text,err):
    for _ in range(500):
        key=(1,*map(int,rng.integers(17,size=4)))
        pos=v@key[:4]%17
        counts=np.bincount(np.concatenate(rows),minlength=len(v))
        if min(np.bincount(pos,weights=counts,minlength=17))>10:break
    else: raise ValueError('incomplete alphabet')
    bags=[]
    for p in range(17):
        indices=np.flatnonzero(pos==p)
        weights=counts[indices]
        bags.append(iter(rng.choice(indices,size=sum(map(len,rows)),p=weights/weights.sum())))
    out=[]
    wanted=[]
    stream=iter(text)
    for r in rows:
        at=rng.integers(17)
        row=[next(bags[at])]
        target=[]
        for _ in r[1:]:
            letter=next(stream)
            target.append(letter)
            at=(at+letter-key[-1])%17
            row.append(next(bags[at]))
        out.append([int(rng.choice(r)) if rng.random()<err else w for w in row])
        wanted.append(target)
    return out,wanted,key

def trial(hand,rule,seed):
    v,rows,tags,words,total=dataset(hand,rule)
    print(hand,rule,'available',sum(len(r)-1 for r in rows),total,flush=True)
    text=message()
    for i in range(5):
        seq,plain,key=control(v,rows,np.random.default_rng(seed+i),text[i*15001:],.05)
        train=[r for r,(p,l) in zip(seq,tags) if not p%2]
        test=[r for r,(p,l) in zip(seq,tags) if p%2]
        target=np.concatenate([t for t,(p,l) in zip(plain,tags) if p%2])
        got=fit(prepare(v,train))
        score,y=read(*prepare(v,test),got)
        pos=v@got[:4]%17
        assert np.array_equal(verify([pos[r] for r in test],[got[-1]]*len(test)),y)
        print(i,key,got,round(score,3),round(np.mean(y==target),4),flush=True)
        assert np.mean(y==target)>=.75

if __name__=='__main__':
    for hand in '231':
        trial(hand,'tall',int(hand)*20)
