"""Audit whether the inferred sector survives other cuts and extra strokes."""

from collections import Counter
from functools import lru_cache
from snap import ROOT, Path, HOMES, VM, save, corpus, N, argparse
from anywhere import groups, pairs
from canon_alphabet import UNIT

MAIN = ("qokeedy", "qokedy", "qoteedy")
SECTOR = {59, 60, 61, 62, 63}


@lru_cache(None)
def options(w, h, mode, cut):
    if cut == "one":
        return {(j - p) % N: ((w, p, j),) for p, j in pairs(w, mode)}
    at = {0, len(w)} | ({m.end() for m in UNIT.finditer(w)} if cut == "unit" else set(range(len(w))))
    # Work backwards. The stored path at each character boundary
    # starts from a known relative position.
    paths = {i: {} for i in at}
    for i in sorted(at, reverse=True):
        for end in sorted((e for e in at if e >= i + 2), reverse=True):
            if end < len(w) and not paths[end]:
                continue
            for p, j in pairs(w[i:end], mode):
                r = (j - p) % N
                if r in paths[i]:
                    continue
                if end == len(w):
                    suffix = ()
                elif cut == "restart":
                    suffix = next(iter(paths[end].values()))
                else:
                    suffix = paths[end].get((j - h) % N)
                    if suffix is None:
                        continue
                paths[i][r] = ((w[i:end], p, j),) + suffix
    return paths[0]


def trace(w, r, h, mode, cut, path):
    assert "".join(u for u, p, j in path) == w
    seq = []
    for i, (u, p, j) in enumerate(path):
        if i and cut == "restart":
            r = (j - p) % N
        start = (r + h) % N
        assert VM[h][0][start][p] == j and (p, j) in pairs(u, mode)
        seq.append(f"{start+1}>{p+1}/{j+1}={u}")
        r = (j - h) % N
    return " ".join(seq)


def run(out):
    data = []
    examples = []
    words = []
    for name, pages in groups(corpus("zl"), corpus("it")):
        cnt = sum(pages.values(), start=Counter())
        for h in HOMES:
            for mode in ("loose", "exact"):
                pools = {}
                for cut in ("one", "unit", "raw", "restart"):
                    paths = {w: options(w, h, mode, cut) for w in cnt}
                    good = {w: set(p) for w, p in paths.items() if p}
                    pools[cut] = good
                    forced = {w for w, s in good.items() if s <= SECTOR}
                    ref = {w for w, s in pools["one"].items() if s <= SECTOR}
                    loads = []
                    for start in range(N):
                        region = {(start + i) % N for i in range(5)}
                        loads.append(sum(cnt[w] for w, s in good.items() if s <= region))
                    row = dict(
                        sample=name,
                        home=h + 1,
                        mode=mode,
                        cut=cut,
                        sites=sum(cnt[w] for w in good),
                        types=len(good),
                        forced=sum(cnt[w] for w in forced),
                        spellings=len(forced),
                        original=sum(cnt[w] for w in forced & ref),
                        drop_three=sum(cnt[w] for w in forced if w not in MAIN),
                        peak=max(loads),
                        peak_start=loads.index(max(loads)),
                    )
                    if name == "zl":
                        print(*row.values())
                    data.append(row)
                    if name == "zl":
                        for w in MAIN:
                            away = sorted(set(paths[w]) - SECTOR)
                            shown = away or sorted(paths[w])
                            example = trace(w, shown[0], h, mode, cut, paths[w][shown[0]]) if shown else "-"
                            examples.append(
                                dict(
                                    home=h + 1,
                                    mode=mode,
                                    cut=cut,
                                    word=w,
                                    starts=len(paths[w]),
                                    outside=len(away),
                                    example=example,
                                )
                            )
                        for w in sorted(forced):
                            words.append(
                                dict(
                                    home=h + 1,
                                    mode=mode,
                                    cut=cut,
                                    word=w,
                                    sites=cnt[w],
                                    offsets=" ".join(map(str, sorted(paths[w]))),
                                )
                            )
                for a, b in (("one", "unit"), ("unit", "raw"), ("raw", "restart")):
                    assert all(s <= pools[b][w] for w, s in pools[a].items())
    save(out / "cuts.tsv", data)
    save(out / "witness.tsv", examples)
    save(out / "sector_words.tsv", words)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
