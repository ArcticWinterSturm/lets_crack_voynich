"""
How long are the runs of neighbouring words on one stem, or on one anchor of the row of ring 2, in the manuscript?

Question  do neighbouring words of a line share the stem N4, or the place of the stem on the row of seventeen
          (box.battery.stem_runs, rules tall / first / last), more often than the same words of the line in another
          order? A reader whose unit is the run of words on one anchor has nothing to stand on otherwise.
Measure   the share of neighbouring words within a line with the same stem / the same anchor, and the share of words
          standing in runs of length 1, 2, 3, 4, 5 and more.
Null      DRAWS draws of the words of every line in a new order (`line`: all of them; `inner`: the first and the
          last word of the line in place, box.control.line_nulls.inner_order). z in units of the draws' sigma.
Control   none: a description, no reader. The stretches are those of the readers of 7 Dec 2026.
Merged    what the stem N4 merges; under an anchor every stem with the same anchor sign.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_spoj/run_lengths.py > results/2026-12-07_anchor_over_words/run_lengths_run.txt
"""

from __future__ import annotations


import numpy as np

import spoj_text
from box import sources
from box.battery import stem_runs
from box.control import streams
from box.control import line_nulls

SEED = 20261207
DRAWS = 500
LONGEST = 5
STRETCHES = (("hand 2", 12), ("hand 3", 12), ("f57r+f66r", 2))


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    print(f"neighbours within a line; nulls: {DRAWS} draws each; z in sigma of the draws\n")
    for unit, pages in STRETCHES:
        text = spoj_text.manuscript(unit, pages)
        lines = [line for page in text.segments("line") for line in page]
        stem_number = {stem: number for number, stem in enumerate(sorted(set(text.stems)))}
        keys = {"stem N4": np.array([stem_number[stem] for stem in text.stems])}
        for rule in stem_runs.RULES:
            keys[f"anchor {rule}"] = np.array([stem_runs.anchor(stem, rule) for stem in text.stems])
        bare = float((keys["anchor tall"] == stem_runs.BARE).mean())
        print(f"== {text.name}: {len(text)} words, {len(lines)} lines, stems with no sign of the row {bare:.3f}")
        for name, key in keys.items():
            described(name, key, lines, streams.np_rng(SEED, unit, name))
        print()


def described(name: str, key: np.ndarray, lines: list[np.ndarray], rng: np.random.Generator) -> None:
    """The text against both nulls: the share of same neighbours and the shares of words by run length."""
    text_same, text_lengths = measured([key[line] for line in lines])
    print(f"{name}: same neighbours {text_same:.4f}; words in runs of 1 2 3 4 5+: {shown(text_lengths)}")
    for kind in ("line", "inner"):
        same, lengths = [], []
        for _ in range(DRAWS):
            drawn = [key[reordered(line, kind, rng)] for line in lines]
            found = measured(drawn)
            same.append(found[0])
            lengths.append(found[1])
        same, lengths = np.array(same), np.array(lengths)
        z = (text_same - same.mean()) / same.std()
        over = int((text_same > same).sum())
        print(
            f"   null {kind:<5}: same {same.mean():.4f} sd {same.std():.4f}, text over {over} of {DRAWS}, z {z:+.1f};"
            f" runs {shown(lengths.mean(0))}; z of the share of words in runs of 2+ "
            f"{((1 - text_lengths[0]) - (1 - lengths[:, 0]).mean()) / lengths[:, 0].std():+.1f}"
        )


def measured(anchors: list[np.ndarray]) -> tuple[float, np.ndarray]:
    return stem_runs.same_share(anchors), stem_runs.length_shares(anchors, LONGEST)


def reordered(line: np.ndarray, kind: str, rng: np.random.Generator) -> np.ndarray:
    if kind == "line":
        return rng.permutation(line)
    return np.array(line_nulls.inner_order([list(line)], rng)[0], dtype=np.int64)


def shown(shares: np.ndarray) -> str:
    return " ".join(f"{share:.3f}" for share in shares)


if __name__ == "__main__":
    main()
