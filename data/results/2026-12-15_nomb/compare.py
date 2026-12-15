"""Rank every second offset by complete local path failures."""
from collections import Counter,defaultdict
from pathlib import Path
import random
import sys
import numpy as np
from matrix import N,code,decode,table
from reference import panels
from join import shifted
from plant import write
from laws import devices,derive

SHORT = [33,37,52,65]


def encode(s):
    x = np.frombuffer(s.encode(),dtype=np.uint8).astype(np.int32)-97
    assert np.all((0<=x)&(x<26))
    a = ((x[:-3]*26+x[1:-2])*26+x[2:-1])*26+x[3:]
    return a[(x[:-3]!=12)&(x[1:-2]!=12)&(x[2:-1]!=12)&(x[3:]!=12)]


def unbroken(rows):
    # A sentinel m drops every artificial window spanning two stretches.
    return encode("m".join("".join(p) for k,h,p in rows))


def failures(t,x):
    codes,n = np.unique(x,return_counts=True)
    return len(x)-n@t[codes]


def gap(z,index=52):
    return int(np.delete(z,index).min()-z[index])


def show(z):
    return ("best "+str(z.min())+" b "+",".join(map(str,np.flatnonzero(z==z.min())))+
            " rank52 "+str(1+(z<z[52]).sum())+" ties "+str((z==z[52]).sum())+
            " four "+" ".join(map(str,z[SHORT])))


def ordered(rows,both,out):
    rng = random.Random(152510)
    for h in ("1","2","3","all"):
        batch = [r for r in rows if h=="all" or r[1]==h]
        x = unbroken(batch)
        internal = encode("m".join(w for _,_,p in batch for w in p))
        total = sum(len("".join(p))-3 for _,_,p in batch)
        print(h,"windows",len(x),"dropped",total-len(x),"internal",len(internal))
        sims = defaultdict(list)
        for _ in range(199):
            texts = []
            for _,_,p in batch:
                q = p.copy()
                rng.shuffle(q)
                texts.append("".join(q))
            ids = encode("m".join(texts))
            c,n = np.unique(ids,return_counts=True)
            for name,t in both.items():
                sims[name].append(len(ids)-n@t[c])
        for name,t in both.items():
            z = failures(t,x)
            base = failures(t,internal)
            sim = np.stack(sims[name])
            margins = np.array([gap(v) for v in sim])
            ranks = (sim<=sim[:,52,None]).sum(1)
            p = (1+(margins>=gap(z)).sum())/200
            pr = (1+(ranks<=(z<=z[52]).sum()).sum())/200
            diff = (t[x].min(1)!=t[x].max(1)).sum()
            print(name,"discriminating",diff,"never",sum(t[x].max(1)==0),show(z))
            print("advantage",gap(z),"null %.4f p %.3f rank tail %.3f"%(margins.mean(),p,pr),
                  "unique shuffled",sum(margins>0),"of 199")
            print("internal",show(base),flush=True)
            for b in range(68):
                print(h,name,b,z[b],base[b],f"{sim[:,b].mean():.5f}",sep="\t",file=out)


def sites(rows,t,out):
    marked = set()
    for k,h,p in rows:
        x = "".join(p)
        idx = [j for j,w in enumerate(p) for _ in w]
        for i in range(len(x)-3):
            w = x[i:i+4]
            if "m" in w:
                continue
            z = t[code(w),SHORT]
            if z.min()!=z.max():
                marked.add(w)
                print(k,h,i,w,int(idx[i]==idx[i+3]),*z,sep="\t",file=out)
    print("different among four",len(marked),"types")


def plants(rows,t):
    lengths = [len("".join(p)) for _,_,p in rows]
    for b in (52,33):
        state = defaultdict(list)
        for s,arcs in shifted(13,b).items():
            for e in arcs:
                state[s,e[2]%17].append(e)
        rng = random.Random(152530+b)
        counts = Counter()
        for _ in range(50):
            ids = encode("m".join(write(n,rng,False,state)[0] for n in lengths))
            z = failures(t,ids)
            assert z[b]==0
            counts[int(sum(z==0))] += 1
        print("planted",b,"ties",sorted(counts.items()),"unique",counts[1],"of 50",flush=True)


if __name__=="__main__":
    w = Path(sys.argv[1])
    rows = sum(panels().values(),[])
    both = {tag:table(w,tag) for tag in ("drawn","deal")}
    drawn = both["drawn"]
    with (w/"exceptions.tsv").open("w") as out:
        print("key","hand","index","window","internal",*SHORT,sep="\t",file=out)
        sites(rows,drawn,out)
    extra = {s for s in derive(devices()[0]) if not drawn[code(s)].any()}
    observed = Counter(decode(c) for c in unbroken(rows))
    print("require b change",sorted((s,observed[s]) for s in extra))
    with (w/"counts.tsv").open("w") as out:
        print("hand","table","b","misses","internal_misses","shuffle_mean",file=out,sep="\t")
        ordered(rows,both,out)
    plants(rows,drawn)
