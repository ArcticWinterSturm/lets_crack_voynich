"""When can consecutive qokee runs use the same direct edge?"""

from collections import Counter
from pathlib import Path
import re

from length import graph
from route import read_book, latin17, corpora, differences

A = graph(2)
DIRECT = (112,135,67,"qokee",2)
assert [e for row in A.values() for e in row if e[3]=="qokee"] == [DIRECT]
assert all("q" not in e[3][1:] for row in A.values() for e in row)


def bridge(s,x):
    if not x:
        yield []
        return
    for edge in A[s]:
        if x.startswith(edge[3]):
            for further in bridge(edge[1],x[len(edge[3]):]):
                yield [edge]+further


def patterns(x, clip):
    # At every possible cut keep all states and the bit pattern of previous
    # qokee decisions. A final step may extend past the right edge.
    at = [set() for _ in range(len(x)+1)]
    at[0] = {(s,"") for s in A}
    for i, layer in enumerate(at[:-1]):
        rest = x[i:]
        for s,bits in layer:
            for e in A[s]:
                w = e[3]
                mark = bits
                if x.startswith("qokee",i):
                    mark += "1" if e==DIRECT else "0"
                for start in range(len(w) if not i and clip else 1):
                    v = w[start:]
                    if rest.startswith(v):
                        at[i+len(v)].add((e[1],mark))
                    elif clip and v.startswith(rest):
                        at[-1].add((e[1],mark))
    assert all(len(b)==x.count("qokee") for s,b in at[-1])
    return sorted({b for s,b in at[-1]})


def run():
    line, = [l.split()[-1] for l in Path("ZL3b-n.txt").read_text().splitlines() if l.startswith("<f108v.40,")]
    print("ZL3b-n",line)
    words = re.split("[.,]",line)
    for suffix in ("ey","eal","otey","qotey","keey","qokeey","qokeedy"):
        print("previous",suffix,"qokee decisions",patterns(suffix+"qokee",True))
    first,second = "qokeedy","qokeey"
    assert words[2:8] == [first]*3+["qotey"]+[second]*2
    for x in ("y","dy"):
        steps = list(bridge(135,x))
        returns = [p for p in steps if p[-1][1]==112]
        print("bridge",x,"all",len(steps),"returns",len(returns),returns)
        if x=="dy":
            one, = returns
            d = [e[2] for e in [DIRECT]+one]
    print("spokes",d,sum(d),"relative return, absolute shift",sum(d)%68,"input deltas",[v%17 for v in d])
    # Independent absolute replay from a nonzero orientation.
    from cutstep import slots,cut
    r = slots(cut.UNIT,False,False)
    pos = [21,(21+56)%68]
    last = 0
    for k in range(3):
        msg = ""
        for s,t,step,w,_ in [DIRECT]+one:
            assert 2*((pos[1]-pos[0])%68)+last==s
            p = (pos[last]+step)%68
            j = t%2
            head = r[1][(p-pos[last]-(13,32)[last])%68][0]
            idx = (p-pos[j])%68
            tail = r[3+j][idx][int(bool(head))]
            if not last and j and idx==11 and head:
                tail *= 2
            assert head+tail==w
            msg += w
            last = j
            pos[j]=p
        print("absolute",k+1,pos,msg)
    for i,j in [(2,5),(6,8),(1,5),(0,5),(2,8),(0,8),(0,10)]:
        x = "".join(words[i:j])
        print(i,j,x,"clipped",patterns(x,True),"aligned",patterns(x,False))
    # Count continuous folded positions covering two or three direct qokee
    # starts and the complete intervening dy, leaving the first spoke free.
    tallies = Counter()
    coverage = Counter()
    for book in corpora.texts("latin"):
        delta = differences(read_book(book.name))
        for repeats in (1,2):
            seq = bytes(i%17 for i in (d[1:]+d[:1])*repeats)
            n = sum(1 for _ in re.finditer(b"(?="+re.escape(seq)+b")",delta))
            tallies[seq]+=n
            coverage[seq]+=int(n>0)
    print("Latin books",len(corpora.texts("latin")))
    for seq,n in tallies.items():
        print("differences",list(seq),"positions",n,"books",coverage[seq])


if __name__=="__main__":
    run()
