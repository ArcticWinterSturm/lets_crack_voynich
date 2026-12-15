"""Equal-distance tests of i-length prediction across a manuscript opening."""
from collections import defaultdict, Counter
from functools import lru_cache
from pathlib import Path
import sys
import re
import numpy as np
from scipy.special import expit, logit
from crossending import PAGE_HEADER, PAGE_VAR, read, baseline, score

data = [r for r in read() if r.ending=="n"]
y = np.array([s.double for s in data],float)
meta = {}
for raw in Path("ZL3b-n.txt").read_text().splitlines():
    p = PAGE_HEADER.match(raw)
    if p:
        meta[p[1]] = dict(PAGE_VAR.findall(p[2]))


def leaf(page):
    return int(re.match("f([0-9]+)",page)[1])


@lru_cache(maxsize=128)
def held_out(leaves,quire=None):
    if quire is None:
        train = np.array([r.folio not in leaves for r in data])
    else:
        train = np.array([r.quire!=quire for r in data])
    return baseline(data,train)


def design(hand):
    bypage = defaultdict(list)
    m = 2 if hand=="1" else 8
    for i,r in enumerate(data):
        if r.hand==hand and (hand=="1" or r.quire=={"2":"M","3":"T"}[hand]):
            bypage[r.page].append(i)
    order = {}
    early,late = {},{}
    for pg,ids in bypage.items():
        if not re.fullmatch("f[0-9]+[rv]",pg) or len(ids)<=m:
            continue
        t = meta[pg]
        if "B" not in t or not re.fullmatch("[A-Z]",t.get("P","")):
            continue
        query = [i for i in ids[m:] if data[i].locus!=data[ids[m-1]].locus]
        if not query:
            continue
        early[pg] = ids[:m]
        late[pg] = query
        assert set(data[i].locus for i in early[pg]).isdisjoint(data[i].locus for i in query)
        key = (t["Q"],ord(t["P"]))
        assert key not in order
        order[key] = pg
    openings = []
    for q,j in sorted(order):
        a,b,c,d = [order.get((q,j+z)) for z in range(4)]
        if not all((a,b,c,d)):
            continue
        if [k[-1] for k in (a,b,c,d)]!=list("rvrv"):
            continue
        if leaf(a)!=leaf(b) or leaf(c)!=leaf(d) or leaf(a)==leaf(c):
            continue
        assert meta[a]["B"]==meta[b]["B"] and meta[c]["B"]==meta[d]["B"]
        if meta[a]["B"]==meta[c]["B"]:
            continue
        openings.extend([(b,a,c,d),(c,d,b,a)])
    assert len(set(r[0] for r in openings))==len(openings)
    return bypage,m,early,late,openings


def bits(z,src,dst):
    v = z[dst]
    delta = 4*(y[src]-expit(z[src])).sum()/(len(src)+4)
    return (score(v+delta,y[dst])-score(v,y[dst])).sum()


def blocked_test(hand,early,late,rows):
    # Under a common quire-excluded model both early and late outcomes of
    # a page move together to a different position in the same quire.
    rng = np.random.default_rng(151560+int(hand))
    actual = 0.
    totals = np.zeros(9999)
    for q in sorted({meta[r[0]]["Q"] for r in rows}):
        part = [r for r in rows if meta[r[0]]["Q"]==q]
        pages = sorted({p for r in part for p in r})
        z = held_out((),q)
        mat = np.array([[bits(z,early[s],late[t]) for s in pages] for t in pages])
        idx = np.array([[pages.index(s) for s in r] for r in part])
        perms = rng.permuted(np.broadcast_to(np.arange(len(pages)),(9999,len(pages))),axis=1)
        for t,b,c,d in idx:
            actual += mat[t,b]-mat[t,c]
            totals += mat[perms[:,t],perms[:,b]]-mat[perms[:,t],perms[:,c]]
    return actual,(1+(totals>=actual-1e-10).sum())/10000


def plant(hand,pages,m,early,late,rows):
    rng = np.random.default_rng(151570+int(hand))
    amounts = np.array([len(early[p])+len(late[p]) for p in pages])
    observed = np.array([y[early[p]+late[p]].mean() for p in pages])
    mean = observed.mean()
    excess = observed.var(ddof=1)-np.mean(observed*(1-observed)/(amounts-1))
    print("plant pages",len(pages),"rate %.6f excess variance %.6f"%(mean,excess))
    if not 0<excess<mean*(1-mean):
        print("cannot calibrate")
        return
    concentration = mean*(1-mean)/excess-1
    for kind in ("side","leaf"):
        units = [p if kind=="side" else leaf(p) for p in pages]
        priors = {k:rng.beta(mean*concentration,(1-mean)*concentration,200) for k in sorted(set(units))}
        rates = {p:priors[k] for p,k in zip(pages,units)}
        base = logit(mean)
        eta = {p:base+4*(rng.binomial(m,rates[p])-m*mean)/(m+4) for p in pages}
        acc = np.zeros((4,200))
        for row in rows:
            t = row[0]
            cnt = len(late[t])
            a = rng.binomial(cnt,rates[t])
            for i,s in enumerate(row):
                acc[i] += (a*eta[s]-cnt*np.logaddexp(0,eta[s]))/np.log(2)
        delta = (acc[0]-acc[1])-(acc[1]-acc[2])
        correct = (delta>0) if kind=="side" else (delta<0)
        print("plant",kind,"correct",correct.sum(),"of 200")


def run(hand,out):
    bypage,m,early,late,rows = design(hand)
    pages = sorted({p for r in rows for p in r})
    print("hand",hand,"sites per source",m,"pages with tokens",len(bypage),"with split",len(early),
          "targets",len(rows),"without target match",len(bypage)-len(rows),"leaves",len(set(map(leaf,pages))),
          "openings",len(rows)//2)
    if not rows:
        return
    n = sum(len(late[r[0]]) for r in rows)
    print("late targets",n)
    gains = []
    for row in rows:
        t = row[0]
        leaves = tuple(sorted(set(map(leaf,row))))
        z = held_out(leaves)
        g = np.array([bits(z,early[s],late[t]) for s in row])
        gains.append(g)
        print(hand,meta[t]["Q"],*row,len(late[t]),*(f"{v:.8f}" for v in g),sep="\t",file=out)
    g = np.stack(gains)
    print("mean gains own reverse facing fourth",*(f"{v:.6f}" for v in g.sum(0)/n))
    diff = g[:,:3]-g[:,1:]
    print("contrasts",*(f"{v:+.6f}" for v in diff.sum(0)/n))
    print("positive target pages",(diff>0).sum(0).tolist(),"of",len(rows))
    byleaf = defaultdict(float)
    for row,v in zip(rows,diff[:,0]):
        byleaf[leaf(row[0])] += v
    vec = np.array(list(byleaf.values()))
    rng = np.random.default_rng(151550+int(hand))
    perms = rng.choice([-1.,1.],size=(9999,len(vec)))@vec
    print("own vs reverse swap p %.4f"%((1+(perms>=vec.sum()-1e-10).sum())/10000))
    actual,p = blocked_test(hand,early,late,rows)
    print("reverse vs facing leave-quire-out %+.6f permutation p %.4f"%(actual/n,p))
    loo = np.array([diff[[i for i,r in enumerate(rows) if k not in map(leaf,r)]].sum(0) for k in byleaf])
    print("omit leaf and all touching openings, positive contrasts",(loo>0).sum(0).tolist(),"of",len(loo))
    if hand!="1":
        plant(hand,pages,m,early,late,rows)


if __name__=="__main__":
    with (Path(sys.argv[1])/"openings.tsv").open("w") as out:
        print("hand","quire","target","reverse","facing","fourth","late",
              "own_bits","reverse_bits","facing_bits","fourth_bits",sep="\t",file=out)
        for hand in ("2","3","1"):
            run(hand,out)
