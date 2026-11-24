"""
H3 for f and p: the first line of a paragraph writes p / f where other lines write k / t. Is which of the two it
writes (p or f) predictable from anything: the previous paragraph, the place of the paragraph on its page, the hand,
the language; on f66r and f49v also the sign of the column beside the line and the word of the block?

Target    the first gallows of the first line of a paragraph (p, f, t, k; a bench cph, cfh, cth, ckh counts as its
          gallows), read in EVA as written; the question is p against f, the paragraphs whose target is p or f.
Measure   mutual information (bits) between the target and each predictor, and the share a predictor gets right by
          its majority class per value, against the share of the majority class overall.
Null      the targets permuted over the paragraphs (DRAWS); one-sided p (larger) on the mutual information.
Texts     ZL everywhere (box.sources.manuscript.pages(reading="zl")); his reading where he has read (reading
          "remotefox", ZL elsewhere) as a second pass; f66r and f49v listed paragraph by paragraph with the column
          sign and the block word beside each first line (too few to test).

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/first_line_fp.py
"""

from __future__ import annotations

import math
import random
from collections import Counter
from dataclasses import dataclass

import column_common as common
from box.sources import f66r
from box.sources import manuscript

DRAWS = 5000
GALLOWS = ("p", "f", "t", "k")


@dataclass(frozen=True, slots=True)
class Paragraph:
    page: str
    locus: str
    target: str
    previous: str
    first_on_page: bool
    hand: str
    language: str


def main() -> None:
    rng = random.Random(1124)
    for reading in ("zl", "remotefox"):
        found = paragraphs(reading)
        print(
            f"\n######## reading {reading}: {len(found)} paragraphs; first gallows of the first line: {dict(Counter(p.target for p in found))}"
        )
        pf = [p for p in found if p.target in ("p", "f")]
        print(f"p or f: {len(pf)} ({dict(Counter(p.target for p in pf))})")
        for name, get in (
            ("previous paragraph's target", lambda p: p.previous),
            ("first paragraph on its page", lambda p: str(p.first_on_page)),
            ("hand", lambda p: p.hand),
            ("language", lambda p: p.language),
            ("page", lambda p: p.page),
        ):
            report(name, [p.target for p in pf], [get(p) for p in pf], rng)
            if name != "page":
                shares = {
                    value: Counter(p.target for p in pf if get(p) == value) for value in sorted({get(p) for p in pf})
                }
                print(
                    "      share of f by value: "
                    + ", ".join(f"{value} {c['f']}/{c['f'] + c['p']}" for value, c in shares.items())
                )
        print("   previous target -> target (p/f paragraphs):", dict(Counter((p.previous, p.target) for p in pf)))
    print("\n######## f66r and f49v, first lines beside the column (his reading)")
    show_columns()


def paragraphs(reading: str) -> list[Paragraph]:
    out = []
    for page in manuscript.pages(reading):
        previous = "-"
        for number, paragraph in enumerate(page.paragraphs):
            target = first_gallows(paragraph[0])
            out.append(
                Paragraph(page.name, paragraph[0][0].locus, target, previous, number == 0, page.hand, page.language)
            )
            previous = target
    return out


def first_gallows(line) -> str:
    for word in line:
        for letter in word.written:
            if letter in GALLOWS:
                return letter
    return "none"


def report(name: str, targets: list[str], predictors: list[str], rng: random.Random) -> None:
    observed = information(targets, predictors)
    null = [information(rng.sample(targets, len(targets)), predictors) for _ in range(DRAWS)]
    p = (1 + sum(n >= observed for n in null)) / (1 + DRAWS)
    right = majority_right(targets, predictors)
    base = Counter(targets).most_common(1)[0][1] / len(targets)
    print(
        f"   {name:<30} MI {observed:.3f} bits (null mean {sum(null) / DRAWS:.3f}), p {p:.3f}; right by majority per value {right:.3f} against {base:.3f}; values {len(set(predictors))}"
    )


def information(targets: list[str], predictors: list[str]) -> float:
    size = len(targets)
    joint = Counter(zip(targets, predictors))
    left, right = Counter(targets), Counter(predictors)
    return sum(c / size * math.log2(c * size / (left[t] * right[x])) for (t, x), c in joint.items())


def majority_right(targets: list[str], predictors: list[str]) -> float:
    by_value: dict[str, Counter] = {}
    for t, x in zip(targets, predictors):
        by_value.setdefault(x, Counter())[t] += 1
    return sum(c.most_common(1)[0][1] for c in by_value.values()) / len(targets)


def show_columns() -> None:
    signs = common.signs_of_line("order")
    blocks = f66r.blocks("paper")
    block_of = {locus: block.word.word.written for block in blocks for locus in block.lines}
    for number, paragraph in enumerate(manuscript.page("f66r")[0].paragraphs):
        line = paragraph[0]
        index = int(line[0].locus.split(".")[1]) - 49
        print(
            f"   f66r paragraph {number + 1} {line[0].locus}: first gallows {first_gallows(line)}; column sign {','.join(s.text for s in signs[index]) or '-'}; block word {block_of.get(line[0].locus, '-')}; first word {line[0].written}"
        )
    labels = {line[0].locus: line[0].written for line in manuscript.page("f49v", kind="L").lines()}
    for number, paragraph in enumerate(manuscript.page("f49v")[0].paragraphs):
        line = paragraph[0]
        sign = labels.get(f"f49v.{int(line[0].locus.split('.')[1]) - 1}", "-")
        print(
            f"   f49v paragraph {number + 1} {line[0].locus}: first gallows {first_gallows(line)}; column sign {sign}; first word {line[0].written}"
        )


if __name__ == "__main__":
    main()
