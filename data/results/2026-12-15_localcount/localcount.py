"""Line order tests of local variation in terminal i length."""
from collections import defaultdict
from pathlib import Path
import re
import sys
import numpy as np
from scipy.special import expit
from crossending import baseline, read

B = 9999


def blocks(keys):
    d = defaultdict(list)
    for i,k in enumerate(keys):
        d[k].append(i)
    return [v for v in d.values() if len(v)>1]


def rearrange(x,divisions,rng):
    for ids in divisions:
        x[:,ids] = rng.permuted(x[:,ids],axis=1)
    return x


def measures(a):
    # Rows are panels, columns ordered eligible loci.
    n = a.shape[1]
    continuity = 2*np.var(a,axis=1,ddof=1)-(np.diff(a,axis=1)**2).mean(1)
    j = np.arange(3,n-2)
    s = np.cumsum(a,axis=1)
    delta = (n*s[:,j-1]-j*s[:,-1:])**2/(n*j*(n-j))
    return np.column_stack((continuity,delta.max(1))),int(3+delta[0].argmax())


def shuffle_indices(n,groups,rng):
    idx = np.broadcast_to(np.arange(n),(B,n)).copy()
    return rearrange(idx,groups,rng)


def tail(sim,observed):
    return (1+(sim>=observed-1e-10).sum(0))/(1+len(sim))


class Page:
    def __init__(self,sites,p,starts):
        self.hand = sites[0].hand
        self.name = sites[0].page
        self.lines = sorted(set(s.locus for s in sites),key=lambda l:int(l.split(".")[1]))
        self.n = len(self.lines)
        self.count = len(sites)
        self.y = np.array([s.double for s in sites],float)
        self.p = p
        membership = np.array([self.lines.index(s.locus) for s in sites])
        self.mean = np.eye(self.n)[membership]
        self.mean /= self.mean.sum(0)
        self.divisions = blocks([l in starts for l in self.lines])
        self.stems = blocks([(s.stem,s.locus in starts) for s in sites])
        self.weight = np.array([self.n-1,1])

    def observed(self,rng,other):
        order = shuffle_indices(self.n,self.divisions,rng)
        vals = (self.y-self.p)@self.mean
        raw = self.y@self.mean
        y = rearrange(np.broadcast_to(self.y,(B,len(self.y))).copy(),self.stems,other)
        main,cut = measures(np.vstack((vals,vals[order])))
        unadjusted,_ = measures(np.vstack((raw,raw[order])))
        within,_ = measures(np.vstack((vals,(y-self.p)@self.mean)))
        self.cut = cut
        self.observed_scores = main[0]
        self.left = vals[:cut].mean()
        self.right = vals[cut:].mean()
        return np.stack((main,unadjusted,within))

    def plant(self,jump,rng):
        step = np.where(np.arange(self.n)<self.n//2,-.5,.5)
        orient = rng.choice([-1,1],(100,1))
        probs = np.clip(self.y.mean()+jump*orient*step,0,1)
        token = probs[:,self.mean.argmax(1)]
        line = ((rng.random(token.shape)<token)-self.p)@self.mean
        trials = np.repeat(line[:,None,:],200,axis=1)
        null = trials[:,1:,:].copy().reshape(-1,self.n)
        trials[:,1:,:] = rearrange(null,self.divisions,rng).reshape(100,199,self.n)
        return measures(trials.reshape(-1,self.n))[0].reshape(100,200,2)


def panels():
    rows = [r for r in read() if r.ending=="n"]
    starts = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+\.\d+),.P.>.*<%>",line)
        if p:
            starts.add(p[1])
    out = defaultdict(list)
    p = np.zeros(len(rows))
    for parity in (0,1):
        train = np.array([r.folio%2==parity for r in rows])
        p[~train] = expit(baseline(rows,train)[~train])
    for i,r in enumerate(rows):
        out[r.hand,r.page].append(i)
    assert np.all((p>0)&(p<1))
    return {h:[Page([rows[i] for i in ids],p[ids],starts) for (a,k),ids in out.items()
               if a==h and len(ids)>=12 and len(set(rows[i].locus for i in ids))>=8] for h in "123"}


def main(work):
    pages = panels()
    maxima = {}
    for hand,sets in pages.items():
        rng = np.random.default_rng(151590+int(hand))
        other = np.random.default_rng(151600+int(hand))
        z = np.zeros((3,B+1,2))
        high = np.zeros(B+1)
        weights = np.zeros(2)
        print("hand",hand,"pages",len(sets),"lines",sum(q.n for q in sets),"sites",sum(q.count for q in sets))
        for page in sets:
            scores = page.observed(rng,other)
            z += scores*page.weight
            high = np.maximum(high,scores[0,:,1])
            weights += page.weight
        maxima[hand] = high
        z /= weights
        for label,samples in zip(("whole","raw","stem"),z):
            print(label,"observed",*(f"{v:+.6f}" for v in samples[0]),"null mean",
                  *(f"{v:+.6f}" for v in samples[1:].mean(0)),"upper",
                  *(f"{v:.4f}" for v in tail(samples[1:],samples[0])))
        if hand=="1":
            continue
        rng = np.random.default_rng(151610+int(hand))
        for jump in (.25,.50):
            pooled = sum(page.plant(jump,rng)*page.weight for page in sets)/weights
            p = (1+(pooled[:,1:,:]>=pooled[:,:1,:]-1e-10).sum(1))/200
            print("plant",jump,"detections",*(p<=.025).sum(0),"of 100")
    high = np.maximum(maxima["2"],maxima["3"])[1:]
    with (work/"line_cuts.tsv").open("w") as out:
        print("hand","page","lines","tokens","continuity","change","last_left","first_right","left_resid",
              "right_resid","family_p",file=out,sep="\t")
        for hand,sets in pages.items():
            ordered = sorted(sets,key=lambda page:-page.observed_scores[1])
            for i,page in enumerate(ordered):
                c,a = page.observed_scores
                p = f"{tail(high,a):.4f}" if hand!="1" else "-"
                k = page.cut
                print(hand,page.name,page.n,page.count,f"{c:.6f}",f"{a:.6f}",
                      page.lines[k-1],page.lines[k],f"{page.left:.6f}",f"{page.right:.6f}",p,
                      file=out,sep="\t")
                if i<3:
                    print("largest",hand,page.name,page.lines[k],"max %.6f"%a,"adjusted",p)


if __name__=="__main__":
    main(Path(sys.argv[1]))
