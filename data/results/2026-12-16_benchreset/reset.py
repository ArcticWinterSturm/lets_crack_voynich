"""Repetition-based two-way continuation task. Reuse the frozen I536 matcher."""
from collections import Counter, defaultdict
from dataclasses import replace
from itertools import combinations
from functools import lru_cache
from math import lcm
from pathlib import Path
import csv
import random
import sys
import numpy as np
from box.plaintext import latin17
import paired

OLD = Path("results/2026-12-16_benchshift")
LETTER = ("o","l","d","r","v","x","k","m","f","t","s","y","e","a","q","ch","sh")
assert len(set(LETTER)) == len(LETTER) == 17


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def original(source):
    pairs = paired.match(paired.sites(paired.input_lines(source, "real")[0]))
    archive = [r for r in read(OLD/"pairs.tsv") if r["name"] == "real"]
    assert len(archive) == len(pairs) == 309
    for (x,y), row in zip(pairs, archive):
        for e, prefix in ((x, "x_"), (y, "y_")):
            assert e.loc == row[prefix+"loc"] and e.mark == row[prefix+"mark"]
            assert e.left == tuple(row[prefix+"left"].split())
            assert e.right == tuple(row[prefix+"right"].split())
    return pairs


def select(pairs):
    seen = defaultdict(set)
    cells = defaultdict(list)
    for x, y in sorted(pairs, key=lambda p:p[0].loc):
        assert x.mark[1] == y.mark and x.page == y.page and x.line != y.line
        key = (x.panel, x.page, x.mark)
        if seen[key].isdisjoint((x.line, y.line)):
            seen[key].update((x.line, y.line))
            cells[key].append((x,y))
    return {k:v for k,v in cells.items() if len(v)>1}


def gap(a, b):
    # Twice the margin in units of single matching sign pairs.
    return (sum(a.left.count(z) - b.left.count(z) for z in a.right)
            - sum(a.left.count(z) - b.left.count(z) for z in b.right))


@lru_cache(maxsize=12)
def flips(n):
    rng = np.random.default_rng(537900+n)
    return 2*rng.integers(2, size=(9999,n))-1


def measure(cells, name, audit=None):
    if not cells:
        return dict(name=name, sites=0, pages=0, tests=0, enough=0, baseline=0, loss=0, hit=0)
    scale = lcm(*(len(v)-1 for v in cells.values()))
    sums = defaultdict(lambda: [0]*5)
    nt = 0
    for (panel,page,mark), v in sorted(cells.items()):
        s = sums[panel,page]
        n = len(v)
        weight = scale // (n-1)
        s[0] += n
        for (x,y),(a,b) in combinations(v,2):
            dx, dy = gap(x,a), gap(y,b)
            s[1] += weight*dx
            s[2] += weight*dy
            s[3] += weight*(2 if dx>0 else int(dx==0))
            s[4] += weight*(2 if dy>0 else int(dy==0))
            nt += 1
            if audit is not None:
                audit.append(dict(panel=panel, page=page, mark=mark, size=n,
                                  x=x.loc, a=a.loc, y=y.loc, b=b.loc, bench2=dx, bare2=dy))
    out = dict(name=name, sites=sum(s[0] for s in sums.values()), pages=len(sums), tests=nt)
    for tag in (0,1,"all"):
        data = [s for (panel,page),s in sums.items() if tag == panel or tag == "all"]
        n, x, y, u, v = [sum(t) for t in zip(*data)] if data else (0,)*5
        denom = n*scale
        out.update({f"sites_{tag}":n, f"pages_{tag}":len(data)})
        for k, z in zip(("bench","bare","loss_margin","bench_win","bare_win"),(x,y,y-x,u,v)):
            out[f"{k}_{tag}"] = z/denom if n else None
    cols = [[s[2],s[2]-s[1]] for _,s in sorted(sums.items())]
    assert max(sum(abs(x) for x in col) for col in zip(*cols)) < 2**62
    mat = np.array(cols, dtype=np.int64)
    draws = flips(len(cols)) @ mat
    pb, pl = (1 + (draws >= mat.sum(axis=0)).sum(axis=0))/10000
    enough = all(out[f"sites_{z}"]>=30 and out[f"pages_{z}"]>=5 for z in (0,1))
    baseline = enough and pb <= .05 and all(out[f"bare_{z}"]>0 for z in (0,1))
    loss = enough and pl <= .05 and all(out[f"loss_margin_{z}"]>0 for z in (0,1))
    return dict(**out, enough=int(enough), p_bare=pb, p_loss=pl, baseline=int(baseline),
                loss=int(loss), hit=int(baseline and loss))


def planted(cells, plain, rep, rate):
    rng = random.Random(537000+rep)
    def create(event, is_bench):
        start = rng.randrange(len(plain)-11)
        shift = rng.randrange(17)
        coin = rng.random()
        before = plain[start:start+6]
        after = plain[start+6:start+12]
        post = 0 if is_bench and coin < rate else shift
        def emit(block, state):
            symbols = tuple(LETTER[(c+state)%17] for c in block)
            assert [(LETTER.index(z)-state)%17 for z in symbols] == list(block)
            return symbols
        return replace(event, left=emit(before,shift), right=emit(after,post))
    return {k:[(create(x,True),create(y,False)) for x,y in v] for k,v in cells.items()}


def calibrate(root, cells):
    plain = latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
    results = []
    for rate in (0, .5, 1):
        scored = [measure(planted(cells,plain,i,rate), f"plant{i}") for i in range(32)]
        results.extend(dict(rate=rate,**r) for r in scored)
        print("rate",rate,"baseline",sum(r["baseline"] for r in scored),"joint",sum(r["hit"] for r in scored),
              "mean bare, bench, loss",*[round(float(np.mean([r[k+"_all"] for r in scored])),5)
                                        for k in ("bare","bench","loss_margin")])
    paired.write(root/"calibration.tsv", results)


def panel(root,source,pairs,cells):
    assert (root/"calibration.tsv").exists()
    audit = []
    results = [measure(cells,"real",audit)]
    for mark in paired.FORMS:
        results.append(measure({k:v for k,v in cells.items() if k[2]==mark},mark))
    for i in range(16):
        lines, _ = paired.input_lines(source,"real",536300+i)
        results.append(measure(select(paired.match(paired.sites(lines))),f"shuffle{i}"))
    for name in source[0]:
        if name.startswith(("b0_","b5_")):
            lines, _ = paired.input_lines(source,name)
            results.append(measure(select(paired.match(paired.sites(lines))),name))
    paired.write(root/"scores.tsv",results)
    paired.write(root/"choices.tsv",audit)
    print("real",results[0])
    for prefix in ("shuffle","b0_","b5_"):
        group = [r for r in results if r["name"].startswith(prefix)]
        print(prefix, len(group),"sufficient",sum(r["enough"] for r in group),
              "baseline",sum(r["baseline"] for r in group),"clean",
              sum(r["enough"] and not r["hit"] for r in group))
    bypos = []
    for j in range(6):
        row = dict(position=j+1, sites=len(pairs))
        for arm, k in enumerate(("bench","bare")):
            c = Counter(p[arm].right[j] for p in pairs)
            row[k+"_o"] = c["o"]
            row[k+"_l"] = c["l"]
        bypos.append(row)
    paired.write(root/"positions.tsv",bypos)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    source = read(paired.SOURCE)
    pairs = original(source)
    cells = select(pairs)
    if sys.argv[2] == "calibration":
        calibrate(root,cells)
    else:
        assert sys.argv[2] == "panel"
        panel(root,source,pairs,cells)
