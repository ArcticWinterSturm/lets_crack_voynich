"""Upper bounds for a pair of opposed discs on the continuations of A21 lines."""

from __future__ import annotations

import argparse
import csv
import re
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path

import numpy as np
from box import sources
from box.wheel import cut, two_discs

RINGS = (1, 3, 4)
ORDER = list(permutations(RINGS, 2))
SIGNS = "dsty"
MOVES = (-12, -3, -4, 0)
RULES = ("through", "row", "free")


def save(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def sites(name: str) -> list:
    book = sources.pages(name)
    print(sources.banner(book))
    rows = []
    for line in book.lines():
        w = line[0]
        if len(line) < 3 or w.sign_kind != "L" or w.sign not in tuple(SIGNS):
            continue
        fold = 0 if w.page == "fRos" else int(re.match(r"f(\d+)", w.page).group(1)) % 5
        for i, word in enumerate(line[1:], 1):
            plain = (
                word.before == " "
                and (i + 1 == len(line) or line[i + 1].before == " ")
                and "?" not in word.written
                and not word.uncertain
            )
            rows.append(
                dict(
                    locus=w.locus,
                    position=i + 1,
                    word=word.written,
                    sign=w.sign,
                    fold=fold,
                    plain=int(plain),
                )
            )
    return rows


def discs(atom: str) -> two_discs.Discs:
    return two_discs.Discs(
        {r: cut.ring_atoms(r, cut.SIGN if r == 2 else atom) for r in cut.ROUND_RINGS}
    )


def fragments(rule: str, atom: str) -> dict:
    wheel = discs(atom).standing(0)
    index = defaultdict(set)
    for i in range(68):
        for ring, h in wheel.on_spoke(i).items():
            if h is None:
                continue
            for side in ("head", "tail"):
                if rule == "free":
                    for start in range(len(h.signs)):
                        for end in range(start + 1, len(h.signs) + 1):
                            index[ring, side, "".join(h.signs[start:end])].add(i)
                else:
                    piece = h.piece(side + (".row" if rule == "row" else ".with"))
                    assert piece
                    index[ring, side, piece].add(i)
    return index


class Inventory:
    def __init__(self, words: list, rule: str, atom: str) -> None:
        self.words = words
        index = fragments(rule, atom)
        paths = []
        self.examples = []
        for n, word in enumerate(words):
            for cut in range(1, len(word)):
                left, right = word[:cut], word[cut:]
                for k, (a, b) in enumerate(ORDER):
                    first = index.get((a, "head", left), ())
                    second = index.get((b, "tail", right), ())
                    for i, j in product(sorted(first), sorted(second)):
                        paths.append((n, k, a - 1, b - 1, i, j))
                        if len(self.examples) == 0 or self.examples[-1]["word"] != word:
                            self.examples.append(
                                dict(
                                    rule=rule,
                                    word=word,
                                    left=left,
                                    right=right,
                                    ring_a=a,
                                    ring_b=b,
                                    start_a=i + 1,
                                    start_b=j + 1,
                                    total=(i + j + 2) % 68,
                                )
                            )
        self.n, self.k, self.a, self.b, self.i, self.j = np.array(paths).T

    def grid(self, rng: np.random.Generator | None = None) -> np.ndarray:
        allowed = np.zeros((len(self.words), 6, 68), dtype=np.int16)
        if rng is None:
            sums = self.i + self.j + 2
        else:
            perm = np.stack([rng.permutation(68) for _ in range(4)])
            sums = perm[self.a, self.i] + perm[self.b, self.j] + 2
        allowed[self.n, self.k, sums % 68] = 1
        return allowed


class Corpus:
    def __init__(self, rows: list, words: list) -> None:
        self.rows = rows
        self.n = len(rows)
        ids = {word: i for i, word in enumerate(words)}
        self.indices = np.array([ids[row["word"]] for row in rows])
        self.lines = defaultdict(list)
        counts = np.zeros((5, 4, len(words)))
        for i, row in enumerate(rows):
            self.lines[row["locus"]].append(i)
            counts[row["fold"], SIGNS.index(row["sign"]), self.indices[i]] += 1
        self.hist = counts.reshape(20, -1)

    def transfer(self, grid: np.ndarray) -> dict:
        raw = (
            (self.hist @ grid.reshape(len(grid), -1).astype(float))
            .reshape(5, 4, 6, 68)
            .astype(int)
        )
        result = {}
        for speed in (0, 1, 2):
            settings = []
            for step in ([-speed, speed] if speed else [0]):
                score = sum(
                    np.roll(raw[:, s], -step * offset, axis=2)
                    for s, offset in enumerate(MOVES)
                )
                settings.append(score.reshape(5, -1))
            held = np.concatenate(settings, axis=1)
            total = held.sum(0)
            fit = total - held
            result[f"held{speed}"] = round(
                float(
                    sum(
                        row[trained == trained.max()].mean()
                        for row, trained in zip(held, fit)
                    )
                ),
                6,
            )
            result[f"best{speed}"] = int(total.max())
        return result

    def upper(self, grid: np.ndarray, tag: dict) -> tuple:
        records = []
        for locus, idx in self.lines.items():
            present = grid[self.indices[idx]]
            hits = present.sum(0)
            k, value = np.unravel_index(hits.argmax(), hits.shape)
            a, b = ORDER[k]
            records.append(
                dict(
                    **tag,
                    locus=locus,
                    n=len(idx),
                    anywhere=int(present.any((1, 2)).sum()),
                    line=int(hits.max()),
                    ring_a=a,
                    ring_b=b,
                    total=value,
                )
            )
        anywhere = sum(r["anywhere"] for r in records)
        line = sum(r["line"] for r in records)
        result = dict(
            **tag,
            lines=len(records),
            tokens=self.n,
            anywhere=anywhere,
            line=line,
            complete=sum(r["line"] == r["n"] for r in records),
            **self.transfer(grid),
        )
        assert anywhere >= line >= max(result[f"best{k}"] for k in range(3))
        return result, records


def main(root: Path, atom: str) -> None:
    root.mkdir(exist_ok=True, parents=True)
    data = {name: sites(name) for name in ("zl", "it")}
    words = sorted({r["word"] for batch in data.values() for r in batch})
    corpora = {name: Corpus(rows, words) for name, rows in data.items()}
    corpora["plain"] = Corpus([r for r in data["zl"] if r["plain"]], words)
    corpora["outside"] = Corpus(
        [r for r in data["zl"] if r["locus"].split(".")[0] not in ("f57v", "f66r")],
        words,
    )
    assert len(corpora["zl"].lines) == 750 and len(corpora["it"].lines) == 785
    totals, examples, detail, controls = [], [], [], []
    table = [dict(sample=name, **r) for name, batch in data.items() for r in batch]
    for rule in RULES:
        model = Inventory(words, rule, atom)
        examples.extend(model.examples)
        grid = model.grid()
        possible = grid.any((1, 2))
        vocabulary = {w for i, w in enumerate(words) if possible[i]}
        for row in table:
            row[rule] = int(row["word"] in vocabulary)
        for sample, corpus in corpora.items():
            result, records = corpus.upper(grid, dict(sample=sample, rule=rule))
            totals.append(result)
            detail.extend(records)
            print(result, flush=True)
        if rule == "free":
            rng = np.random.default_rng(553)
            for i in range(199):
                dealt = model.grid(rng)
                assert np.array_equal(dealt.any((1, 2)), possible)
                controls.append(
                    dict(
                        trial=i,
                        **corpora["zl"].transfer(dealt),
                        **{
                            "outside_" + k: v
                            for k, v in corpora["outside"].transfer(dealt).items()
                        },
                    )
                )
    save(root / "sites.tsv", table)
    save(root / "examples.tsv", examples)
    save(root / "lines.tsv", detail)
    save(root / "scores.tsv", totals)
    save(root / "controls.tsv", controls)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--atom", choices=("unit", "sign"), default="unit")
    args = parser.parse_args()
    main(args.out, args.atom)
