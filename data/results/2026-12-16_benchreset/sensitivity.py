"""Post hoc transfer and sensitivity checks fixed in followup.md."""
from collections import defaultdict
from dataclasses import replace
from pathlib import Path
import random
import sys
from scipy.optimize import linear_sum_assignment
import numpy as np
import paired
from reset import select, measure, read, original


def rematch(events,seed):
    rng = random.Random(seed)
    cells = defaultdict(lambda: ([],[]))
    for e in events:
        k = e.mark[1] if e.mark in paired.FORMS else e.mark
        cells[e.cell+(k,)][int(k==e.mark)].append(e)
    result = []
    for a,b in cells.values():
        if not a or not b:
            continue
        cost = np.array([[rng.random() if x.line != y.line else 1e8 for y in b] for x in a])
        for i,j in zip(*linear_sum_assignment(cost)):
            if cost[i,j]<1e8:
                result.append((a[i],b[j]))
    return result


def describe(rows):
    for col in ("sites","bare_all","bench_all","loss_margin_all","bare_win_all","bench_win_all"):
        x = [r[col] for r in rows]
        print(col,"median",round(float(np.median(x)),5),"range",round(min(x),5),round(max(x),5))
    print("positive",sum(r["loss_margin_all"]>0 for r in rows),"both halves",
          sum(r["loss_margin_0"]>0 and r["loss_margin_1"]>0 for r in rows),
          "baseline",sum(r["baseline"] for r in rows),"joint",sum(r["hit"] for r in rows))


root = Path(sys.argv[1])
a = read(root/"A.tsv")
source = read(paired.SOURCE)
ref = original(source)
events = list(paired.sites(paired.input_lines(source,"real")[0]))
marker = "chockh[:y]"
bad = [(r["page"],r["line"],word) for r in a for word in r["real"].split()
       if "".join(paired.TOK.findall(word)) != word]
assert bad == [("f89v2","11",marker)]


def acells(rows):
    return select(paired.match(paired.sites(paired.input_lines(rows,"real")[0])))


ac = acells([r for r in a if marker not in r["real"]])
audit = []
transfer = measure(ac,"CurrierA",audit)
print("A",transfer)
alternatives = []
for reading in ("chockh","chockhy"):
    rows = [dict(r,real=r["real"].replace(marker,reading)) for r in a]
    alternatives.append(measure(acells(rows), "A_"+reading))
    print("A",reading,alternatives[-1]["sites"],alternatives[-1]["loss_margin_all"])
if audit:
    paired.write(root/"A_choices.tsv",audit)
strict = select(paired.match([replace(e,cell=e.cell+(e.prev,)) for e in events]))
prev = measure(strict,"same_end")
print("same previous ending",prev)
randomized = []
for k in range(128):
    p = rematch(events,537500+k)
    assert len(p)==len(ref)
    randomized.append(measure(select(p),"rematch"+str(k)))
print("rematch",len(randomized))
describe(randomized)
full = select(ref)
drop = [measure({k:v for k,v in full.items() if k[1] != page},"drop_"+page)
        for page in sorted({k[1] for k in full})]
print("omit one page",len(drop))
describe(drop)
paired.write(root/"checks.tsv",[transfer,prev]+alternatives+randomized+drop)
