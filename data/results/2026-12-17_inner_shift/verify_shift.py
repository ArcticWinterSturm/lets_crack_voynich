"""Audit rejected keys and the number of materially distinct surviving decisions."""

from collections import Counter
import diameters as dp
from shifted_text import check
from inner_shift import ROOT, OLD, read, options, assignments, collision, Path, argparse, segment, LETTERS
from inner_scores import weights


def witness(key, left, right, h):
    # Work in units of displacement from 53. Move once or stay at 53,
    # spell either side of the collision and force the next qo.
    def branch(z, parts):
        msg = [] if not z else [(h + z) % 17]
        for w in parts:
            k = key.index(w)
            z = (z + k - h) % 17
            if not z:
                return None
            msg.append(k)
        msg.append((h - z) % 17)
        return tuple(msg)

    def replay(msg):
        z = 0
        units = []
        for k in msg:
            z = (z + k - h) % 17
            units.append(key[k] if z else "qo")
        assert z == 0 and units[-1] == "qo"
        return "".join(units)

    valid = 0
    for z in range(17):
        a, b = branch(z, left), branch(z, right)
        if a and b:
            assert a != b and replay(a) == replay(b)
            valid += 1
    assert valid >= 14
    return valid


def family(key):
    # Put two distinct unit labels at residues 0 and 1, removing
    # translation and scaling without changing the zero tests.
    x = [key.index(w) for w in sorted(key)]
    scale = pow(x[1] - x[0], -1, 17)
    return tuple((v - x[0]) * scale % 17 for v in x)


def run(out):
    stats = Counter()
    counts = Counter()
    for sign in (1, -1):
        for d in range(34):
            for h in (18, 31):
                for key in assignments(options(h, d, sign)):
                    c = collision(tuple(sorted(key)) + ("qo",))
                    stats[c] += 1
                    if c != "-":
                        a, b = c.split(" = ")
                        for start in range(17):
                            counts[witness(key, a.split(), b.split(), start)] += 1
    print("static", stats, "working fork positions by key and home", counts)
    rows = read(out, "shift_keys.tsv")
    scores = read(out, "shift_scores.tsv")
    dp.panel = weights(OLD)
    names, values = dp.panel
    families = set()
    decisions = set()
    vectors = set()
    for i, r in enumerate(rows, 1):
        key = tuple(r["units"].split())
        families.add(family(key))
        s = int(r["parity"] == "even")
        contacts = options((18, 31)[s], int(r["shift"]), int(r["sign"]))
        parsed = []
        for name in names:
            try:
                parsed.append(segment(key + ("qo",), name))
            except ValueError:
                pass
        good, v = dp.vectors(key, s)
        for j, g in enumerate(good):
            h = 2 * j + s
            assert (check(key, parsed, h, contacts) == g).all()
            row = next(t for t in scores if int(t["id"]) == i and int(t["home"]) == h + 1)
            assert v[g].sum(axis=0).tolist() == [int(row[x]) for x in ("train", "held")]
        decisions.add(frozenset(v.tobytes() for v in good))
        vectors.update(v.tobytes() for v in good)
    print(
        "families",
        len(families),
        "sets of 17 vectors",
        len(decisions),
        "distinct vectors",
        len(vectors),
        "out of",
        len(rows) * 17,
    )
    print("spellings considered", len(parsed), "out of", len(names))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
