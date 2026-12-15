"""Post hoc check of the injectivity assumption and dependence on individual stretches."""
from itertools import combinations, product
from pathlib import Path
import sys
import numpy as np
from chains import LETTERS, chains


if __name__=="__main__":
    support = np.load(Path(sys.argv[1])/"support.npy")
    pairs = list(product(range(4),repeat=2))
    names,allowed = [],[]
    for (name,_,_,letters,_),mask in zip(chains(),support):
        if not 0<mask.sum()<4**len(letters):
            continue
        assert set(letters)<={0,1}
        names.append(name)
        valid = {p for p in pairs if mask[int("".join(str(p[i]) for i in letters),4)]}
        allowed.append(valid)
        print(name,"allowed kt"," ".join(str(a)+str(b) for a,b in sorted(valid)))
    for distinct in (False,True):
        pool = {p for p in pairs if not distinct or p[0]!=p[1]}
        result = pool.intersection(*allowed)
        print("distinct",distinct,"intersection",sorted(result))
        for i,k in enumerate(names):
            other = pool.intersection(*(allowed[:i]+allowed[i+1:]))
            if other!=result:
                print("remove",k,"adds",sorted(other-result))
        for n in range(1,len(names)+1):
            witnesses = [c for c in combinations(range(len(names)),n)
                         if pool.intersection(*(allowed[i] for i in c))==result]
            if witnesses:
                print("minimum",n,"sets",len(witnesses),"example",*(names[i] for i in witnesses[0]))
                break
