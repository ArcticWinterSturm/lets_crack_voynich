"""Freeze all long I497 stretches before inspecting any offset results."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import random
import re
import sys

from inputs import G, corpora, read_book, stretches
from pages import HAND_BY_LOCUS, HAND_TAG, HANDS, INLINE_COMMENT, LOCUS, PAGE_HEADER, PAGE_VAR
from plain import rings
from source_runs import groups


def assignments():
    result = {}
    for raw in Path("ZL3b-n.txt").read_text().splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            tagged = HAND_BY_LOCUS.search(header[2])
            hand = "?" if tagged else dict(PAGE_VAR.findall(header[2])).get("H", "?")
            continue
        m = LOCUS.match(raw)
        if not m:
            continue
        if tagged:
            tags = set(HAND_TAG.findall(INLINE_COMMENT.sub("", m[6])))
            if tags:
                hand = next(iter(tags)) if len(tags) == 1 and tags <= HANDS else "?"
        result[m[1]+"."+m[2]] = hand if hand in HANDS else "?"
    return result


def panel():
    hands = assignments()
    rng = random.Random(141500)
    rows = list(groups())
    assert [(k, "".join(v)) for k, v in rows] == list(stretches())
    for name, parts in rows:
        x = "".join(parts)
        if len(x) < 30:
            continue
        folio = int(re.match(r"f(\d+)", name)[1])
        rng.shuffle(parts)
        yield name, folio, hands.get(name.rsplit(".", 1)[0], "?"), x, "".join(parts)


def positive(rows):
    rng = random.Random(141501)
    seq = read_book(corpora.texts("latin")[0].name)
    moves = {(s,d): [e for e in G[s] if e[2] % 17 == d]
             for s in range(136) for d in range(17)}
    for _, _, _, x, _ in rows:
        i = rng.randrange(1, len(seq)-len(x)+1)
        state = rng.randrange(136)
        sample = ""
        while len(sample) < len(x):
            edge = rng.choice(moves[state, (seq[i]-seq[i-1]) % 17])
            w = edge[3]
            sample += w if sample else w[rng.randrange(len(w)):]
            state = edge[1]
            i += 1
        yield sample[:len(x)]


if __name__ == "__main__":
    rows = list(panel())
    assert len(set(r[0] for r in rows)) == len(rows)
    if sys.argv[1:] == ["input"]:
        r = next(rings())
        for h, _ in r[1]:
            print(h or "-")
        for k in (3, 4):
            for pair in r[k]:
                for v in pair:
                    print(v or "-")
        print(len(rows))
        for col in (3, 4):
            for row in rows:
                print(row[col])
        for x in positive(rows):
            print(x)
    else:
        assert len(sys.argv) == 1
        for tag, part in [("all", rows)] + [(str(z), [r for r in rows if r[1]%2 == z]) for z in range(2)]:
            print(tag, "runs", len(part), "pages", len(set(r[0].split(".")[0] for r in part)),
                  "folios", len(set(r[1] for r in part)), "hands", sorted(Counter(r[2] for r in part).items()))
        print("lengths", min(len(r[3]) for r in rows), max(len(r[3]) for r in rows),
              "unchanged", sum(r[3] == r[4] for r in rows))
        print("sha256", sha256("".join(f"{n}\t{x}\n" for n, _, _, x, _ in rows).encode()).hexdigest())
        print("positive input", corpora.texts("latin")[0].name)
