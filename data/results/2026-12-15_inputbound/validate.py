"""Independent short-horizon Bellman checks with explicit next choices."""
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict
from model import Memory,targets,shifted,PAIRS,SCALE


def check(root,pair,mode):
    a,b = pair
    g = shifted(a,b)
    forms = targets() if mode=="all" else {w for w in targets() if w.endswith("tee")}
    m = Memory(forms)
    e = sorted((s,d%17,t,w) for s,row in g.items() for _,t,d,w,_ in row)
    keys = [s*17+d for s,d,_,_ in e]
    cuts = np.flatnonzero(np.r_[True,np.diff(keys)!=0])
    count = np.diff(np.r_[cuts,len(keys)])[:,None,None]
    assert len(cuts)==136*17
    t = np.array([v[2] for v in e])
    words = [v[3] for v in e]
    n = len(m.rep)
    # Column 17 gives feedback, 0..16 fix the action at entry.
    v = np.zeros((7,136,n,18,2),dtype=np.int64)
    v[...,1] = SCALE
    def aggregate(x):
        sums = np.add.reduceat(x,cuts,axis=0)
        return ((sums+count-1)//count).reshape(136,17,18,2)
    result = []
    sizes = np.array(list(map(len,words)))
    after = np.array([[m.state(context+w) for w in words] for context in m.rep])
    single = np.array([w=="e" for w in words])
    rep = [i for i in range(len(words)) for _ in words[i]]
    clip = np.array([m.state(w[j:]) for w in words for j in range(len(w))])
    visible = np.array([len(w)-j for w in words for j in range(len(w))])
    for length in range(1,7):
        rem = np.maximum(0,length-sizes)
        for q,context in enumerate(m.rep):
            x = v[rem,t,after[q]]
            if context+"e" in forms:
                x[single,:,0] += SCALE
                x[single,:,1] *= 2
            y = aggregate(x)
            v[length,:,q,:17] = y[:,:,:17].max(2)
            v[length,:,q,17] = y[:,:,17].max(1)
        first = v[np.maximum(0,length-visible),t[rep],clip]
        y = aggregate(np.maximum.reduceat(first,np.cumsum(np.r_[0,sizes[:-1]]),axis=0))
        result.append([length,*y[:,:,17].max((0,1)),*y[:,:,:17].max((0,1,2))])
    z = np.loadtxt(root/f"{a}_{b}_{mode}.bound",dtype=np.int64)
    np.testing.assert_array_equal(result,z[:6])
    print(a,b,mode,"exact agreement at lengths 1 to 6")
    assert np.all(z[:3,[1,3]]==0)


if __name__=="__main__":
    root = Path(sys.argv[1])
    for pair in (PAIRS[0],PAIRS[-1]):
        for mode in ("all","tee"):
            check(root,pair,mode)
    with (root/"bounds.tsv").open("w") as out:
        print("a","b","mode","n","feedback_mean","feedback_exp","notice_mean","notice_exp",sep="\t",file=out)
        for a,b in PAIRS:
            for mode in ("all","tee"):
                z = np.loadtxt(root/f"{a}_{b}_{mode}.bound",dtype=np.int64)
                assert z.shape==(111,5)
                for row in z:
                    print(a,b,mode,*row,sep="\t",file=out)
