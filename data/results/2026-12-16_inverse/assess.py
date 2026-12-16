"""Score the separately written solver output. Never send labels or test words to the solver."""

from pathlib import Path
from collections import Counter, defaultdict
import json, sys
from export import layout, b


def edges(seq):
    return {tuple(sorted((a, c))) for a, c in zip(seq, seq[1:] + seq[:1])}


def decode(root, name):
    path = root / (name + ".full")
    lines = [line.split() for line in path.read_text().splitlines()]
    total, best, tied, perfect, left, order, phase, start = next(row[1:] for row in lines if row[0] == "B")
    survivors = [(s, int(p), int(t), int(m)) for code, s, p, t, m in [x for x in lines if x[0] == "S"]]
    assert len(survivors) == int(left)
    forced = set.intersection(*(edges(s) for s, p, t, m in survivors)) if survivors else set()
    cycles = {tuple(sorted(edges(s))) for s, p, t, m in survivors}
    directed = {s[s.index("0") :] + s[: s.index("0")] for s, p, t, m in survivors}
    kept = {(int(g), w) for code, g, w in [x for x in lines if x[0] == "K"]}
    summary = dict(
        name=name,
        train=total,
        bound=best,
        open=int(total) - int(best),
        ties=tied,
        perfect=perfect,
        left=left,
        cycles=len(cycles),
        directed=len(directed),
        forced_edges=len(forced),
        best_order=order,
        phase=phase,
        start=start,
    )
    inv = ["".join(line.split()) for line in (root / (name + ".in")).read_text().splitlines()[:55]]
    contacts = []
    for row in lines:
        if row[0] != "C":
            continue
        g = int(row[1])
        if not all((g + t) % 8 >= 4 for s, p, t, m in survivors):
            continue
        pairs = set()
        for pair in row[3:]:
            a, c = map(int, pair.split("/"))
            pairs.add((inv[a], inv[48 + c]))
        contacts.append(
            dict(
                name=name,
                phase=g,
                word=row[2],
                choices=len(pairs),
                pairs=",".join(a + "+" + c for a, c in sorted(pairs)),
            )
        )
    summary["forced_cases"] = sum(r["choices"] == 1 for r in contacts)
    summary["forced_pairs"] = len({r["pairs"] for r in contacts if r["choices"] == 1})
    return summary, kept, survivors, contacts, inv


def check_plant(root, name, s, survivors, contacts, inv, split):
    extra = json.loads((root / (name + ".truth")).read_text())
    truth = extra["truth"]
    p, order = truth["4"]
    key = "".join(str(inv[48:].index(w)) for w in order)
    assert any(
        seq == key and phase == p and t == 0 and m & (1 << (truth["1"][0] % 17))
        for seq, phase, t, m in survivors
    ), name
    assert int(s["open"]) == 0 and s["bound"] == s["train"]
    tape = {}
    for k in ("1", "4"):
        phase, arr = truth[k]
        tape[k] = [w for w in arr for _ in b.units(w)]
    latin = b.latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
    data = json.loads((root / (name + ".eval")).read_text())
    by = defaultdict(set)
    for i, (side, w) in enumerate(zip(split, data)):
        if side or i % 8 < 4:
            continue
        ray = 17 * (i % 4) + extra["key"][latin[i]]
        pair = "+".join(tape[k][((ray - truth[k][0]) % 68 * 2 + 1) * len(tape[k]) // 136] for k in ("1", "4"))
        by[i % 8, w].add(pair)
    for r in contacts:
        actual = by[r["phase"], r["word"]]
        assert actual and actual <= set(r["pairs"].split(",")), (name, r, actual)
        r["actual"] = ",".join(sorted(actual))
    assert contacts and all((int(g) + t) % 8 >= 4 for g, w in by for _, _, t, _ in survivors)
    assert len(contacts) == len(by)
    return dict(
        name=name, truth=key, shift=p, outer_residue=truth["1"][0] % 17, certified=s["forced_edges"] == 7
    )


def main(root, group):
    split, roles, _ = layout()
    items = b.read(root / ((group if group != "clean" else "plant") + "_inventory.tsv"))
    names = [r["name"] for r in items if r["panel"] == "0"]
    if group == "clean":
        names = [f"plant{i}" for i in range(8)]
    scores = []
    positions = []
    left = []
    contacts = []
    checks = []
    for name in names:
        s, kept, survivors, c, inv = decode(root, name)
        if name.startswith("plant"):
            checks.append(check_plant(root, name, s, survivors, c, inv, split))
        data = json.loads((root / (name + ".eval")).read_text())
        assert len(data) == len(split)
        for panel in (0, 1):
            counts = Counter()
            for i, (z, w, r) in enumerate(zip(split, data, roles)):
                if z != panel:
                    continue
                counts[r, "total"] += 1
                counts[r, "kept"] += int((i % 8, w) in kept)
            for role in sorted(set(roles)):
                positions.append(
                    dict(
                        name=name,
                        panel=panel,
                        position=role,
                        tokens=counts[role, "total"],
                        retained=counts[role, "kept"],
                    )
                )
            n = sum(counts[r, "total"] for r in set(roles))
            k = sum(counts[r, "kept"] for r in set(roles))
            if panel == 0:
                assert (n, k) == (int(s["train"]), int(s["bound"]))
            else:
                s.update(test=n, retained=k)
        left.extend(
            dict(name=name, order=seq, phase=p, start=t, outer_phases=m) for seq, p, t, m in survivors
        )
        contacts.extend(c)
        scores.append(s)
        print(
            name,
            s["bound"],
            s["retained"],
            s["perfect"],
            s["left"],
            s["forced_edges"],
            s["forced_cases"],
            s["forced_pairs"],
        )
    if checks:
        n = sum(r["certified"] for r in checks)
        print("Exact ring 4 cycles", n, "of 8. All true settings and contacts retained.")
        if n >= 6:
            (root / "passed").write_text("pass\n")
        b.write(root / "truth.tsv", checks)
    if group == "clean":
        return
    for label, rows in [
        ("scores", scores),
        ("roles", positions),
        ("survivors", left),
        ("contacts", contacts),
    ]:
        if rows:
            b.write(root / f"{group}_{label}.tsv", rows)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
