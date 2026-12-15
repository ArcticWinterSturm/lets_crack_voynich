"""I520 reference panels, evaluated before the original P remainder."""
from collections import Counter,defaultdict
from pathlib import Path
import random
import numpy as np
from source_runs import groups
from application import sample
from laws import devices,derive,unique
from panel import LOCUS,assignments
from join import shifted
from plant import write

DS = (4,11,12)


def panels():
    keep = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = LOCUS.match(line)
        if p and p[4]=="P":
            keep.add(p[1]+"."+p[2])
    names = {key for key,parts in sample()}
    hands = assignments()
    sets = {"prior":[],"additional":[]}
    for key,parts in groups():
        locus = key.rsplit(".",1)[0]
        if locus in keep and sum(map(len,parts))>=4:
            sets["prior" if key in names else "additional"].append((key,hands.get(locus,"?"),parts))
    return sets


def count(strings,u):
    ctr = Counter()
    for s in strings:
        for i in range(len(s)-3):
            d = u.get(s[i:i+4])
            if d is not None:
                ctr[d] += 1
    return [ctr[d] for d in DS]


def shuffle(rows,rng):
    for k,h,p in rows:
        parts = p.copy()
        rng.shuffle(parts)
        yield "".join(parts)


def summarize(name,a):
    a = np.array(a)
    print(name,len(a),"means",*(f"{v:.4f}" for v in a.mean(0)),"min",*a.min(0),"max",*a.max(0),flush=True)


if __name__=="__main__":
    u = unique(derive(devices()[0]))
    sets = panels()
    print("order",*DS)
    for name,rows in sets.items():
        rng = random.Random(152410)
        print(name,len(rows),"stretches",sum(len("".join(p))-3 for k,h,p in rows),"windows")
        summarize("shuffled",[count(shuffle(rows,rng),u) for _ in range(199)])
    for a,b in [(13,32),(15,52)]:
        rng = random.Random(152420+a)
        states = defaultdict(list)
        for s,row in shifted(a,b).items():
            for e in row:
                states[s,e[2]%17].append(e)
        for name,rows in sets.items():
            n = [len("".join(p)) for k,h,p in rows]
            summarize((a,b,name),[count((write(size,rng,False,states)[0] for size in n),u) for _ in range(50)])
