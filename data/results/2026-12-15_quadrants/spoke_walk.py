"""Direct absolute spoke walk with no minimum-arrow pruning or quarter symmetry."""
import sys
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
from windows import model
from report import contains, read, label

root=Path(sys.argv[1])
g=model(15)
heads={}
def index():
    rows=defaultdict(list)
    for s,row in g.items():
        for e in row:
            _,t,d,z,f=e
            if z.startswith("q"):
                heads.setdefault((t,z),e)
            rows[s,z[0]].append(e)
    return rows

edges=index()
real=[row.split() for row in (root/"sites").read_text().splitlines() if row.startswith("real ")]
seen=Counter(row[3] for row in real)
lookup=read(root/"15.masks")
graphs=[6210,16920,4740,4674,4514,4426,4427,65535]
for m in graphs:
    @lru_cache(None)
    def walk(s,x,w):
        if not w:
            return ()
        for e in edges[s,w[0]]:
            _,t,d,z,f=e
            if not (w.startswith(z) or z.startswith(w)):
                continue
            y=(x+d)%68
            if not (m>>(4*(x//17)+y//17))&1:
                continue
            p=walk(t,y,w[len(z):])
            if p is not None:
                return ((e,y),)+p
        return None

    def start(w):
        for e in heads.values():
            s,t,d,z,f=e
            if not (w.startswith(z) or z.startswith(w)):
                continue
            for y in range(68):
                p=walk(t,y,w[len(z):])
                if p is not None:
                    return ((e,y),)+p
        return None

    misses=[w for w in seen if lookup[w] and not contains(lookup[w],m)]
    print(m,label(m),"lost",sum(seen[w] for w in misses),"types",len(misses))
    if m==4426:
        for r in real:
            if r[3] in misses:
                print("exception",*r)
    sample=sorted({w for w,n in seen.items() if n>=30}|set(["qokeedy","qoteedy","qolchee","qoteeyq"])|{w for w in seen if lookup[w] and not contains(lookup[w],4426)})
    for w in sample:
        path=start(w)
        assert bool(path)==contains(lookup[w],m),(m,w,path)
        if path:
            s,_,d,_,_=path[0][0]
            prev=(path[0][1]-d)%68
            assert "".join(e[3] for e,y in path).startswith(w)
            items=[]
            for e,y in path:
                assert s==e[0] and (prev+e[2])%68==y
                t=e[1]
                j=(e[2]+(s%2-t%2)*(s//2))%68
                items.append(f"{y//17+1}.{y%17}@R{3+t%2}[{j}]={e[3]}")
                s,prev=t,y
        if w in ("qokeedy","qoteedy","qolchee","qoteeyq") or (lookup[w] and not contains(lookup[w],4426)):
            print(w,("start="+str(path[0][0][0])+" "+" ".join(items)) if path else "absent")
print("Agree",len(sample),"types across",len(graphs),"graphs")
for b in ["cth","ckh","cph","cfh"]:
    print("bench",b,sum(n for w,n in seen.items() if b in w),sum(n for w,n in seen.items() if b in w and lookup[w]))
