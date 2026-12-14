"""Post hoc denominator and rank checks with the earlier Python path solver."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import re
import sys
import numpy as np

from length import index
from read_tail import POS, panel, shifted, extra


def verify(work):
    rows = list(panel())
    path = Path(__file__).resolve().parent.parent/"2026-12-14_intersection/per_run.tsv"
    with path.open() as f:
        support = {r["run"]:int(r["exact"]) for r in csv.DictReader(f, delimiter="\t")}
    with (work/"examples.tsv").open() as f:
        samples = {r["name"]:r for r in csv.DictReader(f, delimiter="\t")}
    with (work/"positions.tsv").open() as f:
        places = defaultdict(list)
        for r in csv.DictReader(f,delimiter="\t"):
            key = int(r["a"]),int(r["b"]),r["rule"]
            assert int(r["position"]) == len(places[key])
            places[key].append(tuple(int(r[c]) for c in ("original","shuffle","excess")))
    cohort = np.array([0 if r[0] in samples else 1 if not ok else 2
                       for r,ok in zip(rows,(support[r[0]] for r in rows))])
    print("ir-only, other failures, possible at some pair",np.bincount(cohort).tolist())
    assert np.bincount(cohort).tolist() == [161,1553,746]
    classes = defaultdict(list)
    for name,_,_,x,_ in rows:
        if name in samples:
            group = tuple(sorted(set(re.findall("a?i+r",x))))
            classes[group].append(samples[name])
    for g,rs in sorted(classes.items()):
        print("class",g,len(rs),"tail literal/variable counts, dictionary then both pairs",
              [(sum(int(r[prefix+"tail_literal"]) for r in rs),
                sum(int(r[prefix+"tail_variable"]) for r in rs))
               for prefix in ("","13_32_","15_52_")],"example",rs[0]["name"])
    for a,b in ((13,32),(15,52)):
        original = index(shifted(a,b))
        base = np.array([original(r[3]) for r in rows])
        print("pair",a,b,"old successes",int(base.sum()))
        for tag,prefix in (("tail",""),("whole","d")):
            for style,ns in (("_literal",(2,)),("_variable",(1,2,3))):
                rule = tag+style
                heads = tuple(prefix+"a"+"i"*n+"r" for n in ns)
                graph = shifted(a,b)
                for s,t,w in extra(heads,POS,(a,b)):
                    graph[s].append((s,t,(POS+(a,b)[s%2])%68,w,None))
                accepts = index(graph)
                flags = np.array([accepts(row[3]) for row in rows])
                assert not (base & ~flags).any()
                label = f"{a}_{b}_{rule}"
                assert all(int(samples[r[0]][label])==int(v) for r,v in zip(rows,flags) if r[0] in samples)
                shuffle = sum(accepts(row[4]) for row in rows if row[0] in samples)
                values = np.array(places[a,b,rule])
                assert len(values)==68
                assert (flags[cohort==0].sum(),shuffle) == tuple(values[POS,:2])
                ranks = 1+(values>values[POS]).sum(0)
                ties = (values==values[POS]).sum(0)
                print(rule,"passed",np.bincount(cohort[flags],minlength=3).tolist(),
                      "lost",int((base & ~flags).sum()),"ranks",ranks.tolist(),"ties",ties.tolist())


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
