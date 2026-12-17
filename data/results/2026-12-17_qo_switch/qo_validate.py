"""Independent direct mask scans and VM2 replay of selected and one-sided settings."""

from qo_masks import (
    ROOT,
    OLD,
    LETTERS,
    POPCOUNT,
    COLUMNS,
    BUDGET,
    scorer,
    paths,
    read,
    save,
    segment,
    weights,
    HOMES,
    argparse,
    Path,
    np,
)
from inner_keys import inner, steps, START


def independent():
    scan = scorer()
    settings = paths()
    for j in range(6):
        label, off, seq, values = settings[j]
        p = np.random.default_rng(j).permutation(17).astype(np.uint8) if j % 2 else np.arange(17, dtype=np.uint8)
        h = HOMES[(j * 5 + 9) % 17]
        result = np.zeros((4, 10), dtype=np.int32)
        scan(len(values), h % 17, off, seq, values, p, POPCOUNT, result)
        stop = []
        last = []
        for a, b in zip(off, off[1:]):
            r = START
            blocked = 0
            for symbol in seq[a:b]:
                k = int(p[symbol])
                r = (r + k - h) % 68
                if (r - START) % 17 == 0:
                    blocked |= 1 << k
            stop.append(blocked)
            last.append(1 << ((START - r + h) % 17))
        demand = np.asarray(stop, dtype=np.int32)
        need = np.asarray(last, dtype=np.int32)
        direct = []
        for start in range(0, 1 << 17, 2048):
            masks = np.arange(start, start + 2048, dtype=np.int32)[:, None]
            ok = ((masks & demand) == demand) & ((masks & need) == 0)
            direct.append(ok.astype(np.float64) @ values[:, 0].astype(np.float64))
        scores = np.concatenate(direct)
        for k, budget in enumerate(BUDGET):
            candidate = np.where(POPCOUNT <= budget, scores, -1)
            best = np.flatnonzero(candidate == candidate.max())
            win = int(best[POPCOUNT[best].argmin()])
            assert result[k, 0] == win and result[k, 2] == scores[win]
    print("full independent mask scans", 6)


def apply(h, key, path, mask, side):
    s = START
    moves = steps(h, 0)[0]
    plain = []
    for unit in path:
        k = (START - s + h) % 17 if unit == "qo" else key.index(unit)
        p, ring = inner(h)[k][key[k]][0]
        j = moves[s][p]
        direct = j == 52 and side != "opposite"
        opposite = j == 18 and side != "direct"
        if not (mask & (1 << k)) and (direct or opposite):
            if opposite:
                p = (p + 34) % 68
            j = moves[s][p]
            assert j == 52
            out = "qo"
        else:
            out = key[k]
        if out != unit:
            return None
        plain.append(LETTERS[k])
        s = j
    assert s == START
    return "".join(plain)


def evaluate(out):
    rows = read(out, "switch_summary.tsv")
    keys = {
        int(r["id"]): r["units"].split() for r in read(OLD, "keys.tsv") if r["single"] == "1" and r["collision"] == "-"
    }
    names, values = weights(OLD)
    values[:, 6] = values[:, 1] * (values[:, 5] == 0)
    values[:, 7] = values[:, 1] * (values[:, 0] == 0)
    print("held total, other, unseen", values[:, [1, 6, 7]].sum(axis=0))
    ledger = []
    records = []
    for idx, key in keys.items():
        local = []
        for text, v in zip(names, values):
            try:
                units = segment(key + ["qo"], text)
            except ValueError:
                continue
            local.append((text, units, v))
        for h in HOMES:
            tests = [("direct", 0), ("opposite", 0)]
            subset = [r for r in rows if int(r["id"]) == idx and int(r["home"]) == h + 1]
            tests.extend(("both", mask) for mask in sorted({int(r["off"]) for r in subset}))
            for side, mask in tests:
                total = np.zeros(8, dtype=np.int32)
                for text, units, v in local:
                    msg = apply(h, key, units, mask, side)
                    if msg is not None:
                        total += v
                    if side == "both":
                        ledger.append(dict(id=idx, home=h + 1, off=mask, interval=text, input=msg or "-"))
                if side == "both":
                    for r in subset:
                        if int(r["off"]) == mask:
                            assert total.tolist() == [int(r[c]) for c in COLUMNS]
                else:
                    records.append(dict(id=idx, home=h + 1, side=side, **dict(zip(COLUMNS, total.tolist()))))
    save(out / "replayed.tsv", ledger)
    save(out / "sides.tsv", records)
    for side in ("direct", "opposite"):
        for family in ("original", "odd"):
            sub = [r for r in records if r["side"] == side and (family == "odd" or r["home"] == 19)]
            best = max(sub, key=lambda r: r["train"])
            print(side, family, "key/home", best["id"], best["home"], "held", best["held"], "all", best["all"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--scan-only", action="store_true")
    args = p.parse_args()
    independent()
    if not args.scan_only:
        evaluate(args.out)
