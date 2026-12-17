"""One inverse row for every continuation after e, granting arbitrary labels."""
from echo import ROOT,SIB,Path,ABC,LETTERS,csv,panels,segment,key_at,follow,save,Counter,product,argparse
from itertools import permutations
from box.plaintext import latin17
import re


def run(out):
    with (SIB.parent/'corpus'/'tokens.tsv').open() as f:
        den=sum(len(r['written']) for r in csv.DictReader(f,delimiter='\t')
                if r['kind']=='P' and r['page'] not in ('f57v','f66r'))
    words=[]
    for _,w,_ in panels()['agreement'].values():
        try:
            segment(ABC,w)
        except ValueError:
            continue
        words.append(w)
    text=''.join(LETTERS[i] for i in latin17.fold((SIB.parent/'period'/'latin_alphita.txt').read_text().lower()))
    n=len(text)
    prefixes=['qoke','qokee','qote','qotee']
    counts={(p,u):sum(w.startswith(p+u) for w in words) for p,u in product(prefixes,'dy')}
    for k in (1,2):
        for h in (11,28,45,62):
            inv=key_at(k,h)
            for p in prefixes:
                assert follow(inv,1,p)[1][-1]==49
    print('denominators',den,n)
    print('d and y needs',counts)
    rows=[]
    for t in ('icum','inum'):
        start=dict(zip(prefixes,('ide','idem',t[:-1],t)))
        hist={}
        for p,w in start.items():
            hist[p]=Counter(text[i+len(w)] for i in range(len(text)-len(w)) if text.startswith(w,i))
            assert hist[p]==Counter(re.findall('(?='+w+'(.))',text))
            print(t,p,w,hist[p].most_common(4))
        for d,y in permutations(LETTERS,2):
            cols={}
            missing=0
            for p,w in start.items():
                lack=0
                for unit,c in [('d',d),('y',y)]:
                    capacity=hist[p][c]*den
                    lack+=max(0,counts[p,unit]*n-capacity)
                    cols[p+unit]=round(capacity/n,3)
                missing+=lack
            rows.append(dict(t=t,d=d,y=y,shortfall=round(missing/n,3),**cols))
        subset=[r for r in rows if r['t']==t]
        print(t,'best',min(subset,key=lambda r:r['shortfall']),'passes',sum(r['shortfall']==0 for r in subset))
    save(out/'next.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
