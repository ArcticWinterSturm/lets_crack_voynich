"""Simultaneous short copies on the drawn outer ring, anchored at its only q."""
import argparse,csv,sys,re
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
from itertools import product,permutations
import numpy as np
from box.wheel import angle_rings as angle

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-17_bench_literal'))
from literal import read,save
RINGS=angle.load()
R=RINGS[1]
A=angle.CELLS
PINK=tuple(m[0] for t,m in zip(RINGS[2].texts,RINGS[2].middles) if t=='v')
GREEN=(R.middles[0][0],RINGS[3].middles[-1][0],RINGS[4].middles[1][0])
assert PINK==(3297,651,1550,2355) and GREEN==(3091,2939,3071)
QUARTER=tuple((PINK[0]+900*i)%A for i in range(4))
ALL=tuple(sorted(PINK+GREEN,key=lambda x:(x-PINK[0])%A))
SIGNS=tuple(s for word in R.signs for s in word)
N=len(SIGNS)
assert SIGNS.count('q')==1
Q=SIGNS.index('q')
MID=np.array([v for m in R.middles for v in m])
CELLS=np.arange(A)
NEAR=np.argmin(abs((CELLS[:,None]-MID+A//2)%A-A//2),axis=1)
BEGIN=np.cumsum([0]+[len(m) for m in R.signs])
HIT=np.where((R.sign<0)|(R.item<0),-1,BEGIN[R.item]+R.sign)
MAX=3*7
SPLIT=re.compile('ch|sh|.')


def sites(words):
    for (loc,pos),(page,w,_) in words.items():
        if (loc,pos-1) in words:
            continue
        signs=[]
        tags=[]
        while (loc,pos) in words:
            word=words[loc,pos][1]
            units=SPLIT.findall(word)
            tags.extend((f'{loc}.{pos}',word,i) for i in range(len(units)))
            signs.extend(units)
            pos+=1
        for n,s in enumerate(signs):
            if s=='q':
                yield (*tags[n],tuple(signs[max(0,n-MAX):n][::-1]),tuple(signs[n+1:n+1+MAX]))


class Index:
    def __init__(self,sites):
        self.sites=list(sites)
        self.full=(1<<len(self.sites))-1
        self.mask=[defaultdict(int),defaultdict(int)]
        for i,row in enumerate(self.sites):
            for side,letters in enumerate(row[-2:]):
                for j,s in enumerate(letters):
                    self.mask[side][j,s]|=1<<i

    def extend(self,side,blocks,partial,keep):
        # Paths at the same consumed length can be joined by bitwise union.
        states={0:keep}
        for choices in [(partial,),*blocks]:
            nxt=defaultdict(int)
            for start,bits in states.items():
                for w in choices:
                    found=bits
                    for j,s in enumerate(w,start):
                        found&=self.mask[side].get((j,s),0)
                        if not found:
                            break
                    if found:
                        nxt[start+len(w)]|=found
            if not nxt:
                return 0
            states=nxt
        out=0
        for b in states.values():
            out|=b
        return out


@lru_cache(None)
def options(i,mode):
    if i<0:
        return ()
    lengths={'one':[1],'two':[2],'three':[3]}.get(mode,[1,2,3])
    cuts=set()
    for n in lengths:
        offsets=range(n) if mode in ['free','omit_v'] else [0]
        for j in offsets:
            for d in [1,-1] if mode in ['free','omit_v'] else [1]:
                if mode=='omit_v':
                    circle=[u for t in range(N) if (u:=SIGNS[(i+t*d)%N])!='v']
                    cuts.add(tuple(circle[t] for t in range(-j,n-j)))
                else:
                    cuts.add(tuple(SIGNS[(i+t*d)%N] for t in range(-j,n-j)))
    return tuple(sorted(cuts))


@lru_cache(None)
def table(mode):
    return np.array([any('q' in w for w in options(i,mode)) for i in range(N)]+[False])


def settings(arms,kind,mode):
    at=NEAR if kind=='near' else HIT
    idx=at[(CELLS[:,None]+arms)%A]
    good=table(mode)[idx].any(axis=1)
    needed=int(kind[-1]) if kind.startswith('skip') else len(arms)
    good&=(idx>=0).sum(axis=1)>=needed
    groups={}
    for i in np.flatnonzero(good):
        groups.setdefault(tuple(map(int,idx[i])),int(i))
    return groups


def solve(index,arms,kind,mode,order='round',ledger=None):
    matched=0
    groups=settings(arms,kind,mode)
    for row,turn in groups.items():
        picks=[options(j,mode) if j>=0 else ((),) for j in row]
        for k,variants in enumerate(picks):
            for target in variants:
                if 'q' not in target:
                    continue
                q=target.index('q')
                around=tuple(range(len(arms)))
                if order=='round':
                    orders=[d[i:]+d[:i] for d in (around,around[::-1]) for i in around]
                else:
                    orders=permutations(around)
                for seq in orders:
                    cut=seq.index(k)
                    left=[tuple(w[::-1] for w in picks[j]) for j in seq[:cut][::-1]]
                    right=[picks[j] for j in seq[cut+1:]]
                    bits=index.extend(0,left,target[:q][::-1],index.full^matched)
                    if bits:
                        bits=index.extend(1,right,target[q+1:],bits)
                    matched|=bits
                    if ledger is not None:
                        while bits:
                            i=(bits&-bits).bit_length()-1
                            bits&=bits-1
                            _,_,_,a,b=index.sites[i]
                            def witness(chain,letters):
                                for w in product(*chain):
                                    t=sum(w,())
                                    if t==letters[:len(t)]:
                                        return w
                                raise AssertionError
                            x=witness(left,a[q:])
                            y=witness(right,b[len(target)-q-1:])
                            output=[w[::-1] for w in x[::-1]]+[target]+list(y)
                            full=sum(output,())
                            j=sum(map(len,x))+q
                            assert full[:j][::-1]==a[:j] and full[j+1:]==b[:len(full)-1-j]
                            ledger[i]=(turn,','.join(str(v+1) for v in seq),' '.join(map(''.join,output)))
    return matched,len(groups)


def run(out):
    print(angle.fingerprint(),N,'signs')
    hits=[]
    for a in PINK:
        hits.append((R.texts[R.item[a]],SIGNS[HIT[a]]))
    assert hits==[('soeos','s'),('ofol','o'),('pchchy','ch'),('okal','k')]
    print(PINK,hits,GREEN)
    stats=[]
    ledger=[]
    for sample in ['zl','it']:
        ix=Index(sites(read(sample)))
        for label,arms in [('pink',PINK),('quarter',QUARTER),('seven',ALL)]:
            wide=sum(1<<i for i,(*_,a,b) in enumerate(ix.sites) if min(len(a),len(b))>=3*len(arms)-1)
            for kind,mode in [('hit','one'),('hit','forward'),('near','one'),('near','two'),
                              ('near','three'),('near','forward'),('near','free'),('near','omit_v')]:
                log={} if mode=='free' else None
                mask,n=solve(ix,arms,kind,mode,ledger=log)
                stats.append(dict(sample=sample,arms=label,contact=kind,pieces=mode,settings=n,
                                  covered=mask.bit_count(),sites=len(ix.sites),interior=(wide&mask).bit_count(),
                                  interior_sites=wide.bit_count()))
                if log is not None:
                    assert len(log)==mask.bit_count()
                    for i,(loc,w,j,a,b) in enumerate(ix.sites):
                        turn,seq,blocks=log.get(i,('-','-','-'))
                        ledger.append(dict(sample=sample,arms=label,location=loc,word=w,index=j,
                                           left=''.join(a[::-1]),right=''.join(b),turn_cell=turn,
                                           arm_order=seq,pieces=blocks))
                if sample=='zl' or mode=='free':
                    print(*stats[-1].values())
    save(out/'rates.tsv',stats)
    save(out/'sites.tsv',ledger)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
