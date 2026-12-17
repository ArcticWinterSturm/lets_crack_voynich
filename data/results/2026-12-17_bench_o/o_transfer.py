"""Leave one folio out and check legal common positions independently."""
from compare import ROOT,Path,Counter,defaultdict,save,BASE,panels,index,argparse,product,re,np,sys
from reader import ABC,steps,csv
from contact import contact
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def full(key,h,s,fixed):
    desired={'k':18 if key==1 else 35,'t':37,'p':38,'f':11,'ch':39,'q':53,**fixed}
    mat=np.zeros((17,17),dtype=np.int8)
    for p,j in enumerate(steps(h-1,0)[0][s-1]):
        for w in set(contact(p,j,False))|{10:{'f'},37:{'p'}}.get(j,set()):
            if w in ABC and desired.get(w,j+1)==j+1:
                mat[p%17,ABC.index(w)]=1
    return min(maximum_bipartite_matching(csr_matrix(mat)))>=0


def physical(out):
    with (out/'reach.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            key,h=int(r['key']),int(r['home'])
            for col,s in (('after_q',53),('after_ch',39)):
                assert [v for v in range(1,69) if full(key,h,s,{r['unit']:v})]==list(map(int,r[col].split()))
    for key,h in product((1,2),(19,32)):
        for f in ({'o':31},{'e':49},{'o':31,'e':49}):
            ok=[s for s in range(1,69) if full(key,h,s,f)]
            print(key,h,f,len(ok))


def independent(out):
    with (out/'pairs.tsv').open() as f:
        pairs=Counter((r['sample'],r['first'],r['second'],int(r['delta'])) for r in csv.DictReader(f,delimiter='\t') if r['edit']=='o')
    with (ROOT.parent/'2026-12-17_bench_literal'/'windows.tsv').open() as f:
        data=defaultdict(list)
        for r in csv.DictReader(f,delimiter='\t'):
            if r['form'] not in BASE:
                continue
            word=r['word']
            end=len(word)-len(r['tail'].replace('$',''))-3
            p=word[:end]
            if p.endswith(('ch','sh','cho','sho')):
                other=p.endswith('o')
                data[r['sample'],r['loc'].split('.')[0],p[:-1] if other else p,r['x'],r['tail']].append((other,r['loc'],int(r['form']=='cXh')))
    want=Counter()
    for (sample,*_),rows in data.items():
        for (u,a,m),(v,b,n) in product(rows,repeat=2):
            if not u and v:
                want[sample,a,b,m-n]+=1
    assert want==Counter({k:v for k,v in pairs.items() if k[0] in ('zl','it','manual')})
    print('independent pairs',want.total())


def transfer(out):
    raw=ROOT.parents[1]/'corpus'/'tokens.tsv'
    with raw.open() as f:
        languages={r['page']:r['language'] for r in csv.DictReader(f,delimiter='\t') if r['kind']=='P'}
    rows=[]
    for panel,words in panels().items():
        cases=[]
        for (p,x,s),records in index(words,BASE).items():
            if p in ('o','qo','cho'):
                for page,_,loc,m,w in records:
                    folio=re.match('f[0-9]+',page)[0] if page!='fRos' else page
                    cases.append((folio,p,x,s,languages[page],int(m=='cXh')))
        for rich in (False,True):
            base,extra,base_f,extra_f=Counter(),Counter(),Counter(),Counter()
            for f,p,x,s,l,y in cases:
                k=(x,l,s) if rich else (x,)
                base[k,y]+=1
                extra[k,p,y]+=1
                base_f[f,k,y]+=1
                extra_f[f,k,p,y]+=1
            scores=[]
            for f,p,x,s,l,y in cases:
                k=(x,l,s) if rich else (x,)
                a,b=(base[k,i]-base_f[f,k,i] for i in [0,1])
                c,d=(extra[k,p,i]-extra_f[f,k,p,i] for i in [0,1])
                z=(b+0.5)/(a+b+1)
                v=(d+4*z)/(c+d+4)
                scores.append((f,p,y,int((z>=.5)==y),int((v>=.5)==y),np.log2(v/z if y else (1-v)/(1-z))))
            for tag in ('all','o','cho','qo'):
                sub=[r for r in scores if tag=='all' or tag==r[1]]
                if not sub:
                    continue
                by=Counter()
                for r in sub:
                    by[r[0]]+=r[-1]
                rows.append(dict(panel=panel,rich=int(rich),scope=tag,n=len(sub),merged=sum(r[2] for r in sub),
                                 simple=sum(r[3] for r in sub),extra=sum(r[4] for r in sub),
                                 bits=round(sum(by.values())/len(sub),6),folios=len(by),better=sum(v>0 for v in by.values())))
    save(out/'transfer.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    out=p.parse_args().out
    independent(out)
    physical(out)
    transfer(out)
