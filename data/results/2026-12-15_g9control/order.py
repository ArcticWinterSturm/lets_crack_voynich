"""Seam, row and q-window tests on identical segmented EVA streams."""

import ctypes as ct
from pathlib import Path
import numpy as np
import sys
import copy
from box.language import seam_table as st
from box.sources import CANON
from analysis.sev.seam_row_step import PLACE_OF
from words import segments, save, NAMES, NNULL

LIFTS = (("s", "aiin"), ("air", "al"), ("ar", "am"), ("e", "k"), ("o", "r"))


def wheel(root):
    lib = ct.CDLL(str(root / "qwindow.so"))
    lib.prepare.argtypes = [ct.c_char_p]
    lib.prepare.restype = ct.c_int
    lib.compute.argtypes = [ct.c_char_p, ct.POINTER(ct.c_int)]
    lib.compute.restype = None
    assert lib.prepare(str(root / "edges").encode()) == 16258

    def score(line):
        result = (ct.c_int * 3)()
        lib.compute(line.encode("ascii"), result)
        return tuple(result)

    return score


def weighted_table(text, first, last):
    a, b = text.pair_ids(text.ids, text.valid)
    n = len(text.values["first"])
    return (
        np.bincount(last[a] * n + first[b], minlength=n * len(text.values["last"]))
        .reshape(-1, n)
        .astype(float)
    )


def run(root, number, qscore):
    name = NAMES[number]
    docs = list(segments(root, name))
    rings = st.reading.joined(st.ring_items())
    groups = [
        (key, g[-1], nextword)
        for key in ("prstenec1", "prstenec3")
        for g, _, nextword in st.groups(key, [z[0] for z in rings[key]])
    ]
    reader = st.Reader(CANON)
    rows = []
    details = []
    for panel in ("all", "odd"):
        lines = [[(w,) for w in words] for odd, words in docs if odd or panel == "all"]
        t = st.Text(lines, reader)
        assert not reader.capped
        assert all(np.all((t.matrices[k] == 1).sum(axis=1) == 1) for k in ("last", "first"))
        first = t.matrices["first"].argmax(1)
        last = t.matrices["last"].argmax(1)
        places = np.array([PLACE_OF.get(x, -1) for x in t.values["first"]])[first]
        starts = [0] + list(np.flatnonzero(np.diff(t.lines)) + 1)
        letters = [w[0] for w in t.types]
        text = copy.copy(t)
        rng = np.random.default_rng(952900 + number * 2 + int(panel == "odd"))
        for rep in range(NNULL + 1):
            order = np.arange(len(t.ids)) if not rep else np.lexsort((rng.random(len(t.ids)), t.lines))
            text.ids = t.ids[order]
            text.valid = t.valid[order]
            counts = weighted_table(text, first, last)
            if rep == 0:
                assert np.array_equal(counts, text.counts("first", text.ids, text.valid))
            a, b = text.pair_ids(text.ids, text.valid)
            x, y = places[a], places[b]
            good = (x >= 0) & (y >= 0)
            steps = np.bincount((y[good] - x[good]) % 17, minlength=17)
            prefix = text.starts()
            matches = judged = 0
            for key, marker, word in groups:
                value, note = st.fit(prefix, reader, marker, word)
                if value is not None:
                    judged += 1
                    matches += int(value >= 0.5)
                if not rep:
                    details.append(
                        dict(
                            name=name,
                            panel=panel,
                            ring=key,
                            marker=marker,
                            following=word,
                            fit=value if value is not None else "-",
                            distribution=note,
                        )
                    )
            parts = [letters[i] for i in text.ids]
            for i in starts[1:]:
                parts[i] = "|" + parts[i]
            q, base, cycle = qscore("".join(parts))
            row = dict(
                name=name,
                panel=panel,
                rep=rep,
                pairs=len(a),
                steps=int(good.sum()),
                plus1=int(steps[1]),
                mi=st.bits(counts),
                matches=matches,
                judged=judged,
                q=q,
                base=base,
                cycle=cycle,
            )
            for u, v in LIFTS:
                key = "lift_" + u + "_" + v
                row[key] = "-"
                if u in t.values["last"] and v in t.values["first"]:
                    i, j = t.values["last"].index(u), t.values["first"].index(v)
                    den = counts[i].sum() * counts[:, j].sum()
                    if den:
                        row[key] = counts[i, j] * counts.sum() / den
            if not rep:
                row0 = " ".join(map(str, steps))
                print(name, panel, "steps", row0, flush=True)
            rows.append(row)
    save(root / (name + ".order"), rows)
    save(root / (name + ".groups"), details)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    qscore = wheel(root)
    for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        run(root, n, qscore)
