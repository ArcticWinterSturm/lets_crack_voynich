"""Hold readable positions fixed, then check every permutation at a space."""
from itertools import permutations
import re
import numpy as np
from trim import fitted
from contacts import prepare,HERE,Path,paths,accepted,save,read,groups,argparse

MAPS=list(permutations(range(4)))


def run(out):
    code=fitted(out)
    results=[]
    for src in ('zl','it'):
        stats={}
        for loc,words in groups(src,read(src)):
            if loc.startswith(('fRos.','f108v.')):
                continue
            fold=int(re.match(r'f(\d+)',loc)[1])%2
            opts=[]
            for w in words:
                ps=[p for p in paths(w) if accepted(p,code,'trim')]
                a={p[0][0]//17 for p in ps}
                b={(p[-1][0]//17-1)%4 for p in ps}
                opts.append((sum(1<<j for j in a),sum(1<<j for j in b)))
            for restrict in ('readable','unique','endpoints'):
                keep=[i for i,(a,b) in enumerate(opts) if a and
                      (restrict!='unique' or (a.bit_count()==1 and b.bit_count()==1))]
                tab=stats.setdefault((fold,restrict),np.zeros((2,16,16)))
                for i in keep:
                    if i+1 not in keep:
                        continue
                    a,b=opts[i]
                    candidates=[j for j in keep if j!=i]
                    if restrict=='endpoints':
                        # Within this line, compare with other readable words whose
                        # first sign matches that of the actual successor.
                        candidates=[j for j in candidates if prepare([words[j]])[0][0]==prepare([words[i+1]])[0][0]]
                    tab[0,b,opts[i+1][0]]+=1
                    for j in candidates:
                        tab[1,b,opts[j][0]]+=1/len(candidates)
        for (f,mode),tab in sorted(stats.items()):
            for m in MAPS:
                converted=np.array([sum(1<<m[j] for j in range(4) if (b>>j)&1) for b in range(16)])
                seen,expected=tab[:,(converted[:,None]&np.arange(16))>0].sum(axis=1)
                shift=next((x for x in range(4) if all((j+x)%4==m[j] for j in range(4))),'-')
                results.append(dict(src=src,fold='odd' if f else 'even',mode=mode,
                                 order=''.join(str(j+1) for j in m),shift=shift,
                                 sites=int(tab[0].sum()),actual=int(seen),expected=round(expected,3),
                                 surplus=round(seen-expected,3)))
            best=max(results[-24:],key=lambda r:r['surplus'])
            turns=[float(r['surplus']) for r in results[-24:] if r['shift']!='-']
            print(src,f,mode,best['order'],best['surplus'],turns)
    save(out/'turns.tsv',results)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
