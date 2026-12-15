"""Fixed Latin slices and positive and negative controls at (15,52)."""
from collections import Counter,defaultdict
from pathlib import Path
import random
import re
import sys
import numpy as np
from compare_bound import score,threshold,targets,panels
from route import corpora,read_book
from join import shifted


def edges(bias):
    pool = defaultdict(list)
    for s,row in shifted(15,52).items():
        for _,t,d,w,_ in row:
            pool[s,d%17].extend([(t,w)]*(64 if bias and w=="e" else 1))
    assert len(pool)==136*17
    return pool


def roll(sizes,pool,forms,rng,book=None):
    total = tee = 0
    for n in sizes:
        if book is not None:
            i = rng.randrange(1,len(book)-n+1)
        s = rng.randrange(136)
        x = ""
        while len(x)<n:
            if book is None:
                d = 11 if rng.random()<.5 else rng.randrange(17)
            else:
                d = (book[i]-book[i-1])%17
                i += 1
            s,w = rng.choice(pool[s,d])
            if not x:
                x = w[rng.randrange(len(w)):]
            else:
                x += w
        a,b = score(x[:n],forms)
        total += a
        tee += b
    return total,tee


def latin(sizes,forms,out):
    pool = edges(False)
    books = corpora.texts("latin")
    assert len(books)==25
    print("book","letters","min","mean","max","tee_mean","share_11","panels",sep="\t",file=out)
    averages = []
    for j,b in enumerate(books):
        rng = random.Random(152700+j)
        text = list(map(int,read_book(b.name)))
        p = sum((y-x)%17==11 for x,y in zip(text,text[1:]))/(len(text)-1)
        a,t = zip(*(roll(sizes,pool,forms,rng,text) for _ in range(10)))
        print(b.name,len(text),min(a),np.mean(a),max(a),np.mean(t),f"{p:.6f}",
              ",".join(map(str,a)),sep="\t",file=out,flush=True)
        averages.append((np.mean(a),np.mean(t),max(a),max(t)))
    print("25 sources, 10 panels each, mean ranges all and tee, single-panel maxima")
    print(*(f"{v:.2f}" for v in np.min(averages,0)[:2]),*(f"{v:.2f}" for v in np.max(averages,0)))


def artificial(sizes,forms,root):
    k = list(threshold(Counter(sizes),root,15,52,"all"))[1][2]
    print("threshold",k)
    for bias in (False,True):
        pool = edges(bias)
        rng = random.Random(152750+int(bias))
        a,t = zip(*(roll(sizes,pool,forms,rng) for _ in range(50)))
        print("edge weight",64 if bias else 1,"min",min(a),"mean %.3f"%np.mean(a),"max",max(a),
              "passes",sum(v>=k for v in a),"of 50","tee mean %.3f"%np.mean(t))


def shuffled(rows,forms):
    words = []
    ranges = []
    pieces = []
    lengths = []
    groups = defaultdict(list)
    for key,h,p in rows:
        a = len(words)
        for word in p:
            amounts = re.findall("e+",word)
            if amounts:
                groups[key.split(".")[0],h,re.sub("e+","E",word)].append(len(words))
            lengths.append(amounts)
            pieces.append(re.split("e+",word))
            words.append(word)
        ranges.append((a,len(words)))
    def calculate(draw):
        n = all_count = tee_count = 0
        for a,b in ranges:
            x = "".join(draw[a:b])
            n += max(len(x)-3,0)
            q,t = score(x,forms)
            all_count += q
            tee_count += t
        return n,all_count,tee_count
    print("original windows all tee",*calculate(words))
    sets = [js for js in groups.values() if len({tuple(lengths[j]) for j in js})>1]
    print("exchangeable e vector groups",len(sets),"words",sum(map(len,sets)))
    for mode in ("group","runs"):
        rng = random.Random(152760+(mode=="runs"))
        results = []
        for _ in range(99):
            draw = words.copy()
            if mode=="group":
                for a,b in ranges:
                    p = draw[a:b]
                    rng.shuffle(p)
                    draw[a:b] = p
            else:
                for js in sets:
                    src = js.copy()
                    rng.shuffle(src)
                    for i,j in zip(js,src):
                        p = pieces[i]
                        draw[i] = p[0]+"".join(y+w for y,w in zip(lengths[j],p[1:]))
                        assert re.sub("e+","E",draw[i])==re.sub("e+","E",words[i])
            results.append(calculate(draw))
        print(mode,"min",*np.min(results,0),"mean",*(f"{v:.4f}" for v in np.mean(results,0)),
              "max",*np.max(results,0))


if __name__=="__main__":
    root = Path(sys.argv[1])
    rows = sum(panels().values(),[])
    sizes = [len("".join(p)) for k,h,p in rows]
    forms = targets()
    if sys.argv[2]=="latin":
        with (root/"books.tsv").open("w") as out:
            latin(sizes,forms,out)
    elif sys.argv[2]=="plants":
        artificial(sizes,forms,root)
    else:
        shuffled(rows,forms)
