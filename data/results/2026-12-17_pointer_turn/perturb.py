"""Refit the home on odd folios for the selected schedule and perturbed pointer directions."""
from turn import ROOT,OLD,Path,code,read,variant,samples,measurements,select,line,save,csv,argparse,np


def run(out):
    data=samples(variant(read('zl'),'Xch'))
    rows=[]
    with (OLD/'trials.tsv').open() as f:
        for i,row in enumerate(csv.DictReader(f,delimiter='\t')):
            if i>=40:
                break
            arms=tuple(map(int,row['angles'].split(',')))
            table=code('follow',2,'free',arms)
            score=measurements(data,table,1)
            h=select(score)
            r=line('follow',2,'free',1,h,score)
            rows.append(dict(draw=i,arms=row['angles'],**r))
            if i%10==0:
                print(i,h,r['odd_run'],r['even_run'],flush=True)
    save(out/'perturb.tsv',rows)
    for k in ['odd_run','even_run','even_word']:
        v=[r[k] for r in rows]
        print(k,v[0],np.median(v[1:]),sum(a>=v[0] for a in v[1:]),'of 39')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
