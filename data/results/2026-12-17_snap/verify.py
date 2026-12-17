"""Known destinations, explicit forward replay and a trace of manuscript rescues."""

from snap import (
    ROOT,
    Path,
    argparse,
    VM,
    HOMES,
    FAMILIES,
    contacts,
    combined,
    corpus,
    samples,
    save,
    rule_flags,
    Batch,
    Counter,
    N,
    feasible,
    move,
    bits,
    FLAGS,
)
import random, csv


def simulate(rng, h, target, flags, n):
    s = rng.randrange(N)
    rows = []
    for i in range(n):
        seq = []
        for _ in range(3):
            while True:
                p = rng.randrange(N)
                j = (s + p - h) % N
                candidates = combined(rng.choice((3, 4)), j, p)
                if candidates:
                    seq.append(max(candidates, key=lambda x: (len(x), x)))
                    s = target if (flags >> p) & 1 else j
                    break
        rows.append(("sim", i % 5, str(i), tuple(seq)))
    return rows


def direct(seq, h, flags, kind, d):
    possible = set(range(N))
    for w in seq:
        after = set()
        for p, j in contacts(w):
            if any(VM[h][0][s][p] == j for s in possible):
                if flags is None or not flags >> p & 1:
                    after.add(j)
                if flags is None or flags >> p & 1:
                    after.add(d if kind == "snap" else (j + d) % N)
        possible = after
    return bool(possible)


def run(out):
    flags = rule_flags("0")
    rng = random.Random(573)
    checks = []
    for h in HOMES:
        for d in range(N):
            b = Batch(simulate(rng, h, d, flags, 180))
            b.prepare(flags)
            s = b.boards()
            assert s["snap", h][d].bit_count() == len(b.rows)
            ties = sum(x.bit_count() == len(b.rows) for home in HOMES for x in s["snap", home])
            bestturn = max(x.bit_count() for home in HOMES for x in s["turn", home])
            checks.append(dict(home=h + 1, target=d + 1, ties=ties, best_turn=bestturn))
    print(
        "known targets",
        len(checks),
        "unique",
        sum(r["ties"] == 1 for r in checks),
        "turn also perfect",
        sum(r["best_turn"] == 180 for r in checks),
    )
    save(out / "plants.tsv", checks)
    b = Batch(samples(corpus("zl")))
    n = 0
    for g in ("0", "numbered", "optional", "7"):
        flags = rule_flags(g)
        b.prepare(flags)
        s = b.boards()
        for kind in FAMILIES:
            h, d = b.select(s, kind)
            for i, (*_, seq) in enumerate(b.rows):
                if i % 29 == 0:
                    assert direct(seq[:2], h, flags, kind, d) == bool(s[kind, h][d] >> i & 1)
                    assert direct(seq, h, flags, kind, d) == feasible(seq, h, flags, kind, d)
                    n += 2
            if g != "0":
                continue
            base = s["turn", h][0]
            current = s[kind, h][d]
            changed = []
            for i in bits((base ^ current) & b.held):
                _, _, loc, t = b.rows[i]
                gain = (current >> i) & 1
                hit = []
                for p, j in contacts(t[0]):
                    for r, k in contacts(t[1]):
                        a = VM[h][1][k][r]
                        if gain and move(j, p, flags, kind, d) >> a & 1 or (not gain and a == j):
                            hit.append((p + 1, j + 1, a + 1, r + 1, k + 1))
                assert hit
                p, j, a, r, k = min(hit)
                changed.append(
                    dict(
                        location=loc,
                        left=t[0],
                        right=t[1],
                        gain=gain,
                        alternatives=len(hit),
                        first_spoke=p,
                        landing=j,
                        retained=a,
                        next_spoke=r,
                        next_landing=k,
                    )
                )
            save(out / (kind + "_changes.tsv"), changed)
            print(
                kind,
                "q rescues",
                Counter(r["right"] for r in changed if r["gain"] and r["right"].startswith("q")).most_common(8),
            )
            print(
                kind,
                "q paths",
                Counter(
                    (r["next_spoke"], r["next_landing"]) for r in changed if r["gain"] and r["right"].startswith("q")
                ).most_common(8),
            )
    print("direct decisions", n)
    with (out / "winners.tsv").open() as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["sample"] == "zl" and r["group"].isdigit()]
    for kind in FAMILIES:
        groups = [r for r in rows if r["rule"] == kind]
        for k in ("held", "triples"):
            print(
                kind, k, "translated groups at least original", sum(int(r[k]) >= int(groups[0][k]) for r in groups[1:])
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
