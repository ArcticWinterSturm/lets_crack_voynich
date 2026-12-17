"""All-run step ranges, visible short returns and a direct translation check."""

from collections import Counter
import random
from qo_short import ROOT, Path, save, samples, argparse, re
from qo_paths import UNITS
from alphabet import steps


def lengths(text, cuts, fallback):
    spans = [None] * (len(text) + 1)
    spans[0] = (0, 0)
    for i, c in enumerate(text):
        if spans[i] is None:
            continue
        lo, hi = spans[i]
        if text.startswith("qo", i):
            ends = {i + 2}
        else:
            ends = {i + len(u) for u in cuts if text.startswith(u, i)}
            if fallback:
                ends.add(i + 1)
        for j in ends:
            if spans[j] is None:
                spans[j] = (lo + 1, hi + 1)
            else:
                spans[j] = (min(spans[j][0], lo + 1), max(spans[j][1], hi + 1))
    return spans[-1]


def verify():
    rng = random.Random(566)
    move = steps(31, 0)[0]
    for j in range(50):
        fixed = [i + 17 * rng.randrange(4) for i in range(17)]
        phase = list(range(68))
        for _ in range(100):
            p = rng.choice(fixed)
            phase = [move[s][p] for s in phase]
            assert len(set(phase)) == 68 and phase.count(52) == 1
    print("fixed-copy permutations checked", 5000)


def run(out):
    verify()
    rows = []
    spellings = []
    for name, runs in samples().items():
        seqs = ["".join(g) for g in runs]
        max_i = max(len(v) for text in seqs for v in re.findall("i+", text))
        extra = {"p", "ckh", "cth", "cph", "cfh"} | {"a" + "i" * n + last for n in range(1, max_i + 1) for last in "nr"}
        regular = set(UNITS)
        quick = {u + "qo" for u in UNITS if u != "qo"} | {"qo"}
        cnt = Counter()
        for text in seqs:
            for m in re.finditer("qo", text):
                if len(text) - m.end() >= 6:
                    found = [w for w in quick if text.startswith(w, m.end())]
                    assert len(found) <= 1
                    cnt.update(found)
        for w, n in sorted(cnt.items()):
            spellings.append(dict(sample=name, after_qo=w, count=n))
        print(name, cnt)
        for mode, cuts in (("original", regular), ("expanded", regular | extra)):
            assert not any("q" in w and w != "qo" for w in cuts)
            for fallback in (False, True):
                data = [(s.count("qo"), span) for s in seqs if (span := lengths(s, cuts, fallback)) is not None]
                lo = sum(v[0] for n, v in data)
                hi = sum(v[1] for n, v in data)
                anchors = sum(n for n, v in data)
                rows.append(
                    dict(
                        sample=name,
                        mode=mode,
                        fallback=int(fallback),
                        runs=len(data),
                        anchors=anchors,
                        lo=lo,
                        hi=hi,
                        low_rate=anchors / hi,
                        high_rate=anchors / lo,
                        steps_at_17=anchors * 17,
                        steps_at_68=anchors * 68,
                    )
                )
                print(
                    name,
                    mode,
                    int(fallback),
                    len(data),
                    anchors,
                    lo,
                    hi,
                    round(100 * anchors / hi, 3),
                    round(100 * anchors / lo, 3),
                )
    save(out / "frequency.tsv", rows)
    save(out / "visible.tsv", spellings)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
