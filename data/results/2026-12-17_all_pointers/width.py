"""Exploratory follow-up. Can fixed windows produce both selected spellings?"""
from pointer import HERE,Path,PINK,R,HIT,CELLS,A,np,read,sites,save,argparse,SIGNS,MID
from collections import Counter


def piece(cell,width,rule):
    first=HIT[cell]
    assert first>=0
    seq=[first]
    for k in range(1,width+1):
        j=(cell+k)%A
        v=HIT[j]
        if v>=0 and v!=seq[-1] and (rule=='touch' or MID[v]==j):
            seq.append(v)
    return ''.join(SIGNS[i] for i in seq)


def run(out):
    stats=[]
    for src in ['zl','it']:
        words=read(src)
        for flag in [True,False]:
            pool=[w for (l,p),(_,w,_) in words.items() if (l,p-1) in words and words[l,p-1][1].endswith('dy')==flag]
            counts={k:sum(w.startswith(k) for w in pool) for k in ('qol','qoy','qokl','qoky')}
            print(src,flag,counts)
            stats.append(dict(src=src,after_dy=int(flag),**counts))
    save(out/'baseline.tsv',stats)
    rows=[]
    for rule in ('touch','middle'):
        for scope in ('all','first'):
            for w in range(51):
                labels=[]
                for turn in range(2527,2544):
                    seq=[piece((PINK[i]+turn)%A,w if scope=='all' or i==0 else 0,rule) for i in [2,3,0,1]]
                    labels.append(''.join(seq))
                both='dyqol' in labels and 'dyqoky' in labels
                exact=labels[7]=='dyqol' and labels[8]=='dyqoky'
                rows.append(dict(rule=rule,scope=scope,width_cells=w,both=int(both),switch=int(exact),outputs=' '.join(labels)))
                if exact:
                    print(rule,scope,w,Counter(labels))
            print(rule,scope,'both',sum(r['both'] for r in rows[-51:]),'at switch',sum(r['switch'] for r in rows[-51:]))
    save(out/'width.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
