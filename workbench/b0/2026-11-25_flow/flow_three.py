"""
Flow E, three pieces a word, all by counting: the start of an item of ring 1 or 3, one sign of the row itself, the end
of an item of ring 4. The agents' hypothesis from where flows A to D break (flow_show.py, flow_count.py), none of
RemoteFox's words; his words it leans on (25 Nov 2026, the wheel agent's chat): "po kruhu 1 neskaces nahodne", and
that a word carries two to four letters.

Flow      a) a letter is the number of its sign in the row, 0 to 16; the row is a counter, nothing is aligned by it.
          b) a finger on a mark of every ring; counting goes along the signs of the ring from the finger. `moving`:
             the finger of the starts stays where the last word's start ended.
          c) word = head (the item of ring 1 or 3 up to the counted sign) + middle (the sign of the row with that
             number) + tail (the item of ring 4 from the counted sign to its end).
             E3 three letters a word, one a piece; E2 two (the first the head, the second the middle and the tail);
             E1 one (all three pieces by the one number).
          d) the reader cuts the longest end of an item of ring 4 among the 17 from its finger, then the longest
             start of an item among the 17 from the other finger; what is left is the sign of the row.
          e) f66r: the setting of a line is the head ring and the two fingers.
Killer    registered before the look (box.control): the words of f66r parsed by d) with no setting (any start of an
          item of rings 1 and 3, any end of an item of ring 4): the number whose middle is exactly one sign of the row
          that the text writes (WRITTEN). Null: the wheel dealt matched ACROSS rings 1, 3, 4 (pooled; dealt within a
          ring keeps every item on its ring, so every start and end, and cannot differ). Beside it, not in the
          verdict: the words of a line written from one setting per line (letters free), against the wheel dealt
          matched within each ring and across them.
Control   planted texts in the shape of f66r: SHARE of the words written by flow E3 from a setting drawn per line
          (the middle letter drawn among the written signs), the rest f66r's words dealt over the page; a foreign
          plant written on a pooled dealt wheel must not stand.
Merges    nothing; `ch`, `sh` signs of the wheel; a bench with a gallows a sign the wheel does not have.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_flow ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_flow/flow_three.py > results/2026-11-25_three_piece_flow/three_run.txt
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import flow_show as shown
import flow_f66r as tutorial
import flow_count as counted
import flow_common as flow
from box import control
from box.plaintext import latin17

SPAN = flow.SIGNS
SHARE = 0.5
LINE_DEALT = 20
HOLDS = "p parse <= 0.05"
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "@169;v", "t", "s", "@170;", "@171;", "y", "e", "@172;")
WRITTEN = frozenset("oldrktsyefp")
WRITTEN_NUMBERS = tuple(k for k, sign in enumerate(ROW) if sign in WRITTEN)
HEAD_RINGS = (1, 3)
TAIL_RING = 4
CLASSES = ("two pieces", "one written sign", "run of one written sign", "other middle", "no start", "no end")
PLANT = "plant E3"
FOREIGN = "plant E3 on a pooled dealt wheel"
SCORES: dict[str, dict] = {}


@dataclass(frozen=True)
class Pieces:
    """What a wheel gives flow E: the strips of the head rings and of ring 4, and every start and end as sets."""

    strips: dict[int, counted.Strip]
    heads: frozenset[str]
    tails: frozenset[str]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=6)
    parser.add_argument(
        "--dealt",
        type=int,
        default=100,
        help="pooled dealt wheels for the parse; the first LINE_DEALT also for the lines",
    )
    parser.add_argument(
        "--only-plants", action="store_true", help="the probe of power: no manuscript row, nothing of f66r shown"
    )
    args = parser.parse_args()

    page = tutorial.manuscript()
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("found", PLANT, "p parse <= 0.05", "at least 0.8"),
            control.Check("foreign", FOREIGN, "p parse <= 0.05", "at most 0.2"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference=PLANT, share=1.0),
        show=("value", "null mean", "null sd", "p parse", "run", "two", "line", "p line", "p line pooled"),
        prediction=(
            "the planted text has more words with one written sign of the row in the middle than the pooled dealt"
            " wheels give in at least 0.8 of the plants, the plant written on a pooled dealt wheel does not."
            " Manuscript: expected NOT to hold. Most words that end on an end of ring 4 are expected to parse as two"
            " pieces or with a longer middle, and the starts and ends of items of one sign are on every ring, so a"
            " pooled dealt wheel is expected to parse about as many. The condition that refutes flow E, word for"
            " word: the middle piece of the words of f66r (after the start of an item of rings 1 / 3 and the end of"
            " an item of ring 4 are cut off) is one sign of the row that the text writes NOT more often than on the"
            " wheel dealt matched."
        ),
        changes=(
            "flow_count.py (two pieces) was looked at before; of this measure nothing: a first probe was stopped"
            " before its output was read. On the wheel agent's word (25 Nov 2026), before any look: 100 dealt wheels"
            " instead of 20 and a planted share of 0.5 instead of 0.3, and a probe on the planted texts alone"
            " (--only-plants) before the run with the manuscript"
        ),
    )
    run = control.Control("three_piece_flow f66r", rule, measure, seed=1125, script=__file__, streams="row")
    print(f"f66r: {len(page.lines)} lines, {sum(map(len, page.lines))} words (his reading)")
    print(
        run.header(
            f"family modules: flow_common.py sha256 {sha(flow.__file__)}, flow_count.py sha256 {sha(counted.__file__)}"
        )
    )

    drawn = pieces_of(flow.drawn())
    within = [pieces_of(flow.dealt(seed)) for seed in range(LINE_DEALT)]
    pooled = [pieces_of(flow.dealt(seed, pooled=True)) for seed in range(args.dealt)]
    texts = [page]
    texts += [planted(f"{PLANT} {k}", page, drawn, run.stream(PLANT, k)) for k in range(args.plants)]
    texts += [
        planted(f"{FOREIGN} {k}", page, pieces_of(flow.dealt(700 + k, pooled=True)), run.stream(FOREIGN, k))
        for k in range(max(3, args.plants // 2))
    ]
    for text in texts:
        if text is page and args.only_plants:
            continue
        SCORES[text.name] = scored(text, drawn, within, pooled)
        if text is page:
            continue
        row = run.candidate(text.name.rsplit(" ", 1)[0], text.name, text.name)
        print(f"  {text.name}: {tutorial.brief(row.values)}", flush=True)
    if args.only_plants:
        print(run.report())
        return

    row = run.manuscript("f66r", "f66r")
    print(f"  f66r: {tutorial.brief(row.values)}")
    print(run.report())

    show_parse(page, drawn, pooled)
    show_lines(page, drawn)
    plain = shown.latin_classes(shown.LETTERS)
    keys = shown.alphabet_keys()
    book = shown.book_words()
    best = show_back(drawn, plain, keys, book)
    show_samples(drawn, best, plain, keys, page, book)


def sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pieces_of(wheel: flow.Wheel) -> Pieces:
    strips = {ring: counted.strip(wheel, ring) for ring in flow.OUTPUT_RINGS}
    return Pieces(
        strips,
        frozenset(head for ring in HEAD_RINGS for head in strips[ring].heads),
        frozenset(strips[TAIL_RING].tails),
    )


def parsed(
    word: str, heads: frozenset[str] | tuple[str, ...], tails: frozenset[str] | tuple[str, ...]
) -> tuple[str, str, str, str]:
    """The reader's rule d): (class, head, middle, tail). The longest end, then the longest start of what is left."""
    tail = next((word[k:] for k in range(1, len(word)) if word[k:] in tails), None)
    if tail is None:
        return "no end", "", "", ""
    rest = word[: len(word) - len(tail)]
    head = next((rest[:k] for k in range(len(rest), 0, -1) if rest[:k] in heads), None)
    if head is None:
        return "no start", "", rest, tail
    middle = rest[len(head) :]
    if not middle:
        return "two pieces", head, middle, tail
    if middle in WRITTEN:
        return "one written sign", head, middle, tail
    if len(set(middle)) == 1 and middle[0] in WRITTEN:
        return "run of one written sign", head, middle, tail
    return "other middle", head, middle, tail


def class_counts(text: tutorial.Text, pieces: Pieces) -> collections.Counter:
    """Per word the best class any of its readings parses to (the order of CLASSES from `one written sign` on)."""
    order = ("one written sign", "run of one written sign", "two pieces", "other middle", "no start", "no end")
    out: collections.Counter = collections.Counter()
    for line in text.lines:
        for word in line:
            out[min((parsed(reading, pieces.heads, pieces.tails)[0] for reading in word), key=order.index)] += 1
    return out


def scored(text: tutorial.Text, drawn: Pieces, within: list[Pieces], pooled: list[Pieces]) -> dict:
    mine = class_counts(text, drawn)
    null = [class_counts(text, other)["one written sign"] for other in pooled]
    line = coverage(text, drawn)[0][0]
    return {
        "classes": mine,
        "null": null,
        "line": line,
        "line within": [coverage(text, other)[0][0] for other in within],
        "line pooled": [coverage(text, other)[0][0] for other in pooled[:LINE_DEALT]],
    }


def measure(name: str, rng: random.Random) -> dict:
    found = SCORES[name]
    value = found["classes"]["one written sign"]
    null = found["null"]
    return {
        "value": float(value),
        "null mean": statistics.fmean(null),
        "null sd": statistics.stdev(null),
        "excess": value - statistics.fmean(null),
        "p parse": (1 + sum(x >= value for x in null)) / (1 + len(null)),
        "run": float(found["classes"]["run of one written sign"]),
        "two": float(found["classes"]["two pieces"]),
        "line": float(found["line"]),
        "p line": (1 + sum(x >= found["line"] for x in found["line within"])) / (1 + len(found["line within"])),
        "p line pooled": (1 + sum(x >= found["line"] for x in found["line pooled"])) / (1 + len(found["line pooled"])),
        "line within mean": statistics.fmean(found["line within"]),
        "line pooled mean": statistics.fmean(found["line pooled"]),
    }


def coverage(text: tutorial.Text, pieces: Pieces) -> tuple[tuple[int, int, int], list]:
    """The setting of a line is (head ring, finger of the head ring, finger of ring 4); a word is written when it is head + one written sign + tail, both within 17 of their fingers."""
    tails = pieces.strips[TAIL_RING].tails
    tail_at = counted.positions(tails)
    grid = []
    known: dict[tuple[int, tuple[str, ...]], np.ndarray] = {}
    for line in text.lines:
        row = []
        for ring in HEAD_RINGS:
            heads = pieces.strips[ring].heads
            head_at = counted.positions(heads)
            count = np.zeros((len(heads), len(tails)), dtype=np.int32)
            for word in line:
                if (ring, word) not in known:
                    can = np.zeros(count.shape, dtype=bool)
                    for reading in word:
                        for k in range(1, len(reading) - 1):
                            if reading[k] not in WRITTEN:
                                continue
                            first, second = head_at.get(reading[:k]), tail_at.get(reading[k + 1 :])
                            if first and second:
                                can[np.ix_(first, second)] = True
                    known[(ring, word)] = counted.windowed(counted.windowed(can, 0), 1)
                count += known[(ring, word)]
            row.append(count)
        grid.append(row)

    def named(k: int, mark: tuple[int, int]) -> str:
        return f"ring {HEAD_RINGS[k]} from {pieces.strips[HEAD_RINGS[k]].names[mark[0]]}, ring 4 from {pieces.strips[TAIL_RING].names[mark[1]]}"

    return counted.summed(
        text, grid, named, lambda line, k, mark: [word[0] for word in line if known[(HEAD_RINGS[k], word)][mark]]
    )


def planted(name: str, page: tutorial.Text, pieces: Pieces, rng: random.Random) -> tutorial.Text:
    """SHARE of the words of every line written by E3 from a setting drawn for the line, the rest f66r's words dealt over the page."""
    plain = tutorial.latin_classes(3 * sum(map(len, page.lines)), rng.randrange(20000))
    filler = [word for line in page.lines for word in line]
    rng.shuffle(filler)
    tails = pieces.strips[TAIL_RING].tails
    lines, at = [], 0
    for line in page.lines:
        heads = pieces.strips[rng.choice(HEAD_RINGS)].heads
        finger, other = rng.randrange(len(heads)), rng.randrange(len(tails))
        made = []
        for _ in line:
            first, _, third = plain[3 * at : 3 * at + 3]
            word = (
                heads[(finger + first) % len(heads)]
                + ROW[rng.choice(WRITTEN_NUMBERS)]
                + tails[(other + third) % len(tails)]
            )
            made.append((word,) if rng.random() < SHARE else filler[at])
            at += 1
        lines.append(tuple(made))
    return tutorial.Text(name, tuple(lines), page.blocks, True)


def show_parse(page: tutorial.Text, drawn: Pieces, pooled: list[Pieces]) -> None:
    print("\n== the words of f66r parsed by rule d) with no setting ==")
    mine = class_counts(page, drawn)
    theirs = [class_counts(page, other) for other in pooled]
    for name in CLASSES:
        null = [found[name] for found in theirs]
        print(
            f"  {name:26} {mine[name]:4d}   pooled dealt {statistics.fmean(null):6.1f} +- {statistics.stdev(null):.1f}"
        )
    by_class = collections.defaultdict(list)
    middles: collections.Counter = collections.Counter()
    starts: collections.Counter = collections.Counter()
    for line in page.lines:
        for word in line:
            kind, head, middle, tail = parsed(word[0], drawn.heads, drawn.tails)
            by_class[kind].append(f"{head}·{middle}·{tail}" if kind not in ("no end", "no start") else word[0])
            if kind == "one written sign":
                middles[middle] += 1
            starts[(word[0][:2] if word[0][:2] in ("ch", "sh") else "other", kind)] += 1
    print("  the middle sign of the words with one: " + ", ".join(f"{sign} {n}" for sign, n in middles.most_common()))
    for name in CLASSES:
        print(f"  {name}: " + " ".join(by_class[name][:40]) + (" …" if len(by_class[name]) > 40 else ""))
    print(
        "  by the start of the word (ch-, sh-, other): "
        + "; ".join(
            f"{start}: " + ", ".join(f"{name} {starts[(start, name)]}" for name in CLASSES if starts[(start, name)])
            for start in ("ch", "sh", "other")
        )
    )


def show_lines(page: tutorial.Text, drawn: Pieces) -> None:
    (line, block, whole), per_line = coverage(page, drawn)
    print(
        f"\n== f66r written as head + one written sign + tail from one setting: per line {line}, per block {block}, the page {whole} of {sum(map(len, page.lines))} =="
    )
    for at, (words, (n, setting, got)) in enumerate(zip(page.lines, per_line)):
        print(f"{at + 1:3d}  {n}/{len(words):<2d}  {setting:58} | {' '.join(got)}")


def show_back(drawn: Pieces, plain: list[int], keys: dict, book: frozenset[str]) -> dict[str, tuple]:
    """Per variant the setting with the most letters read back by rule d) x words of the book; the fingers tried: every item start, and the five marks of ring 4 with the most distinct ends."""
    print("\n== back: the share of plain letters the reader's rule d) gives back (key row; fingers fixed) ==")
    weights = shown.sign_weights(plain, keys["row"])
    tails = drawn.strips[TAIL_RING].tails
    tail_fingers = sorted(
        range(len(tails)), key=lambda mark: -len({tails[(mark + k) % len(tails)] for k in range(SPAN)})
    )[:5]
    best = {}
    for variant in ("E3", "E2", "E1"):
        found = []
        for ring in HEAD_RINGS:
            heads = drawn.strips[ring].heads
            starts = [at for at, name in enumerate(drawn.strips[ring].names) if name.endswith("sign 1")]
            for finger in starts:
                for other in tail_fingers:
                    back, in_book = back_of(variant, heads, tails, finger, other, weights, book)
                    found.append((back, in_book, ring, finger, other))
        backs = sorted(x[0] for x in found)
        print(
            f"{variant}: {len(found)} settings; back median {statistics.median(backs):.3f}, max {backs[-1]:.3f}, >= 0.95: {sum(x >= 0.95 for x in backs)}; words of the book among what is written: median {statistics.median(x[1] for x in found):.3f}, max {max(x[1] for x in found):.3f}"
        )
        best[variant] = max(found, key=lambda x: x[0] * x[1])
    return best


def numbers_of(variant: str, letters: tuple[int, ...]) -> tuple[int, int, int]:
    if variant == "E3":
        return letters[0], letters[1], letters[2]
    if variant == "E2":
        return letters[0], letters[1], letters[1]
    return letters[0], letters[0], letters[0]


def letters_per_word(variant: str) -> int:
    return int(variant[1])


def back_of(
    variant: str,
    heads: tuple[str, ...],
    tails: tuple[str, ...],
    finger: int,
    other: int,
    weights: np.ndarray,
    book: frozenset[str],
) -> tuple[float, float]:
    """The share of the letter groups (by the product of their frequencies) that rule d) reads back, and the share that write a word of the book."""
    head_window = [heads[(finger + k) % len(heads)] for k in range(SPAN)]
    tail_window = [tails[(other + k) % len(tails)] for k in range(SPAN)]
    n = letters_per_word(variant)
    back = in_book = 0.0
    for group in np.ndindex(*(SPAN,) * n):
        first, second, third = numbers_of(variant, group)
        word = head_window[first] + ROW[second] + tail_window[third]
        weight = float(np.prod(weights[list(group)]))
        back += weight * (read(word, head_window, tail_window) == (first, second, third))
        in_book += weight * (word in book)
    return back, in_book


def read(word: str, head_window: list[str], tail_window: list[str]) -> tuple[int, int, int] | None:
    """Rule d) with the setting: the three numbers, None when the word does not parse or a piece stands twice in its window."""
    tail = next((word[k:] for k in range(1, len(word)) if word[k:] in tail_window), None)
    if tail is None or tail_window.count(tail) > 1:
        return None
    rest = word[: len(word) - len(tail)]
    for k in range(len(rest) - 1, 0, -1):
        if rest[:k] in head_window and rest[k:] in ROW:
            if head_window.count(rest[:k]) > 1:
                return None
            return head_window.index(rest[:k]), ROW.index(rest[k:]), tail_window.index(tail)
    return None


def show_samples(
    drawn: Pieces, best: dict[str, tuple], plain: list[int], keys: dict, page: tutorial.Text, book: frozenset[str]
) -> None:
    lines = [[word[0] for word in line] for line in page.lines]
    print(f"\n== the enciphered Latin in the shape of f66r, {shown.SAMPLE_LINES} lines; key row ==")
    print("f66r")
    for line in lines[: shown.SAMPLE_LINES]:
        print("    " + " ".join(line))
    texts = {"f66r": lines}
    tails = drawn.strips[TAIL_RING].tails
    signs = [keys["row"][letter] for letter in plain]
    for variant, (back, in_book, ring, finger, other) in best.items():
        heads = drawn.strips[ring].heads
        n = letters_per_word(variant)
        for moving in (False, True):
            at, good, text = finger, 0, []
            groups = iter(zip(*[signs[k::n] for k in range(n)]))
            for line in lines:
                made = []
                for _ in line:
                    group = next(groups)
                    first, second, third = numbers_of(variant, group)
                    head_window = [heads[(at + k) % len(heads)] for k in range(SPAN)]
                    tail_window = [tails[(other + k) % len(tails)] for k in range(SPAN)]
                    word = head_window[first] + ROW[second] + tail_window[third]
                    good += read(word, head_window, tail_window) == (first, second, third)
                    made.append(word)
                    if moving:
                        at = (at + first) % len(heads)
                text.append(made)
            title = f"{variant}, the finger of the starts {'moving' if moving else 'fixed'}"
            texts[title] = text
            print(
                f"\n{title}: head ring {ring} from {drawn.strips[ring].names[finger]}, ring 4 from {drawn.strips[TAIL_RING].names[other]}; read back on this text {good / sum(map(len, lines)):.3f} (table {back:.3f}), of the book {in_book:.3f}"
            )
            if not moving:
                print("  the 17 heads: " + " ".join(heads[(finger + k) % len(heads)] for k in range(SPAN)))
                print("  the 17 tails: " + " ".join(tails[(other + k) % len(tails)] for k in range(SPAN)))
                print(
                    "  plain: "
                    + "".join(latin17.LETTERS17[letter] for letter in plain[: n * sum(map(len, lines[:3]))])
                    + " …"
                )
            for line in text[: shown.SAMPLE_LINES]:
                print("    " + " ".join(line))
    print(
        f"\n{'text':40} words dist  book  same  near  q!o   "
        + " ".join(f"-{e:5}" for e in shown.ENDINGS)
        + " len   ch-    sh-    unwritten"
    )
    for title, text in texts.items():
        words = [word for line in text for word in line]
        odd = sum(any(sign in word for sign in ("v", "x", "m", "@")) for word in words) / len(words)
        print(
            f"{title[:40]:40} {shown.features(text, book)} {sum(w.startswith('ch') for w in words) / len(words):6.3f} {sum(w.startswith('sh') for w in words) / len(words):6.3f} {odd:6.3f}"
        )


if __name__ == "__main__":
    main()
