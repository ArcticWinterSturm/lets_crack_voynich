"""Can neighbouring words force a particular spoke of the same inscription?"""

import argparse
from collections import Counter
import numpy as np
from writer_test import ROOT, Path, side, WHEEL, save
from seam import normalize, Reach, UNIT, corpus, bits, HOMES, ALL
from compare import strata, deal, DRAWS

CONTEXTS = ("left", "right", "both")
DESIGNS = [(h, c) for h in HOMES for c in CONTEXTS]


def ends_in_full_unit(p):
    items = [r for r in (3, 4) if (b := WHEEL.on_spoke(p)[r]) and b.signs[-1] == "aiin"]
    assert len(items) <= 1
    return side(p, items[0]) if items else None


def collect():
    readers = {h: Reach(h) for h in HOMES}
    tags = {p: ends_in_full_unit(p) for p in range(68)}
    rows = []
    for line in corpus("zl").values():
        for i, t in enumerate(line):
            end = UNIT.findall(t["word"])[-1:]
            if not t["clean"] or not end or end[0] not in ("aiin", "ain"):
                continue
            left = normalize(line[i - 1]["word"]) if i and t["space"] and line[i - 1]["clean"] else ""
            right = (
                normalize(line[i + 1]["word"])
                if i + 1 < len(line) and line[i + 1]["space"] and line[i + 1]["clean"]
                else ""
            )
            if not left and not right:
                continue
            w = normalize(t["word"])
            row = dict(
                page=t["page"],
                locus=t["locus"],
                position=t["position"],
                target=w,
                short=int(end[0] == "ain"),
                left=left or "-",
                right=right or "-",
            )
            for h, c in DESIGNS:
                reader = readers[h]
                origins = (reader.ends(left, False) if left else 0) if c != "right" else ALL
                nexts = (reader.origins(right, False)[0] if right else 0) if c != "left" else ALL
                mask = 0
                for p, j in reader.panel.contacts(w):
                    if tags[p] is None or not (origins >> reader.inv[0][j][p] & 1 and nexts >> j & 1):
                        continue
                    # A split inside the terminal unit cannot qualify.
                    assert any(
                        x >> p & 1 and y >> j & 1 and len(w) - cut >= 4
                        for cut in range(1, len(w))
                        for a, b in ((0, 0), (0, 1), (1, 0))
                        for x, y in [
                            (
                                reader.panel.reader.tail.get((w[cut:], b), 0),
                                reader.panel.reader.head.get((w[:cut], a), 0),
                            )
                        ]
                    )
                    mask |= 1 << tags[p]
                row[f"h{h+1}_{c}"] = mask
            rows.append(row)
    return rows


def study(rows, out):
    labels = np.array([r["short"] for r in rows], dtype=float)
    masks = np.array([[r[f"h{h+1}_{c}"] for h, c in DESIGNS] for r in rows])
    assert not np.any(
        (masks[:, 2] & ~masks[:, 0])
        | (masks[:, 2] & ~masks[:, 1])
        | (masks[:, 5] & ~masks[:, 3])
        | (masks[:, 5] & ~masks[:, 4])
    )
    # Each design admits a short form on the designated spoke only.
    # An unpaired item always gives the long form.
    allowed = masks != 0
    long = np.stack([masks & 5 != 0, masks & 3 != 0], axis=2)
    short = np.stack([masks & 2 != 0, masks & 4 != 0], axis=2)
    delta = short.astype(float) - long

    def score(y):
        ys = y @ allowed
        baseline = np.maximum(ys, allowed.sum(axis=0) - ys)
        hits = long.sum(axis=0) + (y @ delta.reshape(len(labels), -1)).reshape(*y.shape[:-1], len(DESIGNS), 2)
        return hits, baseline, hits.max(axis=-1) - baseline

    draws, live = deal(labels, strata(rows, False, False))
    hits, base, gain = score(labels)
    null = score(draws)[2].max(axis=1)
    rng = np.random.default_rng(1660)
    # Optimize each orientation exactly under the fixed counts. Long
    # is the reference for this favourable construction.
    result = []
    planted = []
    for k, (h, c) in enumerate(DESIGNS):
        by = Counter(masks[:, k])
        for o in range(2):
            fav = labels.copy()
            advantage = delta[:, k, o] + allowed[:, k]
            for group in live:
                count = int(labels[group].sum())
                order = np.argsort(advantage[group] + 0.25 * rng.random(len(group)))
                fav[group] = 0
                fav[np.array(group)[order[-count:]]] = 1
            planted.append(int(score(fav)[2].max()))
        result.append(
            dict(
                home=h + 1,
                context=c,
                supported=int(allowed[:, k].sum()),
                single_only=by[1],
                first_only=by[2],
                second_only=by[4],
                both_only=by[6],
                mixed_single=by[3] + by[5] + by[7],
                short_first=int(labels @ (masks[:, k] == 2)),
                short_second=int(labels @ (masks[:, k] == 4)),
                constant=int(base[k]),
                first=int(hits[k, 0]),
                second=int(hits[k, 1]),
                gain=int(gain[k]),
            )
        )
    observed = int(gain.max())
    print(
        "sites",
        len(rows),
        "best gain",
        observed,
        "null mean",
        round(null.mean(), 3),
        "p",
        (1 + sum(null >= observed)) / (DRAWS + 1),
    )
    print("best favourable deal", max(planted), "p", (1 + sum(null >= max(planted))) / (DRAWS + 1))
    save(out / "contacts.tsv", rows)
    save(out / "lengths.tsv", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    study(collect(), parser.parse_args().out)
