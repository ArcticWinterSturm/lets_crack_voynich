"""Other fixed reset pairs under the same phase exception. Verify counts directly."""
from echo import ROOT,Path,BASE,PAIRS,ABC,panels,save,argparse,tokens,product,key_at,Counter,csv
import re


def run(out):
    homes=[]
    for a,b in PAIRS:
        possible=[]
        for h in range(1,69):
            if (BASE[b]-h)%17!=8:
                continue
            possible.append(h)
            for k in (1,2):
                inv=key_at(k,h)
                s=inv[1,a][1]
                t=inv[1,b][1]
                assert inv[s,'o'][0]==inv[t,'o'][0]
                assert inv[s,'o'][1]==31 and inv[t,'o'][1]==17
                for x,y in PAIRS:
                    assert inv[31,x][0]==inv[17,y][0]
        homes.append((a,b,possible))
    rows=[]
    for sample,words in panels().items():
        trigrams=Counter()
        direct=Counter()
        for _,w,_ in words.values():
            u=tokens(w,'expand')
            trigrams.update((a,b) for a,o,b in zip(u,u[1:],u[2:]) if o=='o' and b in ABC)
            raw=re.sub(r'c([ktpf])h',r'\1ch',w)
            for item in ('qok','chop','qoke','chopk','qokee','chopkk'):
                direct[item]+=raw.count(item)
        assert trigrams['q','k']==direct['qok'] and trigrams['ch','p']==direct['chop']
        for a,b,options in homes:
            for x,y in PAIRS:
                left=sum(trigrams[a,v] for v in ABC)
                right=sum(trigrams[b,v] for v in ABC)
                rows.append(dict(sample=sample,homes=' '.join(map(str,options)),first=a+'o',second=b+'o',
                                 path1=a+'o'+x,path2=b+'o'+y,n1=left,n2=right,hits1=trigrams[a,x],hits2=trigrams[b,y],
                                 gap=round(trigrams[a,x]/left-trigrams[b,y]/right,6) if left and right else '-'))
        with (out/'rates.tsv').open() as f:
            r=next(r for r in csv.DictReader(f,delimiter='\t') if r['sample']==sample and r['mode']=='expand')
            for item,count in direct.items():
                assert int(r[item])==count
    save(out/'related.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
