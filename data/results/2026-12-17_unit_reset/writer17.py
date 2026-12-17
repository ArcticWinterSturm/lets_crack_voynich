"""One-unit shared-turn writers, both segmented and joined."""

from collections import deque
from itertools import combinations, islice
from alphabet import ROOT, Path, LETTERS, ALL, INVENTORY, under, options, match, restrict, steps, save, argparse
from dial import read
from box import sources
from box.plaintext import latin17


def collision(alphabet):
    todo = deque()
    for x, y in combinations(alphabet, 2):
        if x.startswith(y):
            todo.append(((x,), (y,), x[len(y) :]))
        elif y.startswith(x):
            todo.append(((y,), (x,), y[len(x) :]))
    seen = set()
    while todo:
        a, b, tail = todo.popleft()
        if not tail:
            assert a != b and "".join(a) == "".join(b)
            return " ".join(a) + " = " + " ".join(b)
        if tail in seen:
            continue
        seen.add(tail)
        for w in alphabet:
            if tail.startswith(w):
                todo.append((a, b + (w,), tail[len(w) :]))
            elif w.startswith(tail):
                todo.append((b + (w,), a, w[len(tail) :]))
    return "-"


def key(alphabet, h):
    table = {}
    for s in sorted(ALL):
        row = restrict(options((s - h) % 68), set(alphabet))
        assignment = match(row, ALL)
        assert assignment is not None
        table[s] = {}
        for k, c in enumerate(LETTERS):
            p, j, w = assignment[k]
            assert p % 17 == k and steps(h, 0)[0][s][p] == j
            ring = next(r for r in (1, 3, 4) if under(j if r == 1 else p, r) == w)
            table[s][c] = (w, j, p, ring)
        assert {w for w, *_ in table[s].values()} == set(alphabet)
    return table


def inverse(table):
    return {s: {w: (c, j) for c, (w, j, _, _) in row.items()} for s, row in table.items()}


def encode(table, s, msg):
    words = []
    for c in msg:
        w, s, _, _ = table[s][c]
        words.append(w)
    return words


def decode(inv, s, words):
    message = []
    for w in words:
        c, s = inv[s][w]
        message.append(c)
    return "".join(message)


def segment(alphabet, text):
    cuts = [None] * (len(text) + 1)
    cuts[0] = (0, "")
    for i in range(len(text)):
        if cuts[i] is None:
            continue
        for w in alphabet:
            if text.startswith(w, i):
                assert cuts[i + len(w)] is None
                cuts[i + len(w)] = i, w
    if cuts[-1] is None:
        raise ValueError("Text outside this alphabet")
    words = []
    end = len(text)
    while end:
        end, w = cuts[end]
        words.append(w)
    return words[::-1]


def plant(n):
    model = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    return "".join(islice((LETTERS[k] for seq in model for w in seq for k in latin17.fold(w)), n))


def run(out):
    pool = [r for r in read(out, "alphabets.tsv") if int(r["id"]) and int(r["possible"]) == 68]
    pool.sort(key=lambda r: (-int(r["coverage"]), r["alphabet"]))
    for r in pool:
        r["collision"] = collision(r["alphabet"].split())
    save(
        out / "spellings.tsv",
        [
            dict(id=r["id"], coverage=r["coverage"], q=r["q"], collision=r["collision"], alphabet=r["alphabet"])
            for r in pool
        ],
    )
    print("universal", len(pool), "unambiguous", sum(r["collision"] == "-" for r in pool))
    pool = [r for r in pool if r["q"] == "1"]
    print("with q", len(pool), "unambiguous", sum(r["collision"] == "-" for r in pool))
    reset = [
        w
        for w in INVENTORY
        if sum(under(i, r) == w for i in ALL for r in (1, 3, 4)) == 1 and any(under(i, 1) == w for i in ALL)
    ]
    print("unique outer-only contacts", reset)
    plain = plant(1200)
    records = []
    for r in [pool[0], next(r for r in pool if r["collision"] == "-")]:
        alphabet = r["alphabet"].split()
        print("id", r["id"], "coverage", r["coverage"], "collision", r["collision"], r["alphabet"])
        for h in (18, 31):
            table = key(alphabet, h)
            inv = inverse(table)
            assert all(inv[s]["q"][1] == 52 for s in ALL)
            for s, row in table.items():
                for c, (w, j, p, ring) in row.items():
                    records.append(
                        dict(
                            id=r["id"], home=h + 1, state=s + 1, input=c, spoke=p + 1, ring=ring, written=w, after=j + 1
                        )
                    )
            for s in sorted(ALL):
                words = encode(table, s, plain)
                if r["collision"] == "-":
                    assert segment(alphabet, "".join(words)) == words
                assert decode(inv, s, words) == plain
            words = encode(table, 0, plain)
            if "q" not in words:
                print("no q in plant, use a forced prefix")
                plain_test = inv[0]["q"][0] + plain
                words = encode(table, 0, plain_test)
            else:
                plain_test = plain
            index = words.index("q")
            msgs = [decode(inv, s, words) for s in sorted(ALL)]
            assert all(m[index + 1 :] == plain_test[index + 1 :] for m in msgs)
            print(
                "home",
                h + 1,
                "q count",
                words.count("q"),
                "first",
                index + 1,
                "readings through q",
                len({m[: index + 1] for m in msgs}),
                "same suffix",
                len(plain_test) - index - 1,
            )
            if r["collision"] == "-" and h == 31:
                save(
                    out / "reset.tsv",
                    [
                        dict(start=s + 1, through_q=w[: index + 1], next_24=w[index + 1 : index + 25])
                        for s, w in enumerate(msgs)
                    ],
                )
                save(out / "trace.tsv", [dict(input=c, unit=w) for c, w in zip(plain_test, words)])
    save(out / "keys.tsv", records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
