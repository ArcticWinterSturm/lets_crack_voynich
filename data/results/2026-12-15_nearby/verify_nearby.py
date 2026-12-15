"""Direct source lists, scores and explicit line order check."""
import math
import numpy as np
from nearby import sets


def direct(a,labels,pos):
    gain = 0.
    count = 0
    for i,y in enumerate(labels):
        sources = [j for j in range(len(labels)) if a.line[j]!=a.line[i] and a.stem[j]!=a.stem[i]]
        if len(sources)<3:
            continue
        count += 1
        p = (.5+sum(labels[sources]))/(1+len(sources))
        w = [math.exp(-abs(pos[a.line[i]]-pos[a.line[j]])/4) for j in sources]
        v = (4*p+sum(x*labels[j] for x,j in zip(w,sources)))/(4+sum(w))
        b = p+.25*(v-p)
        gain += math.log2(b/p if y else (1-b)/(1-p))
    assert count==len(a.ids)
    return gain


if __name__=="__main__":
    rng = np.random.default_rng(152500)
    for h,items in sets().items():
        for a in items:
            q = a.q
            pos = np.arange(q.n)
            choices = [pos.copy()]
            y = q.y.copy()
            for group in q.divisions:
                pos[group] = rng.permutation(pos[group])
            for group in q.stems:
                y[group] = rng.permutation(y[group])
            choices.extend([pos,np.arange(q.n)])
            labels = np.stack([q.y,q.y,y])
            values = [direct(a,v,r) for v,r in zip(labels,choices)]
            np.testing.assert_allclose(a.score(labels,np.array(choices)),values,atol=1e-10)
            np.testing.assert_allclose(a.score(labels)[[0,2]],np.array(values)[[0,2]],atol=1e-10)
        print(h,"direct source lists and both randomized scores checked on",len(items),"pages")
