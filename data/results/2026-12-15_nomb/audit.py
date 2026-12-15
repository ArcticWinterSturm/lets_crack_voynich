"""Check the matrix with independent left-to-right propagation in four characters."""
from collections import defaultdict, Counter
from pathlib import Path
import random
import sys
import numpy as np
from compare import SHORT,unbroken
from matrix import code,decode,table
from laws import devices
from reference import panels


def direct(r,b):
    # Reconstruct possible states by choosing the inner slot first.
    start,end,whole = defaultdict(int),defaultdict(int),defaultdict(lambda:defaultdict(int))
    within = set()
    any_heads = set(h for h,_ in r[1])
    for s in range(136):
        gap,last = divmod(s,2)
        for k in (0,1):
            for j,pair in enumerate(r[k+3]):
                d = (j+(k-last)*gap)%68
                t = 2*((gap+(j if k else -j))%68)+k
                for h in [r[1][(d-b)%68][0]] if last else any_heads:
                    w = h+pair[bool(h)]
                    if not last and k and j==11 and h:
                        w += "e"
                    if not w or "@" in w:
                        continue
                    if len(w)<=2:
                        whole[w][s] |= 1<<t
                    for i in range(1,min(3,len(w))+1):
                        start[w[-i:]] |= 1<<t
                        end[w[:i]] |= 1<<s
                    for i in range(len(w)-3):
                        within.add(w[i:i+4])
    def check(x):
        f = [0]*4
        if x in within:
            return True
        for j in (1,2,3):
            f[j] = start[x[:j]]
            for i in range(1,j):
                for s,t in whole[x[i:j]].items():
                    if f[i]>>s&1:
                        f[j] |= t
            if f[j]&end[x[j:]]:
                return True
        return False
    return check


if __name__=="__main__":
    root = Path(sys.argv[1])
    x = unbroken(sum(panels().values(),[]))
    c,n = np.unique(x,return_counts=True)
    for name,r in zip(("drawn","deal"),devices()):
        t = table(root,name)
        diff = t[c][:,SHORT].min(1)!=t[c][:,SHORT].max(1)
        test = set(c[diff])|set(random.Random(152550).sample(list(c),500))
        print(name,"exception types",sum(diff),"sites",n[diff].sum(),"checked types",len(test))
        for b in SHORT:
            check = direct(r,b)
            for i in test:
                assert check(decode(i))==bool(t[i,b]),(b,decode(i))
        if name=="drawn":
            counts = Counter()
            for row in (root/"exceptions.tsv").read_text().splitlines()[1:]:
                q = row.split("\t")
                counts[q[4],"".join(q[5:])] += 1
            assert sum(counts.values())==n[diff].sum()
            print("internal, admission at 33 37 52 65",sorted(counts.items()))
