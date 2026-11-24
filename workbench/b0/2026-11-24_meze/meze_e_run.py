"""
Is the length of the run of `e` after `k` / `t` a state carried by the line? The run by the place of its word in the
line, absolute and relative; is the first word special and the rest flat, or does the run fall along the line?

Question  (the coordinator's brief of 24 Nov 2026, after run_length on the branch znak_1124: the run of `e` is a
          carrier, not spelling; a run of 2+ after `k` / `t` is commoner in the first word of a line, B +0.146,
          A +0.10, a probe without registration; `f66r.54` and `.55` have two `e` in the first word.) Here
          registered beforehand (PREDICTION, printed before any number) and with the nulls of meze_line_plan.
Words     every word of a part of a line (meze_line_plan.text_of) with a unit `k` or `t`; the run = the number of
          units `e` right after its first `k` or `t`; y = 1 for a run of 2 and more (and the mean run beside).
Measure   (1) the first word against the inner words (not first, not last): the difference of y; (2) along the line
          without the first word: the slope of y on the relative place (all words but the first); (3) absolute or
          relative place for the words but the first: meze_line_plan.slopes_by_length (short / long 1 by absolute
          place, ~1.6 by relative), the planted drifts' ranges beside; the share by absolute place 1 .. 7+.
Null      (1) and (2): the words of every part in another order (NULL_DRAWS draws), and the text with its lines broken
          elsewhere (meze_line_plan.broken_elsewhere); z against the shuffled draws.
f66r      the first word of every text line `f66r.50` .. `.81` with a `k` / `t`, paired with the sign of the column
          of the same order (sign line k with `f66r.(49 + k)`, the geometric order of data/f66r_sloupce.tsv; the other
          pairing in the repo, by colops, is not tried): its run by sign, and the share of the variance of the run the
          signs explain (eta squared) against the signs dealt anew among the lines (COLUMN_DRAWS).
Texts     ZL (every page, paragraph text), Currier A and B apart, his four pages (his reading).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_e_run.py > results/2026-11-24_line_plan/e_run_run.txt
"""

from __future__ import annotations

import sys
import random
import collections

import numpy as np

from box import sources

import meze_line_plan as line_plan

SEED = 20261124
NULL_DRAWS = 200
COLUMN_DRAWS = 2000
GALLOWS = ("k", "t")
PREDICTION = """\
Prediction (written before the run):
  (1) the first word has more runs of 2+ than the inner words, by about +0.10 to +0.15 (A and B), over the
      shuffled lines by z >= 3; the lines broken elsewhere lose it.
  (2) without the first word the run does not fall along the line: slope within +-0.05, z under 2 (the agent's
      guess: the first word is special, the rest flat).
  (3) with no slope there is nothing to place: short / long undecided.
  f66r: 32 lines, about 20 first words with k / t; no association is expected to stand (eta squared within the
      dealt signs' range)."""


def main() -> None:
    rng = random.Random(SEED)
    zl = line_plan.text_of("zl", None)
    his = line_plan.text_of("remotefox", sources.read_pages())
    print(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages()))))
    print(f"e_run: the run of e after the first k / t of a word; null draws {NULL_DRAWS}; seed {SEED}")
    print(PREDICTION, flush=True)
    language = {page.name: page.language for page in sources.pages("zl")}
    texts = {
        "ZL": zl,
        "ZL, Currier A": [p for p in zl if language.get(p.page) == "A"],
        "ZL, Currier B": [p for p in zl if language.get(p.page) == "B"],
        "his four pages": his,
    }
    for name, text in texts.items():
        print(describe(name, text, rng), flush=True)
        print(
            describe(f"{name}, lines broken elsewhere", line_plan.broken_elsewhere(text, rng), rng, short=True),
            flush=True,
        )
    print(describe_column(rng))


def runs_of(text: list[line_plan.Part]) -> list[tuple[int, int, float, int]]:
    """(index, length, y, run) of every word with `k` / `t`."""
    out = []
    for part in text:
        for index, word in enumerate(part.words):
            run = run_after_gallows(word)
            if run is not None:
                out.append((index, len(part.words), float(run >= 2), run))
    return out


def run_after_gallows(word: tuple[str, ...]) -> int | None:
    for at, unit in enumerate(word):
        if unit in GALLOWS:
            run = 0
            while at + 1 + run < len(word) and word[at + 1 + run] == "e":
                run += 1
            return run
    return None


def measured(rows: np.ndarray) -> tuple[float, float]:
    """(1) first minus inner and (2) the slope along the line without the first word."""
    first = rows[rows[:, 0] == 0]
    inner = rows[(rows[:, 0] > 0) & (rows[:, 0] < rows[:, 1] - 1)]
    rest = rows[(rows[:, 0] > 0) & (rows[:, 1] > 2)]
    relative = (rest[:, 0] - 1) / (rest[:, 1] - 2)
    slope = float(np.polyfit(relative, rest[:, 2], 1)[0]) if len(rest) > 2 else float("nan")
    return float(first[:, 2].mean() - inner[:, 2].mean()), slope


def describe(name: str, text: list[line_plan.Part], rng: random.Random, short: bool = False) -> str:
    rows = np.array(runs_of(text), dtype=float)
    excess, slope = measured(rows)
    nulls = np.array(
        [measured(np.array(runs_of(line_plan.shuffled_parts(text, rng)), dtype=float)) for _ in range(NULL_DRAWS)]
    )
    z = (np.array([excess, slope]) - nulls.mean(0)) / nulls.std(0)
    head = (
        f"  {name}: {len(rows)} words; first - inner {excess:+.3f} (shuffled {nulls[:, 0].mean():+.3f} +- {nulls[:, 0].std():.3f}, z {z[0]:+.1f});"
        f" slope without the first word {slope:+.3f} (shuffled {nulls[:, 1].mean():+.3f} +- {nulls[:, 1].std():.3f}, z {z[1]:+.1f})"
    )
    if short:
        return head
    by_place = []
    for place in range(8):
        chosen = rows[np.minimum(rows[:, 0], 7) == place]
        by_place.append(f"{chosen[:, 2].mean():.2f} ({len(chosen)})" if len(chosen) else "-")
    mean_run = " ".join(
        f"{rows[np.minimum(rows[:, 0], 7) == p][:, 3].mean():.2f}"
        for p in range(8)
        if (np.minimum(rows[:, 0], 7) == p).any()
    )
    rest = rows[(rows[:, 0] > 0) & (rows[:, 0] < rows[:, 1] - 1) & (rows[:, 1] >= line_plan.LEAST_WORDS)]
    median = float(np.median(rest[:, 1])) if len(rest) else 0.0
    shorts, longs, ratio = line_plan.slopes_by_length(rest, median) if len(rest) > 50 else (float("nan"),) * 3
    plants = {
        kind: np.array(
            [line_plan.slopes_by_length(line_plan.planted(rest, 0.2, kind, rng), median)[2] for _ in range(100)]
        )
        for kind in ("abs", "rel")
    }
    return "\n".join(
        [
            head,
            f"      share of runs 2+ by place 1 .. 8+ (words): {' '.join(by_place)}",
            f"      mean run by place: {mean_run}",
            (
                f"      inner words of parts of {line_plan.LEAST_WORDS}+: slope a word short {shorts:+.4f} long {longs:+.4f}, short / long {ratio:+.2f};"
                f" planted (slope 0.2) abs {np.median(plants['abs']):+.2f} [{np.percentile(plants['abs'], 10):+.2f} {np.percentile(plants['abs'], 90):+.2f}],"
                f" rel {np.median(plants['rel']):+.2f} [{np.percentile(plants['rel'], 10):+.2f} {np.percentile(plants['rel'], 90):+.2f}]"
            ),
        ]
    )


def describe_column(rng: random.Random) -> str:
    """f66r: the run of the first word of a line by the sign of the column (module, f66r)."""
    signs = {sign.line: sign.table for sign in sources.f66r.column() if sign.kind == "sign"}
    pairs = []
    for line in sources.f66r.lines():
        number = int(line[0].locus.split(".")[1])
        sign = signs.get(number - 49)
        run = run_after_gallows(tuple(line[0].readings(1)[0]))
        if sign is not None and run is not None:
            pairs.append((line[0].locus, line[0].written, sign, run))
    runs = np.array([run for *_, run in pairs], dtype=float)
    labels = [sign for _, _, sign, _ in pairs]
    observed = eta_squared(runs, labels)
    dealt = np.array([eta_squared(runs, rng.sample(labels, len(labels))) for _ in range(COLUMN_DRAWS)])
    by_sign: dict[str, list[int]] = collections.defaultdict(list)
    for _, _, sign, run in pairs:
        by_sign[sign].append(run)
    return "\n".join(
        [
            f"  f66r: {len(pairs)} first words with k / t paired with the column sign of the same order: "
            + ", ".join(f"{locus} {written} ({sign}) {run}" for locus, written, sign, run in pairs),
            "    the run by sign: "
            + ", ".join(
                f"{sign} {np.mean(r):.2f} ({len(r)})"
                for sign, r in sorted(by_sign.items(), key=lambda item: -len(item[1]))
            ),
            f"    eta squared {observed:.3f}; signs dealt anew {dealt.mean():.3f} +- {dealt.std():.3f}, as high or higher in {(dealt >= observed).mean():.3f} of {COLUMN_DRAWS}",
        ]
    )


def eta_squared(values: np.ndarray, labels: list[str]) -> float:
    total = float(((values - values.mean()) ** 2).sum()) or 1e-9
    within = 0.0
    for label in set(labels):
        chosen = values[[k for k, other in enumerate(labels) if other == label]]
        within += float(((chosen - chosen.mean()) ** 2).sum())
    return 1 - within / total


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
