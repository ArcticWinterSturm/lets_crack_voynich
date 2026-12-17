"""One fixed output per physical contact, with any pre-word outer state."""

from itertools import combinations
from functools import lru_cache
from scipy.optimize import linear_sum_assignment
from snap import ROOT, Path, N, Reader, VM, HOMES, bits, contacts, corpus, save, Counter, defaultdict, argparse, np
from commands import parts

STRICT = Reader(False, False)


@lru_cache(None)
def pairs(w, mode):
    if mode == "loose":
        return contacts(w)
    return tuple(sorted({(p, j) for x, y in STRICT.cuts(w) for p in bits(x) for j in bits(y)} & set(contacts(w))))


def score(cnt, choices, allow=None):
    locations = sorted({x for w in cnt for x in choices[w] if allow is None or (x[1] - x[0]) % N in allow})
    if not locations:
        return {}, 0
    idx = {x: i for i, x in enumerate(locations)}
    words = list(sorted(cnt))
    m = np.zeros((len(locations), len(words)), np.int32)
    for i, w in enumerate(words):
        for x in choices[w]:
            if x in idx:
                m[idx[x], i] = cnt[w]
    a, b = linear_sum_assignment(m, maximize=True)
    table = {words[i]: locations[j] for j, i in zip(a, b) if m[j, i]}
    return table, sum(cnt[w] for w in table)


def greedy(cnt, choices):
    assigned = {}

    def add(w, used):
        for u in choices[w]:
            if u in used:
                continue
            used.add(u)
            if u not in assigned or add(assigned[u], used):
                assigned[u] = w
                return True
        return False

    for w in sorted(cnt, key=lambda w: (-cnt[w], w)):
        add(w, set())
    return sum(cnt[w] for w in assigned.values()), len(assigned)


def groups(z, it):
    for sample in ("zl", "agreement"):
        pages = defaultdict(Counter)
        for loc, row in z.items():
            alt = it.get(loc, [])
            for j, t in enumerate(row):
                w = t["word"]
                if not t["clean"] or not w.startswith("q"):
                    continue
                if sample == "agreement" and (j >= len(alt) or not alt[j]["clean"] or alt[j]["word"] != w):
                    continue
                pages[t["page"]][w] += 1
        yield sample, pages


def run(out):
    seen = {j for j in range(N) if any(w.startswith("q") for w, _ in parts(1, j))}
    assert seen == {52, 53, 54}
    for h in HOMES:
        for s in range(N):
            positions = [p for p in range(N) if VM[h][0][s][p] in seen]
            assert len(positions) == len({p % 17 for p in positions}) == 3
    summary = []
    raw = []
    local = []
    sets = []
    for sample, pages in groups(corpus("zl"), corpus("it")):
        cnt = sum(pages.values(), Counter())
        for mode in ("loose", "exact"):
            feasible = {w: n for w, n in cnt.items() if pairs(w, mode)}
            choices = {w: pairs(w, mode) for w in feasible}
            table, maximum = score(feasible, choices)
            assert greedy(feasible, choices) == (maximum, len(table))
            clusters = defaultdict(list)
            for w, n in cnt.items():
                opts = choices.get(w, ())
                if opts:
                    clusters[opts].append(w)
                raw.append(
                    dict(
                        sample=sample,
                        mode=mode,
                        word=w,
                        sites=n,
                        chosen="%d/%d" % (table[w][0] + 1, table[w][1] + 1) if w in table else "-",
                        options=" ".join(f"{p+1}/{j+1}" for p, j in opts) or "-",
                    )
                )
            losses = []
            for opts, words in clusters.items():
                if len(words) <= len(opts):
                    continue
                ordered = sorted(words, key=lambda w: (-cnt[w], w))
                loss = sum(cnt[w] for w in ordered[len(opts) :])
                losses.append(loss)
                sets.append(
                    dict(
                        sample=sample,
                        mode=mode,
                        contacts=len(opts),
                        types=len(words),
                        loss=loss,
                        options=" ".join(f"{p+1}/{j+1}" for p, j in opts),
                        words=" ".join(f"{w}={cnt[w]}" for w in ordered),
                    )
                )
            optima = []
            for n in (1, 2):
                v, keys = max(
                    (score(feasible, choices, set(states))[1], states) for states in combinations(range(N), n)
                )
                optima.append(v)
            per = 0
            for page, C in sorted(pages.items()):
                bag = {w: n for w, n in C.items() if w in choices}
                v = score(bag, choices)[1]
                assert greedy(bag, choices)[0] == v
                per += v
                local.append(
                    dict(
                        sample=sample,
                        mode=mode,
                        page=page,
                        total=sum(C.values()),
                        eligible=sum(bag.values()),
                        types=len(bag),
                        maximum=v,
                    )
                )
            row = dict(
                sample=sample,
                mode=mode,
                sites=sum(cnt.values()),
                types=len(cnt),
                eligible=sum(feasible.values()),
                eligible_types=len(feasible),
                best_one=optima[0],
                best_two=optima[1],
                all_starts=maximum,
                fit_types=len(table),
                per_side=per,
                max_group_loss=max(losses, default=0),
            )
            print(*row.values())
            summary.append(row)
    save(out / "ceilings.tsv", summary)
    save(out / "q_contacts.tsv", raw)
    save(out / "q_pages.tsv", local)
    if sets:
        save(out / "shared.tsv", sorted(sets, key=lambda r: -r["loss"]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
