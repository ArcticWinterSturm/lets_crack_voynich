"""Refit the home on other folios and after shuffling each eligible word run."""

from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
from dial import N, Reader, corpus, runs, save, sums, places, bits


def membership(masks: list) -> np.ndarray:
    return np.unpackbits(
        np.frombuffer(b"".join(int(m).to_bytes(9, "little") for m in masks), dtype=np.uint8).reshape(-1, 9),
        axis=1,
        bitorder="little",
    )[:, :N]


class Panel:
    def __init__(self, blocks: list, reader: Reader):
        self.blocks = blocks
        self.reader = reader
        self.rows = [x for block in blocks for x in block]
        self.folds = np.array([r["fold"] for r in self.rows])
        starts = np.cumsum([0] + [len(b) for b in blocks[:-1]])
        self.by_length = {
            k: starts[[len(b) == k for b in blocks]][:, None] + np.arange(k) for k in sorted(set(map(len, blocks)))
        }
        self.pair = np.array([i for k, idx in self.by_length.items() for i in idx[:, :-1].ravel()])
        self.triple = np.array([i for k, idx in self.by_length.items() for i in idx[:, :-2].ravel()])
        names, self.words = np.unique([x["word"] for x in self.rows], return_inverse=True)
        a, b = zip(*(reader.signature(str(name)) for name in names))
        first = sorted(set(a))
        second = sorted(set(b))
        self.ia = np.array([first.index(m) for m in a])
        self.ib = np.array([second.index(m) for m in b])
        self.width = len(second)
        self.lookup = membership([sums(left, right) for left in first for right in second])
        self.reset = np.array([[bool(x & y) for y in second] for x in second], dtype=np.int8)

    def simulate(self, n: int = 499) -> tuple:
        rng = np.random.default_rng(555)
        out = []
        for start in range(0, n + 1, 20):
            count = min(n + 1 - start, 20)
            batch = np.tile(self.words, (count, 1))
            for idx in self.by_length.values():
                subset = batch[int(start == 0) :, idx]
                batch[int(start == 0) :, idx] = rng.permuted(subset, axis=2)
            a = batch[:, self.pair]
            b = batch[:, self.pair + 1]
            code = self.ia[a] * self.width + self.ib[b]
            per_fold = np.stack(
                [self.lookup[code[:, self.folds[self.pair] == k]].sum(1, dtype=np.int32) for k in range(5)], axis=1
            )
            total = per_fold.sum(1)
            train = total[:, None, :] - per_fold
            winners = train == train.max(2, keepdims=True)
            test = ((winners * per_fold).sum(2) / winners.sum(2)).sum(1)
            reset = self.reset[self.ib[a], self.ib[b]].sum(1)
            for i in range(count):
                out.append(
                    dict(trial=start + i, held=round(float(test[i]), 7), best=int(total[i].max()), reset=int(reset[i]))
                )
            if not start:
                self.real = per_fold[0]
                self.winners = winners[0]
                self.counts = total[0]
        return out[0], out[1:]

    def examine(self, tag: dict, detail: bool) -> tuple:
        rows, records = [], []
        for n, index in ((2, self.pair), (3, self.triple)):
            scores = []
            for i in sorted(index):
                items = self.rows[i : i + n]
                words = [x["word"] for x in items]
                m = self.reader.pair(*words) if n == 2 else self.reader.triple(*words)
                common = self.reader.signature(words[0])[1]
                for w in words[1:]:
                    common &= self.reader.signature(w)[1]
                scores.append((m, bool(common), len(set(words)) == 1, any(w.startswith("qok") for w in words)))
                if detail:
                    records.append(
                        dict(
                            **tag,
                            locus=items[0]["locus"],
                            position=items[0]["position"],
                            size=n,
                            text=" ".join(words),
                            homes=places(m),
                            reset=int(bool(common)),
                        )
                    )
            matrix = membership([r[0] for r in scores])
            if n == 2:
                assert np.array_equal(matrix.sum(0), self.counts)
            masks = np.array([r[1:] for r in scores])
            seen = self.winners[self.folds[sorted(index)]]
            held = (matrix * seen).sum(1) / seen.sum(1)
            for scope, keep in (
                ("all", np.ones(len(index), dtype=bool)),
                ("repeat", masks[:, 1]),
                ("different", ~masks[:, 1]),
                ("qok", masks[:, 2]),
                ("other", ~masks[:, 2]),
            ):
                part = matrix[keep]
                totals = part.sum(0)
                rows.append(
                    dict(
                        **tag,
                        size=n,
                        scope=scope,
                        n=int(keep.sum()),
                        some=int(part.any(1).sum()),
                        every=int(part.all(1).sum()),
                        held=round(float(held[keep].sum()), 6),
                        best=int(totals.max()),
                        places=" ".join(str(i + 1) for i in np.flatnonzero(totals == totals.max())),
                        reset=int(masks[keep, 0].sum()),
                    )
                )
        return rows, records


def main(root: Path) -> None:
    root.mkdir(exist_ok=True, parents=True)
    zl, it = corpus("zl"), corpus("it")
    summaries, results, records, controls, byhome = [], [], [], [], []
    for name, data, other, skip in (
        ("zl", zl, None, True),
        ("it", it, None, True),
        ("agree", zl, it, True),
        ("no_skip", zl, None, False),
    ):
        for outer in (True, False):
            reader = Reader(skip, outer)
            blocks = runs(data, reader, other)
            panel = Panel(blocks, reader)
            tag = dict(sample=name, returns="outer" if outer else "inner")
            real, null = panel.simulate()
            controls.extend(dict(**tag, **row) for row in null)
            detail, examples = panel.examine(tag, name == "zl")
            results.extend(detail)
            records.extend(examples)
            assert abs(detail[0]["held"] - real["held"]) < 1e-5 and real["reset"] == detail[0]["reset"]
            for i in range(N):
                byhome.append(
                    dict(
                        **tag,
                        place=i + 1,
                        hits=int(panel.counts[i]),
                        wins=" ".join(map(str, np.flatnonzero(panel.winners[:, i]))) or "-",
                    )
                )
            base = dict(
                **tag,
                all_words=sum(map(len, data.values())),
                runs=len(blocks),
                words=len(panel.rows),
                pairs=len(panel.pair),
            )
            for metric in ("held", "reset"):
                values = np.array([r[metric] for r in null])
                summaries.append(
                    dict(
                        **base,
                        metric=metric,
                        actual=real[metric],
                        mean=round(values.mean(), 5),
                        sd=round(values.std(), 5),
                        ge=int((values >= real[metric]).sum()),
                        trials=len(values),
                    )
                )
            print(
                name,
                tag["returns"],
                len(panel.pair),
                real,
                "null",
                summaries[-2]["mean"],
                summaries[-2]["ge"],
                flush=True,
            )
    for f, rows in [
        ("scores", summaries),
        ("groups", results),
        ("windows", records),
        ("null", controls),
        ("homes", byhome),
    ]:
        save(root / (f + ".tsv"), rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
