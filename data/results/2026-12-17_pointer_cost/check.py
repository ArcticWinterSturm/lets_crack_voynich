"""Backward scalar check and unavoidable outside positions among minimum paths."""
from collections import Counter
import csv
import random
from cost import (HERE,Path,EXAMPLE,menu,geometries,arrays,costs,lines,save,
                  argparse,np,prepare,KEY,FIELDS)
from screen import LINE
from gaps import SIGNS,write


def agree(options):
    cost=min(row[0] for row in options)
    forced=-1
    possible=0
    for v,a,b in options:
        if v==cost:
            forced &= a
            possible |= b
    return cost,forced,possible


def reverse(text,edges,table,d,mode):
    n=len(text)
    future=[None]*(n+1)
    future[n]=[(0,0,0)]*4
    for i in range(n-1,-1,-1):
        v,a,b=agree(future[i+1])
        escape=(v+1,a|(1<<i),b|(1<<i))
        row=[]
        for p,words in enumerate(table):
            options=[escape]
            for k in (1,2,3):
                if i+k<=n and text[i:i+k] in words:
                    options.append(future[i+k][(p+d)%4])
            row.append(agree(options))
        future[i]=[agree(row)]*4 if mode=='any' or i in edges else row
    return agree(future[0])


def summary(out):
    with (out/'summary.tsv').open() as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if r['fold']=='odd']


def setting(r):
    a,b,c,d,e=[r[field] for field in FIELDS]
    return a,b,int(c),int(d),int(e)


def evaluate(rows,key,kind,mode):
    table=list(map(set,menu(key,kind)))
    return [reverse(t,e,table,key[3],mode) for loc,f,t,e in rows]


def check(out):
    rng=random.Random(586)
    picks=rng.sample(geometries(),32)+[EXAMPLE]+[setting(r) for r in summary(out)]
    rows=rng.sample(lines('zl'),40)
    for i,key in enumerate(picks):
        t=write(menu(key,'short'),i%4,key[3],[rng.randrange(17) for _ in range(24)])
        rows.append((str(i),0,t,{0,len(t)}))
    for kind in ('short','relax'):
        labels=arrays(picks,kind)
        for mode in ('word','any'):
            vec=costs(rows,labels,mode)
            for i,key in enumerate(picks):
                result=evaluate(rows,key,kind,mode)
                assert [v for v,a,b in result]==vec[:,i].tolist()
                assert vec[40+i,i]==0
            print(kind,mode,vec.size,'scalar checks',len(picks),'planted')
    t,e=prepare(LINE)
    assert reverse(t,e,list(map(set,KEY)),1,'word')==(0,0,0)
    print('I585 passed')


def run(out):
    check(out)
    results=[]
    detail=[]
    for src in ('zl','it'):
        rows=lines(src)
        for info in summary(out):
            kind,mode=info['table'],info['mode']
            key=setting(info)
            for choice,key0,kind0 in [('chosen',key,kind),('I585',EXAMPLE,'frozen')]:
                if choice=='I585' and kind=='short':
                    continue
                actual=evaluate(rows,key0,kind0,mode)
                for f in (1,0):
                    total=Counter()
                    forced=Counter()
                    possible=Counter()
                    cost=full=0
                    for (_,fold,t,e),(v,a,b) in zip(rows,actual):
                        if f!=fold:
                            continue
                        total.update(t)
                        cost+=v
                        full+=v==0
                        forced.update(x for i,x in enumerate(t) if (a>>i)&1)
                        possible.update(x for i,x in enumerate(t) if (b>>i)&1)
                    if src=='zl' and choice=='chosen' and f:
                        assert cost==int(info['chosen'])
                    prefix=dict(src=src,table=kind0,mode=mode,fold='odd' if f else 'even')
                    missing=sum(v for x,v in total.items() if x not in SIGNS)
                    results.append(dict(**prefix,signs=total.total(),outside=cost,full=full,
                                        forced=forced.total(),absent=missing))
                    for x,n in total.most_common():
                        detail.append(dict(**prefix,sign=x,count=n,forced=forced[x],possible=possible[x]))
                    if not f:
                        print(*results[-1].values(),forced.most_common(7),flush=True)
    save(out/'test.tsv',results)
    save(out/'signs.tsv',detail)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
