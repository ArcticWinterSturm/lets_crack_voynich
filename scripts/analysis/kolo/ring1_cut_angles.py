"""
Where ring 1 was cut (step 1 of peeling the last step, 7 Nov 2026; RemoteFox: "matchujeme ciphertext na mista kola
a hledame v tom pattern, posledni krok algoritmu"; measured by Fable outside the repo, moved onto box here).

Question  Ring 1 stands still against the row, so every piece of ring 1 in the envelope of a word tells, without the
          setting, at which drawn angle the item was cut. Do the cuts the text uses stand on the middles of the row's
          signs, on their edges, on a grid of degrees, or nowhere?
Text      the envelope (box.wheel.envelope.catalog, the wheel mode: sh and ch signs of the wheel) of f66r (the lines
          of text from paper) and f58r (his reading). Over every decomposition of every variant of a word, every
          piece that stands on ring 1 as a cut (not the whole item) gives its cut boundaries: the left one when the
          piece does not start the item, the right one when it does not end it. A word's mass 1 is spread evenly over
          its decompositions and, inside one, over every place the piece stands at (all rings). Beside it the same
          over pinned pieces only (one place on the wheel).
Drawing   the same measure without the text: the 113 boundaries between neighbouring glyphs of ring 1
          (box.sources.wheel.glyphs) and the distinct cut angles of ring 1 that the envelope can cut at all
          (box.wheel.envelope.index), each weight 1.
Measure   per boundary its distance to the nearest middle and to the nearest edge (start or end) of a row sign
          (box.sources.wheel.row), in degrees; the share of mass within 0.5 and 1.0 degrees of a middle / an edge; the
          mean distance to a middle; the signed offset to the nearest middle in eighths of a click. For degrees: the
          mass by angle modulo 1 degree (tenths) and modulo one click of the row from its zero.
Null      the row turned against ring 1 by a uniform random angle (DRAWS draws, seed SEED for every block): the same
          boundaries, the same code; mean, sd and the number of draws at or above the real value.
Control   the drawing: if ring 1 is drawn in register with the row, its glyph boundaries stand on the row's edges
          without any text, and so does every cut the envelope can make; the text then says something only beyond it.
Merges    nothing beyond the envelope's wheel mode (the a family one sign that may be cut).

Prediction (written by Fable before the run). If the thread stands on a row sign, the mass within 1 degree of a middle
(or of an edge) stands above every draw on both pages; a flat histogram says the cuts do not follow the row, and no
grid of degrees shows in the angle modulo 1 degree.

Run from data/:
  mkdir -p results/2026-11-07_ring1_cut_angles && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring1_cut_angles.py > results/2026-11-07_ring1_cut_angles/ring1_cut_angles_run.txt
"""

from __future__ import annotations

import json
import random
import functools
from collections import Counter
from dataclasses import dataclass

import numpy as np

from box.sources import wheel
from box.wheel import envelope

PAGES = ("f66r", "f58r")
DRAWS = 200
SEED = 7
RING = 1
NEAR = 0.5
CLICK = wheel.CLICK
OFFSET_BINS = np.arange(-CLICK / 2, CLICK / 2 + 1e-9, CLICK / 8)
DEGREE_BINS = np.arange(0, 1.0001, 0.1)
CLICK_BINS = np.arange(0, CLICK + 1e-9, CLICK / 8)
ALL = "all decompositions"
PINNED = "pinned pieces"


def main() -> None:
    print(__doc__.split("Prediction (written by Fable before the run).")[1].split("Run from")[0].strip())
    row = Row.of(wheel.row())
    zero = wheel.geometry().quarters[0]

    for label, angles in (
        ("glyph boundaries of ring 1", glyph_boundaries()),
        ("cut angles of the envelope on ring 1", envelope_cut_angles()),
    ):
        cuts = [Cut(angle, 1.0, "drawing") for angle in angles]
        report({"drawing": label, "boundaries": len(cuts)}, cuts, row, zero)

    for page in PAGES:
        for label, cuts in collect(page).items():
            sides = Counter()
            for cut in cuts:
                sides[cut.side] += cut.weight
            head = {"page": page, "pieces": label}
            print(
                json.dumps(
                    {
                        **head,
                        "cut_mass": round(sum(sides.values()), 1),
                        "by_side": {k: round(v, 1) for k, v in sides.items()},
                    }
                )
            )
            report(head, cuts, row, zero)


def glyph_boundaries() -> list[float]:
    """Every boundary between two neighbouring glyphs inside an item of ring 1, as drawn."""
    return [item.glyphs[k].end for item in wheel.glyphs(RING) for k in range(len(item.glyphs) - 1)]


def envelope_cut_angles() -> list[float]:
    """Every distinct angle at which the envelope cuts an item of ring 1 (any piece, any page)."""
    found = set()
    for locations in envelope.index().values():
        for location in locations:
            if location.ring == RING and not location.whole:
                found |= {angle for angle, _ in cut_bounds(location)}
    return sorted(found)


def collect(page: str) -> dict[str, list[Cut]]:
    """Cut boundaries on ring 1 with their mass, over all decompositions and over pinned pieces only."""
    out: dict[str, list[Cut]] = {ALL: [], PINNED: []}
    for word in envelope.catalog(page).words():
        found = word.decompositions()
        if not found:
            continue

        share = 1.0 / len(found)
        for _, decomposition in found:
            for piece in decomposition.pieces:
                places = piece.locations
                for location in places:
                    if location.ring != RING or location.whole:
                        continue
                    for angle, side in cut_bounds(location):
                        out[ALL].append(Cut(angle, share / len(places), side))
                        if len(places) == 1:
                            out[PINNED].append(Cut(angle, share, side))
    return out


def cut_bounds(location: envelope.Location) -> list[tuple[float, str]]:
    """The boundaries of a piece that cut its item: left when it does not start the item, right when it does not end it."""
    bounds = []
    if location.glyph_start > 0:
        bounds.append((location.angle_start, "left"))
    if location.glyph_end < glyph_counts()[location.place]:
        bounds.append((location.angle_end, "right"))
    return bounds


@functools.cache
def glyph_counts() -> tuple[int, ...]:
    """The number of glyphs of every item of ring 1, by place (wheel.glyphs rebuilds the rings on every call)."""
    return tuple(len(item.glyphs) for item in wheel.glyphs(RING))


def report(head: dict, cuts: list[Cut], row: Row, zero: float) -> None:
    angles, at = np.unique(np.array([cut.angle for cut in cuts]), return_inverse=True)
    weights = np.bincount(at, weights=np.array([cut.weight for cut in cuts]))
    real = statistics(angles, weights, row)

    nulls: dict[str, list[float]] = {key: [] for key, value in real.items() if isinstance(value, float)}
    rng = random.Random(SEED)
    for _ in range(DRAWS):
        turned = row.turned(rng.uniform(0, 360))
        for key, value in statistics(angles, weights, turned).items():
            if key in nulls:
                nulls[key].append(value)

    summary = {}
    for key, value in real.items():
        if key not in nulls:
            summary[key] = value
            continue
        draws = np.array(nulls[key])
        summary[key] = {
            "real": round(value, 3),
            "null_mean": round(float(draws.mean()), 3),
            "null_sd": round(float(draws.std()), 3),
            "draws_ge_real": int((draws >= value).sum()),
        }
    print(json.dumps({**head, **summary}))

    grids = {
        "angle_mod_1deg_tenths": histogram(angles % 1.0, weights, DEGREE_BINS),
        "angle_mod_click_eighths": histogram((angles - zero) % CLICK, weights, CLICK_BINS),
    }
    print("  " + json.dumps({**head, **grids}))


def statistics(angles: np.ndarray, weights: np.ndarray, row: Row) -> dict:
    to_middle = circular_distance(angles, row.middles)
    to_edge = circular_distance(angles, row.edges)
    total = weights.sum()
    return {
        "within_0.5_of_middle": float(weights[to_middle <= NEAR].sum() / total),
        "within_1.0_of_middle": float(weights[to_middle <= 1.0].sum() / total),
        "within_0.5_of_edge": float(weights[to_edge <= NEAR].sum() / total),
        "within_1.0_of_edge": float(weights[to_edge <= 1.0].sum() / total),
        "mean_distance_to_middle": float((weights * to_middle).sum() / total),
        "offset_to_middle_histogram": histogram(signed_offset(angles, row.middles), weights, OFFSET_BINS),
    }


def circular_distance(angles: np.ndarray, targets: np.ndarray) -> np.ndarray:
    diff = (angles[:, None] - targets[None, :] + 180) % 360 - 180
    return np.abs(diff).min(1)


def signed_offset(angles: np.ndarray, targets: np.ndarray) -> np.ndarray:
    diff = (angles[:, None] - targets[None, :] + 180) % 360 - 180
    nearest = np.abs(diff).argmin(1)
    return diff[np.arange(len(angles)), nearest]


def histogram(values: np.ndarray, weights: np.ndarray, bins: np.ndarray) -> list[float]:
    found, _ = np.histogram(values, bins=bins, weights=weights)
    return [round(float(x / weights.sum()), 3) for x in found]


@dataclass(frozen=True, slots=True)
class Cut:
    """One cut boundary on ring 1: its drawn angle, its mass, which side of the piece it is (or "drawing")."""

    angle: float
    weight: float
    side: str


@dataclass(frozen=True, slots=True)
class Row:
    """The middles and the edges (start and end) of the 68 signs of the row, in degrees."""

    middles: np.ndarray
    edges: np.ndarray

    @classmethod
    def of(cls, items: list[wheel.Item]) -> Row:
        return cls(
            np.array([item.middle for item in items]),
            np.array([angle for item in items for angle in (item.start, item.end)]),
        )

    def turned(self, turn: float) -> Row:
        return Row((self.middles + turn) % 360, (self.edges + turn) % 360)


if __name__ == "__main__":
    main()
