"""Test the obligatory m before any occurrence of qokeedy in the repaired reader."""
from turn import ROOT,Path,SIGNS,labels,csv,read,save,argparse,Counter
from longer import contains
from pointer import sites


def run(out):
    target=tuple('qokeedy')
    keys=[]
    with (out/'longer.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if not int(r['qokeedy']):
                continue
            tables=[]
            for p in range(4):
                t=[z[0] for z in labels(int(r['h']),r['family'],int(r['offset']),p,'three')]
                c=Counter(w[:2] for w in t)
                tables.append(tuple(w if c[w[:2]]==2 else w[:2] for w in t))
            keys.append(tables)
            d=int(r['d'])
            assert {s for s in SIGNS if contains(tables,d,(s,)+target)}=={'m'}
            assert not any(w==tuple('ke') for t in tables for w in t)
            traces=[]
            for p in range(4):
                u=tuple('mqokeedy')
                if all(u[2*i:2*i+2] in tables[(p+d*i)%4] for i in range(4)):
                    traces.append([((p+d*i)%4+1,tables[(p+d*i)%4].index(u[2*i:2*i+2])+1) for i in range(4)])
            assert traces
            print(r['h'],d,traces)
    assert len(keys)==4 and all(k==keys[0] for k in keys)
    rows=[]
    for src in ('zl','it'):
        c=Counter()
        for loc,w,j,left,right in sites(read(src)):
            if right[:6]!=target[1:]:
                continue
            prior=left[0] if left else '-'
            rows.append(dict(src=src,loc=loc,word=w,index=j,prior=prior,
                             left=''.join(left[::-1]),right=''.join(right)))
            c[prior]+=1
        print(src,c.total(),'known',c.total()-c['-'],'m',c['m'],c.most_common())
    save(out/'preceding.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
