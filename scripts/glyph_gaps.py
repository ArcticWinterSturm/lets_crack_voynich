"""
Do single glyphs in the running text stand apart, as the marks on the wheel of f57v do?

One word in thirty of the paragraph text is a single glyph, and half of them have a space the transliteration
marks as uncertain. On f57v the marks stand three to six times as far from their neighbours as glyphs inside
a word do. If single glyphs of the text are marks of the same kind, the gaps round them on the scans should
be as wide as gaps between words; if they are pieces of words cut off by a doubtful space, as narrow as gaps
inside words.

Measure   For every line with an outline (data/line_boxes, pages with the status ok, lines in one piece) the
          ink inside the outline is summed by column and the runs of empty columns are the gaps, in units of
          the pitch of the lines of the page. The line is aligned by the spaces the transliteration is sure
          of only: as many of the widest gaps as there are sure spaces. Inside every stretch between two sure
          spaces the widest gaps left are taken for its uncertain spaces (so an uncertain space is measured at
          its widest reading), and the widest gap left after that is the widest gap inside a word.
Check     The method is worth something only if the spaces the transliteration calls uncertain come out
          narrower than the sure ones and wider than gaps inside words. Lines where the sure spaces do not
          stand out (the narrowest taken gap under CLEAR times the widest gap left) are counted apart.
Compared  Gaps next to a single glyph against gaps between words of two glyphs and more, sure and uncertain
          apart, by hand. And the share of single glyphs that stand apart on both sides (both gaps at least
          as wide as the median sure gap of their line), next to the same share for words of two glyphs and
          more. An uncertain space cannot come out wider than the narrowest sure gap of its line: it is picked
          from the gaps left after the sure ones. So the share "apart on both sides" mostly counts how many
          glyphs have both spaces sure in the transliteration (review of 7 Oct 2026); the last block of the
          output therefore takes only glyphs and words with both spaces sure and compares those.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/glyph_gaps.py > glyph_gaps_run.txt
"""

from __future__ import annotations

import json
import numpy
import corpus
import statistics
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from collections import defaultdict
from dataclasses import dataclass

BOXES = Path("line_boxes")
SCANS = Path("scans")
INK = 0.72
EMPTY = 1
CLEAR = 1.3
LEAST_WORDS = 3


@dataclass
class Gap:
    hand: str
    sure: bool
    single: bool
    width: float
    line_gap: float
    clear: bool


def main() -> None:
    words = transliteration()
    gaps: list[Gap] = []
    inside: dict[str, list[float]] = defaultdict(list)
    singles: dict[str, list[tuple[bool, bool]]] = defaultdict(list)
    others: dict[str, list[tuple[bool, bool]]] = defaultdict(list)
    sure_singles: list[tuple[float, float]] = []
    sure_others: list[tuple[float, float]] = []
    lines = 0
    for path in sorted(BOXES.glob("*.json")):
        boxes = json.loads(path.read_text())
        scan = numpy.asarray(Image.open(SCANS / boxes["scan"]).convert("L"), dtype=float)
        for page in boxes["pages"]:
            if page["status"] != "ok":
                continue

            for line in page["lines"]:
                tokens = words.get(line["locus"])
                if not tokens or len(line["polygons"]) != 1 or len(tokens) < LEAST_WORDS:
                    continue

                measured = measure(scan, line["polygons"][0], page["pitch"], tokens)
                if measured is None:
                    continue

                lines += 1
                line_gaps, widest_inside, clear = measured
                sure = [width for width, certain in line_gaps if certain]
                middle = statistics.median(sure)
                inside[page["hand"]].extend(widest_inside)
                for k, (width, certain) in enumerate(line_gaps):
                    alone = len(tokens[k][0]) == 1 or len(tokens[k + 1][0]) == 1
                    gaps.append(Gap(page["hand"], certain, alone, width, middle, clear))
                for k, (glyphs, _) in enumerate(tokens):
                    if 0 < k < len(tokens) - 1:
                        apart = (line_gaps[k - 1][0] >= middle, line_gaps[k][0] >= middle)
                        (singles if len(glyphs) == 1 else others)[page["hand"]].append(apart)
                        if line_gaps[k - 1][1] and line_gaps[k][1] and middle > 0:
                            (sure_singles if len(glyphs) == 1 else sure_others).append((line_gaps[k - 1][0] / middle, line_gaps[k][0] / middle))

    print(f"lines measured: {lines}; gaps: {len(gaps)}; in clear lines: {sum(gap.clear for gap in gaps)}")
    for hands in ("123", "1", "2", "3"):
        chosen = [gap for gap in gaps if gap.hand in hands]
        report(f"hands {hands}", chosen, [width for hand in hands for width in inside[hand]], [pair for hand in hands for pair in singles[hand]], [pair for hand in hands for pair in others[hand]])
    report("hands 123, clear lines only", [gap for gap in gaps if gap.clear], [width for widths in inside.values() for width in widths], [], [])
    print("\n=== hands 123, only glyphs and words with both spaces sure in the transliteration (gaps in units of the median sure gap of the line)")
    for label, found in (("single glyphs inside lines", sure_singles), ("words of two glyphs and more inside lines", sure_others)):
        narrower = sorted(min(pair) for pair in found)
        wider = sorted(max(pair) for pair in found)
        print(f"  {label}: {len(found)}; apart on both sides {sum(1 for pair in found if min(pair) >= 1) / len(found):.0%}; the narrower of its two gaps: median {statistics.median(narrower):.2f}, lower quarter {narrower[len(narrower) // 4]:.2f}, under a half of the sure gap {sum(1 for gap in narrower if gap < 0.5) / len(found):.0%}; the wider: median {statistics.median(wider):.2f}")


def transliteration() -> dict[str, list[tuple[tuple[str, ...], str]]]:
    """
    For every locus of the paragraph text in one piece its words as glyphs, each with the space after it.
    """
    lines: dict[str, list] = defaultdict(list)
    broken = set()
    for token in corpus.tokens():
        if token.kind != "P":
            continue

        locus = f"{token.page}.{token.locus}"
        if "/" in (token.before, token.after):
            broken.add(locus)
        lines[locus].append((corpus.glyphs_of(token.written, False), token.after))
    return {locus: tokens for locus, tokens in lines.items() if locus not in broken}


def measure(scan: numpy.ndarray, polygon: list[list[int]], pitch: float, tokens: list) -> tuple[list[tuple[float, bool]], list[float], bool] | None:
    """
    The gaps of one line in the order of the spaces of the transliteration (width in pitches, sure or not),
    the widest gap inside a word for every stretch that has no uncertain space, and whether the sure spaces
    stand out. None when the line has fewer gaps than spaces.
    """
    runs = empty_runs(scan, polygon)
    spaces = [after == "." for _, after in tokens[:-1]]
    if len(runs) < len(spaces) or not any(spaces):
        return None

    by_width = sorted(runs, key=lambda run: -run[1])
    taken = sorted(by_width[: sum(spaces)])
    left = sorted(by_width[sum(spaces) :])
    clear = not left or taken and min(width for _, width in taken) >= CLEAR * max(width for _, width in left)
    edges = [0.0] + [start for start, _ in taken] + [float("inf")]
    line_gaps: list[tuple[float, bool]] = []
    widest_inside: list[float] = []
    stretch = 0
    pending = 0
    for certain in [*spaces, True]:
        if not certain:
            pending += 1
            continue

        within = sorted((width for start, width in left if edges[stretch] < start < edges[stretch + 1]), reverse=True)
        line_gaps += [(width / pitch, False) for width in (within + [0.0] * pending)[:pending]]
        if len(within) > pending:
            widest_inside.append(within[pending] / pitch)
        if stretch < len(taken):
            line_gaps.append((taken[stretch][1] / pitch, True))
        stretch += 1
        pending = 0

    return line_gaps, widest_inside, bool(clear)


def empty_runs(scan: numpy.ndarray, polygon: list[list[int]]) -> list[tuple[int, int]]:
    """
    The runs of columns without ink between the first and the last ink of the line: start and width in pixels.
    """
    xs = [point[0] for point in polygon]
    ys = [point[1] for point in polygon]
    left, top, right, bottom = min(xs), min(ys), max(xs), max(ys)
    mask = Image.new("L", (right - left + 1, bottom - top + 1), 0)
    ImageDraw.Draw(mask).polygon([(x - left, y - top) for x, y in polygon], fill=1)
    inside = numpy.asarray(mask, dtype=bool)
    piece = scan[top : bottom + 1, left : right + 1]
    if piece.shape != inside.shape or not inside.any():
        return []

    dark = (piece < INK * numpy.median(piece[inside])) & inside
    columns = dark.sum(axis=0) >= EMPTY
    inked = numpy.flatnonzero(columns)
    if len(inked) < 2:
        return []

    runs: list[tuple[int, int]] = []
    start = None
    for x in range(inked[0], inked[-1] + 1):
        if not columns[x] and start is None:
            start = x
        if columns[x] and start is not None:
            runs.append((start, x - start))
            start = None
    return runs


def report(name: str, gaps: list[Gap], inside: list[float], singles: list[tuple[bool, bool]], others: list[tuple[bool, bool]]) -> None:
    print(f"\n=== {name}")
    for label, sure in (("sure space", True), ("uncertain space", False)):
        for kind, alone in (("between words", False), ("next to a single glyph", True)):
            widths = [gap.width for gap in gaps if gap.sure == sure and gap.single == alone]
            ratios = [gap.width / gap.line_gap for gap in gaps if gap.sure == sure and gap.single == alone and gap.line_gap > 0]
            if widths:
                print(f"  {label:16} {kind:24} {len(widths):6}  median {statistics.median(widths):.3f} pitch  of the sure gap of the line {statistics.median(ratios):.2f}  as wide as it or wider {sum(ratio >= 1 for ratio in ratios) / len(ratios):.0%}")
    if inside:
        print(f"  widest gap inside a word, per stretch          {len(inside):6}  median {statistics.median(inside):.3f} pitch")
    for label, words in (("single glyphs inside lines", singles), ("words of two glyphs and more inside lines", others)):
        if words:
            both = sum(1 for before, after in words if before and after) / len(words)
            only_before = sum(1 for before, after in words if before and not after) / len(words)
            only_after = sum(1 for before, after in words if after and not before) / len(words)
            print(f"  {label}: {len(words)}; apart on both sides {both:.0%}, only from the word before {only_before:.0%}, only from the word after {only_after:.0%}, on neither {1 - both - only_before - only_after:.0%}")


if __name__ == "__main__":
    main()
