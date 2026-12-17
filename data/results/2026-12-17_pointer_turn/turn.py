"""Simultaneous bitsets for all 3600 outer marks, arbitrary input strings."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'2026-12-17_pointer_streams'))
from inventory import (PINK,SIGNS,RINGS,A,NEAR,HIT,read,variant,SPLIT,options,np,save,
                       Counter,defaultdict,argparse,lru_cache,random,csv,re,OLD,N)
from itertools import product

PERIOD=4
M=np.array(RINGS[2].middles).reshape(4,17)
assert tuple(M[:,4])==PINK
assert len(set(tuple('f' if t=='p' else t for t in RINGS[2].texts[j:j+17]) for j in range(0,68,17)))==1
FULL=(1<<A)-1
FAMILIES=[(g,o) for g in ['fixed','follow'] for o in range(4)]+[('any',0)]


def copies(g,o,p):
    return range(4) if g=='any' else [(o+(p if g=='follow' else 0))%4]


def labels(h,g,o,p,mode,arms=PINK):
    row=[set() for _ in range(17)]
    for k in copies(g,o,p):
        for x,m in enumerate(M[k]):
            j=int(NEAR[(h+arms[p]-m)%A])
            row[x].update(options(j,mode))
    return list(map(sorted,row))


@lru_cache(None)
def direct(mode):
    base=defaultdict(int)
    for i,j in enumerate(NEAR):
        for w in options(int(j),mode):
            base[w]|=1<<i
    return base


@lru_cache(maxsize=64)
def one(p,k,mode,arm):
    result={}
    for w,bits in direct(mode).items():
        y=0
        for m in M[k]:
            shift=int((arm-m)%A)
            y|=(bits>>shift)|(bits<<(A-shift))
        result[w]=y&FULL
    return result


def code(g,o,mode,arms=PINK):
    phases=[]
    for p,arm in enumerate(arms):
        individual=[one(p,k,mode,arm) for k in copies(g,o,p)]
        d=defaultdict(int)
        for table in individual:
            for w,x in table.items():
                d[w]|=x
        phases.append(d)
    return phases


def reach(tables,d,text):
    # All starts for a rotating pointer. Static control always uses arm 1.
    phases=range(4) if d else (0,)
    trail=[[FULL]*4]
    for i in range(1,len(text)+1):
        nexts=[0]*4
        for n in range(1,min(3,i)+1):
            t=text[i-n:i]
            earlier=trail[-n]
            for p in phases:
                if earlier[p]:
                    nexts[(p+d)%4]|=earlier[p]&tables[p].get(t,0)
        trail.append(nexts)
        if i>=3 and not any(map(any,trail[-3:])):
            return 0
    a,b,c,e=trail[-1]
    return a|b|c|e


def samples(words):
    groups=defaultdict(Counter)
    for (loc,pos),(page,w,_) in words.items():
        m=re.match('f([0-9]+)',page)
        if not m:
            continue
        split='odd' if int(m[1])%2 else 'even'
        unit=tuple(SPLIT.findall(w))
        groups[split,'word'][unit]+=1
        if (loc,pos-1) in words:
            continue
        seq=[]
        while (loc,pos) in words:
            seq.extend(SPLIT.findall(words[loc,pos][1]))
            pos+=1
        groups[split,'run'][tuple(seq)]+=1
    return groups


def measurements(data,table,d):
    result={}
    for (fold,kind),counts in data.items():
        masks=Counter()
        for text,n in counts.items():
            masks[reach(table,d,text)]+=n
        x=np.zeros(A,dtype=np.int64)
        for mask,n in masks.items():
            if mask:
                x+=n*np.unpackbits(np.frombuffer(mask.to_bytes(A//8,'little'),dtype=np.uint8),
                                    bitorder='little').astype(np.int64)
        result[fold+'_'+kind]=x
    return result


def select(score):
    return max(range(A),key=lambda j:(score['odd_run'][j],score['odd_word'][j]))


def line(g,o,mode,d,h,score):
    return dict(family=g,copy=o,pieces=mode,advance=d,home=h,
                **{k:int(score[k][h]) for k in sorted(score)},
                max_odd_run=int(score['odd_run'].max()),
                max_even_run=int(score['even_run'].max()))


def test():
    rng=random.Random(583)
    count=0
    for g,o in FAMILIES:
        for mode,d in product(('forward','free'),(1,-1,0)):
            tables=code(g,o,mode)
            for _ in range(4):
                h=rng.randrange(A)
                p=rng.randrange(4) if d else 0
                t=()
                for n in range(9):
                    direct_row=labels(h,g,o,p,mode)
                    assert set(w for group in direct_row for w in group)=={w for w,b in tables[p].items() if b>>h&1}
                    t+=rng.choice(direct_row[rng.randrange(17)])
                    p=(p+d)%4
                assert reach(tables,d,t)>>h&1
                count+=1
    print(count,'nine-turn planted strings accepted at the right home')


def run(out):
    test()
    data=samples(variant(read('zl'),'Xch'))
    print({k:v.total() for k,v in data.items()})
    rows=[]
    for mode in ('forward','free'):
        for g,o in FAMILIES:
            table=code(g,o,mode)
            for d in (1,-1,0):
                if not d and g=='follow':
                    continue
                score=measurements(data,table,d)
                h=select(score)
                row=line(g,o,mode,d,h,score)
                rows.append(row)
                print(*row.values(),flush=True)
    save(out/'turn.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
