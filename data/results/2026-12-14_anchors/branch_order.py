"""Use an eleven-letter equality pattern, then keep one bijection across a run."""
from collections import defaultdict
from functools import lru_cache
from itertools import accumulate
from pathlib import Path
import sys
import numpy as np
from independent import solve
from inputs import stretches
from plain import corpora

A,B=33,49


def pattern(seq):
    code={}
    return "".join(code.setdefault(v,chr(65+len(code))) for v in seq)


def anchor(x,live):
    def follow(i,s,steps):
        if i==B:
            yield steps
            return
        for e in sorted(live[i]):
            if e[0]==s:
                yield from follow(i+len(e[3]),e[1],steps+[e])
    out=[]
    for path in follow(A,129,[]):
        assert "".join(e[3] for e in path)==x[A:B]
        seq=tuple(v%17 for v in accumulate((e[2] for e in path),initial=0))
        out.append((seq,path))
        print("advances",*[e[2] for e in path],"residues",*seq,pattern(seq))
    assert len(out)==2 and all(len(v)==11 for v,_ in out)
    assert len({pattern(v) for v,_ in out})==2
    return out


def windows(seq,positions):
    # Equalities first. Then exclude collisions between distinct residues.
    n=len(seq)-len(positions)+1
    keep=np.ones(n,dtype=bool)
    known={}
    for i,r in enumerate(positions):
        if r in known:
            k=known[r]
            keep &= seq[i:i+n]==seq[k:k+n]
        else:
            known[r]=i
    starts=np.flatnonzero(keep)
    for start in starts:
        if len(set(seq[start:start+len(positions)]))==len(known):
            yield int(start)


def cuts(x,live):
    left=defaultdict(set)
    right=defaultdict(set)
    for i,row in enumerate(live):
        for s,t,d,w in row:
            if i>=B:
                right[i,s].add((min(len(x),i+len(w)),t,d%17))
            if i>=A:
                continue
            for z in range(len(w) if not i else 1):
                if x.startswith(w[z:],i):
                    left[i+len(w)-z,t].add((i,s,d%17))
    return left,right


def bind(mapping,letter,slot):
    if mapping[letter]>=0:
        return mapping if mapping[letter]==slot else None
    if slot in mapping:
        return None
    return mapping[:letter]+(slot,)+mapping[letter+1:]


def extend(tables,seq,start,steps,positions,lo,hi):
    # The preceding input (the last move before A) fixes the rotation.
    left,right=tables
    initial=(-1,)*17
    for i,v in enumerate(positions):
        initial=bind(initial,int(seq[start+i]),v)
        assert initial is not None

    @lru_cache(None)
    def back(i,s,j,m):
        if i<=lo:
            return True
        for p,t,d in left[i,s]:
            if p==0 and j==0:
                return True
            if j>0:
                k=bind(m,int(seq[j-1]),(m[int(seq[j])]-d)%17)
                if k is not None and back(p,t,j-1,k):
                    return True
        return False

    @lru_cache(None)
    def forward(i,s,j,m):
        if i>=hi:
            return back(A,steps[0][0],start,m)
        if j+1==len(seq):
            return False
        for p,t,d in right[i,s]:
            k=bind(m,int(seq[j+1]),(m[int(seq[j])]+d)%17)
            if k is not None and forward(p,t,j+1,k):
                return True
        return False

    answer=forward(B,steps[-1][1],start+len(positions)-1,initial)
    forward.cache_clear()
    back.cache_clear()
    return answer


def load_books(root):
    lines=(root/"cases").read_text().splitlines()
    start=int(lines[0])+2
    count=int(lines[start-1])
    assert count==75
    return [np.frombuffer(v.encode(),dtype=np.uint8)-65 for v in lines[start:start+count]]


def main(root):
    text=dict(stretches())
    circ=text["f70v1.12.1"]
    for variant in (circ,circ.replace("otchykey","oteeykey")):
        live,skip=solve(variant)
        i=55
        print("f70v1.12",variant[51:66],"states at 55",len({e[0] for e in live[i]}),
              "forced whole edges 55 to 66",sum(j not in skip and len(live[j])==1 for j in range(55,66)))
    x=text["f111r.17.1"]
    live,skip=solve(x)
    assert A not in skip and B not in skip and {e[0] for e in live[A]}=={129}
    print("f111r.17",len(x),"observed core",x[A:B],"context",x[:A],x[B:])
    branches=anchor(x,live)
    tables=cuts(x,live)
    books=load_books(root)
    assert len(books)==75
    names=[b.name for b in corpora.texts("latin")]
    print("books",len(names),"eleven-letter windows per group",sum(len(s)-10 for s in books[:25]))
    for idx,(positions,steps) in enumerate(branches):
        for group in range(3):
            hits=[]
            exact=0
            for b,seq in enumerate(books[25*group:25*(group+1)]):
                for start in windows(seq,positions):
                    hits.append((b,start))
                    exact+=all((int(seq[start+j])-int(seq[start]))%17==v for j,v in enumerate(positions))
            print("branch",idx,"group",group,"fixed",exact,"any order",len(hits),flush=True)
            if group==2:
                continue
            for lo,hi in [(30,49),(30,51),(24,55),(15,55),(0,len(x))]:
                # All selected endpoints must be actual cuts if inside the run.
                assert lo not in skip and hi not in skip,(lo,hi)
                hits=[(b,i) for b,i in hits if extend(tables,books[b+25*group],i,steps,positions,lo,hi)]
                print("through",lo,hi,len(hits),flush=True)
            for b,i in hits[:3]:
                print("survivor",names[b],i)


if __name__=="__main__":
    main(Path(sys.argv[1]))
