"""Initial signs and known-answer controls on the same nearest-copy graph."""

import csv
import random
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

from corpus import first_glyph
from flow_data import compact, corpus
from orbit_data import Mirror, corpora, latin17, states

SIGNS = ["d", "y", "q", "o", "s", "p", "t", "sh", "ch", "k", "l", "f"]
WIDTH = 12


def observations():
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
        if not initial or loc not in index:
            continue
        row = index[loc]
        marker = first_glyph(row["written"])
        w = "".join(parts)
        if marker not in SIGNS or not w.startswith(marker):
            continue
        x = compact(w[len(marker) :])
        if len(x) >= 16:
            yield half, int(row["opens"]), SIGNS.index(marker), x[:WIDTH]


def synthetic(items, speed, mode):
    rng = random.Random(57000 + speed * 8 + mode)
    options = defaultdict(list)
    for (s, _), arcs in states(Mirror(False).rings, 32).items():
        for u, d, w in arcs:
            options[s, d].append((u, w))
    tape = [
        v
        for line in corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
        for word in line
        for v in latin17.fold(word)
    ]
    alphabet = list(range(17))
    rng.shuffle(alphabet)
    starts = [0, 5, 12] if speed == 12 else [1, 6, 11]
    for fold, op, m, _ in items:
        while True:
            state = rng.randrange(136)
            start = starts[m % 3] if mode == 1 else rng.randrange(17)
            j = start
            low = rng.randrange(17)
            first = rng.randrange(len(tape) - 32)
            x = ""
            for letter in tape[first : first + 32]:
                low = (low + speed) % 17
                k = (alphabet[letter] - low) % 17
                d = (speed + k - j) % 68
                if not options[state, d]:
                    break
                state, w = rng.choice(options[state, d])
                x += w
                j = k
                if len(x) >= WIDTH + 5:
                    break
            if len(x) < WIDTH + 5:
                continue
            if mode == 3:
                mark = first_glyph(x)
                if mark not in SIGNS:
                    continue
                m = SIGNS.index(mark)
            else:
                mark = SIGNS[m]
            removed = first_glyph(x) == mark
            if removed:
                x = x[len(mark) :]
            yield fold, op, m, x[:WIDTH], start, removed
            break


def main():
    directory = Path(sys.argv[1])
    with (directory / "slots").open("w") as stream:
        table = Mirror(False).rings
        for i in [1, 3, 4]:
            for a, b in table[i]:
                print(compact(a) or "_", compact(b) or "_", file=stream)
    items = list(observations())
    print("eligible", len(items), "width", WIDTH, "markers", SIGNS)
    print("counts", sorted(Counter(m for h, p, m, x in items).items()))
    for speed in [12, 13]:
        for mode in [0, 1, 2, 3]:
            data = [(*z, -1, False) for z in items] if mode == 0 else list(synthetic(items, speed, mode))
            dest = directory / f"set-{speed}-{mode}"
            queries = directory / "queries"
            with queries.open("w") as stream:
                for _, _, m, x, j, removed in data:
                    for sign in [""] + SIGNS:
                        print(sign + x, file=stream)
            out = subprocess.check_output([directory / "entry", directory / "slots", str(speed), queries], text=True)
            result = iter(map(int, out.splitlines()))
            raw = both = small = merged = 0
            with dest.open("w") as stream:
                for f, op, m, x, j, removed in data:
                    a, *rest = [next(result) for _ in range(len(SIGNS) + 1)]
                    if j >= 0:
                        assert (rest[m] if removed else a) >> j & 1
                    first = first_glyph(x)
                    b = (a if first != SIGNS[m] else 0) | rest[m]
                    raw += bool(a)
                    both += bool(b)
                    small += 0 < b.bit_count() <= 8
                    merged += int(removed)
                    print(f, op, m, x, j, int(removed), a, *rest, file=stream)
            assert next(result, None) is None
            print(
                "speed",
                speed,
                "mode",
                mode,
                "strip",
                raw,
                "combined",
                both,
                "at most eight possible",
                small,
                "coalesced or natural",
                merged,
                flush=True,
            )


if __name__ == "__main__":
    main()
