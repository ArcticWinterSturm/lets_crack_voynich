"""Preserve original units when testing variants of a two-spoke aiin along complete strips."""

import argparse
from collections import defaultdict
from functools import lru_cache
import numpy as np
from writer_test import ROOT, Path, side, WHEEL, save, steps
from seam import normalize, UNIT, corpus, HOMES, ALL
from stream import strips
from compare import strata, deal, DRAWS

LENGTHS = ("aiin", "ain")
MODES = ("plain", "short1", "short2", "free", "all")


@lru_cache(None)
def parts(r, j):
    hit = WHEEL.on_spoke(j)[r]
    if hit is None:
        return ()
    result = set()
    units = hit.signs
    for i in range(len(units)):
        for end in range(i + 1, len(units) + 1):
            piece = tuple(units[i:end])
            if "v" in piece or not "".join(piece).isalpha():
                continue
            assert "ain" not in piece
            result.add((piece, 0))
            for k in range(1, len(piece) - 1):
                if piece[k] == "o":
                    result.add((piece[:k] + piece[k + 1 :], 1))
    return sorted(result)


def norm(seq):
    return tuple("aiin" if w == "ain" else w for w in seq)


def contact_index(wanted):
    groups = defaultdict(set)
    for p in range(68):
        for j in range(68):
            for r in (3, 4):
                for a, da in parts(1, j):
                    for b, db in parts(r, p):
                        if da + db > 1 or a + b not in wanted:
                            continue
                        tags = tuple((k, 0 if k < len(a) else side(p, r)) for k, w in enumerate(a + b) if w == "aiin")
                        groups[a + b].add((j, p, tags))
    return groups


def material():
    data = strips(corpus("zl"))
    texts = []
    meta = {}
    wanted = set()
    limit = max(len(w) for i in range(68) for w, _ in parts(1, i)) + max(
        len(w) for i in range(68) for r in (3, 4) for w, _ in parts(r, i)
    )
    for n, seq in enumerate(data):
        text = []
        for t in seq:
            for k, w in enumerate(UNIT.findall(t["word"])):
                if w in LENGTHS:
                    meta[n, len(text)] = dict(
                        strip=n + 1,
                        locus=t["locus"],
                        position=t["position"],
                        unit=k + 1,
                        page=t["page"],
                        target=normalize(t["word"]),
                        short=int(w == "ain"),
                    )
                text.append(w)
        texts.append(tuple(text))
        x = norm(text)
        for i in range(len(text)):
            wanted.update(x[i : i + d] for d in range(2, min(limit, len(x) - i) + 1))
    index = contact_index(wanted)
    lengths = sorted(set(map(len, index)))
    segments = []
    for text in texts:
        x = norm(text)
        segments.append(
            [
                [(i + d, index[x[i : i + d]]) for d in lengths if i + d <= len(x) and x[i : i + d] in index]
                for i in range(len(x))
            ]
        )
    return texts, meta, segments


def paths(text, segments, prev):
    # Store separate reachability masks for each rule. For one masked
    # position, prefix and suffix use free choices with the spelling fixed.
    f = [[ALL] + [0] * len(text) for _ in MODES]
    back = [0] * len(text) + [ALL]
    for i, options in enumerate(segments):
        for end, links in options:
            for j, p, tags in links:
                origin = 1 << prev[j][p]
                dest = 1 << j
                if f[4][i] & origin:
                    f[4][end] |= dest
                    for k in range(4):
                        if f[k][i] & origin and all(
                            (k == 3 and t != 0) or (text[i + a] == "ain") == bool(t and k == t) for a, t in tags
                        ):
                            f[k][end] |= dest
    hits = [int(bool(x[-1])) for x in f]
    assert hits[4] >= hits[3] >= max(hits[:3])
    if not hits[3]:
        return hits, {}
    possible = defaultdict(int)
    for i in reversed(range(len(text))):
        for end, links in segments[i]:
            for j, p, tags in links:
                if not back[end] >> j & 1:
                    continue
                origin = 1 << prev[j][p]
                fail = [a for a, t in tags if not t and text[i + a] == "ain"]
                if not fail:
                    back[i] |= origin
                if origin & f[3][i]:
                    for a, t in tags:
                        if not fail or fail == [a]:
                            possible[i + a] |= 1 << t
    assert back[0]
    assert set(possible) == {i for i, w in enumerate(text) if w in LENGTHS}
    return hits, dict(possible)


def run(out):
    texts, meta, segments = material()
    panel = []
    counts = []
    site_masks = defaultdict(dict)
    for h in HOMES:
        prev = steps(h, 0)[1]
        totals = np.zeros(len(MODES), dtype=int)
        checks = 0
        for n, (text, options) in enumerate(zip(texts, segments)):
            hits, possible = paths(text, options, prev)
            panel.append(dict(strip=n + 1, home=h + 1, **dict(zip(MODES, hits))))
            totals += hits
            for i, mask in possible.items():
                site_masks[n, i][h] = mask
                if checks % 17 == 0:
                    for alt in LENGTHS:
                        changed = text[:i] + (alt,) + text[i + 1 :]
                        assert paths(changed, options, prev)[0][3] == int(bool(mask & (7 if alt == "aiin" else 6)))
                checks += 1
        counts.append(dict(home=h + 1, n=len(texts), **dict(zip(MODES, totals))))
        print("home", h + 1, "sites", checks, "direct length checks", 2 * ((checks + 16) // 17))
    rows = [dict(**meta[k], h19=m.get(18, 0), h32=m.get(31, 0)) for k, m in sorted(site_masks.items())]
    labels = np.array([r["short"] for r in rows], dtype=float)
    masks = np.array([[r["h19"], r["h32"]] for r in rows])
    draws, live = deal(labels, strata(rows, False, False))
    signs = (masks == 2).astype(int) - (masks == 4).astype(int)

    def statistic(y):
        return abs((y - 0.5) @ signs).max(axis=-1)

    actual = statistic(labels)
    null = statistic(draws)
    print("best excess over half", actual, "p", (1 + sum(null >= actual)) / (1 + DRAWS))
    for k, h in enumerate(HOMES):
        current = signs[:, k]
        mixed = [g for g in live if len(set(current[g])) > 1]
        for tag in range(1, 8):
            sel = masks[:, k] == tag
            counts[k][f"mask{tag}"] = int(sel.sum())
            counts[k][f"short_mask{tag}"] = int(labels[sel].sum())
        counts[k]["forced_in_mixed_groups"] = sum(int((current[g] != 0).sum()) for g in mixed)
        counts[k]["informative_groups"] = len(mixed)
    save(out / "strips.tsv", panel)
    save(out / "sites.tsv", rows)
    save(out / "transfer.tsv", counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
