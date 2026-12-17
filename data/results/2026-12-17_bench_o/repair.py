"""Both one-exception repairs, all homes, and a held comparison of qo with cho."""
from o_transfer import full
from reader import ROOT,Path,ABC,LETTERS,save,argparse,steps,row_for,csv,Counter
from contact import WHEEL,contact
from compare import panels,index,BASE,np,re


def physical(out):
    for j,r,w in [(17,1,'o'),(31,1,'o'),(49,1,'e'),(9,3,'e')]:
        unit=WHEEL.on_spoke(j-1)[r]
        assert unit.signs[unit.under]==w
        print(j,r,''.join(unit.signs),unit.under,w)
    homes=[]
    for key in (1,2):
        for fix in ('o','e'):
            tables=[]
            demo=[]
            for offset in range(68):
                switch=offset%17==8
                d={'k':(18 if key==1 else 35)-1,'t':36,'p':37,'f':10,'ch':38,'q':52,
                   'o':16 if switch and fix=='o' else 30,'e':(8+offset)%68 if switch and fix=='e' else 48}
                assert len({j%17 for j in d.values()})==8
                row=row_for(offset,d,False)
                assert {w for p,j,w in row.values()}==set(ABC)
                inv={}
                for i,(p,j,w) in sorted(row.items()):
                    assert w in contact(p,j,False) or (w,j) in [('p',37),('f',10)]
                    assert i==p%17 and j==d.get(w,j)
                    inv[w]=j+1
                    demo.append(dict(start=(offset+30)%68+1,input=LETTERS[i],spoke=p+1,unit=w,after=j+1))
                tables.append((row,inv))
            if key==1 and fix=='o':
                save(out/'home31.tsv',sorted(demo,key=lambda r:(r['start'],r['input'])))
            for h in range(1,69):
                forward=steps(h-1,0)[0]
                for s in range(68):
                    assert all(forward[s][p]==j for p,j,w in tables[(s+1-h)%68][0].values())
                def after(s):
                    return tables[(s-h)%68][1]['o']
                homes.append(dict(key=key,fix=fix,home=h,qo=after(53),cho=after(39),
                                  distinct=int(after(53)!=after(39))))
            print(key,fix,'homes',[(r['home'],r['qo'],r['cho']) for r in homes if r['key']==key and r['fix']==fix and r['distinct']])
    save(out/'homes.tsv',homes)


def assess(out):
    stats=[]
    for panel,data in panels().items():
        cases=[]
        for (prefix,x,s),records in index(data,BASE).items():
            if prefix not in ('qo','cho'):
                continue
            for page,_,loc,m,w in records:
                f=re.match('f[0-9]+',page)[0] if page!='fRos' else page
                cases.append((f,prefix,x,int(m=='cXh')))
        for distinct in (False,True):
            def label(p,x):
                return x,17 if distinct and p=='cho' else 31
            totals=Counter((label(p,x),y) for f,p,x,y in cases)
            held=Counter((f,label(p,x),y) for f,p,x,y in cases)
            floor=sum(min(totals[k,0],totals[k,1]) for k in {a for a,y in totals})
            misses=0
            bits=0
            for f,p,x,y in cases:
                k=label(p,x)
                a,b=(totals[k,i]-held[f,k,i] for i in [0,1])
                misses+=int((b>a)!=y)
                bits-=np.log2(((b if y else a)+0.5)/(a+b+1))
            stats.append(dict(sample=panel,distinct=int(distinct),n=len(cases),minimum_errors=floor,
                              held_errors=misses,held_bits=round(bits/len(cases),6)))
    save(out/'classification.tsv',stats)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    out=p.parse_args().out
    physical(out)
    assess(out)
