"""Refit home and action in 999 matched predecessor deals."""

from snap import ROOT, Path, argparse, np, Batch, corpus, samples, save, rule_flags, FAMILIES, Counter


def run(out):
    panel = Batch(samples(corpus("zl")))
    panel.prepare(rule_flags("0"))
    rng = np.random.default_rng(573)
    data = []
    for draw in range(1000):
        ix = np.arange(len(panel.rows))
        if draw:
            for ids in panel.by.values():
                if len(ids) > 1:
                    ix[ids] = rng.permutation(ids)
        scores = panel.boards(ix)
        row = dict(draw=draw)
        for kind in FAMILIES:
            h, d = panel.select(scores, kind)
            ok = scores[kind, h][d]
            old = scores["turn", h][0]
            for k, v in (
                ("home", h + 1),
                ("parameter", d + int(kind == "snap")),
                ("train", (ok & panel.train).bit_count()),
                ("held", (ok & panel.held).bit_count()),
                ("base", (old & panel.held).bit_count()),
            ):
                row[kind + "_" + k] = v
            for suffix, mask in (("gain", panel.held), ("q", panel.held & panel.q)):
                row[kind + "_" + suffix] = (ok & mask).bit_count() - (old & mask).bit_count()
        row["difference"] = row["snap_gain"] - row["turn_gain"]
        row["q_difference"] = row["snap_q"] - row["turn_q"]
        data.append(row)
    save(out / "deals.tsv", data)
    real, *null = data
    print(real)
    for k in ("snap_held", "turn_held", "snap_gain", "turn_gain", "difference", "snap_q", "turn_q", "q_difference"):
        a = [r[k] for r in null]
        print(k, real[k], "median", np.median(a), "at least real", sum(v >= real[k] for v in a))
    for k in FAMILIES:
        print(k, Counter((r[k + "_home"], r[k + "_parameter"]) for r in null).most_common(6))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
