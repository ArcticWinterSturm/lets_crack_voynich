"""Score all graphs with at least one outgoing arrow per quadrant."""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import numpy as np
import sys
from windows import PAIRS

G=np.arange(65536,dtype=np.int32)
DEG=np.array([[(m>>j&15).bit_count() for j in (0,4,8,12)] for m in range(65536)])
valid=DEG.min(axis=1)>0
size=DEG.sum(axis=1)
deg=DEG.max(axis=1)
ALL=(1<<65536)-1
HAS=[int.from_bytes(np.packbits((G>>i)&1,bitorder="little").tobytes(),"little") for i in range(16)]


def cycle(order):
    z=[int(i)-1 for i in order]
    return sum(1<<(4*i+j) for i,j in zip(z,z[1:]+z[:1]))


def label(m):
    return "/".join("".join(str(j+1) for j in range(4) if m&(1<<(4*i+j))) for i in range(4))


@lru_cache(None)
def covers(m):
    if not m:
        return ALL
    return HAS[m.bit_length()-1]&covers(m^(1<<(m.bit_length()-1)))


def read(path):
    result={}
    for line in path.read_text().splitlines():
        w,*m=line.split()
        v=0
        for a in m:
            v|=covers(int(a))
        result[w]=v
    return result


def connected():
    # Descriptive subset of the scored graphs, added after seeing a transient.
    reach=[(G>>(4*i)&15)|(1<<i) for i in range(4)]
    for j in range(4):
        for i in range(4):
            reach[i]|=np.where((reach[i]>>j)&1,reach[j],0).astype(np.int32)
    return np.logical_and.reduce([r==15 for r in reach])


STRONG=connected()


def families():
    z=np.zeros(65536,dtype=bool)
    for p in permutations('234'):
        order='1'+''.join(p)
        k=cycle(order)
        z[k]=True
        yield order,G==k
    yield "cycle",z
    yield "map",valid&(deg==1)
    yield "two",valid&(deg<=2)
    for k in range(4,17):
        yield str(k),valid&(size==k)
        yield "connected"+str(k),STRONG&(size==k)


def contains(v,m):
    return (v>>int(m))&1


def report(rows,lookup,panel,a,out,examples):
    counts=Counter(r[3] for r in rows)
    internal=Counter(r[3] for r in rows if r[4]=='1')
    bench=lambda w:any(b in w for b in ("cth","ckh","cph","cfh"))
    nums=np.zeros((4,len(G)),dtype=np.int32)
    for w,n in counts.items():
        v=lookup[w]
        if v:
            match=np.unpackbits(np.frombuffer(v.to_bytes(8192,'little'),dtype=np.uint8),bitorder="little")
            for row,amount in zip(nums,(n,1,internal[w],n*bench(w))):
                if amount:
                    row+=match.astype(np.int32)*amount
    base=nums[:,-1].copy()
    print(a,panel,len(rows),len(counts),'internal',sum(internal.values()),'bench',sum(n for w,n in counts.items() if bench(w)),'readable',*base)
    assert base[0]==sum(n for w,n in counts.items() if lookup[w])
    for name,keep in families():
        top=nums[0,keep].max()
        winners=np.flatnonzero(keep&(nums[0]==top))
        m=int(winners[0])
        if panel=="clock" and name=="1234":
            assert top==len(rows)==1000
        print(a,panel,name,keep.sum(),len(winners),m,label(m),len(rows),*base,*nums[:,m],sep='\t',file=out)
        if name in ("1234","1432","cycle","map","two","5","connected5","connected6"):
            print(name,m,label(m),len(winners),'lost',*(base-nums[:,m]))
        if name in ('1234','1432','cycle','map','two') and a==15 and panel=='real':
            for w,n in sorted(counts.items(),key=lambda z:(-z[1],z[0])):
                if lookup[w] and not contains(lookup[w],m):
                    first=next(r for r in rows if r[3]==w)
                    print(name,m,w,n,internal[w],first[1],first[2],sep='\t',file=examples)


def main(root):
    data=defaultdict(list)
    for row in (root/'sites').read_text().splitlines():
        r=row.split()
        data[r[0]].append(r)
    with (root/'scores.tsv').open('w') as out,(root/'misses.tsv').open('w') as ex:
        print('a panel family tested tied mask successors total readable types internal bench kept kept_types kept_internal kept_bench'.replace(' ','\t'),file=out)
        print('family mask window sites internal first_key index'.replace(' ','\t'),file=ex)
        for a in (*PAIRS,0):
            lookup=read(root/f"{a}.masks")
            for panel in (data if a==15 else ['real']):
                report(data[panel],lookup,panel,a,out,ex)


if __name__=="__main__":
    main(Path(sys.argv[1]))
