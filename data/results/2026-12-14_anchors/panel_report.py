"""Replay every reported hit, group counts by inputs and inspect selected witnesses."""
from collections import Counter
import sys
from pathlib import Path
import numpy as np
from trace_run import Trace
from inputs import stretches
from branch_order import load_books
from plain import corpora


def main(root):
    data=dict(stretches())
    lines=(root/"cases").read_text().splitlines()
    books=[s.tobytes() for s in load_books(root)]
    with (root/"books.tsv").open("w") as out:
        print("index","group","book","folded_length",sep="\t",file=out)
        for i,seq in enumerate(books):
            print(i,("project","shuffle","alternate")[i//25],
                  corpora.texts("latin")[i%25].name,len(seq),sep="\t",file=out)
    names=[row.split()[0] for row in lines[-16:]]
    checks=Counter()
    traces={k:Trace(data[k]) for k in names}
    totals=np.zeros((16,75,4),dtype=np.int64)
    plants=0
    for line in (root/"scan.log").read_text().splitlines():
        name,*values=line.split()
        if name=="plant":
            plants+=1
            continue
        b,n,size,raw,live,finish,first=map(int,values)
        assert size==len(books[b]) and n==len(data[name])
        totals[names.index(name),b]=[size,raw,live,finish]
    assert plants==100 and np.all(totals[:,:,0]>0)
    print("100 planted starts retained")
    seen=set()
    for row in (root/"hits.tsv").read_text().splitlines():
        name,b,j=row.split()
        b,j=int(b),int(j)
        assert (name,b,j) not in seen
        seen.add((name,b,j))
        hit=traces[name].witness(books[b],j)
        assert hit is not None,(name,b,j)
        checks[name,b]+=1
    print("unique hits independently replayed",len(seen))
    for i,k in enumerate(names):
        assert all(checks[k,b]==totals[i,b,3] for b in range(75))
    print("name length text then full counts project shuffled alternate")
    for k,row in zip(names,totals):
        print(k,len(data[k]),data[k],*row[:,3].reshape(3,25).sum(1))
    print("pairs of target and start, prefix six, prefix on live paths, complete")
    for j,label in enumerate(["project","shuffle","alternate"]):
        group=totals[:,25*j:25*(j+1)]
        print(label,"pooled",*group.sum(axis=(0,1)))
        for i in range(4):
            print(label,"length",10+5*i,"to",14+5*i,*group[4*i:4*i+4].sum(axis=(0,1)))


if __name__=="__main__":
    main(Path(sys.argv[1]))
