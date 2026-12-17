"""Smallest witness for failed joint resets and single alternate targets."""
from o_transfer import full,product
from reader import direct,row_for,ROOT,Path,ABC,LETTERS,save,argparse
from itertools import combinations


def run(out):
    rows=[]
    for key,h in product((1,2),(19,32)):
        d={'k':(18 if key==1 else 35)-1,'t':36,'p':37,'f':10,'ch':38,'q':52,'o':30,'e':48}
        bad=[s for s in range(1,69) if not full(key,h,s,{'o':31,'e':49})]
        assert len(bad)==4 and all((s-h)%17==8 for s in bad)
        common={w:set(range(68)) for w in ('o','e')}
        for s in bad:
            offset=(s-h)%68
            board=direct(offset,False)
            free={p for p in range(17)}-{(v-offset)%17 for v in d.values()}
            opts={w:{p%17 for cell in board for p,j,unit in cell if unit==w and p%17 in free}
                  for w in sorted(set(ABC)-d.keys())}
            witness=next((tuple(group),labels) for n in range(1,len(opts)+1)
                         for group in combinations(opts,n) if len(labels:=set.union(*(opts[w] for w in group)))<n)
            group,labels=witness
            row=dict(key=key,home=h,state=s,offset=offset,units=' '.join(group),
                     inputs=' '.join(LETTERS[i] for i in sorted(labels)))
            for w in ('o','e'):
                fixed={u:v for u,v in d.items() if u!=w}
                usable={j for cell in board for p,j,unit in cell if unit==w
                        and j%17 not in {v%17 for v in fixed.values()} and row_for(offset,{**fixed,w:j},False)}
                altcheck={v-1 for v in range(1,69) if full(key,h,s,{'o':31,'e':49,w:v})}
                assert usable==altcheck and usable
                common[w]&=usable
                row['alternate_'+w]=' '.join(str(v+1) for v in sorted(usable))
            rows.append(row)
        print('key',key,'home',h,'blocked',bad,'common alternate destinations',
              {w:sorted(v+1 for v in js) for w,js in common.items()})
    save(out/'blocked.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
