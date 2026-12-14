"""Supply exact incoming and outgoing wheel-state sets at the second q."""

from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
import re
import sys
import subprocess

from exits import sites, G
from cutstep import arcs, cut, slots
from length import FORMS, paths, graph
from route import read_book, latin17, corpora, compact, targets, letters


def maps(g):
    # A q must begin a move. A second q closes the first form exactly.
    assert not any("q" in w[1:] for row in g.values() for _,t,d,w,f in row)
    table=defaultdict(int)
    for i,w in enumerate(FORMS):
        for p in paths(g,w):
            z="".join(e[3] for e in p)
            assert z.startswith(w)
            ds=bytes(e[2]%17 for e in p)
            table[2,i,ds] |= 1<<p[0][0]
            if z==w:
                table[0,i,ds[::-1]] |= 1<<p[-1][1]
                table[1,i,ds[:0:-1]] |= 1<<p[-1][1]
    return table


def rows(table):
    for (side,i,ds),val in sorted(table.items()):
        yield f"{side} {i} {letters(ds) or '-'} {val&((1<<64)-1)} {(val>>64)&((1<<64)-1)} {val>>128}"


def reference():
    pairs=Counter()
    for page,line,left,end,d,right in sites():
        b="qok"+"e"*(d+1)+end
        for a in FORMS:
            if left.endswith(a):
                pairs[a,b]+=1
    clean=[w for _,_,_,words in targets() for w in words]
    return [pairs[a,b] for a,b in product(FORMS,repeat=2)],sum(len(compact(w)) for w in clean),sum(map(len,clean))


def shifted(a,b):
    r=slots(cut.UNIT,False,False)
    g=arcs(r,(a,b))
    out=defaultdict(list)
    for s,row in g.items():
        for _,t,d,w,f in row:
            if not s%2 and t%2 and (d-s//2)%68==11 and r[1][(d-a)%68][0]:
                assert w.endswith("e")
                w+="e"
            out[s].append((s,t,d,w,f))
    return out


def main():
    exe,mask,trials = sys.argv[1:]
    if "," in mask:
        table=maps(shifted(*map(int,mask.split(","))))
    else:
        table=maps(graph(int(mask)))
    c,n,raw=reference()
    print("mask",mask,"forms",FORMS,"row then column")
    print("pair counts",c,"units",n,"raw",raw)
    print("distinct patterns per side and form",sorted(Counter((s,i) for s,i,v in table).items()))
    text = [f"{len(table)} {n} {raw} {trials}"," ".join(map(str,c)),*rows(table)]
    for book in corpora.texts("latin"):
        text.append(f"{book.name} {letters(read_book(book.name))}")
    result=subprocess.run([exe],input="\n".join(text)+"\n",capture_output=True,check=True,text=True)
    print(result.stdout,end="")


if __name__=="__main__":
    main()
