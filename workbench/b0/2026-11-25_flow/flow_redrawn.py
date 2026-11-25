"""
The wheel redrawn with TIED errors: what a copyist does to a whole ring, not to each item on its own.

Question  How many words of flows A and B1 change when every ring is redrawn turned as a whole, pinned off its
          centre, or stretched; and does "the item above the sign" hold near the mark that was put on a sign and fall
          apart only far from it?
Errors    per sheet (ring 1, the row, ring 3, ring 4), each drawn on its own:
            turn       the whole ring turned by up to +-TURN of a place of the row
            eccentric  the pin off the centre by up to ECCENTRIC of the radius: an angle a is seen at
                       a + e sin(a - direction) (radians)
            stretch    the ring drawn as an ellipse, axes differing by up to STRETCH: a + (s / 2) sin(2 (a - direction))
          After them the sheets are laid as the drawn wheel lies at the line of the beginning: ring 1 with its `v`
          against the `o` of the row as drawn, ring 3 with its bare `v` against the bare `v` of ring 4 as drawn (the
          one place where the rings are aligned by a mark; the agents' reading, none of his words).
Measure   moved: the share of the words of the sample (flow_show's settings, the shape of f66r) that are another
          word; and the share of the cells that change by the distance, around the ring, of the place read from the
          mark that was aligned: for the disc the dial on the letter's sign, for ring 1 the line of the beginning.
          Flows C and D (flow_count.py) take only the order of the items and their signs: checked to be the same.
Rigid     (the second form, asked for by the wheel agent, 25 Nov 2026; the sizes and the yardstick written here
          BEFORE the run) every ring one rigid sheet: the disc whose mark is put on a sign has no turn of its own
          (the setting takes it away); ring 1 against the row once in register (who redraws sign under sign keeps
          it: the edges of the glyphs of ring 1 sit on the edges of the signs of the row, FAKTA I293) and once with
          one shift of up to half a place; and every item trembles against its own ring by up to a third, a half
          and a whole glyph (the median width of a glyph of that ring). The row is the frame and stays.
          Yardstick: the alignment on a sign SURVIVES when at half a glyph in register at most 0.10 of the words
          change, FALLS when more than 0.30 do, and is FRAGILE between.
Null      none; nothing is judged.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_flow ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_flow/flow_redrawn.py > results/2026-11-25_thread_beak_flow/redrawn_run.txt
"""

from __future__ import annotations

import math
import random
import statistics

import numpy as np

import flow_show as shown
import flow_count as counted
import flow_common as flow
from box.sources import f66r
from box.sources import wheel as wheel_data

TURN = 0.5
ECCENTRIC = 0.02
STRETCH = 0.02
DRAWS = 20
SEED = 1125
BINS = (0, 15, 30, 45, 90, 135, 180)
GLYPH_SHARES = (1 / 3, 1 / 2, 1.0)
SHIFT = 0.5
KINDS = (
    ("turn", (1, 0, 0)),
    ("eccentric", (0, 1, 0)),
    ("stretch", (0, 0, 1)),
    ("all three", (1, 1, 1)),
    ("all three, half size", (0.5, 0.5, 0.5)),
)
SETTINGS = (
    (
        "A, the setting of f66r.54",
        flow.Config("A", 4, flow.Dial(4, 5), "firstrow", "lastrow", "item"),
        54,
        0,
        "q1",
        "random2",
    ),
    (
        "A, most read back x words of the book",
        flow.Config("A", 4, flow.Dial(3, 8), "firstrow", "lastrow", "item"),
        44,
        0,
        "q1",
        "mirror",
    ),
    (
        "A, the same with the tail whole",
        flow.Config("A", 4, flow.Dial(3, 8), "whole", "whole", "item"),
        44,
        0,
        "q1",
        "mirror",
    ),
    ("B1 with a step", flow.Config("B1", 3, flow.Dial(4, 26), "first3", "lastrow", "item"), 0, 1, "alt", "mirror"),
    (
        "B1 with a step, pieces whole",
        flow.Config("B1", 3, flow.Dial(4, 26), "whole", "whole", "item"),
        0,
        1,
        "alt",
        "mirror",
    ),
)


def main() -> None:
    wheel = flow.drawn()
    plain = shown.latin_classes(shown.LETTERS)
    keys = shown.alphabet_keys()
    n = sum(len(line) for line in f66r.lines())
    print(
        f"errors per sheet: turn +-{TURN} of a place, pin off centre up to {ECCENTRIC} of the radius, ellipse up to {STRETCH}; {DRAWS} draws"
    )
    print("\nshare of the words of the sample that are another word on the redrawn wheel")
    print(f"{'setting':42}" + "".join(f"{name:>24}" for name, _ in KINDS))
    for title, config, state, step, policy, key in SETTINGS:
        one = shown.Setting(config, state, step, policy, key, 0.0, 0.0)
        mine = shown.enciphered(wheel, one, plain[:n], keys)
        cells = []
        for _, sizes in KINDS:
            moved = []
            for draw in range(DRAWS):
                other = tied(wheel, random.Random(SEED + draw), *sizes)
                moved.append(sum(a != b for a, b in zip(mine, shown.enciphered(other, one, plain[:n], keys))) / n)
                flow.forget(other)
            cells.append(f"{statistics.fmean(moved):24.3f}")
        print(f"{title:42}" + "".join(cells))
    same = all(
        counted.strip(tied(wheel, random.Random(SEED + draw), 1, 1, 1), ring) == counted.strip(wheel, ring)
        for draw in range(DRAWS)
        for ring in flow.OUTPUT_RINGS
    )
    print(
        f"flows C and D: the strips of rings 1, 3, 4 on every redrawn wheel are the drawn ones: {same} (0.000 everywhere)"
    )
    by_distance(wheel)
    rigid_table(wheel, plain, keys, n)


def rigid_table(wheel: flow.Wheel, plain: list[int], keys: dict, n: int) -> None:
    widths = {ring: glyph_width(ring) for ring in flow.OUTPUT_RINGS}
    print("\n== rigid sheets, every item trembling against its own ring by a share of a glyph ==")
    print(
        "median glyph: "
        + ", ".join(f"ring {ring} {width:.2f} degrees" for ring, width in widths.items())
        + f"; a place of the row {flow.CLICK:.2f}"
    )
    print("share of the words of the sample that are another word")
    heads = [f"{name} {'reg' if not shift else 'shift'}" for name in ("1/3", "1/2", "1") for shift in (False, True)]
    print(f"{'setting':42}" + "".join(f"{head:>12}" for head in heads))
    for title, config, state, step, policy, key in SETTINGS:
        one = shown.Setting(config, state, step, policy, key, 0.0, 0.0)
        mine = shown.enciphered(wheel, one, plain[:n], keys)
        cells = []
        for share in GLYPH_SHARES:
            for shift in (False, True):
                moved = []
                for draw in range(DRAWS):
                    other = rigid(wheel, random.Random(SEED + draw), share, shift, widths)
                    moved.append(sum(a != b for a, b in zip(mine, shown.enciphered(other, one, plain[:n], keys))) / n)
                    flow.forget(other)
                cells.append(f"{statistics.fmean(moved):12.3f}")
        print(f"{title:42}" + "".join(cells))
    print("\nshare of places that get another piece at half a glyph, by the piece")
    for shift in (False, True):
        others = [rigid(wheel, random.Random(SEED + draw), 0.5, shift, widths) for draw in range(DRAWS)]
        for kind in ("whole", "firstrow"):
            mine = [cell[0] if cell else "" for cell in flow.standing_pieces(wheel, kind, "item")]
            changed = statistics.fmean(
                sum(a != (b[0] if b else "") for a, b in zip(mine, flow.standing_pieces(other, kind, "item")))
                / flow.PLACES
                for other in others
            )
            print(f"  ring 1 over the row, {'one shift' if shift else 'in register'}, {kind:8} {changed:.3f}")
        if shift:
            continue
        for ring, dial in ((4, flow.V4), (3, flow.V3)):
            for kind in ("whole", "lastrow", "droprow"):
                mine = np.array(
                    [[cell[0] if cell else "" for cell in row] for row in flow.disc_pieces(wheel, ring, dial, kind)]
                )
                changed = np.mean(
                    [
                        mine
                        != np.array(
                            [
                                [cell[0] if cell else "" for cell in row]
                                for row in flow.disc_pieces(other, ring, dial, kind)
                            ]
                        )
                        for other in others
                    ]
                )
                print(f"  ring {ring} under the row, its v on a sign, {kind:8} {changed:.3f}")


def glyph_width(ring: int) -> float:
    return statistics.median(
        (glyph.end - glyph.start) % 360 for item in wheel_data.glyphs(ring) for glyph in item.glyphs
    )


def rigid(wheel: flow.Wheel, rng: random.Random, share: float, shift: bool, widths: dict[int, float]) -> flow.Wheel:
    """Rigid sheets (module, Rigid): every item moved by up to +-share of a glyph of its ring, ring 1 by one shift more when asked."""
    rings = {}
    for ring, items in wheel.rings.items():
        whole = rng.uniform(-SHIFT, SHIFT) * flow.CLICK if shift and ring == 1 else 0.0
        moved = []
        for item in items:
            by = whole + rng.uniform(-share, share) * widths[ring]
            moved.append(flow.Item(item.units, (item.start + by) % 360, (item.end + by) % 360, item.mark))
        rings[ring] = tuple(moved)
    return flow.Wheel(rings, wheel.row)


def tied(wheel: flow.Wheel, rng: random.Random, turn: float, eccentric: float, stretch: float) -> flow.Wheel:
    """The wheel with every sheet turned, pinned off centre and stretched (module), sizes as shares of TURN, ECCENTRIC, STRETCH."""
    maps = {sheet: sheet_error(rng, turn * TURN, eccentric * ECCENTRIC, stretch * STRETCH) for sheet in (1, 2, 3, 4)}
    rings = {
        ring: [(maps[ring](item.start), maps[ring](item.end), item) for item in wheel.rings[ring]]
        for ring in flow.OUTPUT_RINGS
    }
    row = np.array([maps[2](angle) for angle in wheel.row])
    back = {
        1: signed(middle(rings[1][0]) - row[0]) - signed(wheel.middle(flow.Dial(1, 0)) - wheel.row[0]),
        3: signed(middle(rings[3][flow.V3.place]) - middle(rings[4][flow.V4.place]))
        - signed(wheel.middle(flow.V3) - wheel.middle(flow.V4)),
        4: 0.0,
    }
    return flow.Wheel(
        {
            ring: tuple(
                flow.Item(item.units, (start - back[ring]) % 360, (end - back[ring]) % 360, item.mark)
                for start, end, item in rings[ring]
            )
            for ring in flow.OUTPUT_RINGS
        },
        row,
    )


def sheet_error(rng: random.Random, turn: float, eccentric: float, stretch: float):
    by = rng.uniform(-turn, turn) * flow.CLICK
    off, off_at = rng.uniform(0, eccentric), rng.uniform(0, 2 * math.pi)
    oval, oval_at = rng.uniform(0, stretch), rng.uniform(0, 2 * math.pi)

    def moved(angle: float) -> float:
        a = math.radians(angle)
        return (angle + by + math.degrees(off * math.sin(a - off_at) + oval / 2 * math.sin(2 * (a - oval_at)))) % 360

    return moved


def middle(entry: tuple[float, float, flow.Item]) -> float:
    start, end, _ = entry
    return (start + ((end - start) % 360) / 2) % 360


def signed(angle: float) -> float:
    return (angle + 180) % 360 - 180


def by_distance(wheel: flow.Wheel) -> None:
    """The share of cells that get another piece, by how far around the ring the place read lies from the aligned mark."""
    print(
        "\nshare of places that get another piece, by the distance (degrees around the ring) from the mark that was aligned; all three errors"
    )
    print(f"{'what is read':58}" + "".join(f"{f'{a}-{b}':>9}" for a, b in zip(BINS, BINS[1:])))
    others = [tied(wheel, random.Random(SEED + draw), 1, 1, 1) for draw in range(DRAWS)]
    halves = [tied(wheel, random.Random(SEED + draw), 0.5, 0.5, 0.5) for draw in range(DRAWS)]
    far = np.abs((wheel.row[:, None] - wheel.row[None, :] + 180) % 360 - 180)
    for title, drawn_wheels in (("", others), (", half size", halves)):
        for ring, dial in ((4, flow.V4), (3, flow.V3)):
            for kind in ("whole", "lastrow"):
                mine = np.array(
                    [[cell[0] if cell else "" for cell in row] for row in flow.disc_pieces(wheel, ring, dial, kind)]
                )
                changed = np.mean(
                    [
                        mine
                        != np.array(
                            [
                                [cell[0] if cell else "" for cell in row]
                                for row in flow.disc_pieces(other, ring, dial, kind)
                            ]
                        )
                        for other in drawn_wheels
                    ],
                    axis=0,
                )
                print(f"{f'ring {ring} under the row, its v on a sign, {kind}{title}':58}" + binned(changed, far))
        from_zero = np.abs((wheel.row - wheel.row[0] + 180) % 360 - 180)
        for kind in ("whole", "firstrow"):
            mine = np.array([cell[0] if cell else "" for cell in flow.standing_pieces(wheel, kind, "item")])
            changed = np.mean(
                [
                    mine != np.array([cell[0] if cell else "" for cell in flow.standing_pieces(other, kind, "item")])
                    for other in drawn_wheels
                ],
                axis=0,
            )
            print(f"{f'ring 1 over the row, laid at the zero line, {kind}{title}':58}" + binned(changed, from_zero))


def binned(changed: np.ndarray, far: np.ndarray) -> str:
    return "".join(f"{changed[(far >= a) & (far < b + (b == 180))].mean():9.3f}" for a, b in zip(BINS, BINS[1:]))


if __name__ == "__main__":
    main()
