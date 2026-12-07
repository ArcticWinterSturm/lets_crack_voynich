"""
A description without a verdict: for every stretch of f57r (two paragraphs), f88v (three paragraphs) and f66r (the
fifteen blocks of the column), at which turn of the inner disc does the wheel of two discs write most of its words,
how many, and does the drawn wheel write more than a wheel with its items dealt?

Question  Does one standing of the inner disc per stretch write the words of the stretch from single spokes, and is
          that the drawn geometry (what lies under what) or would any wheel with these items do?
Measure   per shape and dial the sum over the stretches of the most words one turn writes (disc_common, Sum); the
          share of words and of signs; per stretch its best turn.
Null      matched (20 wheels with the items dealt among places of as many signs), shift and deal of the borders of
          the stretches (20 draws each), all by the same code. For "the best of all shapes and dials" each wheel
          takes its own best, so the freedom is the same.
Control   none of its own: tests/box/wheel/test_two_discs.py holds the cipher to the table of the wheel and to the
          line f66r.54 (FAKTA I290).
Merged    nothing (disc_common, Word).

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_describe.py > results/2026-12-07_two_disc_section_reader/describe_run.txt
"""

from __future__ import annotations

import argparse
import collections

import numpy as np

import disc_common as common
from box.wheel import two_discs
from box.control import streams

NEST_SHAPES = list(common.NAMED.values())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=common.DRAWS)
    args = parser.parse_args()

    text = common.tutorial()
    shapes = two_discs.shapes()
    print(f"stretches {len(text.stretches)}, words {len(text.tokens)}, distinct readings {len(text.by_reading)}")
    print(f"shapes {len(shapes)}, dials {len(two_discs.DIALS)}, turns {two_discs.PLACES}, matched wheels {args.draws}")

    drawn = common.written_map(two_discs.Discs.drawn(), text, shapes)
    dealt = [common.written_map(two_discs.Discs.dealt(common.SEED + draw), text, shapes) for draw in range(args.draws)]
    sizes = np.array([len(stretch.tokens) for stretch in text.stretches])
    signs = np.array([token.signs for token in text.tokens], dtype=float)

    print_reach(drawn, dealt, text)
    print_totals(drawn, dealt, text, shapes, args.draws)
    best = best_of(drawn, text)
    print_stretches(drawn, dealt, text, shapes, sizes, signs, best)
    print_switch(drawn, text, shapes, best)
    print_margin(drawn, text, shapes, best)
    print_nests(text, args.draws)


def best_of(written: np.ndarray, text: common.Text) -> tuple[int, int]:
    """The (dial, shape) with the largest total of a map."""
    total = common.totals(common.counts(written, text.stretch_of, len(text.stretches)))
    dial, shape = np.unravel_index(int(total.argmax()), total.shape)
    return int(dial), int(shape)


def print_reach(drawn: np.ndarray, dealt: list[np.ndarray], text: common.Text) -> None:
    """How much of the text the cipher can write at all, with every turn, shape and dial allowed per word."""
    ever = drawn.any(axis=(0, 1, 2))
    null = [found.any(axis=(0, 1, 2)).sum() for found in dealt]
    print("\n== words some standing and shape writes (any turn, any shape, any dial; the ceiling of the family) ==")
    print(
        f"drawn {int(ever.sum())} of {len(ever)} ({ever.mean():.3f}); matched mean {np.mean(null):.1f}, max {max(null)}, drawn above {common.above(ever.sum(), null)} of {len(null)}"
    )
    missing = collections.Counter(token.written for token, hit in zip(text.tokens, ever) if not hit)
    print(
        "most frequent words no standing writes: "
        + ", ".join(f"{word} {count}" for word, count in missing.most_common(25))
    )
    written = collections.Counter(token.written for token, hit in zip(text.tokens, ever) if hit)
    print(
        "most frequent words some standing writes: "
        + ", ".join(f"{word} {count}" for word, count in written.most_common(25))
    )


def print_totals(
    drawn: np.ndarray, dealt: list[np.ndarray], text: common.Text, shapes: list[two_discs.Shape], draws: int
) -> None:
    count = len(text.stretches)
    total = common.totals(common.counts(drawn, text.stretch_of, count))
    null = np.array([common.totals(common.counts(found, text.stretch_of, count)) for found in dealt])
    borders = {}
    for kind in ("shift", "deal"):
        rng = streams.np_rng(common.SEED, "borders", kind)
        borders[kind] = np.array(
            [common.totals(common.counts(drawn, common.null_stretches(text, kind, rng), count)) for _ in range(draws)]
        )

    print(
        f"\n== total: sum over the {count} stretches of the most words one turn writes, of {len(text.tokens)} words =="
    )
    print(f"{'shape':38} {'dial':5} {'drawn':>5} | matched mean max above | shift mean max above | deal mean max above")
    rows = [(name, shapes.index(shape)) for name, shape in common.NAMED.items()]
    for name, s in rows:
        d = int(total[:, s].argmax())
        line = f"{name + ': ' + str(shapes[s]):38} {two_discs.DIALS[d]:5} {total[d, s]:5.0f} | {null[:, :, s].max(1).mean():6.1f} {null[:, :, s].max():4.0f} {common.above(total[d, s], null[:, :, s].max(1)):3d}/{draws}"
        for kind in ("shift", "deal"):
            line += f" | {borders[kind][:, d, s].mean():6.1f} {borders[kind][:, d, s].max():4.0f} {common.above(total[d, s], borders[kind][:, d, s]):3d}/{draws}"
        print(line)

    top = np.argsort(-total.max(0))[:12]
    print(
        "\nthe twelve shapes with the largest total on the drawn wheel (each at its best dial; matched = the same shape, its best dial):"
    )
    for s in top:
        d = int(total[:, s].argmax())
        print(
            f"  {shapes[s]!s:38} {two_discs.DIALS[d]:5} {total[d, s]:5.0f} | matched {null[:, :, s].max(1).mean():6.1f} max {null[:, :, s].max():4.0f} above {common.above(total[d, s], null[:, :, s].max(1)):3d}/{draws}"
        )
    own = null.reshape(draws, -1).max(1)
    print(
        f"\nbest of all shapes and dials: drawn {total.max():.0f}; matched wheels, each its own best: mean {own.mean():.1f}, max {own.max():.0f}, drawn above {common.above(total.max(), own)} of {draws}"
    )
    d, s = np.unravel_index(int(total.argmax()), total.shape)
    for kind in ("shift", "deal"):
        mine = borders[kind].reshape(draws, -1).max(1)
        print(
            f"  borders {kind}, each draw its own best shape and dial: mean {mine.mean():.1f}, max {mine.max():.0f}, drawn above {common.above(total.max(), mine)} of {draws}"
        )


def print_stretches(
    drawn: np.ndarray,
    dealt: list[np.ndarray],
    text: common.Text,
    shapes: list[two_discs.Shape],
    sizes: np.ndarray,
    signs: np.ndarray,
    best: tuple[int, int],
) -> None:
    count = len(text.stretches)
    views = [("best total", *best)] + [
        (name, None, shapes.index(shape)) for name, shape in list(common.NAMED.items())[:4]
    ]
    for name, dial, s in views:
        per = common.counts(drawn, text.stretch_of, count)
        if dial is None:
            dial = int(common.totals(per)[:, s].argmax())
        by_signs = common.counts(drawn, text.stretch_of, count, signs)
        null = np.array([common.counts(found, text.stretch_of, count)[dial, :, s].max(0) for found in dealt])
        print(f"\n== per stretch, shape {name}: {shapes[s]}, dial {two_discs.DIALS[dial]} ==")
        print(
            f"{'stretch':22} {'words':>5} {'best turn(s)':24} {'written':>7} {'share':>6} {'signs':>6} | matched mean max above"
        )
        for k, stretch in enumerate(text.stretches):
            column = per[dial, :, s, k]
            most = column.max()
            turns = [int(turn) for turn in np.flatnonzero(column == most)] if most else []
            sign_share = by_signs[dial, turns[0], s, k] / signs[text.stretch_of == k].sum() if turns else 0.0
            listed = ",".join(map(str, turns[:6])) + ("…" if len(turns) > 6 else "")
            print(
                f"{stretch.name:22} {sizes[k]:5d} {listed:24} {most:7.0f} {most / sizes[k]:6.3f} {sign_share:6.3f} | {null[:, k].mean():5.2f} {null[:, k].max():3.0f} {common.above(most, null[:, k]):3d}/{len(dealt)}"
            )
        best_sum = per[dial, :, s, :].max(0).sum()
        print(
            f"{'sum':22} {sizes.sum():5d} {'':24} {best_sum:7.0f} {best_sum / sizes.sum():6.3f}        | {null.sum(1).mean():5.1f} {null.sum(1).max():3.0f} {common.above(best_sum, null.sum(1)):3d}/{len(dealt)}"
        )


def print_switch(drawn: np.ndarray, text: common.Text, shapes: list[two_discs.Shape], best: tuple[int, int]) -> None:
    """The stretches with `-eody` beside those with `-edy`: the turns that write most of each, and what they write."""
    dial, s = best
    per = common.counts(drawn, text.stretch_of, len(text.stretches))
    discs = two_discs.Discs.drawn()
    print(f"\n== what the best turn of a stretch writes, shape {shapes[s]}, dial {two_discs.DIALS[dial]} ==")
    for k, stretch in enumerate(text.stretches):
        column = per[dial, :, s, k]
        if not column.max():
            print(f"{stretch.name}: no turn writes a word")
            continue
        turn = int(column.argmax())
        standing = discs.standing(turn, two_discs.DIALS[dial])
        wanted = {reading for token in stretch.tokens for reading in token.readings}
        found = []
        for place in range(two_discs.PLACES):
            for word, above, below in standing.ways_at(place, shapes[s]):
                if word in wanted:
                    found.append(
                        f"{word} @{place}:{standing.row[place]} q{place // 17 + 1} [{item_name(above)} | {item_name(below)}]"
                    )
        eody = sum(any(reading.endswith("eody") for reading in token.readings) for token in stretch.tokens)
        edy = sum(any(reading.endswith("edy") for reading in token.readings) for token in stretch.tokens)
        print(
            f"{stretch.name}: -eody {eody}, -edy {edy}; turn {turn} ({standing.row[turn]} q{turn // 17 + 1}, {standing.degrees:.1f} deg): "
            + "; ".join(found)
        )


def print_margin(drawn: np.ndarray, text: common.Text, shapes: list[two_discs.Shape], best: tuple[int, int]) -> None:
    """
    The marginal word of every block of f66r on the wheel: the items it is, or is the head of, the places of the
    row whose spokes lie on them as the wheel is drawn, and whether a best turn of the block is one of those places.
    """
    dial, s = best
    per = common.counts(drawn, text.stretch_of, len(text.stretches))
    standing = two_discs.Discs.drawn().standing(0)
    print(
        f"\n== the marginal word of a block of f66r and the best turn of the block (shape {shapes[s]}, dial {two_discs.DIALS[dial]}) =="
    )
    for k, stretch in enumerate(text.stretches):
        if stretch.page != "f66r":
            continue
        margin = stretch.name.split()[-1]
        column = per[dial, :, s, k]
        turns = {int(turn) for turn in np.flatnonzero(column == column.max())} if column.max() else set()
        over: dict[str, set[int]] = {}
        for place in range(two_discs.PLACES):
            for lying in standing.on_spoke(place).values():
                item = "" if lying is None else "".join(lying.signs)
                if (
                    lying is not None
                    and len(item) > 1
                    and (item == margin or item.startswith(margin) or margin.startswith(item))
                ):
                    over.setdefault(f"r{lying.ring}:{lying.item} {item}", set()).add(place)
        places = set().union(*over.values()) if over else set()
        where = (
            "; ".join(f"{item} at places {sorted(found)}" for item, found in over.items())
            or "no item is it or its head"
        )
        print(
            f"{stretch.name:22} best turns {sorted(turns)[:8]} | {where} | a best turn among them: {'yes' if turns & places else 'no'}"
        )


def item_name(lying: two_discs.Lying | None) -> str:
    return "-" if lying is None else f"r{lying.ring}:{lying.item} {''.join(lying.signs)}"


def print_nests(text: common.Text, draws: int) -> None:
    """The axis of the nest: the named shapes with the items one and two off the spoke met too."""
    count = len(text.stretches)
    print("\n== nests: the named shapes with the neighbouring items met too (reach 1, 2); total as above ==")
    print(
        f"{'shape':38} reach {'drawn':>5} {'share':>6} | matched mean max above | ambiguous words per table, drawn (mean share)"
    )
    for reach in (0, 1, 2):
        drawn_discs = two_discs.Discs.drawn()
        drawn = common.totals(
            common.counts(common.written_map(drawn_discs, text, NEST_SHAPES, reach), text.stretch_of, count)
        )
        null = np.array(
            [
                common.totals(
                    common.counts(
                        common.written_map(two_discs.Discs.dealt(common.SEED + draw), text, NEST_SHAPES, reach),
                        text.stretch_of,
                        count,
                    )
                )
                for draw in range(draws)
            ]
        )
        for s, (name, shape) in enumerate(common.NAMED.items()):
            d = int(drawn[:, s].argmax())
            tables = [
                drawn_discs.standing(turn, two_discs.DIALS[d], reach).table(shape)
                for turn in range(0, two_discs.PLACES, 4)
            ]
            ambiguous = np.mean([len(table.ambiguous()) / max(1, len(table.vocabulary())) for table in tables])
            print(
                f"{name + ': ' + str(shape):38} {reach:5d} {drawn[d, s]:5.0f} {drawn[d, s] / len(text.tokens):6.3f} | {null[:, :, s].max(1).mean():6.1f} {null[:, :, s].max():4.0f} {common.above(drawn[d, s], null[:, :, s].max(1)):3d}/{draws} | {ambiguous:.3f}"
            )
    print_nest_stretches(text, draws)


def print_nest_stretches(
    text: common.Text, draws: int, name: str = "b row cut", dial: str = "drawn", reach: int = 1
) -> None:
    """Per stretch the best turn of one shape with the nest of one item each way, and what that turn writes."""
    shape = common.NAMED[name]
    count = len(text.stretches)
    discs = two_discs.Discs.drawn()
    per = common.counts(common.written_map(discs, text, [shape], reach, (dial,)), text.stretch_of, count)[0, :, 0, :]
    null = np.array(
        [
            common.counts(
                common.written_map(two_discs.Discs.dealt(common.SEED + draw), text, [shape], reach, (dial,)),
                text.stretch_of,
                count,
            )[0, :, 0, :].max(0)
            for draw in range(draws)
        ]
    )
    print(f"\n== per stretch with the nest: {name}: {shape}, dial {dial}, reach {reach} ==")
    print(
        f"{'stretch':22} {'words':>5} {'-eody':>5} {'-edy':>5} {'best turn(s)':20} {'written':>7} {'share':>6} | matched mean max above | what the first best turn writes"
    )
    for k, stretch in enumerate(text.stretches):
        most = per[:, k].max()
        turns = [int(turn) for turn in np.flatnonzero(per[:, k] == most)] if most else []
        eody = sum(any(reading.endswith("eody") for reading in token.readings) for token in stretch.tokens)
        edy = sum(any(reading.endswith("edy") for reading in token.readings) for token in stretch.tokens)
        wrote = ""
        if turns:
            vocabulary = discs.standing(turns[0], dial, reach).table(shape).vocabulary()
            found = collections.Counter(
                token.written for token in stretch.tokens if any(reading in vocabulary for reading in token.readings)
            )
            wrote = " ".join(f"{word}" + (f"×{times}" if times > 1 else "") for word, times in found.items())
        listed = ",".join(map(str, turns[:5])) + ("…" if len(turns) > 5 else "")
        print(
            f"{stretch.name:22} {len(stretch.tokens):5d} {eody:5d} {edy:5d} {listed:20} {most:7.0f} {most / len(stretch.tokens):6.3f} | {null[:, k].mean():5.2f} {null[:, k].max():3.0f} {common.above(most, null[:, k]):3d}/{draws} | {wrote}"
        )
    total = per.max(0).sum()
    print(
        f"{'sum':22} {len(text.tokens):5d} {'':5} {'':5} {'':20} {total:7.0f} {total / len(text.tokens):6.3f} | {null.sum(1).mean():5.1f} {null.sum(1).max():3.0f} {common.above(total, null.sum(1)):3d}/{draws}"
    )


if __name__ == "__main__":
    main()
