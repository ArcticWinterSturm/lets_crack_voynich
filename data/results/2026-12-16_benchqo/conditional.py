"""I542. Next-word qo in matched interior sites. Run from data."""
from collections import Counter
from dataclasses import replace
from functools import lru_cache
from pathlib import Path
import math
import sys
import numpy as np
from box import sources
import paired
from reset import original, read

ENDINGS = ("y","n","r","l","other")


def ending(word):
    c = paired.TOK.findall(word)[-1]
    return c if c in ENDINGS else "other"


def load(rows, name="real", shuffle=None):
    data, moved = paired.input_lines(rows,name,shuffle)
    context = {}
    for r,words,lo,hi in data:
        for i in range(lo+1,hi-1):
            loc = f'{r["page"]}.{r["line"]}.{i+1}'
            assert loc not in context
            context[loc] = ("".join(words[i-1]), "".join(words[i+1]))
    events = list(paired.sites(data))
    return events,context,moved


def matched(events, prev=False):
    return paired.match([replace(e,cell=e.cell+(ending(e.word),)+((e.prev,) if prev else ()))
                         for e in events])


def indicators(pairs, context):
    return np.array([[int(context[s.loc][1].startswith("qo")) for s in pair] for pair in pairs],
                    dtype=np.int64).reshape(-1,2)


def decomposition(raw,context):
    left,right = zip(*raw)
    out, rates = [], {}
    for c in ENDINGS:
        counts = []
        for arm in (left,right):
            events = [e for e in arm if ending(e.word)==c]
            counts.extend([len(events),sum(context[e.loc][1].startswith("qo") for e in events)])
        m,x,b,y = counts
        p = (x+y)/(m+b) if m+b else 0
        if m+b:
            rates[c] = p
        out.append(dict(ending=c,bench=m,bench_qo=x,bare=b,bare_qo=y,
                        pooled=p,contribution=(m-b)*p,remainder=x-y-(m-b)*p))
    return out,rates


@lru_cache(maxsize=12)
def flips(g):
    return 2*np.random.default_rng(542000+g).integers(2,size=(9999,g))-1


def score(name,pairs,y):
    pages = sorted({a.page for a,b in pairs})
    g,n = len(pages),len(pairs)
    assert g>1 and all(a.page==b.page and a.panel==b.panel and ending(a.word)==ending(b.word)
                       and a.line!=b.line and a.mark[1]==b.mark for a,b in pairs)
    idx = {p:i for i,p in enumerate(pages)}
    group = [idx[a.page] for a,b in pairs]
    diff = y[:,0]-y[:,1]
    z = np.zeros(g,dtype=np.int64)
    np.add.at(z,group,diff)
    effect = float(diff.mean())
    residual = z - effect*np.bincount(group)
    se = math.sqrt(g/(g-1)*float(residual @ residual))/n
    p = (1+int(np.sum((flips(g) @ z)>=diff.sum())))/10000
    total,positive = [], []
    for h in (0,1):
        a = diff[[e.panel==h for e,f in pairs]]
        total.append(len(a))
        positive.append(int(a.sum()))
    d = int(np.sum(diff!=0))
    enough = g>=20 and n>=100 and d>=25 and min(total)>=30
    return dict(name=name,pairs=n,pages=g,bench_qo=int(y[:,0].sum()),bare_qo=int(y[:,1].sum()),
                bench_only=int(np.sum(diff==1)),bare_only=int(np.sum(diff==-1)),discordant=d,
                even=total[0],odd=total[1],even_excess=positive[0],odd_excess=positive[1],
                gap=effect,se=se,upper=effect+1.645*se,p=p,enough=int(enough),
                hit=int(enough and p<=.05 and min(positive)>0))


def calibrate(root,raw,pairs,context):
    _,rates = decomposition(raw,context)
    pooled = float(indicators(raw,context).mean())
    base = np.array([rates.get(ending(a.word),pooled) for a,b in pairs])
    results = []
    for i in range(64):
        u = np.random.default_rng(542100+i).random((len(pairs),2))
        for delta in (0,.15):
            y = (u < np.minimum(1,base[:,None]+[delta,0])).astype(np.int64)
            results.append(dict(delta=delta,**score("plant"+str(i),pairs,y)))
    paired.write(root/"calibration.tsv",results)
    for delta in (0,.15):
        block = [r for r in results if r["delta"]==delta]
        print("extra",delta,"sufficient",sum(r["enough"] for r in block),"detections",sum(r["hit"] for r in block),"of 64")


def transcribed(pages,indices,strict=False):
    rows = []
    for page in pages:
        line = 0
        for para in page.paragraphs:
            for j,words in enumerate(para):
                line += 1
                p = words[0].page
                if p in ("f57v","f66r"):
                    continue
                assert p in indices,p
                seq,cuts = [],set()
                for w in words:
                    if seq and (w.before not in (" ",",") or (strict and w.before==",")):
                        cuts.add(len(seq)-1)
                    if not paired.re.fullmatch("[a-z]+",w.written) or w.uncertain:
                        if seq:
                            cuts.add(len(seq)-1)
                        continue
                    seq.append(w.written)
                if seq:
                    rows.append(dict(page=p,odd=indices[p],line=str(line),start=str(int(j==0)),
                                     end=str(int(j+1==len(para))),real=" ".join(seq),
                                     breaks=",".join(map(str,sorted(cuts))) or "-"))
    return rows


def detail(name,pairs,context):
    rows = []
    for kind,levels in (("ending",ENDINGS),("bench",paired.FORMS)):
        for level in levels:
            group = [(a,b) for a,b in pairs if (ending(a.word) if kind=="ending" else a.mark)==level]
            y = indicators(group,context)
            d = int(np.sum(y[:,0]!=y[:,1]))
            rows.append(dict(name=name,kind=kind,level=level,n=len(group),bench_qo=int(y[:,0].sum()),
                             bare_qo=int(y[:,1].sum()),discordant=d,sparse=int(d<5 or len(group)<20)))
    return rows


def report(root,source,events,context,raw,pairs):
    assert (root/"calibration.tsv").exists()
    q = indicators(raw,context)
    old = np.array([[e.right[0]=="o" and context[e.loc][1].startswith("q") for e in pair] for pair in raw])
    print("original sizes",len(raw),"word qo",*q.sum(axis=0),"earlier joined signs",*old.sum(axis=0))
    dec,_ = decomposition(raw,context)
    paired.write(root/"composition.tsv",dec)
    print("composition",sum(r["contribution"] for r in dec),"remaining",sum(r["remainder"] for r in dec))
    records,details,examples,reverse = [],[],[],[]
    def add(name,ps,ctx,moved=0,save=True):
        records.append(dict(moved=moved,**score(name,ps,indicators(ps,ctx))))
        if save:
            print(records[-1])
            details.extend(detail(name,ps,ctx))
    def trace(name,ps):
        for a,b in ps:
            row = dict(name=name,page=a.page,panel=a.panel)
            for s,k in ((a,"bench"),(b,"bare")):
                u,v = context[s.loc]
                row.update({k+"_loc":s.loc,k+"_mark":s.mark,k+"_prev":u,k:s.word,
                            k+"_end":ending(s.word),k+"_next":v})
            examples.append(row)
        for k,arm in zip(("bench","bare"),zip(*ps)):
            prev = [context[s.loc][0] for s in arm]
            c = Counter(map(ending,prev))
            reverse.append(dict(name=name,arm=k,size=len(arm),previous_qo=sum(w.startswith("qo") for w in prev),
                                **{e:c[e] for e in ENDINGS}))
    add("primary",pairs,context)
    trace("raw",raw)
    trace("primary",pairs)
    add("previous",matched(events,True),context)
    for i in range(16):
        ev,ctx,n = load(source,shuffle=536300+i)
        add("shuffle"+str(i),matched(ev),ctx,n,False)
    for key in source[0]:
        if key.startswith(("b0_","b5_")):
            ev,ctx,_ = load(source,key)
            add(key,matched(ev),ctx,save=False)
    for prefix in ("shuffle","b0_","b5_"):
        block = [r for r in records if r["name"].startswith(prefix)]
        print(prefix,len(block),"enough",sum(r["enough"] for r in block),"clean",
              sum(r["enough"] and not r["hit"] for r in block))
    indices = {r["page"]:r["odd"] for r in source}
    for reading in ("zl","it"):
        pages = sources.pages(reading,language="B")
        for strict in ((False,True) if reading=="zl" else (False,)):
            rows = transcribed(pages,indices,strict)
            ev,ctx,_ = load(rows)
            add(reading+("_certain" if strict else ""),matched(ev),ctx)
    for file,rows in [("scores",records),("groups",details),("pairs",examples),("reverse",reverse)]:
        paired.write(root/(file+".tsv"),rows)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    source = read(paired.SOURCE)
    raw = original(source)
    events,ctx,_ = load(source)
    ps = matched(events)
    if sys.argv[2] == "plant":
        calibrate(root,raw,ps,ctx)
    else:
        assert sys.argv[2]=="panel"
        report(root,source,events,ctx,raw,ps)
