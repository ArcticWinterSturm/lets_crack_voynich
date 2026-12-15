"""Count local starts and adjacent pairs on original and shuffled stretches."""
from collections import Counter
import csv
from pathlib import Path
import random
import sys
from bounds import accepts
from laws import devices,derive,unique
from source_runs import groups

BASE = Path(__file__).parent.parent/"2026-12-14_intersection"


def sample():
    with (BASE/"per_run.tsv").open() as f:
        ids = {r["run"] for r in csv.DictReader(f,delimiter="\t") if int(r["exact"])>0}
    out = [(k,parts) for k,parts in groups() if k in ids]
    assert len(out)==len(ids)==746,len(ids)
    assert all(accepts("".join(p),False) for _,p in out)
    return out


def describe(rows,t,name,out):
    u = unique(t)
    z = Counter()
    freq = Counter()
    pairs = Counter()
    for key,parts in rows:
        x = "".join(parts)
        z["sites"] += len(x)-3
        z["pair_positions"] += len(x)-4
        seams = set()
        at = 0
        for word in parts[:-1]:
            at += len(word)
            seams.add(at)
        prev = None
        number = 0
        linked = False
        for i in range(3,len(x)):
            w = x[i-3:i+1]
            z["readable"] += w in t
            z["forced_start"] += bool(t.get(w))
            d = u.get(w)
            if d is not None:
                number += 1
                freq[d] += 1
                crosses = any(j in seams for j in range(i-2,i+1))
                z["cross"] += crosses
                joint = "-"
                if prev is not None:
                    linked = True
                    pairs[prev,d] += 1
                    joint = int(any(j in seams for j in range(i-3,i+1)))
                    z["cross_pair"] += joint
                print(name,key,i,w,d,int(crosses),prev if prev is not None else "-",joint,
                      sep="\t",file=out)
            prev = d
        z["singleton"] += number
        z["one_or_more"] += number>0
        z["two_or_more"] += number>=2
        z["paired_runs"] += linked
    print(name,len(rows),"stretches",sorted(z.items()))
    print("by residue",sorted(freq.items()),"adjacent",sum(pairs.values()),sorted(pairs.items()))
    return sum(pairs.values())


def shuffled(rows,u,observed):
    rng = random.Random(152300)
    # A local pair is a five-character window with both overlapping triggers.
    pair = {a+b[-1] for a in u for b in suffixes[a[1:]]}
    draws = []
    for _ in range(999):
        total = 0
        for _,parts in rows:
            p = parts.copy()
            rng.shuffle(p)
            x = "".join(p)
            total += sum(x[j:j+5] in pair for j in range(len(x)-4))
        draws.append(total)
    print("shuffles",len(draws),"min",min(draws),"mean %.6f"%(sum(draws)/len(draws)),
          "max",max(draws),"upper %.3f"%((1+sum(v>=observed for v in draws))/1000))


if __name__=="__main__":
    from collections import defaultdict
    rows = sample()
    print("readable relaxed connected",sum(accepts("".join(parts),True) for k,parts in rows))
    a,b = map(derive,devices())
    with (Path(sys.argv[1])/"hits.tsv").open("w") as out:
        print("table","run","position","trigger","difference","crosses","previous","pair_crosses",sep="\t",file=out)
        obs = describe(rows,a,"drawn",out)
        describe(rows,b,"deal",out)
    suffixes = defaultdict(list)
    for w in unique(a):
        suffixes[w[:3]].append(w)
    shuffled(rows,unique(a),obs)
