"""Fit every deterministic schedule on odd folios. Compare triples with unrestricted choices."""
from scan import (ROOT,Path,tables,partial,MODES,FAM,X,product,selected,save,argparse)
from gaps import samples,read,variant,reach,key,decode,Counter
from turn import measurements


def run(out):
    data=samples(variant(read('zl'),'Xch'))
    print({k:v.total() for k,v in data.items()})
    rows=[]
    for mode,(g,o) in product(MODES,FAM):
        alive,t=tables(mode,g,o)
        if not alive:
            continue
        for d in (1,-1):
            score=measurements(data,t,d)
            triple=reach(t,d,X*3)
            for h in selected(alive):
                rows.append(dict(rule=mode,family=g,offset=o,d=d,h=h,triple=int(triple>>h&1),
                                 **{k:int(score[k][h]) for k in sorted(score)}))
    save(out/'general.tsv',rows)
    summary=[]
    for mode in MODES:
        for require in [False,True]:
            group=[r for r in rows if r['rule']==mode and (not require or r['triple'])]
            if not group:
                continue
            r=max(group,key=lambda r:(r['odd_run'],r['odd_word'],-r['h']))
            t=key(r['h'],r['family'],r['offset'],mode)
            for kind in ['word','run']:
                hist=data['even',kind]
                ok=sum(n for w,n in hist.items() if any(decode(t,p,r['d'],w) is not None for p in (0,1,2,3)))
                assert ok==r['even_'+kind]
            s=dict(require=int(require),**r,keys=len(group),best_even=max(v['even_run'] for v in group))
            summary.append(s)
            print(*s.values(),flush=True)
    save(out/'winners.tsv',summary)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
