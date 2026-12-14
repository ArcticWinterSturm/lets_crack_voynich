"""Restrict repeat requirements to counts shared across three readings per locus."""

from collections import Counter
import csv
from pathlib import Path
import numpy as np
from exits import sites
from join import FORMS, corpora, read_book, reference


def shared():
    local=Counter((p,line,end) for p,line,left,end,value,right in sites()
                  if value and left.endswith("qokee"+end))
    counts=Counter()
    recorded=Counter()
    with Path(__file__).with_name("parallel.csv").open() as f:
        for row in csv.DictReader(f):
            key=row["folio"],row["line"],row["ending"]
            recorded[key]+=int(row["ZL3b"])
            hits=[int(row[x]) for x in ("ZL3b","IT2a","RF1b")]
            if len(set(hits))!=1:
                print("difference",key,hits)
            counts[key[2]]+=min(hits)
    assert recorded==local
    print("loci",len({k[:2] for k in local}),"folios",len({k[0] for k in local}),
          "occurrences",sum(local.values()),"shared",counts["y"],counts["dy"])
    return np.array([counts["y"],counts["dy"]])


def main(root):
    need=shared()
    books=corpora.texts("latin")
    sizes=np.array([len(read_book(b.name)) for b in books])
    c,units,raw=reference()
    a=np.stack([np.fromfile(root/(name+".bin"),dtype=np.uint32).reshape(4624,len(books),71)
                for name in FORMS[2:]],axis=-1).astype(np.int64)
    for indices in ([0],[34],[68],list(range(68)),[69],[70]):
        v=a[:,:,indices,:]
        miss=np.maximum(need-v,0).sum(axis=-1)
        tot=v.sum(axis=1)
        print("first shift and number",indices[0],len(indices),"missing",miss.min(),
              "full",int((miss==0).sum()),"within one",int((miss<=1).sum()),
              "pooled settings at rate units raw",*[int((tot*d>=need*sizes.sum()).all(axis=-1).sum()) for d in (units,raw)])


if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
