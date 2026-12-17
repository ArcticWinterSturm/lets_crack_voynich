"""Minimum substitutions among maximum packings and matched angular perturbations."""
from packing import PINK,templates,match,runs,read,HERE,Path,SIGNS,argparse,save,csv
from collections import defaultdict
from statistics import median
import random


def cost(lines):
    exact={tuple(SIGNS[i] for i in row) for row in templates(PINK,'near')}
    near={t[:j]+('*',)+t[j+1:] for t in exact for j in range(4)}
    signs=changes=0
    for line in lines:
        dp=[(0,0)]
        for i in range(1,len(line)+1):
            best=dp[-1]
            if i>=4:
                t=tuple(line[i-4:i])
                if t in exact or any(t[:j]+('*',)+t[j+1:] in near for j in range(4)):
                    n,c=dp[i-4]
                    best=max(best,(n+4,c-int(t not in exact)))
            dp.append(best)
        signs+=dp[-1][0]
        changes-=dp[-1][1]
    return signs,changes


def run(out):
    lines=list(runs(read('zl')))
    full,changes=cost(lines)
    print('one substitution per four, maximum coverage and minimum changes',full,changes,flush=True)
    assert full==131328 and changes>=(full-27464)//4
    sample=random.Random(2581).sample(lines,320)
    text=[s for line in sample for s in line+['#']]
    report=[]
    with (out/'trials.tsv').open() as f:
        for i,row in enumerate(csv.DictReader(f,delimiter='\t')):
            if i>=40:
                break
            arms=tuple(map(int,row['angles'].split(',')))
            for kind in ['near','skip2']:
                r=match(text,templates(arms,kind),'free',0)
                report.append(dict(draw=i,arms=row['angles'],kind=kind,**r))
    save(out/'sensitivity.tsv',report)
    for kind in ['near','skip2']:
        sub=[r for r in report if r['kind']==kind]
        print(kind,sub[0])
        for col in ['packed','q']:
            x=[r[col] for r in sub]
            print(col,'median',median(x[1:]),'at least as high',sum(v>=x[0] for v in x[1:]),'of 39')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
