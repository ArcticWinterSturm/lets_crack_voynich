"""Intervening o in matched word frames. All spellings are literal."""
import sys,re,argparse
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
import numpy as np

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'2026-12-17_bench_literal'))
from literal import read,manual,save
UNITS='aiin al ar ch d e f k l o p q r s sh t y'.split()
BASE=('cXh','Xch')
BOTH=('ch','sh')


def panels():
    z=read('zl')
    t=read('it')
    a={k:v for k,v in z.items() if k in t and v[1]==t[k][1]}
    ordinary={k:v for k,v in a.items() if v[2]==t[k][2]=='-'}
    return dict(zl=z,it=t,agreement=a,ordinary=ordinary,manual=manual())


def split(word):
    for i,x in enumerate(word):
        if x not in 'ktpf':
            continue
        if i and word[i-1:i+2]=='c'+x+'h':
            yield word[:i-1],x,word[i+2:],'cXh'
        elif word[i+1:i+3] in ('ch','ee'):
            yield word[:i],x,word[i+3:],'X'+word[i+1:i+3]
        else:
            yield word[:i],x,word[i+1:],'X'


def index(words,forms):
    groups=defaultdict(list)
    for (loc,pos),(page,w,_) in words.items():
        for p,x,s,m in split(w):
            if m in forms:
                assert p+m.replace('X',x)+s==w
                groups[p,x,s].append((page,loc,f'{loc}.{pos}',m,w))
    return groups


def matches(groups,edit,scope,filter_by='both'):
    for (prefix,x,suffix),a in groups.items():
        p=prefix
        if edit=='e_vs_o':
            if not p.endswith('e'):
                continue
            p=p[:-1]
            target=p+'o'
        elif edit=='before':
            target=p[:-2]+'o'+p[-2:]
        else:
            target=p+edit
        keep={'both':p.endswith(BOTH),'ch':p.endswith('ch'),'sh':p.endswith('sh'),
              'empty':not p,'other':bool(p) and not p.endswith(BOTH)}[filter_by]
        if not keep:
            continue
        b=groups.get((target,x,suffix))
        if not b:
            continue
        if scope=='book':
            yield (prefix,x,suffix,'*'),a,b
            continue
        col=0 if scope=='side' else 1
        g=defaultdict(list)
        h=defaultdict(list)
        for t in a:
            g[t[col]].append(t)
        for t in b:
            h[t[col]].append(t)
        for key in sorted(g.keys() & h.keys()):
            yield (prefix,x,suffix,key),g[key],h[key]


def score(groups,sample,scope,edit,by,forms,ledger=None):
    rows=[]
    for (p,x,s,k),a,b in matches(groups,edit,scope,by):
        m=sum(r[3]=='cXh' for r in a)
        n=sum(r[3]=='cXh' for r in b)
        good=m*(len(b)-n)
        bad=n*(len(a)-m)
        rows.append((len(a),len(b),m,n,good,bad,len(a)*len(b),good>bad,good<bad,m/len(a),n/len(b)))
        if ledger is not None:
            for r,t in product(a,b):
                ledger.append(dict(sample=sample,edit=edit,page=r[0],prefix=p,x=x,tail=s or '$',
                                   first=r[2],original=r[4],second=t[2],modified=t[4],
                                   same_line=int(r[1]==t[1]),delta=int(r[3]=='cXh')-int(t[3]=='cXh')))
    la,lb,ma,mb,plus,minus,pairs,up,down,share0,share1=map(sum,zip(*rows)) if rows else (0,)*11
    return dict(sample=sample,forms=','.join(forms),scope=scope,filter=by,edit=edit,groups=len(rows),
                first_n=la,second_n=lb,first_cXh=ma,second_cXh=mb,forward=plus,reverse=minus,
                tie=pairs-plus-minus,more=up,less=down,equal=len(rows)-up-down,
                avg_before=round(share0/len(rows),6) if rows else '-',
                avg_after=round(share1/len(rows),6) if rows else '-')


def run(out):
    stats,ledger,flips=[],[],[]
    for name,panel in panels().items():
        g=index(panel,BASE)
        for scope in ('book','side','line'):
            for by in ('both','ch','sh','empty','other'):
                stats.append(score(g,name,scope,'o',by,BASE,ledger if (scope,by)==('side','both') else None))
            for edit in UNITS+['before','e_vs_o']:
                if edit!='o':
                    stats.append(score(g,name,scope,edit,'both',BASE,
                                       ledger if scope=='side' and edit in ('e','e_vs_o','before') else None))
        for forms in [BASE+('Xee',),BASE+('Xee','X')]:
            g=index(panel,forms)
            for scope in ('book','side','line'):
                for edit in ('o','e'):
                    stats.append(score(g,name,scope,edit,'both',forms))
        for move in ('o','e','e_vs_o','before'):
            totals=Counter()
            for r in ledger:
                if r['sample']==name and r['edit']==move:
                    folio=re.match('f[0-9]+',r['page'])[0] if r['page']!='fRos' else 'fRos'
                    totals[folio]+=r['delta']
            vals=np.array(list(totals.values()),dtype=int)
            null=np.random.default_rng(578).choice([-1,1],(9999,len(vals)))@vals
            flips.append(dict(sample=name,edit=move,folios=len(vals),forward=int(sum(vals>0)),reverse=int(sum(vals<0)),
                              equal=int(sum(vals==0)),observed=int(sum(vals)),at_least=int(sum(null>=sum(vals)))))
    save(out/'matched.tsv',stats)
    save(out/'pairs.tsv',ledger)
    save(out/'flips.tsv',flips)
    for r in stats:
        if r['edit']=='o' and r['filter']=='both' and r['forms']=='cXh,Xch':
            print(r['sample'],r['scope'],r['groups'],'groups',r['forward'],r['reverse'],r['tie'],
                  'mean shares',r['avg_before'],r['avg_after'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
