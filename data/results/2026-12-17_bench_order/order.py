"""Cross-fitted flank likelihoods for I575 two-contact readings."""
import argparse, csv, re, sys
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
B = ROOT.parent / "2026-12-17_bench_contact"
sys.path.insert(0, str(B))
from contact import ABC, X, LETTERS
from readers import segment
from box import sources
from box.plaintext import latin17

BEN = tuple('c'+x+'h' for x in X)
UNITS = X + ('ch',) + BEN + tuple(w for w in ABC if w not in X + ('ch',))
C, N = 4, len(UNITS)
assert len(UNITS) == 21 and set(ABC).isdisjoint(BEN)


def save(path, rows):
    with path.open('w') as f:
        out = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n', delimiter='\t')
        out.writeheader()
        out.writerows(rows)


def real(out):
    def clean(t):
        return not t.uncertain and '?' not in t.written
    it = {line[0].locus: line for line in sources.lines('it', kind='P')}
    counts = Counter()
    sites, bench = [], []
    for line in sources.lines('zl',kind='P'):
        if line[0].page in ('f57v','f66r'):
            continue
        alt = it.get(line[0].locus, [])
        words, agrees = [], []
        for i,t in enumerate(line):
            word = []
            if clean(t):
                counts['words'] += 1
                counts['benches'] += sum(t.written.count(w) for w in BEN)
                try:
                    word = [UNITS.index(x) for x in segment(UNITS,t.written)]
                    counts['readable'] += 1
                    counts['kept'] += sum(5<=v<=8 for v in word)
                except ValueError:
                    pass
            words.append(word)
            agrees.append(int(i<len(alt) and clean(alt[i]) and t.written==alt[i].written))
        for i,word in enumerate(words):
            t=line[i]
            folio=0 if t.page=='fRos' else int(re.match(r'f(\d+)',t.page)[1])
            language = {'A':1,'B':2}.get(t.language,0)
            left = words[i-1][-1] if i and words[i-1] and t.before==' ' else -1
            right = words[i+1][0] if i+1<len(line) and words[i+1] and line[i+1].before==' ' else -1
            for j,u in enumerate(word):
                if u>8:
                    continue
                a = word[j-1] if j else -1
                b = word[j+1] if j+1<len(word) else -1
                aa = word[j-2] if j>1 else -1
                bb = word[j+2] if j+2<len(word) else -1
                sites.append((folio,language,agrees[i],u,a,b,aa,bb,a if j else left,b if j+1<len(word) else right))
                if u>=5:
                    bench.append(dict(location=t.locus+'.'+str(i+1),word=t.written,unit_index=j+1,form=UNITS[u],
                                      left=UNITS[a] if a>=0 else '-',right=UNITS[b] if b>=0 else '-',
                                      agreement=agrees[i],language=t.language or '-'))
    save(out/'sites.tsv',bench)
    print('sample',counts)
    return np.array(sites,dtype=int).T


def distribution(fold,label,neighbour):
    use = (label>=0)&(label<5)&(neighbour>=0)
    z = ((fold[use]*5+label[use])*N+neighbour[use])
    cells = np.bincount(z,minlength=50*N).reshape(10,5,N)
    pool = cells.sum(axis=0)-cells+0.5
    return np.log2(pool/pool.sum(axis=2,keepdims=True))


def collision(y):
    c=np.bincount(y,minlength=N)
    return round(float(c@(c-1))/(len(y)*(len(y)-1)),6) if len(y)>1 else '-'


def measure(arr, across=False, detailed=False):
    fol,lang,agree,u,a,b,aa,bb,left,right=arr
    if across:
        a,b=left,right
    fold=fol%10
    ix=(u>=5)&(u<=8)
    x=u[ix]-5
    f=fold[ix]
    l,r=a[ix],b[ix]
    def side(h,obs):
        ok=obs>=0
        return np.where(ok,h[f,x,obs],0),np.where(ok,h[f,C,obs],0)
    lx,lc=side(distribution(fold,u,a),l)
    rx,rc=side(distribution(fold,u,b),r)
    # Positive differences favour X followed by ch.
    first,second=lx-lc,rc-rx
    rows=[]
    def report(group,mask):
        sel=mask&((l>=0)|(r>=0))
        n=int(sel.sum())
        if not n:
            return
        def avg(z,ok=sel):
            return round(float(z[ok].mean()),6) if ok.any() else '-'
        lo=hi='-'
        if detailed:
            pages=np.unique(fol[ix][sel])
            d=np.bincount(fol[ix][sel],(first+second)[sel])[pages]
            k=np.bincount(fol[ix][sel])[pages]
            draws=np.random.default_rng(576).integers(len(k),size=(1999,len(k)))
            lo,hi=np.round(np.quantile(d[draws].sum(1)/k[draws].sum(1),[.025,.975]),6)
        row=dict(scope=group,n=n,left_n=int(sum(sel&(l>=0))),right_n=int(sum(sel&(r>=0))),
                 left=avg(first,sel&(l>=0)),right=avg(second,sel&(r>=0)),gap=avg(first+second),
                 low=lo,high=hi,X_ch=avg(lx+rc),ch_X=avg(lc+rx),X_X=avg(lx+rx),ch_ch=avg(lc+rc))
        if detailed and not across:
            # First train on the two external neighbours of each literal pair.
            for tag,h1,h2 in [('Xch',np.where((u<4)&(b==C),u,-1),np.where((u==C)&(a>=0)&(a<4),a,-1)),
                              ('chX',np.where((u==C)&(b>=0)&(b<4),b,-1),np.where((u<4)&(a==C),u,-1))]:
                # a and b are the outside neighbours at the first and last units.
                sl=side(distribution(fold,h1,a),l)[0]
                sr=side(distribution(fold,h2,b),r)[0]
                row[tag+'_pairs']=int(sum((h1>=0)&np.isin(h1,np.unique(x[sel]))))
                row[tag+'_score']=avg(sl+sr)
        rows.append(row)
    report('all',x>=0)
    if detailed:
        report('both',(l>=0)&(r>=0))
        for code in (1,2):
            report('AB'[code-1],lang[ix]==code)
        for k,w in enumerate(BEN):
            report(w,x==k)
    rates={}
    for k,w in enumerate(BEN):
        for label,target in [(w,k+5),(X[k],k)]:
            y=b[(u==target)&(b>=0)]
            top=Counter(y.tolist()).most_common(1)
            rates[label]=dict(n=len(y),collision=collision(y),top=UNITS[top[0][0]] if top else '-',
                              share=round(top[0][1]/len(y),6) if top else '-')
    return rows,rates


def run(out):
    arr=real(out)
    groups=[]
    for panel,data,across in [('inside',arr,False),('agreement',arr[:,arr[2]==1],False),('across',arr,True)]:
        rows,rates=measure(data,across,True)
        save(out/(panel+'.tsv'),rows)
        print(panel,rows[0])
        for form,v in rates.items():
            groups.append(dict(panel=panel,form=form,**v))
    save(out/'collision.tsv',groups)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
