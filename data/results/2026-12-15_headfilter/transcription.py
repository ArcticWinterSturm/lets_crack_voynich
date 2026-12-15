"""Sensitivity of the two m readings and exact anchors near them."""
from pathlib import Path
from collections import Counter
import csv
import sys
from geometry import devices,derive,unique,possible
from ligature import Paths
from bounds import blockers
from source_runs import groups


if __name__=="__main__":
    r = devices()[0]
    u = unique(derive(r))
    with (Path(sys.argv[1])/"witnesses.tsv").open() as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    four = [v for v in rows if v["d"]=="4"]
    assert [(v["key"],v["groups"]) for v in four]==[("f24r.11.1","okeem"),("f30r.3.1","keem")]
    inventory = dict(groups())
    # Change just the disputed group on f24r. The uncertain separator
    # before keem on f30r never changes its internal characters.
    for site in four:
        key = site["key"]
        x = "".join(inventory[key])
        print(key,"other obstructions",list(blockers(x)))
        variants = [x,x.replace("okeem","okeer")] if "okeem" in x else [x]
        for v in variants:
            print(key,"ZL" if v==x else "r variant",[(v[i:i+4],u[v[i:i+4]]) for i in range(len(v)-3)
                                                       if v[i:i+4] in u])
    for n in (2,1,0):
        support = Counter(int(v["d"]) for v in rows if v["d"]!="4")
        support[4] = n
        errors = [(sum(k for d,k in support.items() if b not in possible(r,[d])),b) for b in range(68)]
        print("retained m witnesses",n,"best",sorted(errors)[:5])
    for a,b in [(13,32)]+[(s,52) for s in (15,16,17,52,59,61)]:
        rd = Paths(a,b)
        print((a,b),"local",*(int(rd.admits(x)) for x in ("okeem","keem","okeemcheor","cheeykeem")),
              "whole",*(int(rd.admits("".join(inventory[row["key"]]))) for row in four))
    for page in ("f66r.70","f111r.36"):
        v = next(r for r in rows if r["line"]==page and r["d"]=="12")
        assert v["manual"]=="internal"
        print(page,v["groups"],v["trigger"],"manual internal")
