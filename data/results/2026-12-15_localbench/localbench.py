"""Disjoint-line local ch/share predictions of terminal i length in M and T."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys
import numpy as np
from scipy.special import expit, logit
from crossending import baseline, read
from localcount import tail
from panel import assignments, LOCUS, PAGE_HEADER, PAGE_VAR
from source_runs import groups

LOG2 = np.log(2)


def excess(c,t):
    # All even rotations. Entry (r,i) uses only lines of opposite parity to i.
    x = np.arange(len(c))
    pos = (x[None,:]+x[::2,None])%len(x)
    parity = (x[:,None]-x[None,:])%2==1
    window = parity & (abs(x[:,None]-x[None,:])<=4)
    all_c,all_t = c@parity,t@parity
    base = all_c/np.maximum(all_t,1)
    local_c,local_t = c[pos]@window,t[pos]@window
    return (local_c-base*local_t)/(4+local_t)


def detrend(u,n):
    x = np.arange(len(n))
    x = x-np.average(x,weights=n)
    if n@(x*x)==0:
        return u*0
    return u-(u@n/n.sum())[:,None]-((u@(x*n))/(n@(x*x)))[:,None]*x


def compare(k,n,u):
    # k has shape (panels, lines). Leave all tokens of the test line out.
    p = (k.sum(1,keepdims=True)-k+.5)/(n.sum()-n+1)
    a = logit(p)
    penalty = np.logaddexp(0,a[:,None,:]+u[None,:,:])-np.logaddexp(0,a[:,None,:])
    gain = (k@u.T-penalty@n)/LOG2
    derivative = ((k-p*n)@u.T)/LOG2
    return gain,derivative


class Page:
    def __init__(self,name,lines,counts,targets):
        self.name = name
        self.folio = re.match("f[0-9]+",name)[0]
        self.lines = lines
        c,s = np.array([counts[l] for l in lines],float).T
        self.c,self.t = c,c+s
        self.n = np.array([len(targets[l]) for l in lines])
        self.k = np.array([sum(v[0] for v in targets[l]) for l in lines])
        self.resid = np.array([sum(y-p for y,p in targets[l]) for l in lines])
        self.u = excess(c,self.t)

    def results(self):
        gain,derivative = compare(self.k[None,:],self.n,self.u)
        linear = detrend(self.u,self.n)
        adjusted = compare(self.k[None,:],self.n,linear)[0]
        residual = self.resid-self.n*self.resid.sum()/self.n.sum()
        return np.column_stack((gain[0],derivative[0],self.u@residual/LOG2,adjusted[0]))

    def simulate(self,strength,rng):
        b = logit((self.k.sum()+.5)/(self.n.sum()+1))
        p = expit(b+strength*self.u[0])
        k = rng.binomial(self.n,p,size=(200,len(self.n)))
        return compare(k,self.n,self.u)[0]


def panels():
    rows = [r for r in read() if r.ending=="n"]
    prob = np.zeros(len(rows))
    for parity in (0,1):
        fit = np.array([r.folio%2==parity for r in rows])
        prob[~fit] = expit(baseline(rows,fit)[~fit])
    targets = defaultdict(list)
    for r,p in zip(rows,prob):
        targets[r.locus].append((r.double,p))
    counts = defaultdict(lambda:[0,0])
    for key,parts in groups():
        line = key.rsplit(".",1)[0]
        for word in parts:
            counts[line][0] += "ch" in word
            counts[line][1] += "sh" in word
    hands = assignments()
    loci = defaultdict(list)
    omitted = defaultdict(Counter)
    for raw in Path("ZL3b-n.txt").read_text().splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            quire = dict(PAGE_VAR.findall(header[2])).get("Q")
        m = LOCUS.match(raw)
        if not m or m[4]!="P" or m[1]=="f57v":
            continue
        key = m[1]+"."+m[2]
        hand = hands.get(key)
        if (quire,hand) not in [("M","2"),("T","3")]:
            continue
        if "<%>" in raw:
            omitted[hand]["starts"] += 1
        else:
            loci[hand,m[1]].append(key)
    out = defaultdict(list)
    for (h,page),lines in loci.items():
        assert len(set(lines))==len(lines)
        lines.sort(key=lambda l:int(l.split(".")[1]))
        if len(lines)%2:
            omitted[h]["unpaired"] += 1
            omitted[h]["unpaired_targets"] += len(targets[lines[-1]])
            lines = lines[:-1]
        if len(lines)<12:
            reason = "lines"
        else:
            q = Page(page,lines,counts,targets)
            reason = "targets" if q.n.sum()<12 else "sources" if q.t.sum()<12 else ""
        if reason:
            omitted[h]["short_pages_"+reason] += 1
            omitted[h]["short_page_targets"] += sum(len(targets[l]) for l in lines)
        else:
            out[h].append(q)
    return out,omitted


def run(h,sets,out):
    rng = np.random.default_rng(151700+int(h))
    n = sum(q.n.sum() for q in sets)
    print("hand",h,"pages",len(sets),"lines",sum(len(q.n) for q in sets),"targets",n,
          "source presences",int(sum(q.t.sum() for q in sets)))
    scores = []
    for q in sets:
        z = q.results()
        order = np.r_[0,rng.integers(len(z),size=9999)]
        scores.append(z[order])
        flipped = excess(q.c[::-1],q.t[::-1])
        np.testing.assert_allclose(q.u,flipped[(-np.arange(len(z)))%len(z),::-1],atol=1e-12)
        print(h,q.name,len(q.n),q.n.sum(),q.k.sum(),int(q.t.sum()),int(q.c.sum()),
              *(f"{v:+.7f}" for v in z[0]/q.n.sum()),file=out,sep="\t")
    totals = sum(scores)
    for name,v in zip(("gain","derivative","spelling","detrended"),(totals/n).T):
        print(name,"observed %+.7f null %+.7f upper %.4f"%(v[0],v[1:].mean(),tail(v[1:],v[0])))
    deleted = []
    for leaf in sorted({q.folio for q in sets}):
        keep = [i for i,q in enumerate(sets) if q.folio!=leaf]
        v = sum(scores[i][:,0] for i in keep)/sum(sets[i].n.sum() for i in keep)
        deleted.append((v[0],tail(v[1:],v[0]),leaf))
    print("omit folio min %+.7f max %+.7f worst upper %.4f"%(
        min(deleted)[0],max(deleted)[0],max(d[1] for d in deleted)))
    for dose in (0,1,2,4):
        rng = np.random.default_rng(151800+int(h)+10*dose)
        draws = np.zeros((200,1000))
        for q in sets:
            v = q.simulate(dose,rng)
            draws[:,0] += v[:,0]
            draws[:,1:] += np.take_along_axis(v,rng.integers(v.shape[1],size=(200,999)),axis=1)
        p = (1+(draws[:,1:]>=draws[:,:1]-1e-10).sum(1))/1000
        pos = draws[:,0]>0
        print("plant",dose,"mean %+.7f"%(draws[:,0].mean()/n),"positive",pos.sum(),"tail",
              (p<=.05).sum(),"both",(pos&(p<=.05)).sum(),"of 200")


if __name__=="__main__":
    pages,omitted = panels()
    with (Path(sys.argv[1])/"alignment.tsv").open("w") as out:
        print("hand","page","lines","targets","double","sources","ch","gain","derivative",
              "spelling","detrended",sep="\t",file=out)
        for hand in ("2","3"):
            print(hand,"omitted",sorted(omitted[hand].items()))
            run(hand,pages[hand],out)
