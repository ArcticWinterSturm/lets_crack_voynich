"""Two separated interiors per line, plus continuous Latin with a marked or fixed shift."""

import csv
import random
import re
import sys
from collections import Counter
from pathlib import Path

from box.plaintext.latin17 import PLANT_TEXT, fold
from box.sources import corpora
from corpus import first_glyph
from fixed_data import Mirror, edges
from flow_data import compact, corpus


def records():
    with open("corpus/tokens.tsv") as stream:
        index = {
            z["page"] + "." + z["locus"]: z
            for z in csv.DictReader(stream, delimiter="\t")
            if z["kind"] == "P" and z["place"] == "1"
        }
    folds = {}
    for loc, initial, parts in corpus():
        folio = 86 if loc.startswith("fRos.") else int(re.match(r"f(\d+)", loc)[1])
        half = folds.setdefault(folio, len(folds) % 2)
        if not initial or len(parts) < 8 or loc not in index:
            continue
        row = index[loc]
        if len(parts) != int(row["length"]):
            continue
        middle = parts[2:-1]
        cut = len(middle) // 2
        a, b = middle[:cut], middle[cut + 1 :]
        x, y = (compact("".join(z)) for z in [a, b])
        if min(len(x), len(y)) < 6:
            continue
        yield loc, half, row["opens"], first_glyph(row["written"]), x, y, int(bool(set(a) & set(b)))


def simulate(items, labels, seed):
    rng = random.Random(seed)
    rings = Mirror(False).rings
    tables = {shift: edges(shift, rings) for shift in set(labels.values())}
    order = list(range(17))
    rng.shuffle(order)
    letters = (
        i for line in corpora.words("latin", tokenizer="model", only=PLANT_TEXT) for word in line for i in fold(word)
    )
    for loc, half, opening, marker, a, b, shared in items:
        opts = tables[labels[marker]]
        for x in [a, b]:
            state = rng.randrange(len(opts) // 17)
            last = rng.randrange(17)
            raw = ""
            while len(raw) < len(x):
                p = order[next(letters)]
                state, d, w = rng.choice(opts[state, (p - last) % 17])
                assert (last + d) % 17 == p
                raw += w
                last = p
            yield raw[: len(x)]


def main():
    directory = Path(sys.argv[1])
    items = list(records())
    glyphs = sorted({x[3] for x in items})
    labels = dict(zip(glyphs, random.Random(5710).sample(range(68), len(glyphs))))
    print("lines", len(items), "starts", Counter(x[2] for x in items), "shared", sum(x[-1] for x in items))
    print("markers", Counter(x[3] for x in items))
    print("simulation", labels)
    with (directory / "labels").open("w") as stream:
        for loc, half, opening, marker, a, b, shared in items:
            print(loc, half, opening, marker, len(a), len(b), shared, labels[marker], file=stream)
    real = [x for loc, h, o, m, a, b, s in items for x in [a, b]]
    with (directory / "regions").open("w") as stream:
        for j, strings in enumerate(
            [real, simulate(items, labels, 658), simulate(items, dict.fromkeys(glyphs, 32), 658)]
        ):
            for i, text in enumerate(strings):
                assert len(text) == len(real[i])
                print(j, items[i // 2][1], text, file=stream)


if __name__ == "__main__":
    main()
