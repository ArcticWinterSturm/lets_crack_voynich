"""Recompute the reported witnesses, and check selected paths using literal substring counts."""

from collections import Counter
import numpy as np
from windows import ROOT, NAMES, inputs, build, best, fold, read, sources, argparse, Path


def run(out):
    size, targets, totals, figures, names = inputs(out)
    ranges = read(out, "ranges.tsv")
    intervals = read(out, "windows.tsv")
    assert len(ranges) == len(set((r["sample"], r["book"]) for r in ranges)) == 42
    keys = 0
    checks = 0
    for name, lang in names.items():
        text = np.array(fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang))
        for k, sample in enumerate(NAMES):

            def rows(table):
                return [r for r in table if r["sample"] == sample and r["book"] == name]

            (summary,) = rows(ranges)
            data = rows(intervals)
            end = 0
            for r in data:
                assert int(r["start"]) == end + 1 <= int(r["stop"])
                end = int(r["stop"])
                assert int(r["lower"]) <= int(r["at_start"])
            assert end == int(summary["starts"]) == len(text) - size + 1
            a = int(summary["witness"]) - 1
            assert min(int(r["at_start"]) for r in data) == int(summary["upper"])
            assert min(int(r["lower"]) for r in data) == int(summary["lower"])
            assert 0 <= int(summary["upper"]) - int(summary["lower"]) <= 25
            fragment = text[a : a + size]
            tree = build(fragment, 6)
            assert totals[k] - best(tree, [targets[k]])[0] == int(summary["upper"])
            checks += 1
            if int(summary["upper"]) == min(int(r["upper"]) for r in ranges if r["sample"] == sample):
                # Compare the complete frequency dictionaries, including rare tails.
                parents = [b""]
                raw = bytes(fragment.astype("uint8"))
                for d, (counts, par, last, _) in enumerate(tree, 1):
                    parents = [parents[i] + bytes([c]) for i, c in zip(par, last)]
                    assert dict(zip(parents, counts)) == Counter(raw[i : i + d] for i in range(len(raw) - d + 1))
                    keys += len(counts)
    print("verified book and sample pairs", checks, "literal frequency comparisons", keys)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
