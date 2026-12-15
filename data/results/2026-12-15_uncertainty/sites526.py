"""Panel assembly. Never vary s in sh, even when h falls outside the site."""
import re
from itertools import product
import random
from inventory import manuscript,panel
from reference import panels

HOOK=re.compile('r|s(?!h)')
BENCH=re.compile('c[ktpf]h')


def variants(text):
    opts=[("r","s") if HOOK.match(text,i) else (c,) for i,c in enumerate(text[:7])]
    return {"".join(row) for row in product(*opts)}


def qsites():
    source,raw,_=manuscript()
    for first,text,ids,marks in panel(source,raw):
        for i in range(len(text)-6):
            if text[i]!='q':
                continue
            overlap=[(a,b,v) for a,b,v in marks if a<i+7 and b>i]
            assert all(a>=i for a,b,v in overlap)
            bases=set()
            for opt in product(*(v for a,b,v in overlap)):
                word=text
                for (a,b,_),val in reversed(list(zip(overlap,opt))):
                    word=word[:a]+val+word[b:]
                if len(word)-i>=7:
                    bases.add(word[i:i+8])
            main=text[i:i+7]
            yield "manual",first.locus+"."+str(first.index+1),i,main,{s[:7] for s in bases},set.union(*(variants(s) for s in bases)),bool(overlap)
    for part in panels().values():
        for key,h,p in part:
            text="".join(p)
            for i in range(len(text)-6):
                if text[i]=="q":
                    main=text[i:i+7]
                    yield "I525",key,i,main,{main},variants(text[i:i+8]),False


def local():
    source,raw,_=manuscript()
    for first,text,ids,marks in panel(source,raw):
        if len(text)<7:
            continue
        by={a:(b,v) for a,b,v in marks}
        for a in sorted(set(by)|{m.start() for m in HOOK.finditer(text)}):
            b,v=by.get(a,(a+1,(text[a],)))
            i=min(max(a-3,0),len(text)-7)
            assert i<=a<b<=i+7
            span=[text[i:a]+z+text[b:i+7] for z in v]
            assert span[0]==text[i:i+7]
            mark=set(v)=={'r','s'}
            hook=bool(HOOK.match(text,a))
            assert not mark or hook
            stratum=(first.page,first.hand,text[a],int(bool(BENCH.search(span[0]))),int(i==0 or i+7==len(text)))
            yield first.locus,ids[a]+1,a-i,stratum,hook,mark,v,span


def planted(g):
    rng=random.Random(526)
    pools={"r":[],"s":[]}
    while min(map(len,pools.values()))<1000:
        s=rng.randrange(136)
        text=""
        while len(text)<8:
            _,s,_,z,_=rng.choice(g[s])
            text+=z
        if HOOK.match(text,3) and len(pools[text[3]])<1000:
            pools[text[3]].append(text[:7])
    for j in range(1000):
        c="rs"[j%2]
        x=pools[c][j//2]
        alt=pools["s" if c=="r" else "r"][500+j//2]
        yield alt,alt[:3]+c+alt[4:],x
