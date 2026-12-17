"""Audit the new i plus in parsing and test the forced next arm."""
import csv
from gaps import ROOT,Path,SPLIT,read,save,Counter,argparse,contains,variant,runs,SIGNS
from recipe import embedded,collapse,decode


def run(out):
    table=collapse(embedded(1314))
    t=[[tuple(SPLIT.findall(z)) for z in v] for v in table]
    traces=[]
    for w in ('aiin','daiin','qokaiin','otaiin','saiin','qotaiin','qokeey','qokedy','qokeedy','daiiin'):
        for p in range(1,5):
            try:
                trace=list(decode(table,p,w))
            except ValueError:
                continue
            traces.append(dict(word=w,first=p,slots=' '.join(str(x) for _,x,_ in trace),
                               pieces=' '.join(v for _,_,v in trace)))
    save(out/'tails.tsv',traces)
    for w in ['iin','aiin','daiin','qokaiin']:
        a=tuple(w)
        print(w,sorted(s for s in set(SIGNS) if contains(t,-1,a+(s,))))
    assert not contains(t,-1,tuple('iinq'))
    ledger=[]
    for src in ('zl','it'):
        words=read(src)
        for w in ('iin','aiin','daiin','qokaiin'):
            total=known=0
            c=Counter()
            for (loc,pos),(page,text,_) in words.items():
                if not text.endswith(w):
                    continue
                total+=1
                if (loc,pos+1) in words:
                    known+=1
                    nxt=words[loc,pos+1][1]
                    s=SPLIT.findall(nxt)[0]
                    c[s]+=1
                    if s=='q':
                        ledger.append(dict(src=src,suffix=w,location=f'{loc}.{pos}',word=text,next=nxt))
            print(src,w,total,known,c['q'])
    save(out/'blocked.tsv',ledger)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
