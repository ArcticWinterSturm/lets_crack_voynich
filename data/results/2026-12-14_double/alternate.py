"""Audit the one alternate-order setting passing both primary counts."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
import numpy as np
from join import shifted
from excerpts import search
from double_reader import reader, Y, D
from plain import corpora, latin17


def change(g,when):
    # Apply the optional half-turn to an edge only at zero input difference.
    out=defaultdict(list)
    for s,row in g.items():
        for _,t,d,w,f in row:
            extra=(d%17==0)
            for x in (0,68) if extra and (when&1) else (0,):
                for y in (0,68) if extra and (when&2) else (0,):
                    a,b=(s+x)%136,(t+y)%136
                    out[a].append((a,b,d,w,f))
    return out


def shortest(follow,seq,text,center):
    for size in range(2,len(text)*2+1):
        for start in range(max(0,center-size+1,center-len(text)),center):
            end=start+size
            if end>len(seq) or end-center>len(text):
                continue
            lo=max(0,start-1)
            if center-lo in follow(seq[lo:end],start-lo,text*2,len(text))[1]:
                return start,end
    raise AssertionError(center)


def main(root):
    order="adourgnmfstblcehi"
    names=[b.name for b in corpora.texts("latin")]
    a,b=4,34
    col=names.index("latin_herbarium_egerton747")+50
    seq=[ord(c)-65 for c in (root/"controls").read_text().splitlines()[340+col]]
    print(names[col%25],"order",order,"offsets",a,b)
    g=shifted(a,b)
    follow=reader(a,b,34)
    for word in (Y,D):
        matches=[]
        for i in range(4):
            sites,triples,free=search(change(g,i),word,0,seq)
            print(word,("none","before","after","both")[i],
                  len(sites),"triples",len(triples),"free",len(free))
            matches.append(sites)
        assert matches[0]<=matches[1]<=matches[3] and matches[0]<=matches[2]<=matches[3]
        grid=np.loadtxt(root/f"{word}.34.grid",dtype=np.int64)
        assert grid[a*68+b,2+col]==len(matches[3])
        sites=sorted(matches[3])
        gap,x,y=min((y-x,x,y) for x,y in zip(sites,sites[1:]))
        print("nearest centers",x,y,"gap",gap,"limit",len(word))
        pieces=Counter()
        witnesses=set()
        for center in sites:
            start,end=shortest(follow,seq,word,center)
            key="".join(order[c] for c in seq[start:end])
            pieces[key]+=1
            witnesses.add((start,end))
        if word==Y:
            offsets=set()
            pos=0
            name=names[col%25]
            for line in corpora.words("latin",tokenizer="model",only=name):
                for token in line:
                    if token=="quiactos":
                        offsets.add((pos+1,pos+7))
                    pos+=len(latin17.fold(token))
            assert pos==len(seq) and witnesses==offsets and len(witnesses)==len(sites)
            print("all shortest witnesses at letters 2 through 7 of quiactos",len(offsets))
            print("first four zero-based intervals",sorted(witnesses)[:4])
        print("distinct shortest witnesses",len(pieces),"most common",pieces.most_common(5))


if __name__=="__main__":
    main(Path(sys.argv[1]))
