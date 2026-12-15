"""List all local witnesses, tolerances and available manual readings."""
from collections import Counter,defaultdict
import csv
from pathlib import Path
import re
import sys
from reference import panels,DS
from geometry import devices,derive,unique,possible

LOOK = Path("../remotefox/cteni")


def manual(line,w,u):
    p = LOOK/(line.split(".")[0]+".txt")
    if not p.exists():
        return "absent"
    for row in p.read_text().splitlines():
        if row.startswith(line+"\t"):
            raw = row.split("\t")[1]
            if not raw.strip():
                return "empty"
            words = re.findall("[a-z]+",raw)
            if any(w in s for s in words):
                return "internal"
            if w in "".join(words):
                return "joined"
            return "different"
    return "no_line"


def scan(name,rows,u):
    for key,h,parts in rows:
        x = "".join(parts)
        line = key.rsplit(".",1)[0]
        page = line.split(".")[0]
        folio = re.match("f[0-9]+",page)[0]
        idx = [j for j,w in enumerate(parts) for _ in w]
        for i in range(3,len(x)):
            w = x[i-3:i+1]
            if w not in u:
                continue
            d = u[w]
            yield dict(panel=name,key=key,hand=h,folio=folio,page=page,line=line,position=i,
                       trigger=w,d=d,internal=int(idx[i]==idx[i-3]),groups=".".join(parts[idx[i-3]:idx[i]+1]),
                       manual=manual(line,w,u) if d!=11 else "-")


def report(name,rows,choices,rank):
    print(name,len(rows),"sites")
    for d in DS:
        sites = [r for r in rows if r["d"]==d]
        print(d,"sites",len(sites),"folios",len({r["folio"] for r in sites}),
              "pages",len({r["page"] for r in sites}),"by hand",sorted(Counter(r["hand"] for r in sites).items()))
    for key in ("page","line","key"):
        grouped = defaultdict(set)
        for r in rows:
            grouped[r[key]].add(r["d"])
        print(key,"coexist",sorted(Counter(tuple(sorted(s)) for s in grouped.values() if len(s)>1).items()))
    errors = []
    for b in range(68):
        wrong = [r for r in rows if b not in choices[r["d"]]]
        errors.append((len(wrong),len({r["folio"] for r in wrong}),b))
    for j,(n,m,b) in enumerate(sorted(errors)):
        print(name,j+1,b,n,m,sep="\t",file=rank)
    print("misses 33 37 52 65",*[errors[b][0] for b in (33,37,52,65)])
    for k in (0,1,3):
        print("allow",k,[b for n,m,b in errors if n<=k])


if __name__=="__main__":
    root = Path(sys.argv[1])
    drawn,deal = devices()
    u = unique(derive(drawn))
    choices = {d:set(possible(drawn,[d])) for d in DS}
    rows = [r for name,part in panels().items() for r in scan(name,part,u)]
    with (root/"witnesses.tsv").open("w") as out:
        w = csv.DictWriter(out,fieldnames=rows[0].keys(),delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with (root/"ranking.tsv").open("w") as out:
        print("panel","order","b","missed_sites","missed_folios",sep="\t",file=out)
        for name in ("prior","additional","pooled"):
            part = [r for r in rows if name=="pooled" or r["panel"]==name]
            report(name,part,choices,out)
            report(name+"_internal",[r for r in part if r["internal"]],choices,out)
        control = unique(derive(deal))
        dealt = [r for name,part in panels().items() for r in scan(name,part,control)]
        report("deal",dealt,{d:set(possible(deal,[d])) for d in DS},out)
    print("covered extras",[(r["line"],r["trigger"],r["manual"]) for r in rows
                           if r["d"]!=11 and r["manual"]!="absent"])
    print("all four sites",[(r["key"],r["position"],r["groups"],r["trigger"]) for r in rows if r["d"]==4])
