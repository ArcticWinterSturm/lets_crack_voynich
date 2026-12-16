"""Last post hoc diagnostic. Out-of-panel seam expectations, original matched choices."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations
import numpy as np
import sys
import paired
import reset

source = reset.read(paired.SOURCE)
rows = paired.input_lines(source, "real")[0]
cells = reset.select(reset.original(source))
events = list(paired.sites(rows))
edges = {}
for r, words, lo, hi in rows:
    for i in range(lo+1,hi-1):
        loc = f'{r["page"]}.{r["line"]}.{i+1}'
        edges[loc] = ((words[i-1][-1],words[i][0]),(words[i][-1],words[i+1][0]))

vocab = sorted({c for e in events for c in e.left+e.right})


def vector(w):
    counts = Counter(w)
    return np.array([counts[c] for c in vocab],dtype=float)


counts = Counter()
totals = defaultdict(lambda:np.zeros(len(vocab)))
for event in events:
    for side, w in enumerate((event.left,event.right)):
        for edge in (None,edges[event.loc][side]):
            key = event.panel,side,edge
            counts[key] += 1
            totals[key] += vector(w)


def residual(e,side):
    base = 1-e.panel,side,None
    key = 1-e.panel,side,edges[e.loc][side]
    pred = (totals[key] + 5*totals[base]/counts[base])/(counts[key]+5)
    assert abs(pred.sum()-6) < 1e-10
    return vector((e.left,e.right)[side])-pred


def margin(a,b):
    return (residual(a,0)-residual(b,0)) @ (residual(a,1)-residual(b,1))


scores = defaultdict(lambda:np.zeros(2))
sizes = Counter()
for (panel,page,mark), v in sorted(cells.items()):
    sizes[panel,page] += len(v)
    for (x,y),(a,b) in combinations(v,2):
        scores[panel,page] += np.array([margin(x,a),margin(y,b)])/(len(v)-1)
for tag in (0,1,"all"):
    keys = [k for k in sorted(scores) if tag=="all" or k[0]==tag]
    n = sum(sizes[k] for k in keys)
    x,y = sum(scores[k] for k in keys)/n
    print(tag,n,"bare, bench, loss",*[round(float(z),6) for z in (y,x,y-x)])
mat = np.array([[y,y-x] for x,y in (scores[k] for k in sorted(scores))])
p = (1 + (reset.flips(len(mat)) @ mat >= mat.sum(axis=0)-1e-10).sum(axis=0))/10000
print("one-sided p, bare and loss",*p)
