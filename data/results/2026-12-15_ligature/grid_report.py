"""Summarize selected settings, perfect and near-perfect counts, and mask unions."""
import csv
from pathlib import Path
import sys
import numpy as np
from ligature import RULES,PAIRS

PROBES = [("f31v.6.1",1),("f87r.2.1",4),("f31v.6.1",2),("f31v.6.1",3)]
WINS = [a*68+52 for a in [15,16,17,52,59,61]]


def values(x):
    return [i for i in range(17) if x>>i&1]


if __name__=="__main__":
    work = Path(sys.argv[1])
    raw = np.loadtxt(work/"raw_grid",dtype=int)
    assert raw.shape==(4624,26) and np.array_equal(raw[:,0]*68+raw[:,1],np.arange(4624))
    with (work/"masks.tsv").open() as f:
        entries = {(int(r["a"]),int(r["b"]),r["rule"],r["key"],int(r["gallows_index"])):int(r["mask"])
                   for r in csv.DictReader(f,delimiter="\t")}
    for a,b in PAIRS:
        row = raw[a*68+b]
        x = [entries[a,b,rule,key,j] for key,j in PROBES for rule in RULES]
        assert np.array_equal(row[10:],x)
        print("checked probes",a,b,"counts",*row[2:10])
    labels = ["a","b"]+[prefix+r for prefix in ("real_","mixed_","F31_","P87_","f31a_","f31b_") for r in RULES]
    np.savetxt(work/"offsets.tsv",raw,fmt="%d",delimiter="\t",header="\t".join(labels),comments="")
    for i,name in enumerate(labels[2:10],2):
        v = raw[:,i]
        print(name,"max",v.max(),"ties",sum(v==v.max()),"417 416+ 414+",*(sum(v>=k) for k in (417,416,414)))
    for name,panel in [("all",raw),("I504",raw[WINS])]:
        for j,(k,i) in enumerate(PROBES):
            x = panel[:,10+j*4:14+j*4]
            u = np.bitwise_or.reduce(x,axis=1)
            print(name,k,i,"possible",sum(u>0),"forced",sum(v.bit_count()==1 for v in u),
                  "union",values(int(np.bitwise_or.reduce(u))))
    print("I504 totals by rule")
    for row in raw[WINS]:
        print(*row[:10])
