"""Read one character at a time, keeping pending output until a command boundary."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
import numpy as np

from join import shifted
from chains import LETTERS, KEYS, chains

ALL = (1<<136)-1
new = defaultdict(lambda:defaultdict(dict))
initial = defaultdict(lambda:defaultdict(int))
for s,row in shifted(13,32).items():
    for _,t,d,w,_ in row:
        moves = new[w[0]][w[1:]]
        moves[s] = moves.get(s,0) | 1<<t
        for i in range(len(w)):
            initial[w[i]][w[i+1:]] |= 1<<t


@lru_cache(maxsize=16384)
def advance(c,active):
    result = {}
    for rest,moves in new[c].items():
        mask = 0
        for s,bits in moves.items():
            if (active>>s)&1:
                mask |= bits
        if mask:
            result[rest] = mask
    return result


@lru_cache(maxsize=8192)
def run(text,start,first,last):
    pending = {"":start}
    for i,c in enumerate(text):
        if first and i==0:
            pending = initial[c]
            continue
        after = dict(advance(c,pending.get("",0)))
        for rest,states in pending.items():
            if rest and rest[0]==c:
                after[rest[1:]] = after.get(rest[1:],0) | states
        pending = after
    return int(any(pending.values())) if last else pending.get("",0)


def accepts(parts,sequence):
    active = run(parts[0],ALL,True,False)
    for i,q in enumerate(sequence):
        step = 34*int(q)
        active = ((active<<step)&ALL) | (active>>(136-step))
        active = run(parts[i+1],active,False,i==len(sequence)-1)
    return bool(active)


if __name__=="__main__":
    support = np.load(Path(sys.argv[1])/"support.npy")
    rows = list(chains())
    checked = 0
    survivors = np.ones(24,bool)
    empty = 0
    for (name,hand,fresh,letters,parts),mask in zip(rows,support):
        empty += int("" in parts)
        seq = list(product(range(4),repeat=len(letters)))
        for i,p in enumerate(seq):
            assert accepts(parts,p)==bool(mask[i]),(name,p)
            checked += 1
        if 0<mask.sum()<len(seq):
            good = np.array([accepts(parts,tuple(k[letters])) for k in KEYS])
            survivors &= good
            spell = "".join(LETTERS[i] for i in letters)
            print(name,"separate",int(fresh),spell,"sequences",mask.sum(),"/",len(seq),
                  "keys",good.sum(),"reject"," ".join("".join(map(str,k)) for k in KEYS[~good]) or "-")
    print("verified",checked,"sequences","runs with empty segment",empty)
    print("intersection"," ".join("".join(map(str,k)) for k in KEYS[survivors]))
