"""Decode the fitted one-slot table using the following piece to stop qok."""
import csv
from collections import Counter
from contacts import HERE,Path,POOLS,accepted,data,paths,label,Q,show,save,argparse


def fitted(out):
    with (out/'contacts.tsv').open() as f:
        cells=[r for r in csv.DictReader(f,delimiter='\t') if r['model']=='one']
    assert [i for i,r in enumerate(cells) if int(r['exception'])]==[Q]
    return [pool.index(next(w for w in pool if ''.join(w)==r['copy'])) for pool,r in zip(POOLS,cells)]


def encode(contacts,code):
    assert all((a//17-1)%4==b//17 for a,b in zip(contacts,contacts[1:]))
    pieces=[POOLS[j][code[j]] for j in contacts]
    for i,j in enumerate(contacts):
        if j==Q:
            head=pieces[i+1][0] if i+1<len(pieces) else None
            pieces[i]=POOLS[Q][{'o':0,'k':1}.get(head,2)]
    return ''.join(''.join(w) for w in pieces)


def run(out):
    code=fitted(out)
    assert encode([Q,21],code)==encode([Q,22,1],code)=='qoke'
    ledger=[]
    records=[]
    for src in ('zl','it'):
        for f,counts in enumerate(data(src)):
            total=Counter()
            for word,n in counts.most_common():
                valid=[p for p in paths(word) if accepted(p,code,'trim')]
                for p in valid:
                    assert encode([j for j,k in p],code)==word
                if not valid:
                    continue
                total['ok']+=n
                total['q']+=n*word.startswith('q')
                start=Counter(p[0][0]//17 for p in valid)
                ends=Counter((p[0][0]//17,p[-1][0]//17) for p in valid)
                total['unknown']+=n*(len(valid)>1)
                total['same_start']+=n*(max(start.values())>1)
                total['same_ends']+=n*(max(ends.values())>1)
                if src=='zl' and f==0 and (max(start.values())>1 or word in
                    ('qokain','qokaiin','qokeedy','qokeey','qokedy','qotedy','daiin','aiin','chedy')):
                    for p in valid:
                        ledger.append(dict(word=word,count=n,path=show(p),start=p[0][0]//17+1,
                                           next=(p[-1][0]//17-1)%4+1))
            records.append(dict(src=src,fold='odd' if f else 'even',tokens=counts.total(),
                           **{k:total[k] for k in ('ok','q','unknown','same_start','same_ends')}))
            print(*records[-1].values())
    save(out/'trim.tsv',records)
    save(out/'ambiguous.tsv',ledger)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
