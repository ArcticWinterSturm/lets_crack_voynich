"""
Is the space between words an output of a rule over the stream of signs?

RemoteFox 8 Nov 2026 (remotefox/loupani_obalky_teorie.toml): the whole of Voynichese can be poured together and a
fairly primitive model restores the spaces between words with nearly 100 % success. A line is poured into the
stream of its signs (the canon units of box.sources: ch, sh, a bench, the a family as one sign each) and the
simplest rules put the spaces back:

  pair    the sign before and the sign after the gap (a table of pairs);
  window  two signs on each side, backed off to the pair where the window was not seen;
  ngram   three signs on each side, backed off to two and to one.

A rule puts a space where the training text has one in more than half of the gaps with that context. It learns on
some pages and is measured on others: the precision and recall of the borders and the share of words given back
whole (both edges found, no false border inside).

Words    ZL (every page of paragraphs, pages alternately in two halves, each half measured by a rule learnt on the
         other); his pages f49v (remotefox/cteni) and f66r (papir_prepis.txt) measured by a rule learnt on ZL
         without them. A gap at a drawing (/) cuts the line in two; an uncertain space (,) counts as a space and
         its recall is shown apart.
Control  the same code on Latin and Middle High German folded into the 17 classes of the row (latin17.fold), with
         their spaces, and on Latin in its own letters; the null is ZL with the spaces dealt anew in every line,
         keeping the lengths of the line's words (shuffled).
show     the pair rule learnt on ZL without f66r as lists (after which sign always or never a space, before which
         sign always or never) and its mistakes: every line of f66r, the shape of the mistakes over ZL (edge of the
         line, bench, l inside a word, the border of two neighbouring items of ring 1).
rings    the pair, window and ngram rule learnt on all the text laid on the rings 1, 3, 4 read as one stream round
         the wheel: does it put the spaces at the borders of the items? Null: the items in new orders.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/spaces_rule.py measure
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/spaces_rule.py show
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/spaces_rule.py rings --orders 200
"""

from __future__ import annotations

import random
import argparse
import functools
import itertools
import collections
from dataclasses import dataclass

import numpy as np

from box import sources
from box.battery import models
from box.plaintext import latin17

HIS_PAGES = ("f49v", "f66r")
RULES = {"pair": 1, "window": 2, "ngram": 3}
LEAST_SEEN = 2
CORPUS_WORDS = 35000
LINE_BLOCK = 50
SEED = 24
BENCHES = ("ckh", "cth", "cph", "cfh")
ALWAYS = 0.95
NEVER = 0.05
LEAST_SIGN = 20
EDGE = "^"
END = "$"

Sign = str
Word = tuple[Sign, ...]
Line = list[Word]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("measure")
    commands.add_parser("show")
    rings_command = commands.add_parser("rings")
    rings_command.add_argument("--orders", type=int, default=200)
    args = parser.parse_args()
    print(sources.banner(sources.pages(reading="zl")))
    {"measure": measure, "show": show, "rings": rings}[args.command](args)


def measure(args: argparse.Namespace) -> None:
    zl = zl_pages()
    texts = {
        "ZL, pages in two halves": halves_of_pages(zl),
        "his f49v (rule from ZL without f49v, f66r)": his_page_test(zl, his_lines("f49v")),
        "his f66r paper (rule from ZL without f49v, f66r)": his_page_test(zl, f66r_paper()),
        "null: ZL, spaces dealt anew keeping word lengths": halves_of_pages(dealt_pages(zl)),
        "Latin, 17 classes": halves_of_blocks(language_lines("latin", fold=True)),
        "MHG, 17 classes": halves_of_blocks(language_lines("mhg", fold=True)),
        "Latin, own letters": halves_of_blocks(language_lines("latin", fold=False)),
    }
    print("text | rule | gaps | spaces | precision | recall | words whole | recall of uncertain spaces (,)")
    for name, splits in texts.items():
        for rule, width in RULES.items():
            score = Score()
            for train, test in splits:
                table = learn(train)
                for line in test:
                    score.add(line, predict(table, line.stream, width))
            print(f"{name:52s} | {rule:6s} | {score.describe()}", flush=True)


def show(args: argparse.Namespace) -> None:
    zl = zl_pages()
    train = [line for page, lines in zl.items() if page not in HIS_PAGES for line in lines]
    table = learn(train)
    print(f"the pair rule learnt on ZL without {', '.join(HIS_PAGES)}: {len(train)} lines")
    print_rule_lists(table)
    print("\n== f66r (paper), line by line: as written | as the pair rule cuts it; ! marks a line it gets wrong")
    for line in f66r_paper():
        cut = predict(table, line.stream, 1)
        mark = "!" if cut != line.spaces else " "
        print(f"{mark} {line.locus:9s} {spell(line.stream, line.spaces)}\n            {spell(line.stream, cut)}")
    print_mistake_shapes(zl)


def rings(args: argparse.Namespace) -> None:
    zl = zl_pages()
    train = [line for page, lines in zl.items() if page not in HIS_PAGES for line in lines]
    train += [line for page in HIS_PAGES for line in (f66r_paper() if page == "f66r" else his_lines(page))]
    table = learn(train)
    rng = random.Random(SEED)
    print(f"rules learnt on ZL without {', '.join(HIS_PAGES)} and his two pages: {len(train)} lines")
    print(
        "ring | rule | items | borders of items | spaces put | on a border | precision | recall | items whole || new orders: recall mean (range), at least as high | precision mean, at least as high"
    )
    for ring in (1, 3, 4):
        items = ring_items(ring)
        for rule, width in RULES.items():
            own = ring_score(table, items, width)
            nulls = [ring_score(table, rng.sample(items, len(items)), width) for _ in range(args.orders)]
            recalls = [null.recall for null in nulls]
            precisions = [null.precision for null in nulls]
            print(
                f"ring {ring} | {rule:6s} | {len(items):3d} | {own.borders:3d} | {own.put:3d} | {own.hit:3d} | {own.precision:.2f} | {own.recall:.2f} | {own.whole:3d}"
                f" || {np.mean(recalls):.2f} ({min(recalls):.2f}-{max(recalls):.2f}), {sum(one >= own.recall for one in recalls)}/{args.orders}"
                f" | {np.mean(precisions):.2f}, {sum(one >= own.precision for one in precisions)}/{args.orders}",
                flush=True,
            )
        stream, spaces = ring_stream(items)
        print(f"   ring {ring} as drawn (items):  {spell(stream, spaces)}")
        print(f"   ring {ring} cut by the pair rule: {spell(stream, predict(table, stream, 1, round_wheel=True))}")
        print(f"   ring {ring} cut by the ngram rule: {spell(stream, predict(table, stream, 3, round_wheel=True))}")


@dataclass
class TextLine:
    """A line as the stream of its signs, a space or not at every gap, which gaps are uncertain spaces (,)."""

    locus: str
    stream: tuple[Sign, ...]
    spaces: tuple[bool, ...]
    uncertain: tuple[bool, ...]
    starts: tuple[int, ...]

    @classmethod
    def of(cls, locus: str, words: Line, uncertain_before: list[bool]) -> TextLine:
        stream, spaces, uncertain, starts = [], [], [], []
        for number, word in enumerate(words):
            if number:
                spaces.append(True)
                uncertain.append(uncertain_before[number])
            starts.append(len(stream))
            for at, sign in enumerate(word):
                if at:
                    spaces.append(False)
                    uncertain.append(False)
                stream.append(sign)
        return cls(locus, tuple(stream), tuple(spaces), tuple(uncertain), tuple(starts))


class Score:
    def __init__(self) -> None:
        self.gaps = self.spaces = self.put = self.hit = 0
        self.words = self.whole = 0
        self.uncertain = self.uncertain_hit = 0

    def add(self, line: TextLine, cut: tuple[bool, ...]) -> None:
        self.gaps += len(cut)
        self.spaces += sum(line.spaces)
        self.put += sum(cut)
        self.hit += sum(a and b for a, b in zip(line.spaces, cut))
        self.uncertain += sum(line.uncertain)
        self.uncertain_hit += sum(a and b for a, b in zip(line.uncertain, cut))
        self.words += len(line.starts)
        self.whole += whole_words(line.spaces, cut)

    def describe(self) -> str:
        precision = self.hit / self.put if self.put else 0.0
        recall = self.hit / self.spaces if self.spaces else 0.0
        uncertain = f"{self.uncertain_hit / self.uncertain:.2f} of {self.uncertain}" if self.uncertain else "-"
        return f"{self.gaps:7d} | {self.spaces:6d} | {precision:.3f} | {recall:.3f} | {self.whole / self.words:.3f} of {self.words} | {uncertain}"


def whole_words(spaces: tuple[bool, ...], cut: tuple[bool, ...]) -> int:
    """The words of `spaces` that `cut` gives back whole: both edges a border of the cut, no border inside."""
    edges = [-1] + [at for at, space in enumerate(spaces) if space] + [len(spaces)]
    whole = 0
    for left, right in itertools.pairwise(edges):
        left_ok = left == -1 or cut[left]
        right_ok = right == len(spaces) or cut[right]
        if left_ok and right_ok and not any(cut[left + 1 : right]):
            whole += 1
    return whole


def learn(lines: list[TextLine]) -> dict[int, dict[tuple, list[int]]]:
    """For every width 1 to 3 the counts of gaps with and without a space by the signs around the gap."""
    table: dict[int, dict[tuple, list[int]]] = {
        width: collections.defaultdict(lambda: [0, 0]) for width in RULES.values()
    }
    for line in lines:
        for width in RULES.values():
            for at, space in enumerate(line.spaces):
                table[width][context(line.stream, at, width)][space] += 1
    return table


def predict(
    table: dict[int, dict[tuple, list[int]]], stream: tuple[Sign, ...], width: int, round_wheel: bool = False
) -> tuple[bool, ...]:
    """A space at every gap whose context, backed off from `width` to one sign each side, was a space in most cases."""
    gaps = len(stream) if round_wheel else len(stream) - 1
    out = []
    for at in range(gaps):
        decided = False
        for size in range(width, 0, -1):
            no, yes = table[size].get(context(stream, at, size, round_wheel), (0, 0))
            if no + yes >= (LEAST_SEEN if size > 1 else 1):
                out.append(yes > no)
                decided = True
                break
        if not decided:
            out.append(False)
    return tuple(out)


def context(stream: tuple[Sign, ...], at: int, width: int, round_wheel: bool = False) -> tuple:
    """The `width` signs before the gap after stream[at] and the `width` signs after it; edges of a line marked."""
    size = len(stream)
    if round_wheel:
        return tuple(stream[(at - width + 1 + k) % size] for k in range(width)), tuple(
            stream[(at + 1 + k) % size] for k in range(width)
        )
    left = tuple(stream[k] if k >= 0 else EDGE for k in range(at - width + 1, at + 1))
    right = tuple(stream[k] if k < size else END for k in range(at + 1, at + 1 + width))
    return left, right


def halves_of_pages(pages: dict[str, list[TextLine]]) -> list[tuple[list[TextLine], list[TextLine]]]:
    names = sorted(pages)
    halves = [[line for name in names[side::2] for line in pages[name]] for side in (0, 1)]
    return [(halves[0], halves[1]), (halves[1], halves[0])]


def halves_of_blocks(lines: list[TextLine]) -> list[tuple[list[TextLine], list[TextLine]]]:
    blocks = [lines[at : at + LINE_BLOCK] for at in range(0, len(lines), LINE_BLOCK)]
    halves = [[line for block in blocks[side::2] for line in block] for side in (0, 1)]
    return [(halves[0], halves[1]), (halves[1], halves[0])]


def his_page_test(zl: dict[str, list[TextLine]], test: list[TextLine]) -> list[tuple[list[TextLine], list[TextLine]]]:
    return [([line for page, lines in zl.items() if page not in HIS_PAGES for line in lines], test)]


@functools.cache
def zl_pages() -> dict[str, list[TextLine]]:
    """The lines of paragraphs of ZL by page, every line cut at a drawing (/)."""
    out: dict[str, list[TextLine]] = collections.defaultdict(list)
    for line in sources.lines(reading="zl"):
        out[line[0].page].extend(text_lines(line))
    return dict(out)


def his_lines(page: str) -> list[TextLine]:
    return [one for line in sources.lines(only=frozenset({page})) for one in text_lines(line)]


def f66r_paper() -> list[TextLine]:
    return [one for line in sources.f66r.lines("paper") for one in text_lines(line)]


def text_lines(line: list[sources.Word]) -> list[TextLine]:
    """The line in the canon units of each word's first reading, cut into parts at a drawing (/)."""
    out, words, uncertain = [], [], []
    for word in line:
        units = word.readings()[0] if word.written else ()
        if word.before == "/" and words:
            out.append(TextLine.of(line[0].locus, words, uncertain))
            words, uncertain = [], []
        if units:
            words.append(tuple(units))
            uncertain.append(word.before == ",")
    if words:
        out.append(TextLine.of(line[0].locus, words, uncertain))
    return [one for one in out if one.stream]


def dealt_pages(pages: dict[str, list[TextLine]]) -> dict[str, list[TextLine]]:
    """Every line with its spaces dealt anew: the same stream, the lengths of its words in a new order."""
    rng = random.Random(SEED)
    out = {}
    for name, lines in pages.items():
        out[name] = []
        for line in lines:
            edges = list(line.starts) + [len(line.stream)]
            lengths = [b - a for a, b in itertools.pairwise(edges)]
            rng.shuffle(lengths)
            words, at = [], 0
            for length in lengths:
                words.append(line.stream[at : at + length])
                at += length
            out[name].append(TextLine.of(line.locus, words, [False] * len(words)))
    return out


def language_lines(language: str, fold: bool) -> list[TextLine]:
    """About CORPUS_WORDS words of a period corpus by line, folded into the 17 classes of the row or in its letters."""
    out, taken = [], 0
    for number, line in enumerate(sources.corpora.words(language, tokenizer="model")):
        words = []
        for word in line:
            signs = tuple(str(one) for one in latin17.fold(word)) if fold else tuple(models.latin_letters(word.lower()))
            if signs:
                words.append(signs)
        if words:
            out.append(TextLine.of(f"{language}.{number}", words, [False] * len(words)))
            taken += len(words)
        if taken >= CORPUS_WORDS:
            break
    return out


def print_rule_lists(table: dict[int, dict[tuple, list[int]]]) -> None:
    after: dict[Sign, list[int]] = collections.defaultdict(lambda: [0, 0])
    before: dict[Sign, list[int]] = collections.defaultdict(lambda: [0, 0])
    for ((left,), (right,)), (no, yes) in table[1].items():
        after[left][0] += no
        after[left][1] += yes
        before[right][0] += no
        before[right][1] += yes
    for name, counts in (("after", after), ("before", before)):
        shares = {
            sign: yes / (no + yes)
            for sign, (no, yes) in counts.items()
            if no + yes >= LEAST_SIGN and sign not in (EDGE, END)
        }
        always = sorted((sign for sign, share in shares.items() if share >= ALWAYS), key=lambda sign: -shares[sign])
        never = sorted((sign for sign, share in shares.items() if share <= NEVER), key=lambda sign: shares[sign])
        middle = sorted(
            (sign for sign, share in shares.items() if NEVER < share < ALWAYS), key=lambda sign: -shares[sign]
        )
        print(
            f"\n{name} the sign, a space always (>= {ALWAYS}): {' '.join(f'{sign} {shares[sign]:.2f}' for sign in always)}"
        )
        print(
            f"{name} the sign, a space never (<= {NEVER}): {' '.join(f'{sign} {shares[sign]:.2f}' for sign in never)}"
        )
        print(
            f"{name} the sign, it depends on the other side: {' '.join(f'{sign} {shares[sign]:.2f}' for sign in middle)}"
        )
    print(
        "\nthe pair rule for the signs it depends on: left sign: a space before | no space before (pairs seen at least 5 times)"
    )
    middle_left = [
        sign for sign, (no, yes) in after.items() if no + yes >= LEAST_SIGN and NEVER < yes / (no + yes) < ALWAYS
    ]
    for left in sorted(middle_left, key=lambda sign: -sum(after[sign])):
        rows = [(right, no, yes) for ((one,), (right,)), (no, yes) in table[1].items() if one == left and no + yes >= 5]
        spaced = " ".join(f"{right}" for right, no, yes in sorted(rows, key=lambda row: -(row[1] + row[2])) if yes > no)
        joined = " ".join(
            f"{right}" for right, no, yes in sorted(rows, key=lambda row: -(row[1] + row[2])) if yes <= no
        )
        print(f"  {left:5s}: {spaced} | {joined}")


def print_mistake_shapes(zl: dict[str, list[TextLine]]) -> None:
    """Over ZL in two halves: the mistakes of the pair rule by kind of gap, against the share of such gaps."""
    borders = ring_one_borders()
    kinds = (
        "first gap of a line",
        "last gap of a line",
        "next to a bench",
        "l inside a word",
        "a border of ring 1 items",
    )
    gaps: collections.Counter = collections.Counter()
    missed: collections.Counter = collections.Counter()
    extra: collections.Counter = collections.Counter()
    by_pair: dict[str, collections.Counter] = {"missed": collections.Counter(), "extra": collections.Counter()}
    examples: dict[tuple, list[str]] = collections.defaultdict(list)
    pair_gaps: collections.Counter = collections.Counter()
    pair_errors: collections.Counter = collections.Counter()
    for train, test in halves_of_pages(zl):
        table = learn(train)
        for line in test:
            cut = predict(table, line.stream, 1)
            for at, (truth, put) in enumerate(zip(line.spaces, cut)):
                pair = (line.stream[at], line.stream[at + 1])
                shapes = gap_shapes(line, at, borders)
                gaps["all"] += 1
                pair_gaps[pair] += 1
                pair_errors[pair] += truth != put
                for shape in shapes:
                    gaps[shape] += 1
                if truth == put:
                    continue

                kind = "missed" if truth else "extra"
                (missed if truth else extra)["all"] += 1
                for shape in shapes:
                    (missed if truth else extra)[shape] += 1
                by_pair[kind][pair] += 1
                if len(examples[(kind, pair)]) < 4:
                    examples[(kind, pair)].append(
                        f"{line.locus} {spell(line.stream, line.spaces, around=at)} -> {spell(line.stream, cut, around=at)}"
                    )
    print(
        "\n== mistakes of the pair rule over ZL (two halves): kind of gap | gaps | missed spaces (rate) | extra spaces (rate)"
    )
    for shape in ("all",) + kinds:
        print(
            f"  {shape:26s} | {gaps[shape]:6d} | {missed[shape]:5d} ({missed[shape] / max(gaps[shape], 1):.3f}) | {extra[shape]:5d} ({extra[shape] / max(gaps[shape], 1):.3f})"
        )
    print_border_errors(pair_gaps, pair_errors)
    for kind in ("missed", "extra"):
        print(f"\nthe pairs with the most {kind} spaces (times; examples: as written -> as cut)")
        for pair, times in by_pair[kind].most_common(12):
            print(f"  {pair[0]}|{pair[1]} {times}: " + " ; ".join(examples[(kind, pair)][:3]))


def print_border_errors(pair_gaps: collections.Counter, pair_errors: collections.Counter, orders: int = 200) -> None:
    """Are the gaps whose pair is a border of two neighbouring items of a ring cut wrong more often than in a ring of the same items in new orders?"""
    rng = random.Random(SEED)
    print(
        f"\n  error rate on the gaps whose pair is the border of two neighbouring items, against {orders} new orders of the ring's items"
    )
    print("  ring | gaps | errors | rate | new orders: rate mean (range) | orders with at least that rate")
    for ring in (1, 3, 4):
        items = ring_items(ring)
        drawn = border_error_rate(items, pair_gaps, pair_errors)
        null = [border_error_rate(rng.sample(items, len(items)), pair_gaps, pair_errors) for _ in range(orders)]
        rates = [rate for _, _, rate in null]
        print(
            f"  ring {ring} | {drawn[0]:6d} | {drawn[1]:5d} | {drawn[2]:.3f} | {np.mean(rates):.3f} ({min(rates):.3f}-{max(rates):.3f}) | {sum(rate >= drawn[2] for rate in rates)}/{orders}"
        )


def border_error_rate(
    items: list[Word], pair_gaps: collections.Counter, pair_errors: collections.Counter
) -> tuple[int, int, float]:
    pairs = {(a[-1], b[0]) for a, b in zip(items, items[1:] + items[:1])}
    gaps = sum(pair_gaps[pair] for pair in pairs)
    errors = sum(pair_errors[pair] for pair in pairs)
    return gaps, errors, errors / gaps if gaps else 0.0


def gap_shapes(line: TextLine, at: int, borders: set[tuple[Sign, Sign]]) -> list[str]:
    out = []
    first_space = line.spaces.index(True) if True in line.spaces else len(line.spaces)
    last_space = len(line.spaces) - 1 - line.spaces[::-1].index(True) if True in line.spaces else -1
    if at <= first_space:
        out.append("first gap of a line")
    if at >= last_space:
        out.append("last gap of a line")
    pair = (line.stream[at], line.stream[at + 1])
    if pair[0] in BENCHES or pair[1] in BENCHES:
        out.append("next to a bench")
    if "l" in pair and not line.spaces[at]:
        out.append("l inside a word")
    if pair in borders:
        out.append("a border of ring 1 items")
    return out


@functools.cache
def ring_one_borders() -> set[tuple[Sign, Sign]]:
    items = ring_items(1)
    return {(a[-1], b[0]) for a, b in zip(items, items[1:] + items[:1])}


@functools.cache
def ring_items_cached(ring: int) -> tuple[Word, ...]:
    return tuple(tuple(unit[0][0] for unit in item.units) for item in sources.wheel.items(ring))


def ring_items(ring: int) -> list[Word]:
    return list(ring_items_cached(ring))


def ring_stream(items: list[Word]) -> tuple[tuple[Sign, ...], tuple[bool, ...]]:
    """The ring as one stream round the wheel; the gap after the last sign is the border back to the first item."""
    stream = tuple(sign for item in items for sign in item)
    spaces = tuple(at == len(item) - 1 for item in items for at in range(len(item)))
    return stream, spaces


@dataclass
class RingScore:
    borders: int
    put: int
    hit: int
    whole: int

    @property
    def precision(self) -> float:
        return self.hit / self.put if self.put else 0.0

    @property
    def recall(self) -> float:
        return self.hit / self.borders


def ring_score(table: dict[int, dict[tuple, list[int]]], items: list[Word], width: int) -> RingScore:
    """Gaps beside a numbered sign (169 to 172) are left out: the text never writes them."""
    stream, spaces = ring_stream(items)
    cut = predict(table, stream, width, round_wheel=True)
    kept = [at for at in range(len(stream)) if stream[at].isascii() and stream[(at + 1) % len(stream)].isascii()]
    hit = sum(spaces[at] and cut[at] for at in kept)
    borders = [at for at, space in enumerate(spaces) if space]
    whole = sum(
        cut[left] and cut[right] and not any(cut[at] for at in inside_gaps(left, right, len(stream)))
        for left, right in zip(borders, borders[1:] + borders[:1])
    )
    return RingScore(sum(spaces[at] for at in kept), sum(cut[at] for at in kept), hit, whole)


def inside_gaps(left: int, right: int, size: int) -> list[int]:
    return [(left + k) % size for k in range(1, (right - left) % size or size)]


def spell(stream: tuple[Sign, ...], spaces: tuple[bool, ...], around: int | None = None) -> str:
    """The stream with a space at every gap marked; with `around` only the five signs on each side of that gap."""
    shown = [
        "".join(sign if sign.isascii() else "#" for sign in [stream[at]])
        + (" " if at < len(spaces) and spaces[at] else "")
        for at in range(len(stream))
    ]
    if around is not None:
        return "".join(shown[max(0, around - 4) : around + 6]).strip()
    return "".join(shown).strip()


if __name__ == "__main__":
    main()
