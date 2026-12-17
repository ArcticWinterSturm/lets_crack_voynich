"""Reconstruct the alternate inner e in all I578 settings."""
from pathlib import Path
import argparse,sys,csv,random
from collections import Counter,defaultdict
from itertools import product,permutations

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'2026-12-17_bench_echo'
sys.path.insert(0,str(OLD))
from echo import BASE,SIB,ABC,LETTERS,follow,save,steps,row_for,contact,np,panels,segment
from volume import latin17,pattern


def reader(k,h):
    inv={}
    for s in range(1,69):
        offset=(s-h)%68
        d={w:v-1 for w,v in dict(BASE,k=k,o=31).items()}
        if offset%17==8:
            d['e']=(offset+8)%68
        row=row_for(offset,d,False)
        assert set(d.values())<={j for _,j,_ in row.values()}
        for i,(p,j,w) in row.items():
            assert p%17==i and steps(h-1,0)[0][s-1][p]==j and d.get(w,j)==j
            assert w in contact(p,j,False) or (w,j) in [('f',10),('p',37)]
            if w=='e' and offset%17==8:
                assert p==8
            inv[s,w]=i,j+1
    assert len(inv)==68*17
    return inv


def run(out):
    rows=[]
    for h,k in product(range(1,69),(18,35)):
        inv=reader(k,h)
        traces=[]
        for x in 'kt':
            readings={tuple([plain[1:],*path]) for s in range(1,69)
                      for plain,path in [follow(inv,s,'qo'+x+'e'*6)]}
            assert len(readings)==1
            text,*states=readings.pop()
            traces.append((text,states))
        (a,p),(b,q)=traces
        short=pattern((a[:4],b[:4]))
        long=pattern((a,b))
        mode='k' if p[3]!=49 else 't' if q[3]!=49 else 'cycle' if p[4]!=49 else 'normal'
        rows.append(dict(home=h,k=k,mode=mode,short=' '.join(short),long=' '.join(long),
                         k_example=a,t_example=b,k_path=' '.join(map(str,p)),t_path=' '.join(map(str,q))))
    save(out/'paths.tsv',rows)
    groups=defaultdict(list)
    for r in rows:
        groups[r['mode'],r['short'],r['long']].append(r)
    for label,group in groups.items():
        print(*label,len(group),sorted({r['home'] for r in group}))
        r=group[0]
        print(r['k_example'],r['k_path'],r['t_example'],r['t_path'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
