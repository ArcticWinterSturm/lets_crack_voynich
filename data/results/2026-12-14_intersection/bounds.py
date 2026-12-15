"""Find inclusion-minimal obstructions under arbitrary concatenation of emissions."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import re
import sys
import numpy as np

from check_grid import load
from panel import PAGE_HEADER, PAGE_VAR
from plain import rings
from source_runs import groups


def union():
    # For any fixed move the relevant offset can select any one outer head.
    r = next(rings())
    heads = sorted({h for h,_ in r[1]})
    for s in range(136):
        gap,last = divmod(s,2)
        for d in range(68):
            pos = (d + last*gap)%68
            for k in (0,1):
                slot = (pos-k*gap)%68
                t = 2*(pos if k else (gap-pos)%68)+k
                for h in heads:
                    w = h+r[3+k][slot][int(bool(h))]
                    if not last and k and slot==11 and h:
                        w += "e"
                    if w and "@" not in w:
                        yield s,t,w


trans = defaultdict(lambda: defaultdict(int))
for s,t,w in union():
    trans[w][s] |= 1<<t
width = max(map(len,trans))
inside = {""}
left = defaultdict(int)
right = defaultdict(int)
for w,edges in trans.items():
    for j in range(len(w)):
        for s,bits in edges.items():
            left[w[j:]] |= bits
            right[w[:j+1]] |= 1<<s
        inside.update(w[j:k] for k in range(j+1,len(w)+1))


@lru_cache(maxsize=16384)
def advance(w,active):
    out = 0
    for s,bits in trans[w].items():
        if active & (1<<s):
            out |= bits
    return out


def accepts(x, connected):
    if x in inside:
        return True
    f = [0]*(len(x)+1)
    for i in range(len(x)):
        if i and not f[i]:
            continue
        for j in range(i+1,min(i+width,len(x))+1):
            w = x[i:j]
            if not i:
                f[j] |= left.get(w,0)
            elif j == len(x):
                if w in right and (not connected or right[w]&f[i]):
                    return True
            elif w in trans:
                f[j] |= advance(w,f[i]) if connected else 1
    return False


def blockers(x):
    # The earliest admissible start cannot decrease as the right edge
    # advances. Each increase identifies one minimal forbidden suffix.
    start = 0
    for j in range(1,len(x)+1):
        previous = start
        while not accepts(x[start:j],False):
            start += 1
        if start>previous:
            yield start-1, j, x[start-1:j]


def source():
    # Include f57v in the separate inventory only. Reject any marked group.
    for raw in Path("ZL3b-n.txt").read_text().splitlines():
        p = PAGE_HEADER.match(raw)
        if p:
            section = dict(PAGE_VAR.findall(p[2])).get("I","?")
        entry = re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$",raw)
        if not entry:
            continue
        parts = []
        k = 0
        for word in re.split("[.,]",entry[3].strip())+[""]:
            if re.fullmatch("[a-z]+",word):
                parts.append(word)
            elif parts:
                k += 1
                yield f"{entry[1]}.{entry[2]}.{k}",section,parts
                parts = []


def describe(c):
    return ",".join(f"{h}={v}" for h,v in sorted(c.items())) or "-"


def analyze(work):
    rows, grid = load(work)
    n = len(rows)
    source_rows = list(source())
    parts = {k:v for k,_,v in source_rows}
    section = {k:s for k,s,_ in source_rows}
    assert [(k,v) for k,_,v in source_rows if not k.startswith("f57v.")] == list(groups())
    names = {r[0] for r in rows}
    whole, panel, internal, hit, join, certain = [Counter() for _ in range(6)]
    hands,sections = defaultdict(Counter),defaultdict(Counter)
    examples = {}
    evidence = {}
    print("dictionary",len(trans),"max length",width,"source runs including f57v",len(parts))
    for k,sec,words in source_rows:
        x = "".join(words)
        obs = list(blockers(x))
        whole.update(w for i,j,w in obs)
        if k in names:
            evidence[k] = obs
    for w in whole:
        assert not accepts(w,False) and accepts(w[:-1],False) and accepts(w[1:],False)
    best = (grid[:,:n]==2).sum(1).argmax()
    print("fixed", divmod(int(best),68))
    for col in (3,4):
        counts = Counter()
        fixed = grid[:,(col-3)*n:(col-2)*n]==2
        possible = fixed.any(axis=0)
        for idx,(key,folio,hand,raw,mixed) in enumerate(rows):
            x = raw if col==3 else mixed
            connected = accepts(x,True)
            free = accepts(x,False)
            assert fixed[best,idx] <= possible[idx] <= connected <= free
            counts.update({"fixed":int(fixed[best,idx]),"any":int(possible[idx]),
                           "variable":int(connected),"dictionary":int(free)})
            if col==4:
                continue
            assert "".join(parts[key]) == x
            obs = evidence[key]
            assert bool(obs) != free
            cuts = set(np.cumsum(list(map(len,parts[key]))))
            seen = set()
            local = set()
            for i,j,w in obs:
                seen.add(w)
                panel[w] += 1
                if any(i<z<j for z in cuts):
                    join[w] += 1
                else:
                    local.add(w)
                    internal[w] += 1
                examples.setdefault(w,f"{key}@{i}")
            for w in seen:
                hit[w] += 1
                hands[w][hand] += 1
                sections[w][section[key]] += 1
            certain.update(local)
            if seen:
                counts["interior" if local else "only_joins"] += 1
                counts["multiple_occurrences"] += len(obs)>1
                counts["single_symbol_present"] += any(len(w)==1 for w in seen)
        print("original" if col==3 else "shuffled", "written",dict(counts))
        print("blocked", [(k,n-counts[k]) for k in ("fixed","any","variable","dictionary")])
    print("panel types",len(hit),"occurrences",sum(panel.values()),"internal",sum(internal.values()),
          "join",sum(join.values()),"all source types",len(whole))
    print("lengths by occurrence",sorted(Counter(len(w) for w in panel.elements()).items()))
    with (work/"blockers.tsv").open("w") as out:
        print("text","runs","occurrences","internal_runs","internal","joins","book_occurrences",
              "hands","sections","first_example",sep="\t",file=out)
        for w in sorted(hit,key=lambda w:(-hit[w],w)):
            print(w,hit[w],panel[w],certain[w],internal[w],join[w],whole[w],
                  describe(hands[w]),describe(sections[w]),examples[w],sep="\t",file=out)


if __name__ == "__main__":
    analyze(Path(sys.argv[1]))
