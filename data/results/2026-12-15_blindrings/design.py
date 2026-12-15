"""Export inventories, make Latin controls and launch a standalone estimator."""

from collections import Counter, defaultdict
from pathlib import Path
import csv, hashlib, json, random, subprocess, sys
from box.sources import wheel, CANON
from box.plaintext import latin17
from canon_alphabet import GLYPHS

K = (1, 3, 4)
BENCH = ("cth", "ckh", "cph", "cfh")


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write(path, rows):
    with path.open("w") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def units(text):
    u = CANON.units(text)
    assert all(len(t) == len(t[0]) == 1 for t in u)
    return tuple(t[0][0] for t in u)


def inventory():
    rings = wheel.rings()
    return {k: sorted(x.text for x in rings[k] if x.kind == "word") for k in K}


def false_inventory(data, words, seed):
    rng = random.Random(seed)
    pools = defaultdict(list)
    for w in sorted(set(words) - set(sum(data.values(), []))):
        u = units(w)
        if "".join(u) == w:
            pools[len(u)].append(w)
    for p in pools.values():
        rng.shuffle(p)
    pairs = {}
    for k in K:
        for w in data[k]:
            if (k, w) not in pairs:
                pairs[k, w] = pools[len(units(w))].pop()
    return {k: sorted(pairs[k, w] for w in data[k]) for k in K}, pairs


def inputs(root, group):
    data = inventory()
    source = Path("results/2026-12-15_g9control/eva.tsv")
    rows = [
        r
        for r in read(source)
        if r["page"] not in ("f57v", "f66r") and "qokeeody qokeody qokeody qokar" not in r["real"]
    ]
    split = [int(r["odd"]) for r in rows for _ in r["real"].split()]

    def panel(ws):
        assert len(ws) == len(split)
        return [[w for w, j in zip(ws, split) if j == i] for i in (0, 1)]

    if group == "plant":
        latin = latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
        assert len(latin) >= len(split)
        for rep in range(8):
            rng = random.Random(533100 + rep)
            key = list(range(17))
            rng.shuffle(key)
            truth = {}
            for k in K:
                a = data[k].copy()
                rng.shuffle(a)
                truth[k] = (rng.randrange(68), a)
            words = []
            # Independent generation by intersecting the permanent tape of units.
            tracks = {}
            for k, (phase, order) in truth.items():
                tracks[k] = [(w, j) for w in map(units, order) for j in range(len(w))]
            for i, c in enumerate(latin[: len(split)]):
                pos = key[c] + 17 * (i % 4)
                token = ""
                for k in (1, 3 + i // 4 % 2):
                    a = tracks[k]
                    w, j = a[int(((pos - truth[k][0]) % 68 + 0.5) * len(a) / 68)]
                    token += "".join(w[: j + 1] if k == 1 else w[j:])
                words.append(token)
            yield f"plant{rep}", data, panel(words), dict(truth=truth, key=key)
        return
    real = [w for r in rows for w in r["real"].split()]
    yield "real", data, panel(real), {}
    for name in rows[0]:
        if name.startswith(("b0_", "b5_")):
            yield name, data, panel([w for r in rows for w in r[name].split()]), {}
    for rep in range(8):
        rng = random.Random(533200 + rep)
        shuffled = []
        for w in real:
            a = GLYPHS.findall(w)
            assert "".join(a) == w
            rng.shuffle(a)
            shuffled.append("".join(a))
        yield f"shuffle{rep}", data, panel(shuffled), {}
        fake, mapping = false_inventory(data, panel(real)[0], 533300 + rep)
        yield (
            f"false{rep}",
            fake,
            panel(real),
            dict(pairs=[[k, w, z] for (k, w), z in sorted(mapping.items())]),
        )


def main(root, group):
    manifest = []
    fitted = []
    inventory_rows = []
    for name, data, (train, test), extra in inputs(root, group):
        text = []
        keys = []
        for k in K:
            text.append(str(len(data[k])))
            for w in data[k]:
                u = units(w)
                assert "".join(u) == w
                text.append(" ".join([str(len(u)), *u]))
                inventory_rows.append(dict(name=name, ring=k, id=len(keys), text=w, units=".".join(u)))
                keys.append(w)
        text.extend(f"{w} {n}" for w, n in sorted(Counter(train).items()))
        payload = ("\n".join(text) + "\n").encode()
        (root / (name + ".in")).write_bytes(payload)
        raw = subprocess.check_output([root / "fit"], input=payload, cwd=root, timeout=60)
        (root / (name + ".out")).write_bytes(raw)
        lines = raw.decode().splitlines()
        peaks = list(map(float, lines[0].split()))
        assert abs(peaks[0] - max(peaks[1:])) < 1e-7
        order = {}
        for k, line in zip(K, lines[1:]):
            phase, *ids = map(int, line.split())
            start = sum(len(data[m]) for m in K if m < k)
            assert sorted(ids) == list(range(start, start + len(data[k])))
            order[k] = (phase, [keys[i] for i in ids])
            for rank, i in enumerate(ids):
                fitted.append(dict(name=name, ring=k, phase=phase, rank=rank, id=i, text=keys[i]))
        (root / (name + ".json")).write_text(
            json.dumps(dict(order=order, train=Counter(train), test=Counter(test), **extra))
        )
        for fold, words in [("train", train), ("test", test)]:
            manifest.append(
                dict(
                    name=name,
                    fold=fold,
                    tokens=len(words),
                    types=len(set(words)),
                    input_sha=hashlib.sha256(payload).hexdigest(),
                    output_sha=hashlib.sha256(raw).hexdigest(),
                    peak=peaks[0],
                    starts=",".join(map(str, peaks[1:])),
                    bench_words=sum(any(b in w for b in BENCH) for w in words),
                    **{b: sum(w.count(b) for w in words) for b in BENCH},
                )
            )
        print(name, len(train), len(test), round(peaks[0], 3), flush=True)
    for label, rows in [("manifest", manifest), ("layouts", fitted), ("inventory", inventory_rows)]:
        write(root / f"{group}_{label}.tsv", rows)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), sys.argv[2])
