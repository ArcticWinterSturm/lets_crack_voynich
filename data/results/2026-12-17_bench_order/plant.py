"""Encrypt known languages, contract one order and recover it without seeing the key."""
import random
from order import ROOT,B,Path,csv,re,np,argparse,latin17,UNITS,C,N,LETTERS,measure,save

BOOKS=['latin_bacon_secretum_secretorum','latin_herbarium_egerton747',
       'italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento']


def book(name):
    t=(ROOT.parents[1]/'period'/(name+'.txt')).read_text().lower()
    words=[latin17.fold(w) for w in re.findall('[a-z]+',t)]
    lengths=[len(w) for w in words if w]
    chars=[j for w in words for j in w]
    n=min(len(chars),100000)
    first=np.zeros(len(chars),dtype=bool)
    first[0]=True
    first[np.cumsum(lengths)[:-1]]=True
    return chars[:n],first[:n]


def encrypt(key,h,perm,chars):
    table=[[None]*17 for s in range(68)]
    with (B/f'key_{key}.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            s=(int(r['start'])-1+h-19)%68
            j=perm.index(LETTERS.index(r['input']))
            table[s][j]=(UNITS.index(r['unit']),int(r['after'])-1)
    out=[]
    s=0
    for j in chars:
        v,s=table[s][j]
        out.append(v)
    return np.array(out)


def contract(y,start,order,rng,chars):
    ok=((y[:-1]<4)&(y[1:]==C)) if order=='Xch' else ((y[:-1]==C)&(y[1:]<4))
    marked=np.flatnonzero(ok&~start[1:]&(rng.random(len(ok))<0.5))
    u=y.copy()
    u[marked]=5+y[marked+(order=='chX')]
    for x in range(4):
        assert len({chars[j+1] for j in marked[u[marked]==5+x]})<=1
    mask=np.ones(len(u),dtype=bool)
    mask[marked+1]=False
    ids=np.flatnonzero(mask)
    u=u[ids]
    st=start[ids]
    a=np.roll(u,1)
    b=np.roll(u,-1)
    left=a.copy()
    right=b.copy()
    left[0]=right[-1]=-1
    a[st]=-1
    b[np.roll(st,-1)]=-1
    dummy=np.zeros_like(u)
    arr=np.array([ids//1000,dummy,dummy,u,a,b,dummy,dummy,left,right])
    return arr[:,u<=8]


def run(out):
    stats=[]
    for bi,name in enumerate(BOOKS):
        chars,start=book(name)
        for key in (1,2):
            for h in (19,32):
                for i in range(8):
                    perm=list(range(17))
                    if i:
                        random.Random(57600+i).shuffle(perm)
                    y=encrypt(key,h,perm,chars)
                    for order in ['Xch','chX']:
                        seed=576000+1000*bi+100*key+10*(h==32)+i
                        arr=contract(y,start,order,np.random.default_rng(seed),chars)
                        for across in [False,True]:
                            rows,rates=measure(arr,across)
                            r=rows[0]
                            stats.append(dict(book=bi,key=key,home=h,permutation=i,order=order,
                                              panel='across' if across else 'inside',n=r['n'],
                                              gap=r['gap'],correct=int((r['gap'] if order=='Xch' else -r['gap'])>0),
                                              **{w:v['collision'] for w,v in rates.items()}))
    save(out/'plants.tsv',stats)
    for panel in ['inside','across']:
        for order in ['Xch','chX']:
            q=[r for r in stats if r['panel']==panel and r['order']==order]
            print(panel,order,'correct',sum(r['correct'] for r in q),'of',len(q))
            for v in ['gap','n','ckh','cth','cph','cfh']:
                z=[r[v] for r in q if r[v]!='-']
                print(v,len(z),np.round(np.quantile(z,[0,.5,1]),5))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
