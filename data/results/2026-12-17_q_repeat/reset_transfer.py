"""Transfer the frozen joined keys to new spellings with arbitrary qo separation."""

import re
from collections import Counter
from functools import lru_cache
from joined_reset import ROOT, Path, LETTERS, ALL, START, PATHS, joined, cuts, raw, readings, save, argparse
from reset_pairs import read
from repeats import samples


def load(out, h):
    table = {s: {} for s in ALL}
    for r in read(out, "completed.tsv"):
        if int(r["home"]) != h:
            continue
        s, p, j, ring = [int(r[k]) - 1 for k in ("before", "spoke", "after", "ring")]
        k = LETTERS.index(r["input"])
        w = r["written"]
        assert p % 17 == k and (s + p - h + 1) % 68 == j
        assert w in set(map(raw, cuts(j if ring == 0 else p, ring + 1)))
        table[s][k] = (p, j, w)
    assert all(len(row) == len(set(el[2] for el in row.values())) == 17 for row in table.values())
    return table


def count(table, text):
    @lru_cache(None)
    def visit(i, s):
        if i == len(text):
            assert s == START
            return 1
        return sum(visit(i + len(w), j) for p, j, w in table[s].values() if text.startswith(w, i))

    return visit(0, START)


def possible(units, text):
    seen = {0}
    for i in range(len(text)):
        if i in seen:
            seen.update(i + len(w) for w in units if text.startswith(w, i))
    return len(text) in seen


def gaps(groups):
    for seq in groups:
        text = "".join(seq)
        ends = [m.end() for m in re.finditer("qo", text)]
        for a, b in zip(ends, ends[1:]):
            yield text[a:b]


def run(out):
    data = samples()
    targets = set(map(joined, PATHS))
    ledger = []
    summary = []
    for h in (19, 32):
        table = load(out, h)
        units = {w for row in table.values() for p, j, w in row.values()}
        for name, groups in data.items():
            counts = Counter(gaps(groups))
            assert targets <= set(counts)
            for w, n in sorted(counts.items()):
                ways = count(table, w)
                if len(w) <= 16:
                    assert ways == sum(1 for _ in readings(table, w))
                eligible = possible(units, w)
                if ways:
                    assert eligible
                if w in targets:
                    assert ways == 1
                ledger.append(
                    dict(
                        home=h,
                        sample=name,
                        interval=w,
                        sites=n,
                        target=int(w in targets),
                        inventory=int(eligible),
                        ways=ways,
                    )
                )
            for part in ("target", "other", "eligible_other"):
                rows = [
                    r
                    for r in ledger
                    if r["sample"] == name
                    and r["home"] == h
                    and r["target"] == (part == "target")
                    and (part != "eligible_other" or r["inventory"])
                ]

                def group(v):
                    sub = [r for r in rows if min(2, r["ways"]) == v]
                    return len(sub), sum(r["sites"] for r in sub)

                result = dict(home=h, sample=name, part=part, types=len(rows), sites=sum(r["sites"] for r in rows))
                for i, key in enumerate(("none", "unique", "multiple")):
                    result[key + "_types"], result[key + "_sites"] = group(i)
                print(h, name, part, len(rows), result["sites"], *[group(i) for i in range(3)])
                summary.append(result)
    save(out / "intervals.tsv", ledger)
    save(out / "transfer.tsv", summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
