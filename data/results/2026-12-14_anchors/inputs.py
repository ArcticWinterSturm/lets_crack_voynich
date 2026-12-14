"""Supply the selected reader, raw stretches and independent seeded plants."""
from hashlib import sha256
from pathlib import Path
import random
import re
import sys

from length import graph
from route import read_book, corpora

G=graph(2)


def stretches():
    pages=set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p=re.match(r"^<(f\w+)>\s*<!",line)
        if p:
            pages.add(p[1])
        entry=re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$",line)
        if not entry or entry[1] not in pages or entry[1]=="f57v":
            continue
        chunk=[]
        k=0
        for word in re.split("[.,]",entry[3].strip())+[""]:
            if re.fullmatch("[a-z]+",word):
                chunk.append(word)
            elif chunk:
                k+=1
                yield f"{entry[1]}.{entry[2]}.{k}","".join(chunk)
                chunk=[]


def plants():
    rng=random.Random(141201)
    seq=read_book(corpora.texts("latin")[0].name)
    for j in range(100):
        start=j*32+1
        state=rng.randrange(136)
        walk=[]
        for i in range(start,start+32):
            d=(seq[i]-seq[i-1])%17
            edge=rng.choice([e for e in G[state] if e[2]%17==d])
            walk.append(edge)
            state=edge[1]
        yield f"plant{j:03}",start,walk


def order(name):
    return sha256(name.encode("ascii")).digest()


def deck():
    print(sum(map(len,G.values())))
    for row in G.values():
        for s,t,d,w,_ in row:
            print(s,t,d,w)


def read_atlas(path):
    with open(path) as f:
        for line in f:
            name,length,ok=line.split()
            rows=[]
            if int(ok):
                for i in range(1,int(length)):
                    fields=next(f).split()
                    assert int(fields[0])==i
                    rows.append((*map(int,fields[1:11]),int(fields[11],2),int(fields[12],2)))
            yield name,rows if int(ok) else None


if __name__=="__main__":
    deck()
    names=set()
    for name,x in stretches():
        assert name not in names,name
        names.add(name)
        print(name,x)
    for name,start,walk in plants():
        print(name,"".join(e[3] for e in walk))
