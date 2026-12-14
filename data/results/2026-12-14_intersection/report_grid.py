"""Summarize paired coverage, retaining every stretch and every offset."""
from contextlib import redirect_stdout
from pathlib import Path
import sys
import numpy as np

from check_grid import load, BASE

work = Path(sys.argv[1])
rows, grid = load(work)
n = len(rows)
folios = np.array([r[1] for r in rows])
hands = np.array([r[2] for r in rows])
halves = [folios%2 == i for i in range(2)]
settings = np.arange(len(grid))
plants = (grid[:,2*n:] == 2).sum(1)
table = dict(a=settings//68, b=settings%68, plant=plants)
per_run = {}


def pair(i):
    return "(%d,%d)" % divmod(i,68)


def rank(c,i):
    return f"rank {1+(c>c[i]).sum()} ties {(c==c[i]).sum()}"


def details(label, c, u, i):
    print(label, pair(i), "original", c[i], "shuffle", u[i], "difference", c[i]-u[i], rank(c,i))


def transfer(x, y, tag):
    counts = [x[:,part].sum(1) for part in halves]
    nulls = [y[:,part].sum(1) for part in halves]
    delta = [c-u for c,u in zip(counts,nulls)]
    winners = np.ones(len(grid),bool)
    advantage = True
    print(tag, "Pearson coverage %.6f excess %.6f" % (
        np.corrcoef(*counts)[0,1], np.corrcoef(*delta)[0,1]))
    for z, part in enumerate(halves):
        other = 1-z
        table[f"{tag}_real{z}"] = counts[z]
        table[f"{tag}_perm{z}"] = nulls[z]
        winners &= counts[z] == counts[z].max()
        print("training parity", z, "n", part.sum(), "test n", (~part).sum())
        for label, score in (("coverage", counts), ("excess", delta)):
            i = score[z].argmax()
            print(label, "training", pair(i), "score", score[z][i], rank(score[z],i))
            details("test", counts[other], nulls[other], i)
            if label == "excess":
                d = x[i,~part].astype(int) - y[i,~part]
                f = folios[~part]
                totals = np.array([d[f == j].sum() for j in np.unique(f)])
                rng = np.random.default_rng(141502+z)
                sims = rng.choice([-1,1], (9999, len(totals))) @ totals
                p = (1+(sims>=totals.sum()).sum())/10000
                print("test excess", rank(delta[other],i), "folios", len(totals),
                      "positive", (totals>0).sum(), "negative", (totals<0).sum(),
                      "one-sided p %.4f" % p)
                advantage &= p<=0.05
    print("shared maxima", winners.sum(), "both excess tests pass", advantage)
    return winners, advantage


with (work/"controls_run.txt").open("w") as ctrl, (work/"intersection_run.txt").open("w") as primary:
    with redirect_stdout(ctrl):
        print("settings", len(grid), "plant", pair(BASE), plants[BASE], "/", n, rank(plants,BASE),
              "best other", np.delete(plants,BASE).max())
    original = grid[:,:n]
    shuffled = grid[:,n:2*n]
    for tag, cutoff in (("exact",2), ("sensitivity",1)):
        x, y = original>=cutoff, shuffled>=cutoff
        c, u = x.sum(1), y.sum(1)
        support = x.sum(0)
        per_run[tag] = support
        per_run[tag+"_shuffle"] = y.sum(0)
        best = c.argmax()
        with redirect_stdout(primary):
            print(tag, "n", n, "settings", len(c), "all", (c==n).sum(),
                  "majority", (c>n/2).sum(), "possible anywhere", (support>0).sum(),
                  "none", (support==0).sum(), "all possible", (c==(support>0).sum()).sum())
            print("min median max", c.min(), np.median(c), c.max(),
                  "best %.3f%% of all, %.3f%% of possible" % (100*c.max()/n,100*c.max()/(support>0).sum()))
            details("best", c, u, best)
            print("all maxima", " ".join(pair(i) for i in np.flatnonzero(c == c.max())))
            details("reference", c, u, BASE)
            print("shuffle maximum", u.max(), pair(u.argmax()), "original above", (c>u.max()).sum())
            print("paired excess min median max", (c-u).min(), np.median(c-u), (c-u).max(),
                  "positive settings", (c>u).sum())
            if cutoff == 2:
                exact_best = best
            else:
                print("newly possible anywhere", ((support>0)&(per_run["exact"]==0)).sum())
                for i in sorted({BASE, best, exact_best}):
                    print("flips", pair(i), (original[i]==1).sum(), "shuffled", (shuffled[i]==1).sum())
            for hand in sorted(set(hands)):
                part = hands==hand
                sub = x[:,part].sum(1)
                print("hand", hand, "n", part.sum(), "at best", sub[best], "at reference", sub[BASE],
                      "maximum", sub.max(), pair(sub.argmax()), "ties", (sub==sub.max()).sum())
        with redirect_stdout(ctrl):
            shared, advantage = transfer(x,y,tag)
            if cutoff == 2:
                passed = shared & (c>n/2) & (c>u.max()) & advantage & (plants[BASE]==n)
                print("distinguished", passed.sum())
np.savetxt(work/"grid.tsv", np.column_stack(list(table.values())), fmt="%d",
           delimiter="\t", header="\t".join(table), comments="")
with (work/"per_run.tsv").open("w") as out:
    print("run","folio","hand","length",*per_run,sep="\t",file=out)
    for i, (name, f, hand, x, _) in enumerate(rows):
        print(name, f, hand, len(x), *(v[i] for v in per_run.values()), sep="\t",file=out)
