"""Post hoc explanation for two offset identities, relaxing the head at every move."""
from collections import defaultdict
from pathlib import Path
import numpy as np
from bounds import union,advance,left,trans
from plain import rings


def final(s):
    f = [0]*(len(s)+1)
    for j in range(1,len(s)+1):
        f[j] = left[s[:j]]
        for i in range(1,j):
            if s[i:j] in trans:
                f[j] |= advance(s[i:j],f[i])
    return {i%2 for i in range(136) if f[-1]>>i&1}


if __name__=="__main__":
    import sys
    grid = np.loadtxt(Path(sys.argv[1])/"offsets.tsv",skiprows=1,dtype=int)
    for j in (14,22):
        masks = np.bitwise_or.reduce(grid[:,j:j+4],axis=1)
        expect = 1<<((grid[:,1]+3)%17) if j==14 else 1<<12
        assert np.all((masks==0)|(masks==expect))
        print(j,"matches",np.count_nonzero(masks))
    r = next(rings())
    for s in ("m","me","ee","hee"):
        print(s,"previous rings",sorted(v+3 for v in final(s)))
    # Multiple characters could belong to one emission. Enumerate overlaps.
    for pattern in ("mp","mep","heef"):
        possibilities = set()
        for w in trans:
            for i,c in enumerate(w):
                if c!=pattern[-1]:
                    continue
                pre = w[:i]
                if not (pre.endswith(pattern[:-1]) or pattern[:-1].endswith(pre)):
                    continue
                prior = pattern[:-1][:max(0,len(pattern)-1-i)]
                rings_in = final(prior) if prior else {0,1}
                for s,t in trans[w].items():
                    if s%2 in rings_in:
                        possibilities.add((w,i,s%2))
        print(pattern,"emissions",len(possibilities),"positions",sorted({i for w,i,v in possibilities}),
              "incoming",sorted({v+3 for w,i,v in possibilities}))
        if pattern=="heef":
            assert possibilities=={("f",0,1)}
        else:
            assert all(i==0 and v==1 for w,i,v in possibilities)
    print("heads containing p",[(i,h) for i,(h,_) in enumerate(r[1]) if "p" in h])
    print("bare f",[(i,j) for i in (3,4) for j,pair in enumerate(r[i]) if pair[0]=="f"])
