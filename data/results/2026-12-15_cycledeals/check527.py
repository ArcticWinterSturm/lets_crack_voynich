"""Old-implementation replay with the I526 reachability code."""
from pathlib import Path
import sys
import itertools
from collections import defaultdict
from readability import Reader

ORDERS=['1'+''.join(p) for p in itertools.permutations("234")]


def arrows(order):
    z=[int(i)-1 for i in order]
    return sum(1<<(4*i+j) for i,j in zip(z,z[1:]+z[:1]))


def digit(order):
    z=[int(i)-1 for i in order]
    return sum(j<<(2*i) for i,j in zip(z,z[1:]+z[:1]))


def main(root):
    g=defaultdict(list)
    with (root/"1.edges").open() as f:
        for i in range(int(next(f))):
            s,t,d,z=next(f).split()
            g[int(s)].append((int(s),int(t),int(d),z,None))
    r=Reader(g)
    words={row.split()[3] for row in (root/"sites").read_text().splitlines() if row.startswith('real ')}
    for order in ORDERS:
        k=arrows(order)
        r.graphs[k]=[sum(((1<<17)-1)<<(17*j) for j in range(4) if (k>>(4*i+j))&1) for i in range(4)]
    n=0
    for w,line in zip((root/"types").read_text().splitlines(),(root/"1.fits").read_text().splitlines(),strict=True):
        if w not in words:
            continue
        b,m=line.split()
        assert r.fits(w)==int(b)
        for o in ORDERS:
            assert r.fits(w,arrows(o))==((int(m,16)>>digit(o))&1),(w,o)
        n+=1
    assert n==1198
    print("Fresh deal 1 matches I526 for unrestricted and six cycles on",n,"types")


if __name__=="__main__":
    main(Path(sys.argv[1]))
