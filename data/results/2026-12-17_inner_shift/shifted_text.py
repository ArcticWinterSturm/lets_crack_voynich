"""Reselect by training score for each feasible alignment, then evaluate held folios."""

import numpy as np
from inner_shift import ROOT, OLD, LETTERS, options, read, save, segment, argparse, Path
from inner_scores import weights, METRICS
from alphabet import steps


def check(key, parsed, h, contacts):
    result = []
    step = steps(h, 0)[0]
    for path in parsed:
        s = 52
        zero = 0
        ok = True
        for w in path:
            k = (52 - s + h) % 17 if w == "qo" else key.index(w)
            p, r, i = contacts[k][key[k]][0]
            j = step[s][p]
            if j == 18:
                p = (p + 34) % 68
                j = step[s][p]
                assert j == 52
            out = "qo" if j == 52 else key[k]
            zero = (zero + k - h) % 17
            assert (out == "qo") == (zero == 0)
            if out != w:
                ok = False
                break
            s = j
        if ok:
            assert s == 52
        result.append(ok)
    return np.array(result)


def run(out):
    data = read(out, "shift_keys.tsv")
    names, values = weights(OLD)
    pools = {tuple(sorted(r["units"].split())) for r in data}
    print("different inventories", len(pools))
    results = []
    for idx, r in enumerate(data):
        key = r["units"].split()
        d = int(r["shift"])
        sign = int(r["sign"])
        odd = r["parity"] == "odd"
        contacts = options(18 if odd else 31, d, sign)
        parsed = []
        rows = []
        for i, text in enumerate(names):
            try:
                units = segment(key + ["qo"], text)
            except ValueError:
                continue
            parsed.append(units)
            rows.append(i)
        for h in range(0 if odd else 1, 34, 2):
            valid = check(key, parsed, h, contacts)
            scores = values[rows][valid].sum(axis=0).tolist()
            keedy = int(check(key, [list("keedy") + ["qo"]], h, contacts)[0]) if set("keedy") <= set(key) else 0
            results.append(
                dict(
                    sign=sign,
                    shift=d,
                    id=idx + 1,
                    home=h + 1,
                    keedy=keedy,
                    ceiling=int(values[rows, 2].sum()),
                    **dict(zip(METRICS, scores)),
                )
            )
    save(out / "shift_scores.tsv", results)
    winners = []
    reference = read(OLD, "home_scores.tsv")
    for row in results:
        if row["shift"] != 0 or row["sign"] != 1:
            continue
        matched = [r for r in reference if r["single"] == "1" and int(r["home"]) == row["home"]]
        assert all(int(matched[row["id"] - 1][m]) == row[m] for m in METRICS)
    for mode in ("fixed", "all"):
        for sign, d in sorted({(r["sign"], r["shift"]) for r in results}, reverse=True):
            group = [
                r for r in results if r["sign"] == sign and r["shift"] == d and (mode == "all" or r["home"] in (19, 32))
            ]
            best = min(group, key=lambda r: (-r["train"], data[r["id"] - 1]["units"].split(), r["home"]))
            winners.append(dict(mode=mode, **best))
            print(
                mode,
                sign,
                d,
                "key",
                best["id"],
                "home",
                best["home"],
                "train",
                best["train"],
                "held",
                best["held"],
                "keedy",
                best["keedy"],
            )
    save(out / "winners.tsv", winners)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
