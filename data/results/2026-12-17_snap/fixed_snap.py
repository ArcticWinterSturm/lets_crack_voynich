"""Upper bounds for a deterministic 17-letter table on arrival at one place."""

from snap import (
    ROOT,
    Path,
    argparse,
    VM,
    HOMES,
    contacts,
    corpus,
    samples,
    save,
    rule_flags,
    Batch,
    Counter,
    N,
    bits,
    np,
)
from commands import parts, ROW
from functools import lru_cache
from scipy.optimize import linear_sum_assignment


@lru_cache(None)
def routes(w, h, d):
    return tuple((p, j) for p, j in contacts(w) if VM[h][1][j][p] == d)


def matching(counts, h, d):
    words = sorted(counts)
    weights = np.zeros((17, len(words) + 17), dtype=np.int32)
    for i, w in enumerate(words):
        keys = {p % 17 for p, j in routes(w, h, d)}
        assert keys
        for k in keys:
            weights[k, i] = counts[w]
    a, b = linear_sum_assignment(weights, maximize=True)
    table = {words[i]: int(k) for k, i in zip(a, b) if weights[k, i]}
    assert sum(counts[w] for w in table) == weights[a, b].sum()
    return table


def report(out, kind, train, held, h, d):
    tw = matching(train, h, d)
    hw = matching(held, h, d)
    return dict(
        subset=kind,
        home=h + 1,
        target=d + 1,
        train=sum(train.values()),
        train_fit=sum(train[w] for w in tw),
        held=sum(held.values()),
        by_train=sum(held[w] for w in tw),
        oracle=sum(held[w] for w in hw),
        types=len(held),
        fit_types=len(hw),
    )


def run(out):
    panel = Batch(samples(corpus("zl")))
    panel.prepare(rule_flags("0"))
    scores = panel.boards()
    selected = panel.select(scores, "snap")
    rows = []
    detail = []
    for h in HOMES:
        baseline = scores["turn", h][0]
        for d in range(N):
            added = scores["snap", h][d] & ~baseline
            for kind in ("all", "q"):
                mask = added if kind == "all" else added & panel.q
                train, held = [Counter(panel.rows[i][3][1] for i in bits(mask & b)) for b in (panel.train, panel.held)]
                row = report(out, kind, train, held, h, d)
                rows.append(row)
                if (h, d) != selected:
                    continue
                print(row)
                tw = matching(train, h, d)
                hw = matching(held, h, d)
                for w in sorted(set(held) | set(train)):
                    for p, j in routes(w, h, d):
                        matches = 0
                        for r in (3, 4):
                            for a, x in parts(1, j):
                                for b, y in parts(r, p):
                                    if a + b == w and x + y <= 1:
                                        matches += 1
                                        detail.append(
                                            dict(
                                                subset=kind,
                                                word=w,
                                                train=train[w],
                                                held=held[w],
                                                spoke=p + 1,
                                                residue=p % 17 + 1,
                                                row=ROW[p].text,
                                                outer=j + 1,
                                                ring=r,
                                                first=a,
                                                second=b,
                                                omitted_o=x + y,
                                                selected_train=int(tw.get(w) == p % 17),
                                                selected_oracle=int(hw.get(w) == p % 17),
                                            )
                                        )
                        assert matches
    save(out / "fixed.tsv", rows)
    save(out / "routes.tsv", detail)
    for kind in ("all", "q"):
        candidates = [r for r in rows if r["subset"] == kind]
        print("selected by fixed training", max(candidates, key=lambda r: r["train_fit"]))
        print("best held oracle", max(candidates, key=lambda r: r["oracle"]))
    q = {r["word"]: r["held"] for r in detail if r["subset"] == "q" and r["held"]}
    print("q alternatives")
    for w in sorted(q, key=lambda w: -q[w]):
        print(w, q[w], sorted({r["spoke"] for r in detail if r["word"] == w}))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
