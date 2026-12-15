"""Exhaust bench shift sequences across complete stretches."""
from collections import Counter
import itertools
from pathlib import Path
import re
import sys
import numpy as np

from benchturn import LETTERS, assignments, groups
from deal import dealt
from feasibility import isolated
from moves import Reader

KEYS = np.array(list(itertools.permutations(range(4))),dtype=int)
SUBSET = [1,2,3]
assert ["".join(map(str,v)) for v in KEYS[SUBSET]]==["0132","0213","0231"]
SETTINGS = [(13,32)]+[(a,52) for a in (15,16,17,52,59,61)]


def chains():
    used = {name.split("@")[0] for name,_,_,_ in isolated()}
    hands = assignments()
    for name,parts in groups():
        x = "".join(re.sub("ai+n","aiin",re.sub("c([ktpf])h",lambda m:m[1].upper(),p)) for p in parts)
        seq = [LETTERS.index(c.lower()) for c in x if c.isupper()]
        if len(seq)>=2:
            yield name,hands.get(name.rsplit(".",1)[0],"?"),name not in used,seq,re.split("[KTPF]",x)


def segment(rd,text,states):
    # states has one row per command prefix and one column per wheel state.
    f = [np.zeros_like(states) for _ in range(len(text)+1)]
    f[0] = states
    for i in range(len(text)):
        if not f[i].any():
            continue
        for j in range(i+1,min(i+9,len(text))+1):
            arc = rd.whole.get(text[i:j])
            if arc is not None:
                s,t,_,_ = arc
                np.logical_or.at(f[j].T,t,f[i][:,s].T)
    return f[-1]


def propagate(rd,parts):
    f = (rd.forward(parts[0])>0)[None,:] if parts[0] else np.ones((1,136),bool)
    for i,word in enumerate(parts[1:]):
        f = np.stack([np.roll(f,34*q,axis=1) for q in range(4)],axis=1).reshape(-1,136)
        if i==len(parts)-2:
            return (f & (rd.backward(word)>0)).any(1)
        if word:
            f = segment(rd,word,f)


def encode(panel):
    seq = []
    hands = []
    intervals = []
    bases = []
    for _,h,_,x,_ in panel:
        intervals.append(slice(len(seq),len(seq)+len(x)))
        seq.extend(x)
        hands.extend([h]*len(x))
        bases.extend(4**np.arange(len(x)-1,-1,-1))
    return np.array(seq),np.array(hands),intervals,np.array(bases)


def scores(support,letters,intervals,bases):
    idx = np.add.reduceat(KEYS[:,letters]*bases,[i.start for i in intervals],axis=1)
    return support[np.arange(len(intervals)),idx].sum(1)


def null(panel,support,within):
    letters,hands,intervals,bases = encode(panel)
    pool = intervals if within else [np.flatnonzero(hands==h) for h in np.unique(hands)]
    rng = np.random.default_rng(151527 if within else 151525)
    best = []
    count = Counter()
    n = support.any(1).sum()
    for _ in range(999):
        draw = letters.copy()
        for ix in pool:
            draw[ix] = rng.permutation(letters[ix])
        z = scores(support,draw,intervals,bases)
        best.append(z.max())
        count[int((z==n).sum())] += 1
    return np.array(best),sorted(count.items())


def plant(panel,support):
    _,_,intervals,bases = encode(panel)
    rng = np.random.default_rng(151526)
    inv = np.argsort(KEYS[SUBSET[0]])
    possible = [np.flatnonzero(r) for r in support]
    ties = Counter()
    for _ in range(200):
        letters = np.zeros(len(bases),int)
        for ix,options in zip(intervals,possible):
            if len(options):
                letters[ix] = inv[(rng.choice(options)//bases[ix])%4]
        z = scores(support,letters,intervals,bases)
        assert z[SUBSET[0]] == support.any(1).sum()
        ties[int((z==z.max()).sum())] += 1
    print("planted ties",sorted(ties.items()),"unique",ties[1])


def summarize(label,panel,support,log,controls):
    arr = encode(panel)
    z = scores(support,arr[0],arr[2],arr[3])
    n = int(support.any(1).sum())
    unrestricted = int((support.sum(1)==[4**len(r[3]) for r in panel]).sum())
    survive = int((z==n).sum())
    print(label,"runs",len(panel),"sites",len(arr[0]),"possible",n,"all sequences",unrestricted,
          "conditional survivors",survive,"unconditional",int((z==len(panel)).sum()),
          "best",z.max(),"ties",int((z==z.max()).sum()),"three",z[SUBSET].tolist(),
          "zero",support[:,0].sum())
    print(label,*z,sep="\t",file=log)
    if controls:
        for within in (False,True):
            best,counts = null(panel,support,within)
            p = lambda v: (1+(best>=v).sum())/1000
            print("within" if within else "hand","conditional survivors",counts,
                  "null best range",best.min(),np.median(best),best.max(),
                  "p %.3f top three p %.3f"%(p(z.max()),p(z[SUBSET].max())))
        plant(panel,support)
    return survive


def main(work):
    rows = list(chains())
    assert len(rows)==285 and sum(len(r[3]) for r in rows)==634
    fresh = np.array([row[2] for row in rows])
    counts = []
    with (work/"keys.tsv").open("w") as log:
        print("setting",*("".join(map(str,r)) for r in KEYS),sep="\t",file=log)
        for j,(a,b) in enumerate(SETTINGS+[(13,32)]):
            rd = Reader(a,b,None if j<len(SETTINGS) else dealt()[1:])
            label = f"{a}_{b}" if j<len(SETTINGS) else "dealt"
            support = np.zeros((len(rows),4**5),bool)
            for i,row in enumerate(rows):
                v = propagate(rd,row[-1])
                support[i,:len(v)] = v
            if j==0:
                np.save(work/"support.npy",support)
            num = summarize(label,rows,support,log,j==0)
            if j<len(SETTINGS):
                counts.append(num)
            if j==0:
                summarize("separate",[r for r in rows if r[2]],support[fresh],log,True)
            del rd
    print("primary rank by fewest conditional survivors",1+sum(v<counts[0] for v in counts),
          "of",len(counts),"ties",counts.count(counts[0]))


if __name__=="__main__":
    main(Path(sys.argv[1]))
