"""Uniform and biased input panels. Check actual start and d at each law."""
from collections import Counter,defaultdict
from pathlib import Path
import random
import sys
import numpy as np
from join import shifted
from laws import devices,derive,unique
from application import sample


def write(n,rng,bias,by_state):
    s = rng.randrange(136)
    words = []
    starts = {}
    i = 0
    while i<n:
        d = 11 if bias and rng.random()<.5 else rng.randrange(17)
        _,s,actual,w,_ = rng.choice(by_state[s,d])
        assert actual%17==d
        j = rng.randrange(len(w)) if not words else 0
        if not j:
            starts[i] = d
        words.append(w[j:])
        i += len(w)-j
    return "".join(words)[:n],starts


def trial(lengths,rng,bias,by_state,t,u):
    stats = Counter()
    freq = Counter()
    for n in lengths:
        x,truth = write(n,rng,bias,by_state)
        count = pairs = 0
        before = False
        for i in range(3,n):
            w = x[i-3:i+1]
            assert w in t
            if t[w]:
                assert i in truth
                stats["starts"] += 1
            d = u.get(w)
            if d is not None:
                assert truth[i]==d,(x,i,d,truth)
                freq[d] += 1
                count += 1
                pairs += before
            before = d is not None
        stats["two_or_more"] += count>=2
        stats["pairs"] += pairs
    return [stats[k] for k in ("starts","two_or_more","pairs")]+[freq[i] for i in range(17)]


if __name__=="__main__":
    t = derive(devices()[0])
    u = unique(t)
    by_state = defaultdict(list)
    for s,row in shifted(13,32).items():
        for edge in row:
            by_state[s,edge[2]%17].append(edge)
    assert len(by_state)==136*17
    lengths = [sum(map(len,p)) for k,p in sample()]
    print("sites per panel",sum(n-3 for n in lengths),"pair positions",sum(n-4 for n in lengths))
    with (Path(sys.argv[1])/"simulations.tsv").open("w") as out:
        print("bias","panel","starts","two_or_more","pairs",*range(17),sep="\t",file=out)
        for bias in (0,1):
            rng = random.Random(152310+bias)
            a = []
            for j in range(50):
                v = trial(lengths,rng,bias,by_state,t,u)
                a.append(v)
                print(bias,j,*v,sep="\t",file=out)
            a = np.array(a)
            counts = a[:,2]
            print("bias",bias,"mean starts two_or_more pairs",*a[:,:3].mean(0),"range",min(counts),max(counts))
            print("checked",a[:,3:].sum(),"singletons over 50 panels",*a[:,3:].sum(0))
            if not bias:
                limit = np.quantile(counts,.95)
            else:
                print("uniform q95",limit,"biased above",(counts>limit).sum(),"of 50")
