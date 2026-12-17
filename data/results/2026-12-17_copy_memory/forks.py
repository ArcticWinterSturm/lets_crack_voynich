"""Find a largest family of mutually incompatible starts for an online writer."""

from itertools import combinations
from collections import defaultdict
from counts import ROOT, Path, argparse, books, sites, save, MASKS


def choose(rows, j=0):
    # Different next inputs can never conflict here. For one input,
    # different outputs always conflict and permit independent subtrees.
    best = rows[:1]
    by = defaultdict(lambda: defaultdict(list))
    for loc, tail in rows:
        if j < len(tail):
            z, w = tail[j]
            by[z][w].append((loc, tail))
    for branch in by.values():
        members = []
        for child in branch.values():
            members.extend(choose(child, j + 1))
        if len(members) > len(best):
            best = members
    return best


def conflict(a, b):
    for i, ((z, w), (z2, w2)) in enumerate(zip(a, b)):
        if z != z2:
            break
        if w != w2:
            return i + 1
    return 0


def check(witness):
    lengths = [1] * len(witness)
    for i, j in combinations(range(len(witness)), 2):
        pos = conflict(witness[i][1], witness[j][1])
        assert pos > 0
        lengths[i] = max(lengths[i], pos)
        lengths[j] = max(lengths[j], pos)
    return [(loc, t[:n]) for (loc, t), n in zip(witness, lengths)]


def run(out):
    summary = []
    detail = []
    for name, book in books():
        for mask in MASKS:
            data = [
                (page, line, loc, tuple((z, w) for z, w, *_ in tail))
                for page, line, loc, tail in sites(book, mask)
                if tail
            ]
            for domain, j in (("book", None), ("side", 0), ("line", 1)):
                groups = defaultdict(list)
                for r in data:
                    groups[r[j] if j is not None else "*"].append(r[2:])
                winners = {k: check(choose(v)) for k, v in groups.items()}
                key = max(winners, key=lambda k: len(winners[k]))
                sizes = [len(v) for v in winners.values()]
                tag = dict(sample=name, mask=mask, domain=domain)
                result = dict(
                    **tag,
                    groups=len(groups),
                    over1=sum(n > 1 for n in sizes),
                    over2=sum(n > 2 for n in sizes),
                    over4=sum(n > 4 for n in sizes),
                    bound=max(sizes),
                    example=key,
                )
                summary.append(result)
                print(*result.values())
                for k, chosen in winners.items():
                    if k == key or len(chosen) > 4:
                        for loc, t in chosen:
                            detail.append(
                                dict(
                                    **tag,
                                    key=k,
                                    start=loc,
                                    base=" ".join(z for z, w in t),
                                    actual=" ".join(w for z, w in t),
                                )
                            )
    save(out / "forks.tsv", summary)
    save(out / "witnesses.tsv", detail)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
