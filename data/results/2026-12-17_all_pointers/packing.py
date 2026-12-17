"""Find maximum disjoint coverage, independent of input, including a q-free test."""
from pointer import (ALL,PINK,HIT,NEAR,SIGNS,N,HERE,Path,np,read,save,
                     options,product,argparse,Counter,A,CELLS,SPLIT,csv)
from functools import lru_cache
import random


def runs(words):
    for (loc,pos) in words:
        if (loc,pos-1) in words:
            continue
        chain=[]
        while (loc,pos) in words:
            chain.extend(SPLIT.findall(words[loc,pos][1]))
            pos+=1
        yield chain


def templates(arms,kind):
    idx=(NEAR if kind=='near' else HIT)[(CELLS[:,None]+arms)%A]
    n=int(kind[-1]) if kind.startswith('skip') else len(arms)
    rows=set()
    for raw in idx[(idx>=0).sum(axis=1)>=n]:
        row=tuple(int(j) for j in raw if j>=0)
        for t in (row,row[::-1]):
            for k in range(len(t)):
                rows.add(t[k:]+t[:k])
    return sorted(rows)


def match(text,rows,mode,errors):
    # Bit j denotes a cursor just before sign j. A blank is a hard barrier.
    size=len(text)
    v=np.array(text,dtype=object)
    labels={s:int.from_bytes(np.packbits(v==s,bitorder='little'),'little')
            for s in set(text) if s!='#'}
    start=sum(labels.values())
    @lru_cache(None)
    def choices(i):
        by={}
        for w in options(i,mode):
            mask=start
            for j,s in enumerate(w):
                mask&=labels.get(s,0)>>j
            if mask:
                by[len(w)]=by.get(len(w),0)|mask
        return sorted(by.items())
    ends={}
    for row in rows:
        if errors:
            assert mode=='one'
            exact=start
            relaxed=0
            for i in row:
                keep=labels.get(SIGNS[i],0)
                relaxed=((relaxed&keep)|(exact&start))<<1
                exact=(exact&keep)<<1
            ends[len(row)]=ends.get(len(row),0)|exact|relaxed
            continue
        cur={0:start}
        for i in row:
            nxt={}
            for n,prior in cur.items():
                for width,mask in choices(i):
                    both=prior&mask
                    if both:
                        nxt[n+width]=nxt.get(n+width,0)|(both<<width)
            cur=nxt
            if not cur:
                break
        for n,bits in cur.items():
            ends[n]=ends.get(n,0)|bits
    choices.cache_clear()
    union=0
    best=[0]*(size+1)
    lengths=[[] for _ in best]
    for n,bits in ends.items():
        for j in range(1,n+1):
            union|=bits>>j
        flags=np.unpackbits(np.frombuffer(bits.to_bytes((size+8)//8,'little'),dtype=np.uint8),bitorder='little')
        for j in np.flatnonzero(flags):
            lengths[int(j)].append(n)
    for j in range(1,size+1):
        best[j]=best[j-1]
        for n in lengths[j]:
            best[j]=max(best[j],best[j-n]+n)
    assert best[-1]<=union.bit_count()<=start.bit_count()
    return dict(total=start.bit_count(),local=union.bit_count(),packed=best[-1],
                fraction=round(best[-1]/start.bit_count(),5),q=(labels.get('q',0)&union).bit_count())


def run(out):
    chains=list(runs(read('zl')))
    streams={drop:[s for line in chains for s in line+['#'] if not (drop and s=='q')] for drop in (False,True)}
    with (out/'rates.tsv').open() as f:
        expected={(r['arms'],r['contact'],r['pieces']):int(r['covered'])
                  for r in csv.DictReader(f,delimiter='\t') if r['sample']=='zl'}
    with (out/'relax.tsv').open() as f:
        extra={(int(r['arms']),r['kind']):int(r['hits']) for r in csv.DictReader(f,delimiter='\t') if r['order']=='round'}
    report=[]
    for label,arms in [('pink',PINK),('seven',ALL)]:
        for kind,mode,errors in [('near','one',0),('near','one',1),('near','forward',0),
                                 ('near','free',0),('skip2','free',0),('skip1','free',0)]:
            if len(arms)==7 and kind=='skip1':
                continue
            rows=templates(arms,kind)
            rng=random.Random(581)
            known=[]
            for row in rng.choices(rows,k=50):
                block=[s for j in row for s in rng.choice(options(j,mode))]
                if errors:
                    block[rng.randrange(len(block))]='?'
                known.extend(block)
            assert match(known,rows,mode,errors)['packed']==len(known)
            for drop,text in streams.items():
                r=match(text,rows,mode,errors)
                if not drop and not errors:
                    assert r['q']==(expected[label,kind,mode] if kind=='near' else extra[len(arms),kind])
                row=dict(arms=label,contact=kind,pieces=mode,errors=errors,remove_q=int(drop),**r)
                print(*row.values(),flush=True)
                report.append(row)
    save(out/'packing.tsv',report)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
