"""Resolve a single collision by reading one more sign on both colliding inputs."""
from turn import ROOT,PINK,M,A,NEAR,SIGNS,save,argparse,Path,np,labels,FAMILIES,copies,SPLIT,samples,read,variant,Counter,csv
from distinguish import capacity
from instant import instant
from turn import reach


def contains(tables,d,text):
    # A missing prefix or suffix can hide part of one codeword on either side.
    stack={(0,p) for p in range(4)}
    while stack:
        i,p=stack.pop()
        for w in tables[p]:
            for skip in range(len(w) if not i else 1):
                part=w[skip:]
                k=min(len(part),len(text)-i)
                if text[i:i+k]!=part[:k]:
                    continue
                if i+k==len(text):
                    return True
                stack.add((i+k,(p+d)%4))
    return False


def run(out):
    size=capacity('fixed',0,'two')
    data=samples(variant(read('zl'),'Xch'))
    rows=[]
    for g,o in FAMILIES[:-1]:
        phases=np.array([np.roll(size[copies(g,o,p)[0]],-PINK[p]) for p in range(4)])
        three,_=instant(g,o,'three')
        for h in np.flatnonzero(phases.sum(axis=0)==67):
            h=int(h)
            if not (three>>h&1):
                continue
            tables=[]
            for p in range(4):
                triples=[z[0] for z in labels(h,g,o,p,'three')]
                c=Counter(w[:2] for w in triples)
                use=[w if c[w[:2]]==2 else w[:2] for w in triples]
                assert len(set(use))==17
                assert not any(w[:2] in use for w in use if len(w)==3)
                if len(c)<17:
                    conflict=' '.join(''.join(w) for w in use if len(w)==3)
                    arm=p+1
                tables.append(dict.fromkeys(use,1))
            for d in [1,-1]:
                got={s:int(contains(tables,d,tuple(SPLIT.findall(s)))) for s in ['qokee','qokedy','qokeedy','qokaiin','qokaldar']}
                rows.append(dict(family=g,offset=o,h=h,d=d,arm=arm,long=conflict,**got))
    print('one-collision repairs',len(rows),'with qokeedy',sum(r['qokeedy'] for r in rows))
    for r in rows:
        if not r['qokeedy']:
            continue
        tables=[]
        for p in range(4):
            tri=[z[0] for z in labels(r['h'],r['family'],r['offset'],p,'three')]
            c=Counter(w[:2] for w in tri)
            tables.append({w if c[w[:2]]>1 else w[:2]:1 for w in tri})
        for fold in ('odd','even'):
            r[fold]=sum(n for w,n in data[fold,'run'].items() if reach(tables,r['d'],w))
    for r in rows:
        r.setdefault('odd','-')
        r.setdefault('even','-')
    if rows:
        save(out/'longer.tsv',rows)
        for r in [r for r in rows if r['qokeedy']][:3]:
            print(r)
        print('best held',max((r['even'] for r in rows if r['qokeedy']),default='-'))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
