"""Upper bounds for continuous f108v.40 with free changes of active pointer."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'2026-12-17_pointer_gap'
sys.path.insert(0,str(OLD))
from envelope import flexible
from scan import FAM,selected,FULL
from fixed import domain,complete
from gaps import SPLIT,save,read,product,argparse,csv,Counter,defaultdict,variant,random,np,re
from recipe import embedded,collapse

LINE='daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin'.split()
BASE=[[tuple(SPLIT.findall(w)) for w in row] for row in collapse(embedded(1314))]
RULES=('none','q','word','any')


def prepare(words):
    text=[]
    starts=[]
    for w in words:
        starts.append(len(text))
        text.extend(SPLIT.findall(w))
    return tuple(text),starts+[len(text)]


def allowed(text,edges,mode):
    if mode=='none':
        return set()
    if mode=='any':
        return set(range(1,len(text)))
    if mode=='q':
        return {i for i in edges[1:-1] if text[i]=='q'}
    assert mode=='word'
    return set(edges[1:-1])


def masks(table,d,text,reset):
    dp=[[FULL]*4]+[[0]*4 for _ in text]
    for i in range(len(text)):
        a,b,c,e=dp[i]
        if i in reset:
            dp[i]=[a|b|c|e]*4
        for p,start in enumerate(dp[i]):
            if start:
                for n in range(1,min(3,len(text)-i)+1):
                    dp[i+n][(p+d)%4]|=start&table[p].get(text[i:i+n],0)
    return [a|b|c|e for a,b,c,e in dp]


def run(out):
    t,edges=prepare(LINE)
    for src in ['zl','it']:
        words=read(src)
        assert [w for (l,i),(_,w,_) in words.items() if l=='f108v.40']==LINE
    rows=[]
    hits=[]
    for rule,(g,o) in product(('pair','clip'),FAM):
        valid,table=flexible(rule,g,o)
        for d in (1,-1):
            prior=0
            for mode in RULES:
                dp=masks(table,d,t,allowed(t,edges,mode))
                assert not prior&~dp[-1]
                prior=dp[-1]
                rows.append(dict(start=rule,g=g,o=o,d=d,mode=mode,valid=valid.bit_count(),
                    **{'w'+str(i):dp[j].bit_count() for i,j in enumerate(edges[1:],1)}))
                for h in selected(dp[-1]):
                    hits.append(dict(start=rule,g=g,o=o,d=d,mode=mode,h=h))
    for mode in RULES:
        group=[r for r in rows if r['mode']==mode]
        print(mode,*[sum(r[k] for r in group) for k in list(rows[0])[5:]])
    save(out/'screen.tsv',rows)
    if hits:
        save(out/'hits.tsv',hits)
    dom=domain('pair','fixed',1,1314)
    for k in ('frozen','keepsix','adjust'):
        table=[]
        for p in range(4):
            choices={}
            for x,pool in enumerate(dom[p]):
                assert BASE[p][x] in pool
                keep=k=='frozen' or (k=='keepsix' and (p,x) in USED)
                choices.update(dict.fromkeys([BASE[p][x]] if keep else pool,FULL))
            table.append(choices)
        for mode in RULES:
            dp=masks(table,-1,t,allowed(t,edges,mode))
            print(k,mode,'endpoints',[i for i,v in enumerate(edges) if dp[v]],
                  'furthest',max(i for i,v in enumerate(dp) if v))
    print(len(t),edges)


def used():
    from recipe import decode
    return {(p-1,x-1) for p,x,w in decode(collapse(embedded(1314)),2,''.join(LINE[:6]))}


USED=used()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
