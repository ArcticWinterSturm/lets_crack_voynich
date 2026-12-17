"""Count written windows at each gallows without segmenting the word."""
import argparse,csv,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from box import sources
import page_readings

ROOT=Path(__file__).resolve().parent
DATA=ROOT.parents[1]
FORMS=('cXh','Xch','chX','Xee','eXe','eeX')
LS=('ch','sh','o')


def save(path,rows):
    with path.open('w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def read(key):
    path=DATA/'corpus'/('tokens.tsv' if key=='zl' else 'tokens_it.tsv')
    raw={}
    with path.open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['kind']=='P':
                k=(r['page']+'.'+r['locus'],int(r['place']))
                assert k not in raw
                raw[k]=r['page'],r['written'],r['noise']
                assert ('?' in r['written'])==(r['noise']=='unreadable')
    current={(w.locus,i+1):(w.page,w.written) for line in sources.lines(key,kind='P') for i,w in enumerate(line)}
    assert current=={k:v[:2] for k,v in raw.items()}
    print(key,len(raw),hashlib.sha256(path.read_bytes()).hexdigest())
    return {k:v for k,v in raw.items() if v[0] not in ('f57v','f66r') and '?' not in v[1]}


def manual():
    out={}
    for line in sources.lines('remotefox',kind='P'):
        for i,w in enumerate(line):
            if w.page not in page_readings.READ_BY_REMOTEFOX:
                continue
            assert w.source.name==f'remotefox/cteni/{w.page}.txt'
            if not w.uncertain and len(w.variants)==1 and '?' not in w.written:
                out[w.locus,i+1]=w.page,w.written,'-'
    for page in page_readings.READ_BY_REMOTEFOX:
        source=DATA.parent/'remotefox'/'cteni'/(page+'.txt')
        print(page,sum(v[0]==page for v in out.values()),hashlib.sha256(source.read_bytes()).hexdigest())
    return out


def windows(word):
    for i,x in enumerate(word):
        if x not in 'ktpf':
            continue
        hits=[]
        for form in FORMS:
            j=i-form.index('X')
            if j<0 or word[j:j+3]!=form.replace('X',x):
                continue
            left=next((v for v in LS if word[:j].endswith(v)),'other' if j else 'start')
            hits.append((form,left,word[j+3:]))
        if hits:
            assert len({a for a,_,_ in hits})==len(hits)
            assert len(hits)==1 or all(a!='cXh' for a,_,_ in hits)
            yield i,x,hits


def rates(m,n):
    return round(m/n,6) if n else '-'


def panel(key,words,ledger,stats,checks):
    counts=Counter()
    groups=defaultdict(Counter)
    n=ambiguous=0
    for (loc,pos),(page,w,_) in words.items():
        for i,x,hits in windows(w):
            n+=1
            ambiguous+=int(len(hits)>1)
            for form,left,tail in hits:
                if key in ('zl','it','manual'):
                    ledger.append(dict(sample=key,loc=f'{loc}.{pos}',word=w,gallows_index=i+1,
                                       x=x,windows=len(hits),form=form,left=left,tail=tail or '$'))
                if left not in LS:
                    continue
                side='o' if left=='o' else 'bench'
                for label in ('all',x):
                    counts[label,side,form,'any']+=1
                    if len(hits)==1:
                        counts[label,side,form,'unique']+=1
                for rule in ('any','unique'):
                    if rule=='unique' and len(hits)>1:
                        continue
                    if form in ('Xch','cXh'):
                        groups[rule,page,x,tail][side,form]+=1
            # At a given site one context can occur under several cuts.
            for side in ('o','bench'):
                mask=[left in (['ch','sh'] if side=='bench' else ['o']) for _,left,_ in hits]
                for label in ('all',x):
                    counts[label,side,'possible']+=any(mask)
                    counts[label,side,'forced']+=all(mask)
    print(key,len(words),'eligible',n,'multiple',ambiguous)
    for label in ('all',*'ktpf'):
        for side in ('bench','o'):
            m=counts[label,side,'cXh','any']
            for rule in ('any','unique'):
                c={form:counts[label,side,form,rule] for form in FORMS}
                possible=counts[label,side,'possible']
                forced=counts[label,side,'forced']
                assert possible>=forced>=m
                stats.append(dict(sample=key,x=label,before=side,selection=rule,**c,
                                  pair_rate=rates(m,m+c['Xch']),six_unique=rates(m,sum(c.values())) if rule=='unique' else '-',
                                  possible=possible,forced=forced,min_rate=rates(m,possible),max_rate=rates(m,forced)))
    for rule in ('any','unique'):
        groups_used=plus=minus=total=0
        for (r,_,_,_),c in groups.items():
            if rule!=r:
                continue
            a,b,c1,d=(c[s,f] for s in ('bench','o') for f in ('cXh','Xch'))
            total+=(a+b)*(c1+d)
            groups_used+=int((a+b)*(c1+d)>0)
            plus+=a*d
            minus+=b*c1
        checks.append(dict(sample=key,selection=rule,groups=groups_used,forward=plus,reverse=minus,ties=total-plus-minus))


def run(out):
    zl=read('zl')
    it=read('it')
    own=manual()
    agree={k:v for k,v in zl.items() if k in it and v[1]==it[k][1]}
    ordinary={k:v for k,v in agree.items() if v[2]==it[k][2]=='-'}
    samples=dict(zl=zl,it=it,agreement=agree,ordinary=ordinary,manual=own,
                 manual_without_f66r={k:v for k,v in own.items() if v[0]!='f66r'},
                 manual_f66r={k:v for k,v in own.items() if v[0]=='f66r'})
    ledger,stats,checks=[],[],[]
    for key,words in samples.items():
        panel(key,words,ledger,stats,checks)
    save(out/'windows.tsv',ledger)
    save(out/'rates.tsv',stats)
    save(out/'matched.tsv',checks)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
