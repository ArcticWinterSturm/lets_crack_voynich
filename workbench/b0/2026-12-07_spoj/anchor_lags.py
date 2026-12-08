"""
Is the lack of neighbours on one anchor in hand 2 a rule of the step between words, or the way words lie along a line?

Question  run_lengths.py found fewer neighbouring words on the same anchor in hand 2 than the line in another order
          gives, and more in hand 3. Does that hold only for direct neighbours (a step between words), or for words
          one and two apart as well (words of a kind have their part of the line)?
Measure   the share of pairs of words of a line LAG apart (1, 2, 3) with the same stem N4 / the same anchor on the
          row of ring 2 (box.battery.stem_runs, rules tall / first / last); two bare stems do not share an anchor.
Null      DRAWS draws of the words of every line in a new order (`line`: all of them; `inner`: the first and the
          last word of the line in place), and `column`: every word stays at its place in the line (first, second,
          ...) and goes to another line of its page, so what words of a kind owe to their place in the line stays
          and only who stands next to whom goes; and `class`: the words of a line change places only with words
          of their own class (CLASSES: the stem opens with a tall sign, with `ch` / `sh`, or otherwise), so the
          order of the classes along every line stays as written and only which word of the class stands where
          goes. z in units of the draws' sigma. The key `class` is that class itself.
Triples   beside, the most frequent triples of neighbouring words A . B . A' of a line whose outer words share the
          anchor `tall` and whose middle word has another, as written and by the classes of the three words.
Control   none: a description, no reader and no verdict.
Merged    what the stem N4 merges; under an anchor every stem with the same anchor sign.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_spoj/anchor_lags.py > results/2026-12-07_anchor_over_words/anchor_lags_run.txt
"""

from __future__ import annotations

import collections

import numpy as np

import spoj_text
import run_lengths
from box import sources
from box.battery import stem_runs
from box.battery import edit_digits
from box.control import streams

SEED = 20261207
DRAWS = 500
LAGS = (1, 2, 3)
CLASSES = ("tall", "ch/sh", "other")
TRIPLES = 12
STRETCHES = (("hand 2", 12), ("hand 3", 12), ("f57r+f66r", 2))


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    print(f"pairs of words of a line, LAG apart; nulls: {DRAWS} draws each; z in sigma of the draws\n")
    for unit, pages in STRETCHES:
        text = spoj_text.manuscript(unit, pages)
        lines = [line for page in text.segments("line") for line in page]
        stem_number = {stem: number for number, stem in enumerate(sorted(set(text.stems)))}
        keys = {"stem N4": np.array([stem_number[stem] for stem in text.stems])}
        classes = np.array([class_of(stem) for stem in text.stems])
        keys["class"] = classes
        for rule in stem_runs.RULES:
            keys[f"anchor {rule}"] = np.array([stem_runs.anchor(stem, rule) for stem in text.stems])
        print(f"== {text.name}: {len(text)} words, {len(lines)} lines")
        columns = columns_of(text)
        for name, key in keys.items():
            rng = streams.np_rng(SEED, "lags", unit, name)
            found = same_at_lags([key[line] for line in lines])
            drawn = {kind: [] for kind in ("line", "inner", "column", "class")}
            for kind, values in drawn.items():
                for _ in range(DRAWS):
                    if kind == "column":
                        source = np.arange(len(text))
                        for column in columns:
                            source[column] = rng.permutation(column)
                        values.append(same_at_lags([key[source[line]] for line in lines]))
                        continue
                    if kind == "class":
                        source = np.arange(len(text))
                        for line in lines:
                            for one in range(len(CLASSES)):
                                mine = line[classes[line] == one]
                                source[mine] = rng.permutation(mine)
                        values.append(same_at_lags([key[source[line]] for line in lines]))
                        continue
                    values.append(same_at_lags([key[run_lengths.reordered(line, kind, rng)] for line in lines]))
            for at, lag in enumerate(LAGS):
                words = [f"{name:<13} lag {lag}: text {found[at]:.4f}"]
                for kind, values in drawn.items():
                    mine = np.array(values)[:, at]
                    z = (found[at] - mine.mean()) / mine.std()
                    over = int((found[at] > mine).sum())
                    words.append(f"null {kind} {mine.mean():.4f} sd {mine.std():.4f} over {over} z {z:+.1f}")
                print(" | ".join(words))
        triples(text, lines, keys["anchor tall"], classes)
        print()


def class_of(stem: tuple[str, ...]) -> int:
    """The class of a stem by its first sign: 0 a tall sign, 1 `ch` / `sh`, 2 anything else."""
    return 0 if stem[0] in edit_digits.TALL else 1 if stem[0] in ("ch", "sh") else 2


def triples(text: spoj_text.Text, lines: list[np.ndarray], anchors: np.ndarray, classes: np.ndarray) -> None:
    """The triples A . B . A' of a line (module, Triples): how many, the most frequent, and their classes."""
    written: collections.Counter = collections.Counter()
    kinds: collections.Counter = collections.Counter()
    every = 0
    for line in lines:
        for a, b, c in zip(line, line[1:], line[2:]):
            every += 1
            if anchors[a] == anchors[c] != stem_runs.BARE and anchors[b] != anchors[a]:
                written[text.written[a], text.written[b], text.written[c]] += 1
                kinds[" . ".join(CLASSES[classes[at]] for at in (a, b, c))] += 1
    total = sum(written.values())
    print(f"triples A . B . A' (outer words on one anchor `tall`, the middle on another): {total} of {every} triples")
    print("   by class: " + "; ".join(f"{kind} {count / total:.3f}" for kind, count in kinds.most_common(6)))
    print(
        "   most frequent: " + "; ".join(f"{' '.join(words)} x{count}" for words, count in written.most_common(TRIPLES))
    )


def columns_of(text: spoj_text.Text) -> list[np.ndarray]:
    """Per page and place in the line the words that stand at that place in the lines of the page."""
    out = []
    for page in text.segments("line"):
        for place in range(max(len(line) for line in page)):
            out.append(np.array([line[place] for line in page if len(line) > place], dtype=np.int64))
    return out


def same_at_lags(lines: list[np.ndarray]) -> list[float]:
    """Per lag the share of pairs of words of a line that far apart with the same key (never two bare ones)."""
    out = []
    for lag in LAGS:
        same = pairs = 0
        for line in lines:
            if len(line) <= lag:
                continue
            same += int(((line[lag:] == line[:-lag]) & (line[lag:] != stem_runs.BARE)).sum())
            pairs += len(line) - lag
        out.append(same / max(1, pairs))
    return out


if __name__ == "__main__":
    main()
