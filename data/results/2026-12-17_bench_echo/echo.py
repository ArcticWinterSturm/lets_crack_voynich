"""Count forced-equality continuations of qo and cho, with local controls."""
from pathlib import Path
import sys,csv,re,argparse
from collections import Counter,defaultdict
from itertools import product
import numpy as np

ROOT=Path(__file__).resolve().parent
SIB=ROOT.parent
sys.path.insert(0,str(SIB/'2026-12-17_bench_o'))
from compare import panels,save
from reader import ABC,LETTERS,steps,row_for
from readers import segment
from contact import contact

FIXED=('k','t','p','f','ch','q','e')
BASE={'k':18,'t':37,'p':38,'f':11,'ch':39,'q':53,'e':49}
PAIRS=[('k','p'),('e','k'),('q','ch')]
BEN=('ckh','cth','cph','cfh')
TOK=re.compile('|'.join((*BEN,*sorted(ABC,key=lambda x:-len(x)),'.')))


def key_at(key,h):
    fixed=dict(BASE,k=18 if key==1 else 35)
    inv={}
    for s in range(1,69):
        offset=(s-h)%68
        d={w:v-1 for w,v in fixed.items()}
        d['o']=16 if offset%17==8 else 30
        row=row_for(offset,d,False)
        assert len(row)==17
        for i,(p,j,w) in row.items():
            assert p%17==i and steps(h-1,0)[0][s-1][p]==j
            assert w in contact(p,j,False) or (w,j) in [('f',10),('p',37)]
            inv[s,w]=(i,j+1)
    assert len(inv)==68*17
    return inv


def follow(inv,s,tokens):
    plain,path='',[]
    for w in tokens:
        j,s=inv[s,w]
        plain+=LETTERS[j]
        path.append(s)
    return plain,path


def check(out):
    examples=[]
    for key in [1,2]:
        d=dict(BASE,k=18 if key==1 else 35)
        assert {(u,v) for u,v in product(FIXED,repeat=2) if (d[u]-d[v])%17==14}==set(PAIRS)
        for h in range(1,69):
            eq=(17-39-31+53)%17==0 and (39-h)%17==8
            if h not in [14,31,48,65]:
                assert not eq
                continue
            assert eq
            inv=key_at(key,h)
            if (key,h)==(1,31):
                with (SIB/'2026-12-17_bench_o'/'home31.tsv').open() as f:
                    for r in csv.DictReader(f,delimiter='\t'):
                        assert inv[int(r['start']),r['unit']]==(LETTERS.index(r['input']),int(r['after']))
            for s in range(1,69):
                for tail in product(PAIRS,repeat=3):
                    a,b=zip(*tail)
                    x,j=follow(inv,s,('q','o',*a))
                    y,k=follow(inv,s,('ch','o',*b))
                    assert x[1:]==y[1:] and all((v-w)%17==14 for v,w in zip(j,k))
            for a,b in [(('q','o','k','e','e'),('ch','o','p','k','k'))]:
                for t in (a,b):
                    msg,states=follow(inv,h,t)
                    examples.append(dict(key=key,home=h,units=' '.join(t),states=' '.join(map(str,states)),
                                         labels=msg,shared=msg[1:]))
    save(out/'proof.tsv',examples)


def rate(n,total):
    return round(n/total,6) if total else '-'


def summary(counts):
    a,b=counts
    fields={}
    shares=[]
    for i,c in enumerate((a,b)):
        lab=['qo','cho'][i]
        den=c.total()
        vals=[c[p[i]] for p in PAIRS]
        vals.append(den-sum(vals))
        fields[lab]=den
        for name,v in zip([p[i] for p in PAIRS]+['rest'],vals):
            fields[lab+'_'+name]=v
        fields[lab+'_rate']=rate(vals[0],den)
        shares.append(np.array(vals)/den if den else None)
    if a and b:
        gap=shares[0]-shares[1]
        fields.update(gap=round(float(gap[0]),6),tv=round(float(abs(gap).sum()/2),6))
    else:
        fields.update(gap='-',tv='-')
    return fields


def tokens(word,mode):
    if mode=='split':
        try:
            return segment(ABC,word)
        except ValueError:
            return []
    raw=TOK.findall(word)
    assert ''.join(raw)==word
    if mode=='literal':
        return raw
    return [v for u in raw for v in ((u[1],'ch') if u in BEN else (u,))]


def locations(words,mode,across):
    for (loc,pos),(page,w,_) in words.items():
        units=tokens(w,mode)
        n=len(units)
        if across:
            j=pos
            while len(units)<n+4 and (loc,j+1) in words:
                j+=1
                nxt=tokens(words[loc,j][1],mode)
                if not nxt:
                    break
                units+=nxt
        for i in range(n):
            if units[i] not in ('q','ch') or units[i+1:i+2]!=['o']:
                continue
            t=units[i:i+5]
            yield page,loc+'.'+str(pos),w,i,t


def run(out):
    check(out)
    stats=[]
    ledger=[]
    strata=[]
    for sample,words in panels().items():
        for mode,across in [('literal',False),('split',False),('expand',False),('expand',True)]:
            label=mode if not across else 'joined'
            by=defaultdict(lambda:[Counter(),Counter()])
            counts=[Counter(),Counter()]
            prefix=[0,0]
            paths=Counter()
            for page,slot,w,i,t in locations(words,mode,across):
                j=int(t[0]=='ch')
                prefix[j]+=1
                matches=('q','o','k','e','e') if not j else ('ch','o','p','k','k')
                for k in (3,4,5):
                    if tuple(t[:k])==matches[:k]:
                        paths[''.join(matches[:k])]+=1
                if len(t)>=3 and t[2] in ABC:
                    counts[j][t[2]]+=1
                    by[page][j][t[2]]+=1
                if mode=='expand' and not across:
                    ledger.append(dict(sample=sample,at=slot,word=w,index=i+1,units=' '.join(t)))
            matched=[(p,a,b) for p,(a,b) in by.items() if a and b]
            gaps=[a['k']/a.total()-b['p']/b.total() for _,a,b in matched]
            stats.append(dict(sample=sample,mode=label,all_qo=prefix[0],all_cho=prefix[1],**summary(counts),
                              **{word:paths[word] for word in ('qok','qoke','qokee','chop','chopk','chopkk')},
                              sides=len(gaps),positive=sum(g>0 for g in gaps),negative=sum(g<0 for g in gaps),
                              mean=round(float(np.mean(gaps)),6) if gaps else '-'))
            if label=='expand':
                for p,a,b in matched:
                    strata.append(dict(sample=sample,page=p,**summary((a,b))))
    save(out/'rates.tsv',stats)
    save(out/'sides.tsv',strata)
    save(out/'sites.tsv',ledger)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
