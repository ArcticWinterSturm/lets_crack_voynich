"""Rebuild the opposed vocabulary by explicit turns and plant a sign-controlled writer."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from opposed import Corpus, Inventory, ORDER, RULES, SIGNS, discs, save


def chunks(hit, rule: str, head: bool) -> set:
    if hit is None:
        return set()
    letters = hit.signs
    if rule == "free":
        return {
            "".join(letters[i:j])
            for i in range(len(letters))
            for j in range(i + 1, len(letters) + 1)
        }
    if head:
        n = hit.under + 1 if rule == "through" else max(1, hit.row_before)
        return {"".join(letters[:n])}
    n = len(letters) - hit.under if rule == "through" else max(1, hit.row_after)
    return {"".join(letters[-n:])}


def direct(words: list, rule: str, atom: str) -> np.ndarray:
    drawn = discs(atom).standing(0)
    positions = [drawn.on_spoke(i) for i in range(68)]
    ids = {word: i for i, word in enumerate(words)}
    result = np.zeros((len(words), 6, 68), bool)
    for k, (a, b) in enumerate(ORDER):
        heads = [chunks(p[a], rule, True) for p in positions]
        tails = [chunks(p[b], rule, False) for p in positions]
        for total in range(68):
            j = (total - 2) % 68
            for i in range(68):
                for left in heads[i]:
                    for right in tails[j]:
                        word = left + right
                        if word in ids:
                            result[ids[word], k, total] = True
                j = (j - 1) % 68
    return result


def writer(rule: str, atom: str) -> dict:
    wheel = discs(atom).standing(0)
    starts = {"d": -12, "s": -3, "t": -4, "y": 0}
    rows = []
    for fold in range(5):
        for sign in SIGNS:
            phase = starts[sign]
            for step in range(68):
                a = wheel.on_spoke((13 + phase + step) % 68)[1]
                b = wheel.on_spoke((37 + phase - step) % 68)[4]
                if a is None or b is None:
                    continue
                left = sorted(chunks(a, rule, True))[0]
                right = sorted(chunks(b, rule, False))[0]
                rows.append(
                    dict(word=left + right, locus=(fold, sign), sign=sign, fold=fold)
                )
    vocab = sorted({r["word"] for r in rows})
    grid = Inventory(vocab, rule, atom).grid()
    corpus = Corpus(rows, vocab)
    for r, idx in zip(rows, corpus.indices):
        assert grid[idx, ORDER.index((1, 4)), (52 + 2 * starts[r["sign"]]) % 68]
    result = corpus.transfer(grid)
    assert result["best2"] == result["held2"] == len(rows) > 0
    return dict(rule=rule, tokens=len(rows), **result)


def main(root: Path, atom: str) -> None:
    def read(name: str) -> list:
        with (root / name).open(encoding="utf-8") as handle:
            return list(csv.DictReader(handle, delimiter="\t"))

    rows = read("sites.tsv")
    words = sorted({r["word"] for r in rows})
    reports = []
    for rule in RULES:
        matrix = direct(words, rule, atom)
        assert np.array_equal(matrix, Inventory(words, rule, atom).grid())
        reports.append(writer(rule, atom))
        print(
            rule,
            len(words),
            "word types checked at all 408 settings, planted hits",
            reports[-1]["held2"],
        )
    save(root / "writers.tsv", reports)
    full = {r["word"] for r in read("parts.tsv") if r["two"] != "-"}
    touched = {r["word"] for r in rows if r["sample"] == "zl" and r["free"] == "1"}
    assert touched <= full
    print("Additional ZL types with access to all items", len(full - touched))
    controls = read("controls.tsv")
    scores = next(
        r for r in read("scores.tsv") if r["sample"] == "zl" and r["rule"] == "free"
    )
    for k in ("held0", "held1", "held2"):
        values = np.array([float(r[k]) for r in controls])
        print(
            k,
            scores[k],
            "null mean",
            round(values.mean(), 3),
            "at least drawn",
            sum(values >= float(scores[k])),
            "of",
            len(values),
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--atom", choices=("unit", "sign"), default="unit")
    args = parser.parse_args()
    main(args.out, args.atom)
