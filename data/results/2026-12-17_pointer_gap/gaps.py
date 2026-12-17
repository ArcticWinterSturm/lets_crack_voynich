"""Read the remainder of a pair when the ray passes between its two items."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'2026-12-17_pointer_turn'
sys.path.insert(0,str(OLD))
from turn import (PINK,M,A,NEAR,HIT,SIGNS,N,save,argparse,np,random,Counter,defaultdict,
                  samples,read,variant,reach,SPLIT,re,csv,copies,product,lru_cache)
from pointer import R,MID,BEGIN,sites
from longer import contains
from inventory import runs

ITEM=np.repeat(np.arange(len(R.texts)),list(map(len,R.signs)))
EDGE=(ITEM[NEAR]!=ITEM[(NEAR+1)%N])
AFTER=(np.arange(A)-MID[NEAR]+A//2)%A-A//2>0
BETWEEN=EDGE&AFTER&(R.item<0)
MOTION=['fixed','follow']


def details(h,g,o,p,arms=PINK):
    k=copies(g,o,p)[0]
    return (h+arms[p]-M[k])%A


def raw_cells(cells,mode):
    j=NEAR[cells]
    clip=BETWEEN[cells] if mode!='pair' else np.zeros(len(j),dtype=bool)
    start=(j+clip)%N
    lengths=2-clip.astype(int)
    if mode=='skip':
        lengths[:]=2
    if mode=='end':
        lengths=np.minimum(lengths,BEGIN[ITEM[start]+1]-start)
    if mode=='short':
        lengths[:]=1
    return start,lengths


def pieces(cells,mode='clip',limit=3):
    start,minimum=raw_cells(cells,mode)
    full=[tuple(SIGNS[(j+i)%N] for i in range(limit)) for j in start]
    hist=Counter(w[:i] for w in full for i in range(1,limit+1))
    out=[]
    for w,n in zip(full,minimum):
        for size in range(n,limit+1):
            if hist[w[:size]]==1:
                out.append(w[:size])
                break
        else:
            return None
    return out


def key(h=2013,g='follow',o=0,mode='clip',limit=3,arms=PINK):
    return [pieces(details(h,g,o,p,arms),mode,limit) for p in range(4)]


def decode(tables,p,d,t):
    result=[]
    i=0
    while i<len(t):
        choices=[j for j,w in enumerate(tables[p]) if t[i:i+len(w)]==w]
        if len(choices)!=1:
            return None
        x=choices[0]
        result.append(x)
        i+=len(tables[p][x])
        p=(p+d)%4
    return result


def write(tables,p,d,slots):
    return sum((tables[(p+i*d)%4][x] for i,x in enumerate(slots)),())


def test(tables):
    rng=random.Random(584)
    for t in tables:
        assert len(t)==len(set(t))==17
        assert not any(a!=b and a[:len(b)]==b for a in t for b in t)
    for p,d in product(range(4),[1,-1]):
        plain=list(range(17))*4+[rng.randrange(17) for _ in range(500)]
        assert decode(tables,p,d,write(tables,p,d,plain))==plain


def report(out):
    rows=[]
    for h in (2013,2014):
        for mode in ('pair','clip','skip','end','short'):
            tables=key(h,mode=mode)
            if not all(tables):
                print(h,mode,'blocked',[(p+1) for p,t in enumerate(tables) if not t])
                continue
            test(tables)
            print(h,mode,Counter(len(w) for t in tables for w in t),
                  [''.join(write(tables,p,1,[0,4,3,6])) for p in range(4)])
            for p,t in enumerate(tables):
                cells=details(h,'follow',0,p)
                for x,(a,w) in enumerate(zip(cells,t)):
                    j=NEAR[a]
                    pair=SIGNS[j]+SIGNS[(j+1)%N]
                    rows.append(dict(h=h,rule=mode,arm=p+1,slot=x+1,cell=a,nearest=MID[j],
                                     item=R.texts[ITEM[j]],pair=pair,gap=int(BETWEEN[a]),output=''.join(w)))
    save(out/'keys.tsv',rows)
    tables=key()
    if all(tables):
        for p,t in enumerate(tables):
            print(p+1,*map(''.join,t))
        for s in ['qokeedy','yqokeedy','qokeedy'*3,'qokedy','qokeey','qokaiin','qokaldar','qotey','sheeal']:
            t=tuple(SPLIT.findall(s))
            print(s,[(p+1,d,a) for p,d in product(range(4),(1,-1)) if (a:=decode(tables,p,d,t)) is not None],
                  [contains(tables,d,t) for d in (1,-1)])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    report(p.parse_args().out)
