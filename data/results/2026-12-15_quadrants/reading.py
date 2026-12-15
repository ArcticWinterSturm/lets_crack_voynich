"""One post hoc transcription check at f104r.27, independent of the I525 scores."""
from pathlib import Path
from collections import defaultdict, Counter
from functools import lru_cache
import sys
root=Path(sys.argv[1])
rows=defaultdict(list)
heads={}
with (root/'15.in').open() as f:
    n=int(f.readline().split()[0])
    for _ in range(n):
        s,t,d,z=f.readline().split()
        s,t,d=map(int,(s,t,d))
        if z.startswith("q"):
            heads.setdefault((t,z),(s,t,d,z))
        rows[s,z[0]].append((t,d,z))
counts=Counter(r.split()[3] for r in (root/'sites').read_text().splitlines() if r.startswith("real "))
for m in [4426,65535]:
    @lru_cache(None)
    def walk(s,x,w,clip):
        if not w: return ()
        for t,d,z in rows[s,w[0]]:
            if not (w.startswith(z) or (clip and z.startswith(w))):continue
            y=(x+d)%68
            if (m>>(4*(x//17)+y//17))&1:
                tail=walk(t,y,w[len(z):],clip)
                if tail is not None:return ((y,t,z),)+tail
        return None
    def start(w,clip):
        for s,t,d,z in heads.values():
            if not (w.startswith(z) or (clip and z.startswith(w))):continue
            for y in range(68):
                tail=walk(t,y,w[len(z):],clip)
                if tail is not None:return s,((y,t,z),)+tail
    for v in ('qekeeey','qokeeey','qoparaiin','qopasaiin'):
        print(m,v,("seven-character sites "+str(counts[v])) if len(v)==7 else "following group")
        for suff in (('', 'qoparaiin','qopasaiin') if len(v)==7 else ('',)):
            text=v+suff
            p=start(text,False)
            if p is None:
                for j in range(1,len(text)+1):
                    if start(text[:j],True) is None:
                        print(text,"first impossible prefix",text[:j])
                        break
                else:
                    print("prefix only",text)
            else:
                assert "".join(z for y,t,z in p[1])==text
                print(text,"end",f"state {p[0]}",' '.join(f'{y//17+1}.{y%17}={z}' for y,t,z in p[1]))

# Direct replay against the original wheel edges, bypassing the path search.
from windows import model
g=model(15)
s=0
parts=[]
for q,i,z in [(4,2,'q'),(1,0,'ok'),(4,13,'e'),(1,7,'e'),(2,1,'e'),
              (3,14,'y'),(1,16,'q'),(2,1,'o'),(3,5,'p'),(1,11,'a'),(2,0,'saiin')]:
    y=17*(q-1)+i
    parts.append((y,z))
states={s}
prev=None
for y,z in parts:
    assert prev is None or y//17+1 in ((2,4),(3,),(1,),(1,))[prev//17]
    values=[(t,d,3+t%2,(d+(s%2-t%2)*(s//2))%68) for s in sorted(states)
            for _,t,d,w,_ in g[s] if z==w and (prev is None or (prev+d)%68==y)]
    assert values
    print("spoke",y,z,"(state, displacement, ring, slot)",values)
    states={t for t,d,r,j in values}
    prev=y
assert "".join(z for y,z in parts)=="qokeeeyqopasaiin"
