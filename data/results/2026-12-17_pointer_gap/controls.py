"""Refit the mark, phase, direction and quarter on the I581 perturbed crosses."""
from scan import (ROOT,Path,X,LEFT,RIGHT,save,argparse,product,FAM,rotate,copies,
                  selected,A,FULL,lru_cache,reach)
from envelope import relaxed
from gaps import PINK,csv,Counter
from inventory import OLD

TARGET=LEFT+X*3+RIGHT
PARTS={TARGET[i:i+j] for i in range(len(TARGET)) for j in (1,2,3)}


@lru_cache(None)
def component(rule,k,n):
    valid,allcodes=relaxed(rule,k)
    outputs={}
    for w in PARTS:
        if len(w)<n:
            continue
        v=allcodes.get(w,0)
        if len(w)>n:
            v&=~allcodes.get(w[:-1],0)
        if v:
            outputs[w]=v
    return valid,outputs


def check(arms):
    hits=[]
    for rule,(g,o) in product(('clip','pair'),FAM):
        a=FULL
        pool=[]
        for p,arm in enumerate(arms):
            opts={}
            for n in (1,2,3):
                valid,data=component(rule,copies(g,o,p)[0],n)
                a&=rotate(valid,arm)
                opts[n]={w:rotate(v,arm) for w,v in data.items()}
            pool.append(opts)
        if not a:
            continue
        for lens in [(1,1,2,2),(2,1,2,2)]:
            tables=[p[n] for p,n in zip(pool,lens)]
            for d in (1,-1):
                mask=reach(tables,d,TARGET)&a
                for h in selected(mask):
                    hits.append((rule,g,o,d,h,''.join(map(str,lens))))
    return hits


def run(out):
    rows=[]
    with (OLD/'trials.tsv').open() as f:
        for i,r in enumerate(csv.DictReader(f,delimiter='\t')):
            arms=tuple(map(int,r['angles'].split(',')))
            got=check(arms)
            if i==0:
                assert arms==PINK
                print(got)
                with (out/'schedules.tsv').open() as h:
                    assert set(got)=={(r['rule'],r['g'],int(r['o']),int(r['d']),int(r['h']),r['lengths'])
                                      for r in csv.DictReader(h,delimiter='\t')}
            rows.append(dict(draw=i,arms=r['angles'],top_short=sum(a[-1]=='1122' for a in got),both=len(got)))
    save(out/'controls.tsv',rows)
    for k in ('top_short','both'):
        v=[r[k] for r in rows]
        print(k,v[0],'controls any',sum(x>0 for x in v[1:]),'at least as many',sum(x>=v[0] for x in v[1:]),'of',len(v)-1)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
