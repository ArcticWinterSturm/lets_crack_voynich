"""
A probe of the flow that follows from where flow_show.py and flow_f66r.py break: the rings as strips of signs, the
letter entered as a COUNT of signs from a mark. Nothing stands above or below anything, so a redrawn wheel writes the
same (only the order of the items and their signs is used).

Who said  the agents' hypothesis, none of RemoteFox's words; his words it starts from (24 Nov 2026, the wheel agent's
          chat): the cut is rather a count of letters than a thread; 25 Nov 2026: the wheel is redrawn on four sheets
          and pinned, nobody keeps it to a degree.
Strip     a ring as its units in order around the ring; position p lies in an item at its k-th unit. Head(p) = the
          item from its start up to p, with p; tail(p) = the item from p to its end.
Flows     C  one letter a word. The setting of the stretch: a head (the first signs of an item of ring 1, or
             nothing) and a mark of ring 3 or 4. The letter's sign is the n-th of the row (0 to 16): count n units
             on from the mark and copy from there to the end of that item.
          D  two letters a word. The setting: a mark of ring 1 and a mark of ring 3 or 4. The first letter counts
             on ring 1 and copies the item up to there, the second counts on ring 3 or 4 and copies from there to
             the item's end.
Measure   back: the share of the letters (C) or pairs of letters (D, by the product of the frequencies of the two
          letters) the reader gets as one, the best setting; book: the share of what a setting writes that is a
          word of the book; the sample in the shape of f66r; f66r: the words of a line written with one setting per
          line (per block, page), the letters free.
Null      the wheel dealt matched (flow_common.dealt), the same code. NOT registered and with no planted text: a
          description beside a null, nothing is judged here.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_flow ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_flow/flow_count.py > results/2026-11-25_thread_beak_flow/count_run.txt
"""

from __future__ import annotations

import argparse
import functools
import statistics
import collections
from dataclasses import dataclass

import numpy as np

import flow_show as shown
import flow_f66r as tutorial
import flow_common as flow
from box.plaintext import latin17

SPAN = flow.SIGNS
TAIL_RINGS = (3, 4)


@dataclass(frozen=True)
class Strip:
    heads: tuple[str, ...]
    tails: tuple[str, ...]
    names: tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dealt", type=int, default=20)
    args = parser.parse_args()

    wheel = flow.drawn()
    plain = shown.latin_classes(shown.LETTERS)
    keys = shown.alphabet_keys()
    book = shown.book_words()
    page = tutorial.manuscript()
    lines = [[word[0] for word in line] for line in page.lines]
    strips = {ring: strip(wheel, ring) for ring in flow.OUTPUT_RINGS}
    print("strips: " + ", ".join(f"ring {ring} {len(found.tails)} signs" for ring, found in strips.items()))

    print("\n== flow C (one letter a word; head set for the stretch, tail by count) ==")
    back_c(strips, plain, keys)
    print("\n== flow D (two letters a word; head by count on ring 1, tail by count on ring 3 or 4) ==")
    best = back_d(strips, plain, keys, book)
    sample_d(strips, best, plain, keys, lines, book)
    f66r_against_dealt(page, strips, args.dealt)


def strip(wheel: flow.Wheel, ring: int) -> Strip:
    heads, tails, names = [], [], []
    for item in wheel.rings[ring]:
        for k in range(len(item.units)):
            heads.append("".join(item.units[: k + 1]))
            tails.append("".join(item.units[k:]))
            names.append(f"`{item.text}` sign {k + 1}")
    return Strip(tuple(heads), tuple(tails), tuple(names))


def back_c(strips: dict[int, Strip], plain: list[int], keys: dict) -> None:
    weights = shown.sign_weights(plain, keys["row"])
    for ring in TAIL_RINGS:
        tails = strips[ring].tails
        n = len(tails)
        found = []
        for mark in range(n):
            window = [tails[(mark + k) % n] for k in range(SPAN)]
            counts = collections.Counter(window)
            found.append((sum(weights[k] for k, tail in enumerate(window) if counts[tail] == 1), mark, window))
        found.sort(reverse=True)
        back, mark, window = found[0]
        print(
            f"ring {ring}: back median {statistics.median(x[0] for x in found):.3f}, best {back:.3f} from {strips[ring].names[mark]} (key row)"
        )
        print("    the 17 tails: " + " ".join(window))
        clash = collections.Counter(
            tail for _, _, window in found for tail, c in collections.Counter(window).items() if c > 1
        )
        print(
            "    tails written by more than one letter, in how many of the settings: "
            + ", ".join(f"{tail} {c}" for tail, c in clash.most_common(10))
        )


def back_d(strips: dict[int, Strip], plain: list[int], keys: dict, book: frozenset[str]) -> dict[str, tuple]:
    """Per key the setting (ring, mark of ring 1, mark of the tail ring) with the most pairs read back x words of the book."""
    heads = strips[1].heads
    n1 = len(heads)
    out = {}
    for key in ("row", "random1"):
        weights = shown.sign_weights(plain, keys[key])
        pair_weight = np.outer(weights, weights).ravel()
        found = []
        for ring in TAIL_RINGS:
            tails = strips[ring].tails
            n = len(tails)
            for mark1 in range(n1):
                mine = [heads[(mark1 + a) % n1] for a in range(SPAN)]
                for mark in range(n):
                    theirs = [tails[(mark + b) % n] for b in range(SPAN)]
                    words = [head + tail for head in mine for tail in theirs]
                    counts = collections.Counter(words)
                    back = sum(w for word, w in zip(words, pair_weight) if counts[word] == 1)
                    in_book = sum(w for word, w in zip(words, pair_weight) if word in book)
                    found.append((back, in_book, ring, mark1, mark))
        backs = sorted(x[0] for x in found)
        books = sorted(x[1] for x in found)
        print(
            f"key {key}: {len(found)} settings; back median {statistics.median(backs):.3f}, p90 {backs[int(len(backs) * 0.9)]:.3f}, max {backs[-1]:.3f}, >= 0.95: {sum(x >= 0.95 for x in backs)}"
        )
        print(
            f"    words of the book among what a setting writes: median {statistics.median(books):.3f}, p90 {books[int(len(books) * 0.9)]:.3f}, max {books[-1]:.3f}"
        )
        out[key] = max(found, key=lambda x: x[0] * x[1])
        out[f"{key} book"] = max(found, key=lambda x: x[1])
    return out


def sample_d(
    strips: dict[int, Strip],
    best: dict[str, tuple],
    plain: list[int],
    keys: dict,
    lines: list[list[str]],
    book: frozenset[str],
) -> None:
    print(f"\nthe enciphered Latin in the shape of f66r, {shown.SAMPLE_LINES} lines (f66r itself: show_run.txt)")
    texts = {"f66r": lines}
    for title, (back, in_book, ring, mark1, mark) in best.items():
        key = keys[title.split()[0]]
        heads, tails = strips[1].heads, strips[ring].tails
        signs = [key[letter] for letter in plain[: 2 * sum(map(len, lines))]]
        words = [
            heads[(mark1 + a) % len(heads)] + tails[(mark + b) % len(tails)] for a, b in zip(signs[::2], signs[1::2])
        ]
        text, at = [], 0
        for line in lines:
            text.append(words[at : at + len(line)])
            at += len(line)
        texts[f"D, key {title}"] = text
        print(
            f"\nD, key {title}: tail ring {ring}, mark of ring 1 {strips[1].names[mark1]}, mark of ring {ring} {strips[ring].names[mark]}; back {back:.3f}, of the book {in_book:.3f}"
        )
        print("  the 17 heads: " + " ".join(heads[(mark1 + a) % len(heads)] for a in range(SPAN)))
        print("  the 17 tails: " + " ".join(tails[(mark + b) % len(tails)] for b in range(SPAN)))
        print(
            "  plain: "
            + "".join(latin17.LETTERS17[letter] for letter in plain[: 2 * sum(map(len, lines[: shown.SAMPLE_LINES]))])
        )
        for line in text[: shown.SAMPLE_LINES]:
            print("    " + " ".join(line))
    print(f"\n{'text':62} words dist  book  same  near  q!o   " + " ".join(f"-{e:5}" for e in shown.ENDINGS) + " len")
    for title, text in texts.items():
        print(f"{title[:62]:62} {shown.features(text, book)}")


def f66r_against_dealt(page: tutorial.Text, strips: dict[int, Strip], dealt: int) -> None:
    print(
        f"\n== f66r: words of a line written with one setting per line / block / page, letters free; drawn wheel and {dealt} wheels dealt matched =="
    )
    print("   (not registered, no planted text: a description beside a null)")
    wheels = [strips] + [
        {ring: strip(wheel, ring) for ring in flow.OUTPUT_RINGS} for wheel in map(flow.dealt, range(dealt))
    ]
    flows = (
        ("C", coverage_c),
        ("D", coverage_d),
        ("D13 (head from ring 1 or 3)", functools.partial(coverage_d, head_rings=(1, 3))),
    )
    for name, scored in flows:
        values = np.array([scored(page, found)[0] for found in wheels])
        mine, null = values[0], values[1:]
        total = sum(map(len, page.lines))
        for u, unit in enumerate(tutorial.UNITS):
            p = (1 + int((null[:, u] >= mine[u]).sum())) / (1 + len(null))
            print(
                f"flow {name}, one setting per {unit:5}: {mine[u]:3d} of {total} words; dealt {null[:, u].mean():.1f} +- {null[:, u].std(ddof=1):.1f} (max {null[:, u].max()}), p {p:.3f}"
            )
    for name, scored in flows:
        _, per_line = scored(page, strips)
        print(f"\nflow {name} per line (the best setting of the line): n/words, setting | written")
        for at, (line, (n, setting, got)) in enumerate(zip(page.lines, per_line)):
            print(f"{at + 1:3d}  {n}/{len(line):<2d}  {setting:58} | {' '.join(got)}")


def coverage_c(page: tutorial.Text, strips: dict[int, Strip]) -> tuple[tuple[int, int, int], list]:
    """Flow C: the setting of a line is (head, tail ring, mark); a word is written when it is head + a tail of the 17 from the mark."""
    heads = ("",) + tuple(dict.fromkeys(strips[1].heads))
    members = [(head, ring) for head in heads for ring in TAIL_RINGS]
    where = {ring: positions(strips[ring].tails) for ring in TAIL_RINGS}
    grid = []
    for line in page.lines:
        row = []
        for head, ring in members:
            n = len(strips[ring].tails)
            count = np.zeros(n, dtype=np.int32)
            for word in line:
                at = np.zeros(n, dtype=bool)
                for reading in word:
                    if reading.startswith(head) and len(reading) > len(head):
                        at[where[ring].get(reading[len(head) :], [])] = True
                if at.any():
                    count += windowed(at, 0)
            row.append(count)
        grid.append(row)
    return summed(
        page,
        grid,
        lambda k, mark: f"head `{members[k][0]}` + ring {members[k][1]} from {strips[members[k][1]].names[mark]}",
        lambda line, k, mark: written_c(line, members[k], strips, mark),
    )


def written_c(line: tuple, member: tuple[str, int], strips: dict[int, Strip], mark: int) -> list[str]:
    head, ring = member
    tails = strips[ring].tails
    window = {head + tails[(mark + k) % len(tails)] for k in range(SPAN)}
    return [word[0] for word in line if set(word) & window]


def coverage_d(
    page: tutorial.Text, strips: dict[int, Strip], head_rings: tuple[int, ...] = (1,)
) -> tuple[tuple[int, int, int], list]:
    """Flow D: the setting of a line is (head ring, tail ring, mark of each); both pieces of a word within 17 of their marks."""
    members = [(head_ring, ring) for head_ring in head_rings for ring in TAIL_RINGS]
    grid = []
    known: dict[tuple[int, int, tuple[str, ...]], np.ndarray] = {}
    for line in page.lines:
        row = []
        for head_ring, ring in members:
            head_at, tail_at = positions(strips[head_ring].heads), positions(strips[ring].tails)
            shape = (len(strips[head_ring].heads), len(strips[ring].tails))
            count = np.zeros(shape, dtype=np.int32)
            for word in line:
                if (head_ring, ring, word) not in known:
                    can = np.zeros(shape, dtype=bool)
                    for reading in word:
                        for k in range(1, len(reading)):
                            first, second = head_at.get(reading[:k]), tail_at.get(reading[k:])
                            if first and second:
                                can[np.ix_(first, second)] = True
                    known[(head_ring, ring, word)] = windowed(windowed(can, 0), 1)
                count += known[(head_ring, ring, word)]
            row.append(count)
        grid.append(row)

    def named(k: int, mark: tuple[int, int]) -> str:
        head_ring, ring = members[k]
        return (
            f"ring {head_ring} from {strips[head_ring].names[mark[0]]}, ring {ring} from {strips[ring].names[mark[1]]}"
        )

    return summed(
        page, grid, named, lambda line, k, mark: [word[0] for word in line if known[(*members[k], word)][mark]]
    )


def positions(strings: tuple[str, ...]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = collections.defaultdict(list)
    for at, text in enumerate(strings):
        out[text].append(at)
    return dict(out)


def windowed(can: np.ndarray, axis: int) -> np.ndarray:
    """[mark] whether one of the SPAN positions from the mark on is set."""
    out = np.zeros_like(can)
    for k in range(SPAN):
        out |= np.roll(can, -k, axis=axis)
    return out


def summed(page: tutorial.Text, grid: list[list[np.ndarray]], named, written) -> tuple[tuple[int, int, int], list]:
    """The values per line, block and page over grid[line][member][mark], and per line its best setting and words."""
    members = range(len(grid[0]))
    line_value = sum(max(int(grid[at][k].max()) for k in members) for at in range(len(grid)))
    starts = list(page.blocks) + [len(grid)]
    block_value = sum(
        max(int(sum(grid[at][k] for at in range(a, b)).max()) for k in members) for a, b in zip(starts, starts[1:])
    )
    page_value = max(int(sum(grid[at][k] for at in range(len(grid))).max()) for k in members)
    per_line = []
    for at, line in enumerate(page.lines):
        k = max(members, key=lambda k: int(grid[at][k].max()))
        mark = np.unravel_index(int(grid[at][k].argmax()), grid[at][k].shape)
        mark = int(mark[0]) if len(mark) == 1 else (int(mark[0]), int(mark[1]))
        per_line.append((int(grid[at][k].max()), named(k, mark), written(line, k, mark)))
    return (line_value, block_value, page_value), per_line


if __name__ == "__main__":
    main()
