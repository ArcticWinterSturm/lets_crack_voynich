"""Recode benches and refit the optimistic word-boundary model."""
from collections import Counter
from check import HERE, Path, geometries, arrays, lines, costs, FIELDS, setting, summary, save, argparse, np
from gaps import SIGNS


def run(out):
    settings=geometries()
    labels=arrays(settings,'relax')
    result=[]
    for src,bench in [('zl','X'),('zl','Xch'),('zl','chX'),('it','literal'),('it','X')]:
        rows=lines(src,bench)
        values=costs(rows,labels,'word')
        for fold in (1,0):
            group=np.array([f==fold for l,f,t,e in rows])
            counts=Counter(x for l,f,t,e in rows if f==fold for x in t)
            scores=values[group].sum(axis=0)
            if fold:
                winner=int(scores.argmin())
            best=int(scores.argmin())
            record=dict(src=src,bench=bench,fold='odd' if fold else 'even',
                        signs=counts.total(),absent=sum(n for x,n in counts.items() if x not in SIGNS),
                        **dict(zip(FIELDS,settings[best])),minimum=int(scores[best]),
                        trained=int(scores[winner]),mark175=int(scores[settings.index(setting(summary(out)[0]))]),
                        per_line=int(values[group].min(axis=1).sum()))
            result.append(record)
            print(*record.values(),flush=True)
    save(out/'variants.tsv',result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
