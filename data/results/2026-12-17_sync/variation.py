"""Sensitivity of the matched contrasts to the construction of the key."""

from collections import defaultdict, Counter
from recovery import panel, prepare, follow, cut
from readers import ROOT, Path, reader, alphabets, HOMES, POS, save, np, argparse, SIGNS


def paired(data, scope, sign):
    groups = defaultdict(lambda: [[], []])
    for i, r in enumerate(data):
        if r["scope"] not in (scope, "inside") or (sign != "all" and r["sign"] != sign):
            continue
        groups[r["hand"], r["language"], r["sign"], len(r["first"])][int(r["scope"] == "inside")].append(i)
    active = []
    weight = np.zeros(len(data), dtype=float)
    for start, other in groups.values():
        if start and other:
            active += start
            weight[other] = len(start) / len(other)
    assert np.isclose(weight.sum(), len(active))
    return active, weight


def merged(maps, seqs):
    x = np.broadcast_to(POS, (len(seqs), 68))
    table = np.vstack([maps, POS])
    for units in seqs.T:
        x = table[units[:, None], x]
    return (x == x[:, 0:1]).all(axis=1)


def run(out):
    rows = panel()
    records = []
    for mode, abc in alphabets():
        data = prepare(abc, rows)
        unique = sorted({r["first"] for r in data})
        ix = {w: i for i, w in enumerate(unique)}
        owner = np.array([ix[r["first"]] for r in data])
        seqs = np.full((len(unique), max(map(len, unique))), 17, dtype=int)
        for i, w in enumerate(unique):
            seqs[i, : len(w)] = w
        groups = {}
        for scope, sign in [("paragraph", "all"), ("line", "all"), ("paragraph", "p")]:
            active, weight = paired(data, scope, sign)
            if not active:
                continue
            allrows = [i for i, r in enumerate(data) if r["scope"] == scope and sign in ("all", r["sign"])]
            groups[scope, sign] = (active, weight, allrows)
        for h in HOMES:
            for seed in range(57400, 57528):
                m, _ = reader(abc, h, seed)
                status = merged(m, seqs)
                if seed == 57400:
                    assert all(bool(status[i]) == (len(set(follow(m, w))) == 1) for i, w in enumerate(unique))
                hit = status[owner]
                resets = "".join(sorted(w for i, w in enumerate(abc) if len(set(m[i])) == 1))
                word = cut(abc, "pdaiin")
                steps = [len(set(follow(m, word[:j]))) for j in range(1, len(word) + 1)]
                for (scope, sign), (active, weight, allrows) in groups.items():
                    n = int(hit[active].sum())
                    control = float(weight[hit].sum())
                    records.append(
                        dict(
                            mode=mode,
                            home=h + 1,
                            seed=seed,
                            scope=scope,
                            sign=sign,
                            n=len(allrows),
                            merged=int(hit[allrows].sum()),
                            matched=len(active),
                            hits=n,
                            expected=round(control, 6),
                            delta=round((n - control) / len(active), 6),
                            resets=resets,
                            trace=" ".join(map(str, steps)) or "-",
                        )
                    )
            for scope, sign in groups:
                part = [
                    r for r in records if (r["mode"], r["home"], r["scope"], r["sign"]) == (mode, h + 1, scope, sign)
                ]
                a = [r["merged"] for r in part]
                b = [r["delta"] for r in part]
                print(
                    mode,
                    h + 1,
                    scope,
                    sign,
                    part[0]["n"],
                    min(a),
                    np.median(a),
                    max(a),
                    "matched median",
                    round(float(np.median(b)), 5),
                    "positive",
                    sum(x > 0 for x in b),
                )
                if sign == "p":
                    print("p traces", Counter(r["trace"] for r in part))
            print(mode, h + 1, "reset sets", Counter(r["resets"] for r in part))
    save(out / "variation.tsv", records)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
