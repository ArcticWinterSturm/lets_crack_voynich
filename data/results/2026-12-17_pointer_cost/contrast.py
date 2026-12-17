"""Sensitivity to the two target words and to the one permitted exception."""
from collections import Counter
from contacts import (HERE,Path,POOLS,accepted,data,fit,paths,label,Q,show,save,argparse)

PAIR={'qokain','qokaiin'}


def apply(counts,code,free):
    return sum(n for w,n in counts.items() if any(accepted(p,code,free) for p in paths(w)))


def run(out):
    even,odd=data('zl')
    rows=[]
    for case,drop,exclude in [('excludeQ',False,Q),('omitPair',True,None)]:
        counts=Counter({w:n for w,n in odd.items() if not drop or w not in PAIR})
        code,free=fit(counts,True,exclude)
        rows.append(dict(case=case,free=label(free),train=apply(counts,code,free),
                         even=apply(even,code,free),pair=apply({w:even[w] for w in PAIR},code,free),
                         code=' '.join('*' if j==free else ''.join(POOLS[j][k]) for j,k in enumerate(code))))
        print(rows[-1],flush=True)
    save(out/'contrast.tsv',rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
