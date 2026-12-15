"""Recompute both folds with direct token lists and a separate linear solver."""
from pathlib import Path
import csv
import sys
import numpy as np
from line_prediction import eligible


def direct(q,d):
    tr = list(range(d,q.n,2))
    te = list(range(1-d,q.n,2))
    ids = q.mean.argmax(1)
    train = np.isin(ids,tr)
    test = ~train
    assert set(ids[test])==set(te) and not set(ids[test]).intersection(ids[train])
    a = [(q.y[ids==i]-q.p[ids==i]).mean() for i in tr]
    def objective(j):
        return j*(len(a)-j)/len(a)*(np.mean(a[:j])-np.mean(a[j:]))**2
    j = max(range(3,len(a)-2),key=objective)
    cut = (tr[j-1]+tr[j])//2
    def rate(keep):
        return (q.y[keep].sum()+.5)/(keep.sum()+1)
    common = rate(train)
    early = rate(train&(ids<cut))
    late = rate(train&(ids>=cut))
    x = np.r_[ids[train],0,q.n-1]
    y = np.r_[q.y[train],.5,.5]
    b,m = np.linalg.lstsq(np.c_[np.ones(len(x)),x],y,rcond=None)[0]
    scores = np.zeros(3)
    for i,k in zip(ids[test],q.y[test]):
        p = np.clip([common,early if i<cut else late,b+m*i],.02,.98)
        scores += np.log2(p if k else 1-p)
    return q.lines[cut],test.sum(),scores


if __name__=="__main__":
    with (Path(sys.argv[1])/"folds.tsv").open() as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    lookup = {(r["hand"],r["page"],int(r["train_parity"])):r for r in rows}
    checked = 0
    for hand,sets in eligible().items():
        for page in sets:
            count = 0
            for parity in range(2):
                row = lookup[hand,page.name,parity]
                cut,n,s = direct(page,parity)
                assert cut==row["later_from"] and n==int(row["tokens"])
                np.testing.assert_allclose(s,[float(row[k+"_bits"]) for k in ("constant","step","trend")],
                                           rtol=0,atol=5.1e-7)
                checked += 1
                count += n
            assert count==page.count
    assert len(rows)==len(lookup)==checked
    print("Direct cuts, held-out membership, count and three scores matched for",checked,"folds")
