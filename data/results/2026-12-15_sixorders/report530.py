"""Paired comparisons on each identical set of windows. Use exact ranks."""

from fractions import Fraction
from statistics import mean, median
from pathlib import Path
import sys
from six import ORDERS, NAMES, table, save


def rate(r, o):
    return Fraction(int(r[o]) * 100, int(r["q"]))


def summary(rs, order):
    r, *sh = rs
    assert [int(x["rep"]) for x in rs] == list(range(40))
    n = int(r[order])
    hits = [int(r[o]) for o in ORDERS]
    x = [rate(z, order) for z in rs]
    base = [rate(z, "free") for z in rs]
    paired = [v - b for v, b in zip(x, base)]
    cond = [Fraction(100 * int(z[order]), int(z["free"])) for z in rs]

    def gain(v):
        return v[0] - mean(v[1:])

    def p(v):
        return sum(t >= v[0] for t in v) / len(v)

    assert gain(x) == gain(base) + gain(paired)
    entry = dict(
        name=r["name"],
        panel=r["panel"],
        order=order,
        hits=n,
        q=r["q"],
        free=r["free"],
        rank=1 + sum(h > n for h in hits),
        tied=hits.count(n),
        lost=int(r["free"]) - n,
    )
    for k, v in [("raw", x), ("free_rate", base), ("difference", paired), ("given_free", cond)]:
        entry.update(
            {
                k: float(v[0]),
                k + "_low": float(min(v[1:])),
                k + "_median": float(median(v[1:])),
                k + "_high": float(max(v[1:])),
                k + "_mean": float(mean(v[1:])),
                k + "_gain": float(gain(v)),
                k + "_p": p(v),
            }
        )
    entry["median_gap"] = float(x[0] - median(x[1:]))
    return entry


def main(root):
    rows = table(root / "counts.tsv")
    stats = []
    arms = []
    for panel in ("odd", "all"):
        for name in NAMES:
            rs = [r for r in rows if r["panel"] == panel and r["name"] == name]
            assert all(int(z["1234"]) - int(z["1243"]) == int(z["only1234"]) - int(z["only1243"]) for z in rs)
            for o in ORDERS:
                stats.append(summary(rs, o))
        print(panel, "hits rank raw% raw_gain free_gain paired_gain paired_p conditional_gain conditional_p")
        for o in ORDERS:
            sub = [r for r in stats if r["order"] == o and r["panel"] == panel]
            r = sub[0]
            print(
                o,
                r["hits"],
                r["rank"],
                *(
                    round(r[k], 4)
                    for k in (
                        "raw",
                        "raw_gain",
                        "free_rate_gain",
                        "difference_gain",
                        "difference_p",
                        "given_free_gain",
                        "given_free_p",
                    )
                ),
            )
            for group in ("b0", "b5"):
                rr = [r for r in sub if r["name"].startswith(group)]
                assert len(rr) == 8
                arm = dict(
                    panel=panel,
                    arm=group,
                    order=o,
                    strict_wins=sum(r["rank"] == r["tied"] == 1 for r in rr),
                    shared_wins=sum(r["rank"] == 1 and r["tied"] > 1 for r in rr),
                    paired_pass=sum(r["difference_p"] <= 0.05 for r in rr),
                )
                for k in (
                    "raw",
                    "raw_gain",
                    "free_rate_gain",
                    "difference_gain",
                    "given_free_gain",
                    "rank",
                    "raw_median",
                ):
                    for f in (min, median, max):
                        arm[k + "_" + f.__name__] = f([r[k] for r in rr])
                arms.append(arm)
        print("G9 arm, order, rank range, raw median, paired min/median/max, paired passes")
        for a in arms:
            if a["panel"] == panel and a["order"] in ("1234", "1243", "1432"):
                print(
                    a["arm"],
                    a["order"],
                    a["rank_min"],
                    a["rank_max"],
                    round(a["raw_median"], 3),
                    *[round(a["difference_gain_" + k], 3) for k in ("min", "median", "max")],
                    a["paired_pass"],
                )
    save(root / "statistics.tsv", stats)
    save(root / "arms.tsv", arms)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
