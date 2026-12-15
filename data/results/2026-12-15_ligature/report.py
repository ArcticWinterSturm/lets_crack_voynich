"""Fixed-rule path support, isolated groups, controls and residue masks."""
from collections import defaultdict, Counter
from pathlib import Path
import random
import sys
from ligature import Paths,MARK,selection,convert,sites,RULES,PAIRS,accepts


def bare(rows,count):
    rng = random.Random(152100)
    pool = [(key,i) for key,_,_,parts,_,tag in rows if tag and "B" not in tag
            for i in sites("".join(parts))]
    chosen = defaultdict(set)
    for k,i in rng.sample(pool,count):
        chosen[k].add(i)
    for key,_,_,parts,_,tag in rows:
        if key in chosen:
            yield "".join("c"+c+"h" if i in chosen[key] else c for i,c in enumerate("".join(parts)))


def analyze(pair,rows,out):
    rd = Paths(*pair)
    panel = [r for r in rows if r[-1]=="B"]
    nsites = sum(len(MARK.findall("".join(p))) for _,_,_,p,_,_ in panel)
    control = list(bare(rows,nsites))
    previous = ["".join(r[3]) for r in rows if not r[-1] and rd.admits("".join(r[3]))]
    assert all(not MARK.search(x) for x in previous)
    print("offsets",*pair,"total",len(panel),"sites",nsites,"previous unchanged",len(previous),
          "bare control stretches",len(control))
    for rule in (*RULES,"","ch"):
        ok,shuffle,free,loose,p_only = [Counter() for _ in range(5)]
        stats = defaultdict(Counter)
        byletter = defaultdict(Counter)
        for key,h,p,parts,mixed,_ in panel:
            raw = "".join(parts)
            x = convert(raw,rule)
            a = rd.admits(x)
            ok[h] += a
            shuffle[h] += rd.admits(convert(mixed,rule))
            free[h] += accepts(x.lower(),False)
            p_only[h] += a and p
            loose[h] += 1
            if rule not in RULES:
                continue
            masks = rd.masks(x)
            assert all(masks)==a
            j = 0
            offset = 0
            for word in parts:
                group = convert(word,rule)
                local = rd.masks(group)
                for u,v in zip(sites(group),local):
                    m = masks[j]
                    c = group[u]
                    assert m&v==m
                    mode = "bench" if c.isupper() else "bare"
                    stats[mode][m.bit_count()] += 1
                    byletter[c]["all"] += 1
                    byletter[c]["admit"] += bool(m)
                    if m.bit_count()==1:
                        byletter[c][m.bit_length()-1] += 1
                        stats[mode]["local" if m==v else "extra"] += 1
                    if m and m!=v:
                        stats[mode]["narrower"] += 1
                    print(pair[0],pair[1],rule,key,h,int(p),j,offset+u,c,m,v,sep="\t",file=out)
                    j += 1
                offset += len(group)
            assert j==len(masks)
        both = sum(rd.admits(convert("".join(r[3]),rule)) for r in rows if r[-1]=="BI")
        other = sum(rd.admits(convert(x,rule)) for x in control)
        print(rule or "omit","written",sum(ok.values()),"shuffle",sum(shuffle.values()),"free",sum(free.values()),
              "P",sum(p_only.values()),"other blocks",both,other,
              "hands",[(h,ok[h],loose[h]) for h in sorted(loose)],flush=True)
        for mode,d in stats.items():
            print(mode,"forced",d[1],"local",d["local"],"extra",d["extra"],"narrower",d["narrower"],
                  "counts",[(i,d[i]) for i in range(18) if d[i]])
        for c in sorted(byletter):
            d = byletter[c]
            print(c,d["admit"],"of",d["all"],"forced",[(i,d[i]) for i in range(17) if d[i]])


if __name__=="__main__":
    rows = selection()
    print("P",sum(r[-1]=="B" and r[2] for r in rows),"of 417")
    with (Path(sys.argv[1])/"masks.tsv").open("w") as out:
        print("a","b","rule","key","hand","P","gallows_index","position","letter","mask","group_mask",
              file=out,sep="\t")
        for pair in PAIRS:
            analyze(pair,rows,out)
