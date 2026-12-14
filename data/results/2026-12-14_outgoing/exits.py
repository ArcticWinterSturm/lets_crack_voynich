"""Can the end of the direct qokee move account for the following text?"""

from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import re

from length import index
from prior_e import G, check, compare, locations, normal
from sensitivity import zscore

EXIT = 135
# A sentinel can only precede the text if it can be written from EXIT.
marked = {s:row.copy() for s,row in G.items()}
marked[0].append((0,EXIT,0,"!",0))
at_exit = index(marked)


def sites():
    pages = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+)>\s*<!", line)
        if p:
            pages.add(p[1])
        entry = re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$", line)
        if not entry or entry[1] not in pages or entry[1]=="f57v":
            continue
        tokens = re.split("[.,]",entry[3].strip())
        for i,w in enumerate(tokens):
            if not re.fullmatch("[a-z]+",w):
                continue
            for hit in re.finditer("qok(ee?)(dy|y)",w):
                lo,hi=i,i+1
                while lo and re.fullmatch("[a-z]+",tokens[lo-1]):
                    lo-=1
                while hi<len(tokens) and re.fullmatch("[a-z]+",tokens[hi]):
                    hi+=1
                left = "".join(tokens[lo:i])+w[:hit.start()]
                right = w[hit.end():]+"".join(tokens[i+1:hi])
                yield entry[1],entry[2],left,hit[2],int(hit[1]=="ee"),right


@lru_cache(None)
def begins(x):
    # Right-clipped paths computed backwards over complete moves.
    states = {s for s,row in G.items() if any(e[3].startswith(x) for e in row)}
    for j in range(1,len(x)):
        following = begins(x[j:])
        states.update(s for s,row in G.items() if s not in states and
                      any(t in following and w==x[:j] for _,t,d,w,f in row))
    return frozenset(states)


@lru_cache(None)
def forward(s,x):
    return any(w.startswith(x) or (x.startswith(w) and forward(t,x[len(w):]))
               for _,t,d,w,f in G[s])


def select(data,k):
    skip = Counter()
    rows = []
    for page,line,left,end,d,right in data:
        if len(left)<6 or len(right)<k:
            skip["short"]+=1
            continue
        pre,post = left[-6:],right[:k]
        x = end+post
        if not all(normal(pre+root+x) for root in ("qoke","qokee")):
            skip["spelling"]+=1
            continue
        if not check(pre,end)[2]:
            skip["entry"]+=1
            continue
        states = begins(x)
        assert (EXIT in states)==forward(EXIT,x)==at_exit("!"+x)
        rows.append((page,line,pre,end,d,post,states))
    print("history 6 following",k,"skipped",dict(skip),"eligible",len(rows),"pages",len({r[0] for r in rows}))
    return rows


def cells(rows,s=EXIT,prev=True):
    out = defaultdict(Counter)
    for page,line,pre,end,d,post,states in rows:
        key = (page,end,pre[-1] if prev else "")
        out[key][int(s in states),d]+=1
    return out


def summary(rows,prev=True):
    groups = cells(rows,prev=prev)
    c = sum(groups.values(), Counter())
    print("blocked single/double, open single/double",*[c[i,j] for i in [0,1] for j in [0,1]])
    compare(groups)


def main():
    data=list(sites())
    assert [r[:5] for r in data]==list(locations())
    print("all sites",len(data))
    for k in (6,3,4,5,7,8):
        rows = select(data,k)
        summary(rows)
        if k==6:
            for end in ("y","dy"):
                sub = [r for r in rows if r[3]==end]
                print("ending",end,"blocked examples",[(r[0]+"."+r[1],r[5]) for r in sub if EXIT not in r[-1]][:4])
                summary(sub)
            print("page and ending only")
            summary(rows,False)
            ranks = {s:zscore(cells(rows,s)) for s in G}
            for name,pool in (("all",list(G)),("last 4",list(range(1,136,2)))):
                valid=[s for s in pool if ranks[s][0]>0]
                print(name,"informative states",len(valid),"state 135 sites and z",ranks[135],
                      "at least as high",sum(ranks[s][1]>=ranks[EXIT][1] for s in valid),
                      "top",sorted(valid,key=lambda s:-ranks[s][1])[:6])


if __name__=="__main__":
    main()
