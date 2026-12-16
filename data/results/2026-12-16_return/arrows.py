"""Write with two marked spokes. Decoding assumes known boundaries between strokes."""

import argparse
from itertools import islice
from pathlib import Path
from functools import lru_cache
from box.plaintext import latin17
from dial import discs, sources, save, read

WHEEL = discs("unit").standing(0)
LETTERS = latin17.LETTERS17


@lru_cache(None)
def label(i, r):
    hit = WHEEL.on_spoke(i % 68).get(r)
    word = "".join(hit.signs) if hit else ""
    return word if word.isalpha() else ""


def turn(s, k):
    for p in range(k, 68, 17):
        j = (s + p - 31) % 68
        outer = label(j, 1)
        if not (outer and (label(p, 3) or label(p, 4))):
            continue
        arrow = {8: -1, 10: 1}.get(p + 1)
        switch = bool(arrow and label(j + arrow, 1) == outer)
        r = 3 if switch or not label(p, 4) else 4
        assert label(p, r)
        return p, j, outer + label(p, r), r, switch
    raise ValueError(f"No contact from {s+1} for {LETTERS[k]}")


def encode(plain):
    s = 0
    for i, c in enumerate(plain):
        p, j, w, r, sw = turn(s, LETTERS.index(c))
        yield dict(step=i + 1, letter=c, state=s + 1, selected=p + 1, after=j + 1, word=w, ring=r, arrow=int(sw))
        s = j


def decode(words):
    s = 0
    plain = []
    for word in words:
        candidates = []
        for k, c in enumerate(LETTERS):
            _, j, w, _, _ = turn(s, k)
            if w == word:
                candidates.append((c, j))
        if len(candidates) != 1:
            raise ValueError(f"Expected one reading for {word} from {s+1}")
        c, s = candidates[0]
        plain.append(c)
    return "".join(plain)


def test(root):
    from simple import ACTIVE, solve

    optimum, _ = solve()
    assert optimum[:3] == (18, "1234", 4)
    keys = []
    outgoing = {}
    for s in sorted(ACTIVE):
        outgoing[s] = {}
        for k, c in enumerate(LETTERS):
            p, j, w, r, sw = turn(s, k)
            assert j in ACTIVE and w not in outgoing[s] and (p, j) == optimum[4][s][k][:2]
            outgoing[s][w] = j
            keys.append(dict(state=s + 1, letter=c, selected=p + 1, after=j + 1, word=w, ring=r, arrow=int(sw)))
    assert len(keys) == 850 and sum(t["arrow"] for t in keys) == 18
    save(root / "arrows_key.tsv", keys)
    model = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    plain = "".join(islice((LETTERS[k] for seq in model for w in seq for k in latin17.fold(w)), 1200))
    trace = list(encode(plain))
    assert len(plain) == 1200 and decode([t["word"] for t in trace]) == plain
    save(root / "arrows_trace.tsv", trace)
    starts = {}
    for row in outgoing.values():
        for w, j in row.items():
            starts.setdefault(w, set()).add(j)

    def joined(text):
        pool = [set() for _ in range(len(text) + 1)]
        for w, positions in starts.items():
            if text.startswith(w):
                pool[len(w)].update(positions)
        for i in range(1, len(text)):
            for s in pool[i]:
                for w, j in outgoing[s].items():
                    if text.startswith(w, i):
                        pool[i + len(w)].add(j)
        return bool(pool[-1])

    panel = []
    for row in read(root, "windows.tsv"):
        if row["returns"] != "inner" or row["size"] != "2":
            continue
        a, b = row["text"].split()
        exact = any(b in outgoing[j] for j in starts.get(a, ()))
        gapless = joined(a + b)
        assert not exact or gapless
        panel.append(
            dict(locus=row["locus"], position=row["position"], text=row["text"], exact=int(exact), gapless=int(gapless))
        )
    save(root / "arrows_pairs.tsv", panel)
    print("cells", len(keys), "letters recovered", len(trace), "arrow uses", sum(t["arrow"] for t in trace))
    print("pairs", len(panel), "exact", sum(t["exact"] for t in panel), "gapless", sum(t["gapless"] for t in panel))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--encode", help="Letters from " + LETTERS)
    group.add_argument("--decode", help="Space-delimited output of --encode")
    args = parser.parse_args()
    if args.out:
        test(args.out)
    elif args.encode is not None:
        print(" ".join(t["word"] for t in encode(args.encode.lower())))
    else:
        print(decode(args.decode.split()))
