"""
Two pointers on the wheel of two discs (box.wheel.two_discs), a description without a verdict: the outer stem and the
inner piece of a word need not lie on one spoke. The first pointer goes round the row and takes the stem (the head of
the item of ring 1 on its spoke, or the sign of the row); the second is a narrow window that stands at the beginning
of the row, the inner disc is turned under it once per stretch, and the inner piece is cut from what lies in the
window on ring 3 or 4, as it is or with its `o` left out.

The hypothesis is the outside reader's (8 Dec 2026, on the builder's wheel of two discs): in f57r.1-5 the end `-eody`
has many stems at once and oteeody lies in one arc of ring 4, so it cannot lie on one spoke under stems scattered
round the wheel. None of it is RemoteFox's. His words on a bench (remotefox/loupani_obalky_teorie.toml, 14 Nov 2026):
"porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco
takovyho. chce to evalnout a pocitat s tim"; what a bench does here (BENCH below) is an axis.

Question  How many words of a stretch does that procedure write when it is bound (a window of 1 to 5 places, one
          turn per stretch, the step a setting of the stretch or by the state of the wheel), on the drawn wheel and
          on wheels with dealt items; and can a reader take the two letters back?
Window    the places of the row at ANCHOR (place 0: the first `o`, under the bare `v` of ring 1, the line of the
          beginning) by width: 1 the place itself, 2 it and the next, 3 one each side, 4 one before and two after,
          5 two each side. The turn of the inner disc (the dial "drawn" on a sign of the row) is the setting of
          the stretch; the place in the window is the second letter.
Items     the same without spokes (the outside reader's own wording: "a window of 1 to 5 neighbouring items"): the
          window is 1 to 5 neighbouring items of ring 3 or of ring 4, where it starts is the setting of the
          stretch (67 settings), the inner piece is ANY tail of an item in the window (the cut is free: it is the
          second letter), the stem is any head of an item of ring 1 ("head") or a sign of the row ("sign"). No
          state of a spoke, so the step is never / always / section only.
Wide      "bare": spokes alone; "slack": every spoke true to half a place of the row (two_discs, Slack).
Shape     SHAPES: head by the row + tail by the row; head without + tail with the sign under the spoke (I290);
          the sign of the row + tail by the row. Inner piece of ring 3 or 4.
Step      the `o` of the inner piece left out: never; always; section (the stretch takes the setting that writes
          more); on1 on3 on4 off1 off3 off4 by what the spoke of the SECOND pointer lies on (two_discs.Skip).
Measure   per unit (skip_common: tutorial, hand 2, hand 3) the sum over the stretches of the most words one turn
          writes, the words on `-edy` and `-eody` among them at that turn. Ambiguity: of the words the table of a
          turn writes, the share written by more than one pair (letter of the first pointer, place in the window).
Null      matched, ring, slip (skip_common: DRAWS wheels each) and shift (the borders of the stretches moved on the
          drawn wheel), by the same code. With the first pointer free and the turn free, a dealt wheel differs
          from the drawn one only in what lies TOGETHER in the window and in the counts on the row: the nulls of
          wheels are weak here by construction; the null that can bite is shift.
Bench     a word with a bench with a tall sign (cth ckh cph cfh) is read without the bench (`shckheody` as
          `sheody`) in every row of the bench table, and the bench then does one of: nothing ("ignored": step a
          setting of the stretch); "toggle on": the setting of the step flips at the bench word and stays; "toggle
          word": the bench word alone is copied with the other setting; "new turn": the stretch is cut at the
          bench word, each piece takes its own turn and setting. Null: the same number of marks per page at other
          words (moved round the page by one offset), 20 draws, the words with a bench still read without it.
Control   test_two_pointers.py: the map against words built by hand from the pieces of the component.
Merged    nothing; in the bench table the bench with a tall sign is dropped from a word.

Run from data/ (about 10 min):
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/two_pointers.py > results/2026-12-08_skip_step_two_discs/pointers_run.txt
"""

from __future__ import annotations

import re
import sys
import time
import argparse
import collections
import dataclasses

import numpy as np

import skip_common
import disc_common as common
from box.wheel import two_discs
from box.control import streams

ANCHOR = 0
OFFSETS = (-2, -1, 0, 1, 2)
WIDTHS = {1: (0,), 2: (0, 1), 3: (-1, 0, 1), 4: (-1, 0, 1, 2), 5: (-2, -1, 0, 1, 2)}
WIDES = ("bare", "slack")
SHAPES = {
    "head.row + tail.row": two_discs.Shape("head.row", "tail.row"),
    "head.without + tail.with": two_discs.Shape("head.without", "tail.with"),
    "sign + tail.row": two_discs.Shape("sign", "tail.row"),
}
STEPS = (skip_common.NEVER, two_discs.ALWAYS, *two_discs.STATES)
RULES = (skip_common.NEVER, two_discs.ALWAYS, skip_common.SECTION, *two_discs.STATES)
DIAL = "drawn"
STEMS = ("head", "sign")
ITEM_RULES = (skip_common.NEVER, two_discs.ALWAYS, skip_common.SECTION)
BENCH = re.compile(r"c[ktpf]h")
BENCH_RULES = ("ignored", "toggle on", "toggle word", "new turn")
BENCH_SHAPE = "head.row + tail.row"
NULLS = (*skip_common.WHEEL_NULLS, skip_common.SHIFT)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=skip_common.DRAWS)
    args = parser.parse_args()

    where = skip_common.layout()
    print(
        f"stretches {len(where.text.stretches)}, words {len(where.text.tokens)}; window at place {ANCHOR}, dial {DIAL}"
    )
    print_windows()
    print_ambiguity()

    started = time.time()
    drawn_maps = {wide: windows(written_map(two_discs.Discs.drawn(), where.text, wide)) for wide in WIDES}
    drawn = {wide: unit_sums(found, where) for wide, found in drawn_maps.items()}
    nulls: dict[str, dict[str, list[np.ndarray]]] = {kind: {wide: [] for wide in WIDES} for kind in NULLS}
    for kind in skip_common.WHEEL_NULLS:
        for draw in range(args.draws):
            discs = skip_common.wheel(kind, draw)
            for wide in WIDES:
                nulls[kind][wide].append(unit_sums(windows(written_map(discs, where.text, wide)), where))
            print(f"{kind} {draw}: {time.time() - started:.0f} s", file=sys.stderr, flush=True)
    for wide in WIDES:
        rng = streams.np_rng(skip_common.SEED, "pointers", skip_common.SHIFT, wide)
        for _ in range(args.draws):
            order = skip_common.shifted_order(where, rng)
            nulls[skip_common.SHIFT][wide].append(unit_sums(drawn_maps[wide], where, order))
    print_sums(drawn, nulls, where)
    del drawn_maps

    print_items(where, args.draws)
    print_bench(where, args.draws)


def heads(discs: two_discs.Discs, shape: two_discs.Shape, wide: str) -> dict[str, frozenset[int]]:
    """The stems the first pointer can take anywhere round the row, each with the letters (places % 17) it stands at."""
    stood = discs.standing(0, DIAL, slack=0.5 if wide == "slack" else 0.0, nest=two_discs.OUTER)
    found: dict[str, set[int]] = collections.defaultdict(set)
    for place in range(two_discs.PLACES):
        if shape.outer == two_discs.SIGN:
            found[stood.row[place]].add(place % two_discs.LETTERS)
            continue
        for lying in stood.outer[place]:
            if piece := lying.piece(shape.outer):
                found[piece].add(place % two_discs.LETTERS)
    return {piece: frozenset(letters) for piece, letters in found.items()}


def tails(stood: two_discs.Standing, place: int, shape: two_discs.Shape, wide: str) -> list[frozenset[str]]:
    """Per step of STEPS the inner pieces the second pointer can cut at a place of its window."""
    lyings = [
        lying for ring in shape.inner_rings() for lying in stood.inner[ring][place] if wide == "slack" or lying.on_spoke
    ]
    plain = frozenset(piece for lying in lyings if (piece := lying.piece(shape.inner)))
    left_out = frozenset(piece for lying in lyings if (piece := lying.piece(shape.inner, "o", stood.row[place])))
    on_spoke = stood.on_spoke(place)
    by_state = [left_out if two_discs.Skip("o", when).holds(on_spoke) else plain for when in two_discs.STATES]
    return [plain, left_out, *by_state]


def window_place(offset: int) -> int:
    return (ANCHOR + offset) % two_discs.PLACES


def written_map(discs: two_discs.Discs, text: common.Text, wide: str) -> np.ndarray:
    """[turn][offset of OFFSETS][shape * step][word] whether a stem with the piece cut at that place writes the word."""
    out = np.zeros((two_discs.PLACES, len(OFFSETS), len(SHAPES) * len(STEPS), len(text.tokens)), dtype=bool)
    wanted = text.by_reading
    for s, shape in enumerate(SHAPES.values()):
        stems = heads(discs, shape, wide)
        with_tail: dict[str, np.ndarray | None] = {}
        for turn in range(two_discs.PLACES):
            stood = discs.standing(turn, DIAL, slack=0.5, nest=two_discs.INNER)
            for o, offset in enumerate(OFFSETS):
                for step, pieces in enumerate(tails(stood, window_place(offset), shape, wide)):
                    for piece in pieces:
                        if piece not in with_tail:
                            numbers = [wanted[stem + piece] for stem in stems if stem + piece in wanted]
                            with_tail[piece] = np.concatenate(numbers) if numbers else None
                        if with_tail[piece] is not None:
                            out[turn, o, s * len(STEPS) + step, with_tail[piece]] = True
    return out


def windows(written: np.ndarray) -> np.ndarray:
    """[turn][width][view][word]: a word is written in a window when a place of the window writes it."""
    return np.stack(
        [written[:, [OFFSETS.index(offset) for offset in offsets]].any(axis=1) for offsets in WIDTHS.values()], axis=1
    )


def ruled(counts: np.ndarray) -> np.ndarray:
    """[class][turn][width][shape][rule of RULES][stretch] from the counts by view (shape * step)."""
    shaped = counts.reshape(*counts.shape[:3], len(SHAPES), len(STEPS), counts.shape[-1])
    never, always = shaped[..., 0, :], shaped[..., 1, :]
    section = np.where(always[skip_common.ALL] > never[skip_common.ALL], always, never)
    return np.concatenate([shaped[..., :2, :], section[..., None, :], shaped[..., 2:, :]], axis=-2)


def unit_sums(in_window: np.ndarray, where: skip_common.Layout, order: np.ndarray | None = None) -> np.ndarray:
    """[class][width][shape][rule][unit] the sum over the stretches of a unit of the words of the best turn."""
    by_rule = ruled(skip_common.counted(in_window, where, order))
    turn = by_rule[skip_common.ALL].argmax(axis=0)
    best = np.take_along_axis(by_rule, turn[None, None], axis=1)[:, 0]
    return np.stack([best[..., list(span)].sum(axis=-1) for span in where.units.values()], axis=-1)


def print_windows() -> None:
    """What lies in the window on rings 3 and 4 at every turn (the widest window), on the drawn wheel."""
    discs = two_discs.Discs.drawn()
    print("\n== ring 4 round the wheel (drawn), items of more than one sign with the places of the row over them ==")
    stood = discs.standing(0)
    over: dict[tuple[int, str], list[int]] = collections.defaultdict(list)
    for place in range(two_discs.PLACES):
        lying = stood.on_spoke(place)[4]
        if lying is not None and len(lying.signs) > 1:
            over[(lying.item, "".join(lying.signs))].append(place)
    print(
        "  " + "; ".join(f"{item} {name} over places {places[0]}-{places[-1]}" for (item, name), places in over.items())
    )

    print(
        "\n== what lies in the window (width 5, places 66 67 0 1 2) at every turn of the inner disc: ring 3 | ring 4 =="
    )
    for turn in range(two_discs.PLACES):
        stood = discs.standing(turn, DIAL)
        found = {ring: [] for ring in two_discs.INNER_RINGS}
        for offset in OFFSETS:
            for ring in two_discs.INNER_RINGS:
                lying = stood.on_spoke(window_place(offset))[ring]
                found[ring].append("-" if lying is None else "".join(lying.signs))
        print(f"  turn {turn:2d}: " + " ".join(found[3]) + " | " + " ".join(found[4]))


def print_ambiguity() -> None:
    """Of the words the table of a turn writes, the share that more than one pair of letters writes (drawn wheel)."""
    discs = two_discs.Discs.drawn()
    print(
        "\n== reading back: words of the table of a turn written by more than one (letter of pointer 1, place in the window) =="
    )
    print(f"{'wide':6} {'shape':26} " + " ".join(f"{'w' + str(width) + ': words, ambiguous':>24}" for width in WIDTHS))
    for wide in WIDES:
        for name, shape in SHAPES.items():
            stems = heads(discs, shape, wide)
            sizes = {width: [] for width in WIDTHS}
            shares = {width: [] for width in WIDTHS}
            for turn in range(two_discs.PLACES):
                stood = discs.standing(turn, DIAL, slack=0.5, nest=two_discs.INNER)
                cut = {offset: tails(stood, window_place(offset), shape, wide)[0] for offset in OFFSETS}
                for width, offsets in WIDTHS.items():
                    pairs: dict[str, set[tuple[int, int]]] = collections.defaultdict(set)
                    for offset in offsets:
                        for piece in cut[offset]:
                            for stem, letters in stems.items():
                                pairs[stem + piece] |= {(letter, offset) for letter in letters}
                    sizes[width].append(len(pairs))
                    shares[width].append(np.mean([len(found) > 1 for found in pairs.values()]) if pairs else 0.0)
            print(
                f"{wide:6} {name:26} "
                + " ".join(f"{np.mean(sizes[width]):15.1f} {np.mean(shares[width]):8.3f}" for width in WIDTHS)
            )


def print_sums(
    drawn: dict[str, np.ndarray], nulls: dict[str, dict[str, list[np.ndarray]]], where: skip_common.Layout
) -> None:
    sizes = where.class_sizes()
    for u, (unit, span) in enumerate(where.units.items()):
        of = sizes[:, list(span)].sum(axis=1)
        for wide in WIDES:
            print(
                f"\n== {unit}, {wide}: words written of {of[0]} (-edy {of[1]}, -eody {of[2]}); sum over stretches of the best turn =="
            )
            print(
                f"{'shape':26} w {'rule':8} {'all':>5} {'-edy':>5} {'-eody':>5} | "
                + " | ".join(f"{kind}: all mean max above, -edy mean, -eody mean" for kind in NULLS)
            )
            for s, shape in enumerate(SHAPES):
                for w, width in enumerate(WIDTHS):
                    for r, rule in enumerate(RULES):
                        mine = drawn[wide][:, w, s, r, u]
                        line = f"{shape:26} {width} {rule:8} {mine[0]:5d} {mine[1]:5d} {mine[2]:5d}"
                        for kind in NULLS:
                            null = np.array([found[:, w, s, r, u] for found in nulls[kind][wide]])
                            line += f" | {null[:, 0].mean():7.1f} {null[:, 0].max():5d} {skip_common.above(mine[0], null[:, 0]):2d}/{len(null)} {null[:, 1].mean():6.1f} {null[:, 2].mean():5.1f}"
                        print(line)


def item_pieces(discs: two_discs.Discs) -> list[tuple[int, int, frozenset[str], frozenset[str]]]:
    """Per item of rings 3 and 4 (ring, place on it): its tails as they are and with every `o` left out."""
    out = []
    for ring in two_discs.INNER_RINGS:
        for number, item in enumerate(discs.items(ring)):
            plain = frozenset("".join(item[cut:]) for cut in range(len(item)))
            left_out = frozenset("".join(sign for sign in item[cut:] if sign != "o") for cut in range(len(item)))
            out.append((ring, number, plain, left_out - {""}))
    return out


def item_stems(discs: two_discs.Discs, kind: str) -> frozenset[str]:
    """
    The stems of the first pointer without spokes: every head of an item of ring 1, or every sign of the row.

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "sign":
        return frozenset(discs.row)
    if kind != "head":
        raise ValueError(f"a stem is one of {STEMS}, not {kind!r}")
    return frozenset(
        "".join(item[:cut]) for item in discs.items(two_discs.OUTER_RING) for cut in range(1, len(item) + 1)
    )


def item_map(discs: two_discs.Discs, text: common.Text, kind: str) -> np.ndarray:
    """[setting][width][never, always][word]: a stem with a tail of one of the `width` items from the setting on."""
    pieces = item_pieces(discs)
    stems = item_stems(discs, kind)
    wanted = text.by_reading
    per_item = np.zeros((len(pieces), 2, len(text.tokens)), dtype=bool)
    for k, (_, _, plain, left_out) in enumerate(pieces):
        for step, tails_of in enumerate((plain, left_out)):
            numbers = [wanted[stem + tail] for tail in tails_of for stem in stems if stem + tail in wanted]
            if numbers:
                per_item[k, step, np.concatenate(numbers)] = True

    out = np.zeros((len(pieces), len(WIDTHS), 2, len(text.tokens)), dtype=bool)
    rings = np.array([ring for ring, _, _, _ in pieces])
    for ring in two_discs.INNER_RINGS:
        mine = np.flatnonzero(rings == ring)
        seen = np.zeros_like(per_item[mine])
        for w in range(len(WIDTHS)):
            seen |= np.roll(per_item[mine], -w, axis=0)
            out[mine, w] = seen
    return out


def item_sums(in_window: np.ndarray, where: skip_common.Layout, order: np.ndarray | None = None) -> np.ndarray:
    """[class][width][rule of ITEM_RULES][unit] the sum over the stretches of the words of the best setting."""
    counts = skip_common.counted(in_window, where, order)
    never, always = counts[..., 0, :], counts[..., 1, :]
    section = np.where(always[skip_common.ALL] > never[skip_common.ALL], always, never)
    by_rule = np.stack([never, always, section], axis=3)
    setting = by_rule[skip_common.ALL].argmax(axis=0)
    best = np.take_along_axis(by_rule, setting[None, None], axis=1)[:, 0]
    return np.stack([best[..., list(span)].sum(axis=-1) for span in where.units.values()], axis=-1)


def print_items(where: skip_common.Layout, draws: int) -> None:
    """The window of neighbouring items (module, Items): what lies in it, the sums, the nulls, the reading back."""
    drawn = two_discs.Discs.drawn()
    for ring in two_discs.INNER_RINGS:
        print(f"\n== ring {ring} in its order (a window is 1 to 5 neighbours of it) ==")
        print("  " + " ".join("".join(item) for item in drawn.items(ring)))

    print("\n== reading back, window of items: words of a setting written by more than one (stem, item, cut) ==")
    print(f"{'stem':5} " + " ".join(f"{'w' + str(width) + ': words, ambiguous':>24}" for width in WIDTHS))
    pieces = item_pieces(drawn)
    for kind in STEMS:
        stems = item_stems(drawn, kind)
        line = f"{kind:5} "
        for w in range(len(WIDTHS)):
            sizes, shares = [], []
            for ring in two_discs.INNER_RINGS:
                mine = [plain for found, _, plain, _ in pieces if found == ring]
                for first in range(len(mine)):
                    ways = collections.Counter(
                        stem + tail for k in range(w + 1) for tail in mine[(first + k) % len(mine)] for stem in stems
                    )
                    sizes.append(len(ways))
                    shares.append(np.mean([count > 1 for count in ways.values()]))
            line += f" {np.mean(sizes):15.1f} {np.mean(shares):8.3f}"
        print(line)

    sizes = where.class_sizes()
    for kind in STEMS:
        in_window = item_map(drawn, where.text, kind)
        mine = item_sums(in_window, where)
        nulls = {
            null: np.array(
                [item_sums(item_map(skip_common.wheel(null, draw), where.text, kind), where) for draw in range(draws)]
            )
            for null in skip_common.WHEEL_NULLS
        }
        rng = streams.np_rng(skip_common.SEED, "items", skip_common.SHIFT, kind)
        nulls[skip_common.SHIFT] = np.array(
            [item_sums(in_window, where, skip_common.shifted_order(where, rng)) for _ in range(draws)]
        )
        for u, (unit, span) in enumerate(where.units.items()):
            of = sizes[:, list(span)].sum(axis=1)
            print(
                f"\n== window of items, stem {kind}, {unit}: words written of {of[0]} (-edy {of[1]}, -eody {of[2]}) =="
            )
            print(
                f"w {'rule':8} {'all':>5} {'-edy':>5} {'-eody':>5} | "
                + " | ".join(f"{null}: all mean max above, -edy mean, -eody mean" for null in NULLS)
            )
            for w, width in enumerate(WIDTHS):
                for r, rule in enumerate(ITEM_RULES):
                    here = mine[:, w, r, u]
                    line = f"{width} {rule:8} {here[0]:5d} {here[1]:5d} {here[2]:5d}"
                    for null in NULLS:
                        found = nulls[null][:, :, w, r, u]
                        line += f" | {found[:, 0].mean():7.1f} {found[:, 0].max():5d} {skip_common.above(here[0], found[:, 0]):2d}/{draws} {found[:, 1].mean():6.1f} {found[:, 2].mean():5.1f}"
                    print(line)
        if kind == "head":
            print_item_stretches(in_window, where, drawn)


def print_item_stretches(in_window: np.ndarray, where: skip_common.Layout, discs: two_discs.Discs) -> None:
    """Per stretch of the tutorial the window (width 3, step a setting) that writes most of it, and what lies in it."""
    pieces = item_pieces(discs)
    w = list(WIDTHS).index(3)
    counts = skip_common.counted(in_window[:, w], where)
    sizes = where.class_sizes()
    print("\n== window of 3 items, stem head, step a setting of the stretch: the best window per stretch (drawn) ==")
    print(
        f"{'stretch':22} {'words':>5} {'-eody':>5} {'-edy':>5} {'window':30} {'step':7} {'written':>7} {'-eody':>5} {'-edy':>5}"
    )
    for k in where.units["tutorial"]:
        never, always = counts[:, :, 0, k], counts[:, :, 1, k]
        out = always[0].max() > never[0].max()
        mine = always if out else never
        setting = int(mine[0].argmax())
        ring = pieces[setting][0]
        ring_items = discs.items(ring)
        names = " ".join("".join(ring_items[(pieces[setting][1] + n) % len(ring_items)]) for n in range(3))
        stretch = where.text.stretches[k]
        print(
            f"{stretch.name:22} {len(stretch.tokens):5d} {sizes[2, k]:5d} {sizes[1, k]:5d} {'r' + str(ring) + ': ' + names:30} {'o out' if out else 'o kept':7} {mine[0, setting]:7d} {mine[2, setting]:5d} {mine[1, setting]:5d}"
        )


def without_bench(where: skip_common.Layout) -> tuple[skip_common.Layout, np.ndarray]:
    """The text with every bench with a tall sign dropped from its word, and which words had one."""
    marks = []
    stretches = []
    for stretch in where.text.stretches:
        tokens = []
        for token in stretch.tokens:
            marks.append(any(BENCH.search(reading) for reading in token.readings))
            readings = tuple(dict.fromkeys(BENCH.sub("", reading) for reading in token.readings))
            tokens.append(dataclasses.replace(token, readings=readings))
        stretches.append(dataclasses.replace(stretch, tokens=tuple(tokens)))
    return skip_common.Layout(common.Text(tuple(stretches)), where.units), np.array(marks)


def bench_sums(never: np.ndarray, always: np.ndarray, where: skip_common.Layout, marks: np.ndarray) -> np.ndarray:
    """
    [rule of BENCH_RULES][width][unit][all words, words with a mark] written, from the maps [turn][width][word] of
    the copy without the step and with it (module, Bench).
    """
    stretch_of = where.text.stretch_of
    starts = where.starts
    passed = np.cumsum(marks) - np.concatenate([[0], np.cumsum(marks)])[starts][stretch_of]
    flips = {"ignored": np.zeros(len(marks), dtype=bool), "toggle on": passed % 2 == 1, "toggle word": marks}
    out = []
    for rule in BENCH_RULES:
        if rule == "new turn":
            cuts = np.unique(np.concatenate([starts, np.flatnonzero(marks)]))
            chosen = best_of([never, always], cuts, marks)
        else:
            cuts = starts
            chosen = best_of([np.where(flips[rule] ^ first, always, never) for first in (False, True)], cuts, marks)
        owner = stretch_of[cuts]
        units = [chosen[..., np.isin(owner, list(span))].sum(axis=-1) for span in where.units.values()]
        out.append(np.stack(units).transpose(2, 0, 1))
    return np.stack(out)


def best_of(settings: list[np.ndarray], cuts: np.ndarray, marks: np.ndarray) -> np.ndarray:
    """
    [all words, words with a mark][width][piece]: every piece of the text between two cuts takes, of the maps given
    ([turn][width][word] each, one per setting), the setting and the turn that write most of its words.
    """
    counted = np.stack(
        [
            np.stack([np.add.reduceat(one & mask, cuts, axis=-1, dtype=np.int32) for mask in (True, marks)])
            for one in settings
        ]
    )
    flat = counted.transpose(1, 3, 0, 2, 4).reshape(2, counted.shape[3], -1, counted.shape[-1])
    choice = flat[0].argmax(axis=1)
    return np.take_along_axis(flat, choice[None, :, None, :], axis=2)[:, :, 0, :]


def print_bench(where: skip_common.Layout, draws: int) -> None:
    stripped, marks = without_bench(where)
    s = list(SHAPES).index(BENCH_SHAPE) * len(STEPS)
    print(
        f"\n== the bench with a tall sign as a switch ({BENCH_SHAPE}; words with a bench read without it), drawn wheel =="
    )
    print(
        "words written: sum over stretches of the best turn (and setting of the step); in brackets the words with a bench among them"
    )
    for unit, span in where.units.items():
        tokens = [token for k in span for token in stripped.text.stretches[k].tokens]
        first = stripped.starts[span[0]]
        print(f"  {unit}: {int(marks[first : first + len(tokens)].sum())} words with a bench of {len(tokens)}")
    for wide in WIDES:
        in_window = windows(written_map(two_discs.Discs.drawn(), stripped.text, wide))
        print_bench_table(
            f"window of places, {wide}", in_window[:, :, s, :], in_window[:, :, s + 1, :], stripped, where, marks, draws
        )
    in_window = item_map(two_discs.Discs.drawn(), stripped.text, "head")
    print_bench_table(
        "window of items, stem head", in_window[:, :, 0], in_window[:, :, 1], stripped, where, marks, draws
    )


def print_bench_table(
    name: str,
    never: np.ndarray,
    always: np.ndarray,
    stripped: skip_common.Layout,
    where: skip_common.Layout,
    marks: np.ndarray,
    draws: int,
) -> None:
    mine = bench_sums(never, always, stripped, marks)
    rng = streams.np_rng(skip_common.SEED, "bench", name)
    null = np.array([bench_sums(never, always, stripped, moved_marks(stripped, marks, rng)) for _ in range(draws)])
    print(f"\n-- {name} --")
    print(
        f"{'unit':9} w {'rule':12} {'all':>5} {'(bench)':>8} | marks moved: all mean max above, (bench) mean max above"
    )
    for u, unit in enumerate(where.units):
        for w, width in enumerate(WIDTHS):
            for r, rule in enumerate(BENCH_RULES):
                words, benches = mine[r, w, u]
                found = null[:, r, w, u]
                print(
                    f"{unit:9} {width} {rule:12} {words:5d} {'(' + str(benches) + ')':>8}"
                    f" | {found[:, 0].mean():7.1f} {found[:, 0].max():5d} {skip_common.above(words, found[:, 0]):2d}/{draws} {found[:, 1].mean():6.1f} {found[:, 1].max():4d} {skip_common.above(benches, found[:, 1]):2d}/{draws}"
                )
    if "bare" not in name:
        print_bench_lines(name, never, always, stripped, where, marks)


def moved_marks(where: skip_common.Layout, marks: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """The marks of every page moved round the page by one random offset."""
    return marks[skip_common.shifted_order(where, rng)]


def print_bench_lines(
    name: str,
    never: np.ndarray,
    always: np.ndarray,
    stripped: skip_common.Layout,
    where: skip_common.Layout,
    marks: np.ndarray,
) -> None:
    """The blocks of f66r with a bench: the turn and setting of the block (width 5), word by word what is written."""
    w = list(WIDTHS).index(5)
    print(
        f"\n== f66r, the blocks with a bench ({name}, width 5, the step a setting of the block): word, with the o kept / o out =="
    )
    for k in where.units["tutorial"]:
        stretch = where.text.stretches[k]
        first = stripped.starts[k]
        mine = slice(first, first + len(stretch.tokens))
        if stretch.page != "f66r" or not marks[mine].any():
            continue
        kept, out = never[:, w, mine], always[:, w, mine]
        score = np.maximum(kept.sum(axis=1), out.sum(axis=1))
        turn = int(score.argmax())
        setting = "o out" if out[turn].sum() > kept[turn].sum() else "o kept"
        words = []
        for n, token in enumerate(stretch.tokens):
            how = ("K" if kept[turn, n] else "") + ("O" if out[turn, n] else "") or "-"
            words.append(f"{token.written}{'*' if marks[mine][n] else ''}[{how}]")
        print(f"  {stretch.name}: turn {turn}, block {setting}, writes {score[turn]} | " + " ".join(words))
    print(
        "  [K] written with the o kept, [O] with the o left out, [KO] either way (no o in its piece), [-] not written, * has a bench"
    )


if __name__ == "__main__":
    main()
