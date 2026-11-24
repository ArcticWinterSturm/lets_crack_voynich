"""
Is the line a planned unit or only where the writing breaks? The drift of word classes along a line by absolute and
by relative place, the extra sign before the first word, the `-m` of the last word.

Question  (a) I95: the classes of the quarters of the wheel drift along a line (E = `e` and no family of `a`, EA both,
          A the family of `a` and no `e`; I95's share of A from the first inner word to the last but one 33 -> 52 %).
          Does the drift follow the absolute place of a word (first, second ...) or its place relative to the
          length of its line? Relative: the writer knew how long the line would be before writing it. The same for
          `t` against `k` (words with one of the two gallows, benches by their gallows).
          (b) The first word of a line is `one sign + a much commoner word` more often than other words; the last
          word ends in `m`. Which signs are extra, are they signs of the row of seventeen, and are they as frequent
          as the signs of the column of f66r?
Measure   (a) inner words of the parts of lines (the first and the last word left out, as I95; the values centred by the length of their line; a part = a line or
          its piece on one side of a drawing, A35) of lines of LEAST_WORDS words and more; short lines up to the
          median length, long above it. The class score (E 0, EA 0.5, A 1) and the t share by absolute place
          (1 .. ABS_BINS-1, then ABS_BINS and more) and by relative place i / (L - 1) in ABS_BINS equal bins.
          `drift` = the slope of the score on the relative place (least squares). The decision: inside lines of one
          length (each length its own level) the slope a word along the line, pooled over the short lines and over
          the long ones; short / long is 1 for a drift by absolute place and about (L long - 1) / (L short - 1) for
          one by relative place; the planted drifts give the two ranges (10th to 90th percentile).
          (b) a word is `extra + commoner` when it has two units and more and the word without its first unit is a
          type of the same text RATIO times as common and at least LEAST_REST times; shares by place (first,
          second, inner, last); the extra signs at the first place, the share of them that are signs of the row
          (ROW), and their distance (total variation) to the signs of the f66r column against the distance of the
          first units of inner words to the column, with multinomial draws of the first units of inner words of the
          same size as the null; and against the extra signs of inner words (the same rule away from the edge), drawn
          as many. The last word: its EVA ends in `m` or `g` (g = m, canon), by place.
Null      (a) the inner words of every part shuffled among themselves (NULL_DRAWS draws): the drift with no plan.
          Planted drift (power): the score drawn as a Bernoulli of the text's mean plus a slope, by absolute or by
          relative place, the slope the size of the text's drift; the two plants' ranges of short / long must part.
Controls  (c) the same code on: Latin (the battery's held-out text, words in the 17 letters laid on the lines of the
          text: E = `e` and no `a`, A = `a` and no `e`, t against c), the text with the words of every part in
          another order, the text with its lines broken elsewhere (the words of a page run together and cut again
          into the page's line lengths dealt in another order).
Texts     his four pages (his reading, box.sources) and ZL (all pages, paragraph text); canon units, the canonical
          reading of every word.
Assumed   by the agent: LEAST_WORDS, ABS_BINS, RATIO, LEAST_REST, the classes of I95 in canon units (`e` alone, and
          `e` or a bench beside); the planted Bernoulli.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_line_plan.py > results/2026-11-24_line_plan/line_plan_run.txt
"""

from __future__ import annotations

import sys
import random
import functools
import collections
from dataclasses import dataclass

import numpy as np

from box import sources
from box.plaintext import latin17

SEED = 20261124
LEAST_WORDS = 5
ABS_BINS = 7
NULL_DRAWS = 200
PLANT_DRAWS = 100
RATIO = 3
LEAST_REST = 5
ROW = {"o", "l", "d", "r", "v", "x", "k", "m", "f", "p", "t", "y", "e"}
BENCHES = {"ch", "sh", "cth", "ckh", "cph", "cfh"}
SHOWN = 12

Units = tuple[str, ...]


def main() -> None:
    his = text_of("remotefox", sources.read_pages())
    zl = text_of("zl", None)
    print(sources.banner(sources.pages("remotefox", only=frozenset(sources.read_pages())), sources.pages("zl")))
    print(
        f"line_plan: parts of lines of {LEAST_WORDS} words and more for (a); seed {SEED}; null draws {NULL_DRAWS}, plants {PLANT_DRAWS}"
    )
    rng = random.Random(SEED)
    latin = latin_on_lines(zl, rng)
    texts = {
        "his four pages": his,
        "ZL": zl,
        "ZL, the words of a part shuffled": shuffled_parts(zl, rng),
        "ZL, the lines broken elsewhere": broken_elsewhere(zl, rng),
        "his pages, the lines broken elsewhere": broken_elsewhere(his, rng),
        "Latin on ZL's lines": latin,
    }
    print("\n(a) the drift along the line: inner words, score E 0 / EA 0.5 / A 1 (and t share among k/t words)")
    for name, text in texts.items():
        for variable in ("class", "class e+bench", "t"):
            print(describe_drift(name, text, variable, rng), flush=True)
    print("\n(b) the first and the last word")
    column = column_signs()
    print(
        f"  the signs of the f66r column ({sum(column.values())}): "
        + " ".join(f"{s} {n}" for s, n in column.most_common())
    )
    for name, text in texts.items():
        print(describe_edges(name, text, column, rng), flush=True)


@dataclass(frozen=True)
class Part:
    """The words of a line, or of its piece on one side of a drawing, in canon units; the EVA of every word; its page."""

    words: tuple[Units, ...]
    written: tuple[str, ...]
    page: str


def text_of(reading: str, pages: tuple[str, ...] | None) -> list[Part]:
    """The paragraph text (kind P) cut into parts of lines (word.part), canonical units of every word."""
    found = sources.pages(reading, only=frozenset(pages) if pages else None)
    out = []
    for page in found:
        for line in page.lines():
            by_part: dict[int, list] = collections.defaultdict(list)
            for word in line:
                by_part[word.part].append(word)
            for words in by_part.values():
                units = [tuple(word.readings(1)[0]) for word in words]
                kept = [(u, w.written) for u, w in zip(units, words) if u]
                if kept:
                    out.append(Part(tuple(u for u, _ in kept), tuple(w for _, w in kept), page.name))
    return out


def latin_on_lines(shape: list[Part], rng: random.Random) -> list[Part]:
    """The held-out Latin, words in the 17 letters, laid on the parts of the shape; EVA stands for the letters."""
    words = [
        tuple(latin17.LETTERS17[x] for x in latin17.fold(w))
        for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
        for w in line
    ]
    words = [w for w in words if w]
    out, at = [], rng.randrange(1000)
    for part in shape:
        taken = words[at : at + len(part.words)]
        at += len(part.words)
        if len(taken) < len(part.words):
            break
        out.append(Part(tuple(taken), tuple("".join(w) for w in taken), part.page))
    return out


def shuffled_parts(text: list[Part], rng: random.Random) -> list[Part]:
    out = []
    for part in text:
        order = rng.sample(range(len(part.words)), len(part.words))
        out.append(Part(tuple(part.words[k] for k in order), tuple(part.written[k] for k in order), part.page))
    return out


def broken_elsewhere(text: list[Part], rng: random.Random) -> list[Part]:
    """The words of a page run together and cut again into the page's part lengths dealt in another order."""
    by_page: dict[str, list[Part]] = collections.defaultdict(list)
    for part in text:
        by_page[part.page].append(part)
    out = []
    for page, parts in by_page.items():
        words = [w for p in parts for w in p.words]
        written = [w for p in parts for w in p.written]
        sizes = [len(p.words) for p in parts]
        rng.shuffle(sizes)
        at = 0
        for size in sizes:
            out.append(Part(tuple(words[at : at + size]), tuple(written[at : at + size]), page))
            at += size
    return out


def describe_drift(name: str, text: list[Part], variable: str, rng: random.Random) -> str:
    """(a) for one text and one variable (module, Measure, Null)."""
    rows = drift_rows(text, variable)
    if len(rows) < 50:
        return f"  {name:40s} {variable:14s} too few words ({len(rows)})"

    arr = np.array(rows, dtype=float)
    slope = drift_slope(arr)
    median = float(np.median(arr[:, 1]))
    short, long, ratio = slopes_by_length(arr, median)
    nulls = np.array([drift_slope(shuffled_rows(text, variable, rng)) for _ in range(NULL_DRAWS)])
    plants = {
        kind: np.array([slopes_by_length(planted(arr, slope, kind, rng), median)[2] for _ in range(PLANT_DRAWS)])
        for kind in ("abs", "rel")
    }
    out = [
        (
            f"  {name:40s} {variable:14s} {len(arr)} words; drift {slope:+.3f} (null {nulls.mean():+.3f} +- {nulls.std():.3f}, z {(slope - nulls.mean()) / (nulls.std() or 1e-9):+.1f});"
            f" slope a word short {short:+.4f} long {long:+.4f}, short / long {ratio:+.2f};"
            f" planted abs {np.median(plants['abs']):+.2f} [{np.percentile(plants['abs'], 10):+.2f} {np.percentile(plants['abs'], 90):+.2f}],"
            f" planted rel {np.median(plants['rel']):+.2f} [{np.percentile(plants['rel'], 10):+.2f} {np.percentile(plants['rel'], 90):+.2f}]"
        )
    ]
    for group, chosen in (("short", arr[:, 1] <= median), ("long", arr[:, 1] > median)):
        sub = arr[chosen]
        by_abs = " ".join(f"{m:.2f}" if n >= 10 else "  - " for m, n in bin_means(sub[:, 2], abs_bin(sub)))
        by_rel = " ".join(f"{m:.2f}" if n >= 10 else "  - " for m, n in bin_means(sub[:, 2], rel_bin(sub)))
        out.append(
            f"      {group:5s} (L {int(sub[:, 1].min())}..{int(sub[:, 1].max())}, {len(sub)} words) by absolute place 1..{ABS_BINS}+: {by_abs} | by relative place: {by_rel}"
        )
    return "\n".join(out)


def drift_rows(text: list[Part], variable: str) -> list[tuple[int, int, float]]:
    """(index, length, value) of every inner word of the parts of LEAST_WORDS words and more that the variable classifies."""
    out = []
    for part in text:
        length = len(part.words)
        if length < LEAST_WORDS:
            continue
        for index in range(1, length - 1):
            value = valued(part.words[index], variable)
            if value is not None:
                out.append((index, length, value))
    return out


def shuffled_rows(text: list[Part], variable: str, rng: random.Random) -> np.ndarray:
    """The inner words of every part shuffled among the inner places (module, Null)."""
    out = []
    for part in text:
        length = len(part.words)
        if length < LEAST_WORDS:
            continue
        inner = list(part.words[1:-1])
        rng.shuffle(inner)
        for index, word in enumerate(inner, 1):
            value = valued(word, variable)
            if value is not None:
                out.append((index, length, value))
    return np.array(out, dtype=float)


def planted(arr: np.ndarray, slope: float, kind: str, rng: random.Random) -> np.ndarray:
    """The values drawn anew: a Bernoulli of the mean plus the slope on the relative place, or on the absolute place scaled to the same span."""
    relative = arr[:, 0] / (arr[:, 1] - 1)
    if kind == "abs":
        span = np.median(arr[:, 1]) - 2
        relative = (arr[:, 0] - 1) / span
    p = np.clip(arr[:, 2].mean() + slope * (relative - relative.mean()), 0.01, 0.99)
    draws = np.array([rng.random() for _ in range(len(arr))])
    return np.column_stack([arr[:, 0], arr[:, 1], (draws < p).astype(float)])


def valued(word: Units, variable: str) -> float | None:
    """The class score (E 0, EA 0.5, A 1) or 1 for t and 0 for k; None where the variable does not classify the word."""
    if variable == "t":
        has_t = any(u in ("t", "cth") for u in word)
        has_k = any(u in ("k", "ckh", "c") for u in word)
        return None if has_t == has_k else float(has_t)

    has_e = "e" in word or (variable == "class e+bench" and any(u in BENCHES for u in word))
    has_a = any(u.startswith("a") for u in word)
    if not (has_e or has_a):
        return None
    return 0.5 if has_e and has_a else 1.0 if has_a else 0.0


def abs_bin(arr: np.ndarray) -> np.ndarray:
    return np.minimum(arr[:, 0], ABS_BINS).astype(int) - 1


def rel_bin(arr: np.ndarray) -> np.ndarray:
    return np.minimum((arr[:, 0] / (arr[:, 1] - 1) * ABS_BINS).astype(int), ABS_BINS - 1)


def bin_means(values: np.ndarray, bins: np.ndarray) -> list[tuple[float, int]]:
    return [
        (float(values[bins == b].mean()) if (bins == b).any() else float("nan"), int((bins == b).sum()))
        for b in range(ABS_BINS)
    ]


def slopes_by_length(arr: np.ndarray, median: float) -> tuple[float, float, float]:
    """
    The slope of the value a word along the line inside lines of one length (each length its own level), pooled over
    the short lines and over the long ones, and short / long: 1 when the drift goes by absolute place, about
    (L long - 1) / (L short - 1) when by relative place.
    """
    out = []
    for chosen in (arr[:, 1] <= median, arr[:, 1] > median):
        sub = arr[chosen]
        x, y = sub[:, 0].copy(), sub[:, 2].copy()
        for length in np.unique(sub[:, 1]):
            here = sub[:, 1] == length
            x[here] -= x[here].mean()
            y[here] -= y[here].mean()
        out.append(float((x * y).sum() / ((x * x).sum() or 1e-9)))
    return out[0], out[1], out[0] / out[1] if out[1] else float("nan")


def drift_slope(arr: np.ndarray) -> float:
    relative = arr[:, 0] / (arr[:, 1] - 1)
    return float(np.polyfit(relative, arr[:, 2], 1)[0])


def describe_edges(name: str, text: list[Part], column: collections.Counter, rng: random.Random) -> str:
    """(b) for one text (module, Measure)."""
    counts = collections.Counter(w for part in text for w in part.words)
    places = collections.defaultdict(lambda: [0, 0])
    extras: collections.Counter = collections.Counter()
    examples = []
    ends_m = collections.defaultdict(lambda: [0, 0])
    inner_first: collections.Counter = collections.Counter()
    inner_extras: collections.Counter = collections.Counter()
    for part in text:
        length = len(part.words)
        for index, (word, written) in enumerate(zip(part.words, part.written)):
            place = "first" if index == 0 else "last" if index == length - 1 else "second" if index == 1 else "inner"
            extra = is_extra(word, counts)
            places[place][0] += extra
            places[place][1] += 1
            ends_m[place][0] += written.endswith(("m", "g"))
            ends_m[place][1] += 1
            if place == "inner" and len(word) >= 2:
                inner_first[word[0]] += 1
            if extra and place == "first":
                extras[word[0]] += 1
                if len(examples) < SHOWN:
                    examples.append(f"{written}={word[0]}+{''.join(word[1:])}")
            if extra and place == "inner":
                inner_extras[word[0]] += 1
    shares = " ".join(
        f"{p} {places[p][0] / max(1, places[p][1]):.3f} ({places[p][1]})" for p in ("first", "second", "inner", "last")
    )
    m_shares = " ".join(f"{p} {ends_m[p][0] / max(1, ends_m[p][1]):.3f}" for p in ("first", "second", "inner", "last"))
    n = sum(extras.values())
    row = sum(c for s, c in extras.items() if s in ROW) / max(1, n)
    base_row = sum(c for s, c in inner_first.items() if s in ROW) / max(1, sum(inner_first.values()))
    distance = tvd(extras, column)
    base = np.array([tvd(drawn(inner_first, n, rng), column) for _ in range(NULL_DRAWS)])
    to_base = tvd(extras, inner_first)
    m = sum(inner_extras.values())
    inner_row = sum(c for s, c in inner_extras.items() if s in ROW) / max(1, m)
    inner_drawn = np.array([tvd(drawn(inner_extras, n, rng), column) for _ in range(NULL_DRAWS)])
    return "\n".join(
        [
            f"  {name}: extra + commoner (ratio {RATIO}, rest >= {LEAST_REST}) by place: {shares}",
            f"      the extra signs at the first place ({n}): "
            + " ".join(f"{s} {c}" for s, c in extras.most_common(SHOWN)),
            (
                f"      of them signs of the row {row:.2f} (first units of inner words {base_row:.2f}); total variation to the f66r column {distance:.3f},"
                f" the first units of inner words drawn as many {base.mean():.3f} +- {base.std():.3f} (z {(distance - base.mean()) / (base.std() or 1e-9):+.1f}); to the first units of inner words {to_base:.3f}"
            ),
            f"      the extra signs at inner places ({m}): "
            + " ".join(f"{s} {c}" for s, c in inner_extras.most_common(SHOWN)),
            (
                f"      of them signs of the row {inner_row:.2f}; total variation to the f66r column {tvd(inner_extras, column):.3f}; the first place's against inner extras drawn as many"
                f" {inner_drawn.mean():.3f} +- {inner_drawn.std():.3f} (z {(distance - inner_drawn.mean()) / (inner_drawn.std() or 1e-9):+.1f}); first against inner extras {tvd(extras, inner_extras):.3f}"
            ),
            f"      e.g. {', '.join(examples)}",
            f"      EVA ends in m or g by place: {m_shares}",
        ]
    )


def is_extra(word: Units, counts: collections.Counter) -> bool:
    if len(word) < 2:
        return False
    rest = counts.get(word[1:], 0)
    return rest >= LEAST_REST and rest >= RATIO * counts[word]


def tvd(one: collections.Counter, other: collections.Counter) -> float:
    a, b = sum(one.values()) or 1, sum(other.values()) or 1
    return 0.5 * sum(abs(one.get(k, 0) / a - other.get(k, 0) / b) for k in set(one) | set(other))


def drawn(counts: collections.Counter, n: int, rng: random.Random) -> collections.Counter:
    keys = list(counts)
    return collections.Counter(rng.choices(keys, weights=[counts[k] for k in keys], k=n))


@functools.cache
def column_signs() -> collections.Counter:
    """The single signs of the f66r column (sources.f66r.column, kind `sign`), a numbered sign as it stands."""
    return collections.Counter(sign.table for sign in sources.f66r.column() if sign.kind == "sign")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
