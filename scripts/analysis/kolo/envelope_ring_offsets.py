"""
Ring offsets from the envelope: do the pieces of one word stand on the wheel of f57v at angular distances that tell
which rings turn together? (RemoteFox 4 Nov 2026: "na tom pařezu je kolo 1. a pak se na to připíchnou dvě kola ...
jeden je staticky na špalku, dva pod ním rotují. zatím jsme zkoušeli jen rotaci dvou"; "nevím jestli by to nešlo
nějak odvodit, nebo změřit z obálek".)

Question  Which pairs of rings behave as fixed together and which as turning against each other, and so which cut of
          the wheel into discs (1|2|34, 1|23|4, 12|3|4, 12|34, 123|4) the text supports.
Text      the envelope (box.wheel.envelope, the wheel mode, the wheel read since 2 Nov): every word with every
          decomposition into pieces of the wheel and every place each piece stands at. His four read pages by
          paragraph and the book (his reading where he read, ZL elsewhere, text of paragraphs) by page.
Weights   over decompositions: `weighted` (every decomposition, weight exp(fewest - pieces)), `cheapest` (the cheapest
          to a human by the envelope's cost, ties shared), `unique` (only words with a single decomposition); the
          weight of a piece is shared evenly among the places it stands at.
Measure   M1 (asked): for every pair of pieces of one decomposition and every pair of their places, the angular
          difference in the drawn position (the later piece minus the earlier on one ring, the inner ring minus the
          outer between two), in bins of 5 degrees per pair of rings.
            book   the largest share of the weight in a 35-degree window anywhere: one offset for the whole text
                   (rings fixed together, the pieces of a word taken along one thread);
            gain   the same with a window of its own per unit (page / paragraph), weighted, minus book: one offset per
                   unit, another in the next (a disc turned per unit);
            drawn  the share in the window at 0 (the thread as drawn).
          M2 (added, because M1 is blind when every letter writes from one ring, as the cracker's programs do): per
          ring the profile of the places used per unit; the units aligned by a shift each to a template built from
          the aligned units (ALIGN_ROUNDS rounds, leave-one-out); gain = aligned fit minus the fit at shift 0 to the
          book's profile (cosines of centred profiles). Two turning rings on one disc shift together: the share of
          units whose shifts differ by the mode +- 15 degrees (agree).
Nulls     N1 the second piece of every pair dealt among the pairs of its unit (the unit's pieces kept, the word
          broken); N2 the wheel turned, every ring by a random angle: only `drawn` depends on it, so it is computed
          exactly (the window at 0 against the windows at every angle); N3 the items of every ring dealt among its
          places (geometry broken, vocabulary kept). DRAWS draws each, the same code.
Rule      fixed before the plants were run: a pair of rings is `turning` when gain is z >= Z over N1 and N3, else
          `fixed` when book is z >= Z over N1 and N3; a ring turns (M2) when its gain is z >= Z over N3; two turning
          rings share a disc when agree is z >= Z over N3, they are apart when it is z < 1.
Control   plants in the shape of the same text, measured by the same code:
            thread   every word one plain letter (Latin, 17 classes onto the places of the row), 1 to 3 pieces taken
                     along the thread through its sign on the row (any quarter) on distinct rings, a whole item or a
                     run of 1 to 3 letters around the thread; every disc but ring 1's turned per unit by a random
                     offset; cuts 1234, 12|34, 123|4, 1|2|34, 1|23|4, 12|3|4; signal share 1.0 and 0.3 (the rest of
                     the words: the same pieces at independent threads); letters slipped at 4 %;
            cracker  short_programs/plant.py written in the shape of the text, one setting per unit in cut 12|34 or
                     123|4, scribe's slips and foreign units as practical.py, with q1+next2+thread4+item (writes ring
                     4) and q1+thread3+item (ring 3). The cracker has no two turning discs (another agent builds them).
Merges    nothing beyond the envelope's wheel mode (sh, ch signs of the wheel; the a family one sign that may be cut).

Run from data/:
  OMP_NUM_THREADS=1 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_ring_offsets.py --workers 2 > results/2026-11-04_envelope_ring_offsets/envelope_ring_offsets_run.txt
"""

from __future__ import annotations

import math
import time
import zlib
import random
import argparse
import functools
import multiprocessing
from collections import Counter
from dataclasses import dataclass

import numpy as np
from scipy import sparse

from box.sources import wheel
from box.sources import manuscript
from box.wheel import envelope as ev
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac

BINS = 72
DEGREES = 360 / BINS
HALF = 3
DRAWS = 20
Z = 3.0
SEED = 20261104
ALIGN_ROUNDS = 5
RINGS = (1, 2, 3, 4)
PAIRS = tuple((a, b) for a in RINGS for b in RINGS if a <= b)
WEIGHTINGS = ("weighted", "cheapest", "unique")
READ_PAGES = ("f49v", "f58r", "f85r1", "f66r")
CUTS = {
    "1234": ((1, 2, 3, 4),),
    "12|34": ((1, 2), (3, 4)),
    "123|4": ((1, 2, 3), (4,)),
    "1|2|34": ((1,), (2,), (3, 4)),
    "1|23|4": ((1,), (2, 3), (4,)),
    "12|3|4": ((1, 2), (3,), (4,)),
}
SHARES = (1.0, 0.3)
SLIP = 0.04
SLIP_LETTERS = ("o", "e", "d", "y", "a", "l", "k", "r", "s", "ch", "i", "t")
PIECES_PER_WORD = ((1, 0.15), (2, 0.55), (3, 0.30))
RING_CHANCE = {1: 1.0, 2: 0.5, 3: 1.0, 4: 1.0}
CRACKER_PROGRAMS = ("q1+next2+thread4+item", "q1+thread3+item")
CRACKER_CUTS = ("12|34", "123|4")
CRACKER_ERRORS = 0.04
CRACKER_FOREIGN = 0.1
LEFT_OUT_MAX = 0.2
COST_BASE = 100
NULL_SPREAD_FLOOR = 1e-3
PREDICTION = """\
PREDICTION (written before the manuscript was measured): I197 found no geometric rule of composition (same ray among
them) and I198 no shift of the row per page over the atlas, so: M1 no pair of different rings above N1 and N3 (neither
fixed nor turning), the same ring at most a little locality from items cut in two; M2 no ring turning over N3. If the
thread plants pass, a pair or ring in the manuscript above the rule would be new."""


def main() -> None:
    global DRAWS
    args = parse_args()
    DRAWS = args.draws
    started = time.time()
    print(__doc__.split("\n\nRun from")[0])
    print(
        f"\nbins {DEGREES:g} degrees, window +-{HALF} bins ({(2 * HALF + 1) * DEGREES:g} degrees), draws {DRAWS}, z {Z}"
    )
    print(f"pieces of the wheel in the envelope's index: {len(pieces())}")

    texts = {"read": read_text(), "book": book_text()}
    jobs = []
    for scope in args.scopes:
        if "thread" in args.kinds:
            jobs += [
                (scope, "thread", cut, share)
                for cut in args.cuts
                for share in args.shares
                if scope == "book" or share == 1.0
            ]
        if scope == "book" and "cracker" in args.kinds:
            jobs += [
                (scope, "cracker", f"{program} {cut}", 0.0)
                for program in CRACKER_PROGRAMS
                for cut in CRACKER_CUTS
            ]
        if "manuscript" in args.kinds:
            jobs.append((scope, "manuscript", "", 0.0))

    with multiprocessing.Pool(args.workers) as pool:
        results = pool.map(run_job, jobs, chunksize=1)

    for (scope, kind, cut, share), result in zip(jobs, results):
        if kind == "manuscript":
            print("\n" + PREDICTION)
        print_result(scope, kind, cut, share, texts[scope], result)

    print_power(jobs, results)
    print(f"\ntook {time.time() - started:.0f} s")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument(
        "--draws",
        type=int,
        default=DRAWS,
        help="null draws (fewer only for a smoke run)",
    )
    parser.add_argument(
        "--scopes", nargs="+", default=["read", "book"], choices=["read", "book"]
    )
    parser.add_argument(
        "--kinds",
        nargs="+",
        default=["thread", "cracker", "manuscript"],
        choices=["thread", "cracker", "manuscript"],
    )
    parser.add_argument("--cuts", nargs="+", default=list(CUTS), choices=list(CUTS))
    parser.add_argument(
        "--shares",
        nargs="+",
        type=float,
        default=list(SHARES),
        help="signal shares of the thread plants (the read pages take 1.0 only)",
    )
    return parser.parse_args()


@functools.cache
def read_text() -> Text:
    """His four read pages, a unit per paragraph."""
    found = manuscript.pages(only=frozenset(READ_PAGES))
    units = [
        Unit(f"{page.name}.p{k + 1}", [word for line in paragraph for word in line])
        for page in found
        for k, paragraph in enumerate(page.paragraphs)
    ]
    return Text("read pages by paragraph", units, found.describe())


@functools.cache
def book_text() -> Text:
    """The book, his reading where he read, a unit per page."""
    found = manuscript.pages()
    return Text(
        "book by page",
        [Unit(page.name, page.words(), page.paragraphs) for page in found],
        found.describe(),
    )


def run_job(job: tuple[str, str, str, float]) -> dict:
    scope, kind, cut, share = job
    shape = read_text() if scope == "read" else book_text()
    seed = SEED + zlib_hash(f"{scope}|{kind}|{cut}|{share}")
    if kind == "manuscript":
        units = [
            [tuple(ev.decompose_spellings(word.variants)) for word in unit.words]
            for unit in shape.units
        ]
    elif kind == "thread":
        units = thread_plant(shape, CUTS[cut], share, seed)
    else:
        program, cracker_cut = cut.split()
        units = cracker_plant(shape, program, cracker_cut, seed)
    return {weighting: measure(units, weighting, seed) for weighting in WEIGHTINGS}


def zlib_hash(text: str) -> int:
    return zlib.crc32(text.encode()) % 100_000


def measure(
    units: list[list[tuple[ev.Variant, ...]]], weighting: str, seed: int
) -> dict:
    """M1 and M2 on the words of the units under one weighting, against the nulls."""
    rng = np.random.default_rng(seed)
    entries = entries_of(units, weighting)
    angles = place_angles()
    real_h = piece_hists(angles)
    m1 = m1_stats(pair_hists(entries, real_h))
    m2 = m2_stats(entries.singles @ real_h.reshape(len(pieces()), -1))
    n1, n3, n3_m2 = [], [], []
    for _ in range(DRAWS):
        n1.append(m1_stats(pair_hists(entries, real_h, shuffled_second(entries, rng))))
        dealt_h = piece_hists(dealt_angles(rng))
        n3.append(m1_stats(pair_hists(entries, dealt_h)))
        n3_m2.append(m2_stats(entries.singles @ dealt_h.reshape(len(pieces()), -1)))

    return {
        "words": entries.words,
        "kept": entries.kept,
        "m1": m1,
        "m1_n1": stack(n1),
        "m1_n3": stack(n3),
        "m2": m2,
        "m2_n3": stack(n3_m2),
    }


def entries_of(units: list[list[tuple[ev.Variant, ...]]], weighting: str) -> Entries:
    unit_of, first, second, weight = [], [], [], []
    singles = np.zeros((len(units), len(pieces())))
    words = kept = 0
    for u, words_of_unit in enumerate(units):
        for variants in words_of_unit:
            words += 1
            found = records_of(variants)[weighting]
            if found is None:
                continue

            kept += 1
            for (i, j), w in found.pairs.items():
                unit_of.append(u)
                first.append(i)
                second.append(j)
                weight.append(w)
            for i, w in found.pieces.items():
                singles[u, i] += w

    return Entries(
        len(units),
        np.array(unit_of, dtype=np.int64),
        np.array(first, dtype=np.int64),
        np.array(second, dtype=np.int64),
        np.array(weight, dtype=float),
        singles,
        words,
        kept,
    )


@functools.cache
def records_of(variants: tuple[ev.Variant, ...]) -> dict[str, Record | None]:
    """
    Every weighting's pairs and pieces of one word, its decompositions weighing 1 together, summed over the lattice
    without listing the decompositions (a planted word of three whole items has hundreds of thousands).
    """
    lattices = [lattice_of(variant) for variant in variants]
    lattices = [found for found in lattices if len(found.starts)]
    counted = [(found, found.paths(np.ones(len(found.starts)))) for found in lattices]
    if not any(paths[0, -1] > 0 for _, paths in counted):
        return {weighting: None for weighting in WEIGHTINGS}

    weighted = [
        (found, found.paths(np.full(len(found.starts), math.exp(-1.0))))
        for found in lattices
    ]
    cheapest = [(found, *found.cheapest()) for found in lattices]
    best = min(costs[0, -1] for _, costs, _ in cheapest)
    total_count = sum(paths[0, -1] for _, paths in counted)
    return {
        "weighted": summed_record(
            [
                (found, paths, np.full(len(found.starts), math.exp(-1.0)))
                for found, paths in weighted
            ]
        ),
        "cheapest": cheapest_record(cheapest, best),
        "unique": (
            summed_record(
                [(found, paths, np.ones(len(found.starts))) for found, paths in counted]
            )
            if total_count == 1
            else None
        ),
    }


def lattice_of(variant: ev.Variant) -> WordLattice:
    """The edges of a variant's lattice with their pieces and the scalar cost of each (see WordLattice)."""
    size = len(variant.letters)
    ids = piece_ids()
    starts, ends, found, costs = [], [], [], []
    for start in range(size):
        for end in variant.edges[start]:
            piece = variant.piece(start, end)
            a_cuts = int(piece.a_cut) + int(end in variant.inner and end < size)
            starts.append(start)
            ends.append(end)
            found.append(ids[piece.letters])
            costs.append(
                COST_BASE**3
                + COST_BASE**2 * int(not piece.whole)
                + COST_BASE * a_cuts
                - int(piece.whole)
            )
    return WordLattice(
        size,
        np.array(starts, dtype=np.int64),
        np.array(ends, dtype=np.int64),
        np.array(found),
        np.array(costs),
    )


def summed_record(found: list[tuple[WordLattice, np.ndarray, np.ndarray]]) -> Record:
    """Pairs and pieces weighted by the sum over paths (the values of the edges multiply along a path)."""
    total = sum(paths[0, -1] for _, paths, _ in found)
    pairs: Counter = Counter()
    singles: Counter = Counter()
    for lattice, paths, values in found:
        left = paths[0, lattice.starts] * values
        right = values * paths[lattice.ends, -1]
        add_record(
            pairs,
            singles,
            lattice,
            left * paths[lattice.ends, -1] / total,
            left[:, None]
            * paths[lattice.ends[:, None], lattice.starts[None, :]]
            * right[None, :]
            / total,
        )
    return Record(dict(pairs), dict(singles))


def cheapest_record(
    found: list[tuple[WordLattice, np.ndarray, np.ndarray]], best: float
) -> Record:
    """Pairs and pieces over the cheapest decompositions of all variants, every one weighing the same."""
    total = sum(counts[0, -1] for _, costs, counts in found if costs[0, -1] == best)
    pairs: Counter = Counter()
    singles: Counter = Counter()
    for lattice, costs, counts in found:
        if costs[0, -1] != best:
            continue
        s, e, c = lattice.starts, lattice.ends, lattice.costs
        single_cost = costs[0, s] + c + costs[e, -1]
        single = (
            np.where(single_cost == best, counts[0, s] * counts[e, -1], 0.0) / total
        )
        pair_cost = (
            (costs[0, s] + c)[:, None]
            + costs[e[:, None], s[None, :]]
            + (c + costs[e, -1])[None, :]
        )
        pair = (
            counts[0, s][:, None]
            * counts[e[:, None], s[None, :]]
            * counts[e, -1][None, :]
        )
        add_record(
            pairs,
            singles,
            lattice,
            single,
            np.where(pair_cost == best, pair, 0.0) / total,
        )
    return Record(dict(pairs), dict(singles))


def add_record(
    pairs: Counter,
    singles: Counter,
    lattice: WordLattice,
    single: np.ndarray,
    pair: np.ndarray,
) -> None:
    for k in np.flatnonzero(single > 0):
        singles[int(lattice.pieces[k])] += float(single[k])
    for i, j in zip(*np.nonzero(pair > 0)):
        pairs[int(lattice.pieces[i]), int(lattice.pieces[j])] += float(pair[i, j])


@functools.cache
def pieces() -> tuple[tuple[str, ...], ...]:
    return tuple(sorted(ev.index()))


@functools.cache
def piece_ids() -> dict[tuple[str, ...], int]:
    return {piece: k for k, piece in enumerate(pieces())}


@functools.cache
def item_middles() -> dict[int, np.ndarray]:
    """The middle angle of every item of every ring, by place, in the drawn position."""
    return {
        ring: np.array([ev.middle(item.start, item.end) for item in wheel.glyphs(ring)])
        for ring in RINGS
    }


@functools.cache
def place_angles() -> tuple[tuple[tuple[int, int, float], ...], ...]:
    """Per piece its places: (ring, place, the middle of the piece there), the opener included."""
    index = ev.index()
    return tuple(
        tuple(
            (loc.ring, loc.place, ev.middle(loc.angle_start, loc.angle_end))
            for loc in index[piece]
        )
        for piece in pieces()
    )


def dealt_angles(
    rng: np.random.Generator,
) -> tuple[tuple[tuple[int, int, float], ...], ...]:
    """N3: the items of every ring dealt among its places, each piece moved with its item."""
    middles = item_middles()
    dealt = {ring: rng.permutation(len(middles[ring])) for ring in RINGS}
    return tuple(
        tuple(
            (
                ring,
                place,
                (angle - middles[ring][place] + middles[ring][dealt[ring][place]])
                % 360,
            )
            for ring, place, angle in places
        )
        for places in place_angles()
    )


def piece_hists(angles: tuple[tuple[tuple[int, int, float], ...], ...]) -> np.ndarray:
    """[piece, ring, bin]: the places of every piece, weighing 1 together."""
    out = np.zeros((len(angles), len(RINGS), BINS))
    for p, places in enumerate(angles):
        for ring, _, angle in places:
            out[p, ring - 1, int(angle // DEGREES) % BINS] += 1 / len(places)
    return out


def shuffled_second(entries: Entries, rng: np.random.Generator) -> np.ndarray:
    """N1: the second piece of every pair dealt among the pairs of its unit (entries are sorted by unit)."""
    return entries.second[np.lexsort((rng.random(len(entries.second)), entries.unit))]


def pair_hists(
    entries: Entries, hists: np.ndarray, second: np.ndarray | None = None
) -> np.ndarray:
    """
    [unit, pair of rings, bin]: the weight of the angular differences of the pairs of pieces, per unit. A pair of
    different rings a < b is the angle on b minus the angle on a, whichever piece came first in the word.
    """
    second = entries.second if second is None else second
    size = len(pieces())
    spectra = np.fft.rfft(hists, axis=2)
    matrix = sparse.csr_matrix(
        (entries.weight, (entries.unit * size + entries.first, second)),
        shape=(entries.units * size, size),
    )
    folded = (matrix @ spectra.reshape(size, -1)).reshape(
        entries.units, size, len(RINGS), -1
    )
    cross = np.einsum("paf,upbf->uabf", spectra.conj(), folded)
    differences = np.fft.irfft(cross, n=BINS, axis=-1)
    out = np.zeros((entries.units, len(PAIRS), BINS))
    for k, (a, b) in enumerate(PAIRS):
        out[:, k] = differences[:, a - 1, b - 1]
        if a != b:
            out[:, k] += np.roll(differences[:, b - 1, a - 1][:, ::-1], 1, axis=-1)
    return np.clip(out, 0, None)


def window(hist: np.ndarray) -> np.ndarray:
    """The weight in the window centred at every bin."""
    return sum(np.roll(hist, k, axis=-1) for k in range(-HALF, HALF + 1))


def m1_stats(hists: np.ndarray) -> dict[str, np.ndarray]:
    book = hists.sum(0)
    total = np.maximum(book.sum(-1), 1e-12)
    windows = window(book)
    shares = windows / total[:, None]
    unit_best = window(hists).max(-1).sum(0)
    return {
        "weight": book.sum(-1),
        "book": shares.max(-1),
        "gain": unit_best / total - shares.max(-1),
        "drawn": shares[:, 0],
        "drawn_z": (shares[:, 0] - shares.mean(-1)) / np.maximum(shares.std(-1), 1e-12),
        "mode": shares.argmax(-1) * DEGREES,
    }


def m2_stats(profiles: np.ndarray) -> dict[str, np.ndarray]:
    """Per ring the gain of aligning the units by a shift each, and per pair of rings the agreement of the shifts."""
    profiles = profiles.reshape(len(profiles), len(RINGS), BINS)
    gains, weights, shifts = [], [], []
    for r in range(len(RINGS)):
        gain, weight, shift = aligned_gain(profiles[:, r])
        gains.append(gain)
        weights.append(weight)
        shifts.append(shift)
    agree = []
    for a, b in PAIRS:
        if a == b:
            agree.append(np.nan)
            continue
        both = np.minimum(weights[a - 1], weights[b - 1])
        hist = np.bincount(
            (shifts[a - 1] - shifts[b - 1]) % BINS, weights=both, minlength=BINS
        )
        agree.append(window(hist).max() / max(hist.sum(), 1e-12))
    return {
        "gain": np.array(gains),
        "weight": np.array([w.sum() for w in weights]),
        "agree": np.array(agree),
    }


def aligned_gain(profiles: np.ndarray) -> tuple[float, np.ndarray, np.ndarray]:
    """
    One ring: the weighted mean over units of (the best fit to the leave-one-out template of aligned units) minus (the
    fit at shift 0 to the leave-one-out profile of the book), the units' weights and shifts (bins).
    """
    weight = profiles.sum(1)
    alive = weight > 0
    shift = np.zeros(len(profiles), dtype=np.int64)
    if alive.sum() < 2:
        return 0.0, weight, shift

    fit0 = fits(profiles, profiles.sum(0)[None] - profiles)[:, 0]
    for _ in range(ALIGN_ROUNDS):
        rolled = np.stack([np.roll(p, -s) for p, s in zip(profiles, shift)])
        found = fits(profiles, rolled.sum(0)[None] - rolled)
        shift = found.argmax(1)
    best = found.max(1)
    gain = float(((best - fit0) * weight)[alive].sum() / weight[alive].sum())
    return gain, weight, shift


def fits(profiles: np.ndarray, templates: np.ndarray) -> np.ndarray:
    """[unit, shift]: the cosine of the centred profile against its centred template moved by the shift."""
    x = profiles - profiles.mean(1, keepdims=True)
    t = templates - templates.mean(1, keepdims=True)
    norms = np.maximum(np.linalg.norm(x, axis=1) * np.linalg.norm(t, axis=1), 1e-12)
    return (
        np.fft.irfft(
            np.fft.rfft(x, axis=1) * np.fft.rfft(t, axis=1).conj(), n=BINS, axis=1
        )
        / norms[:, None]
    )


def stack(found: list[dict[str, np.ndarray]]) -> dict[str, np.ndarray]:
    return {key: np.stack([row[key] for row in found]) for key in found[0]}


def thread_plant(
    shape: Text, cut: tuple[tuple[int, ...], ...], share: float, seed: int
) -> list[list[tuple[ev.Variant, ...]]]:
    """
    The thread plant in the shape of a text: per unit an offset per disc (ring 1's disc stays), per word one plain
    letter, its pieces along the thread through its sign on the row, or (1 - share of the words) at threads of their own.
    """
    rng = random.Random(seed)
    disc_of = {ring: k for k, disc in enumerate(cut) for ring in disc}
    permutation = list(range(wheel.ROW_PLACES))
    rng.shuffle(permutation)
    plain = plain_letters()
    row = item_middles()[wheel.ROW_RING]
    at = rng.randrange(len(plain))
    out = []
    for unit in shape.units:
        offsets = [0.0] + [rng.uniform(0, 360) for _ in cut[1:]]
        words = []
        for _ in unit.words:
            letter = plain[at % len(plain)]
            at += 1
            place = permutation[letter] + wheel.ROW_PLACES * rng.randrange(4)
            thread = row[place] + offsets[disc_of[wheel.ROW_RING]]
            count = rng.choices(
                [k for k, _ in PIECES_PER_WORD], [w for _, w in PIECES_PER_WORD]
            )[0]
            rings = weighted_sample(rng, count)
            signal = rng.random() < share
            letters: list[str] = []
            for ring in rings:
                angle = (thread if signal else rng.uniform(0, 360)) - offsets[
                    disc_of[ring]
                ]
                letters += piece_at(ring, angle % 360, rng)
            words.append((plant_variant(slipped(letters, rng)),))
        out.append(words)
    return out


@functools.cache
def plain_letters() -> list[int]:
    return pl.latin_letters(8000)


def weighted_sample(rng: random.Random, count: int) -> list[int]:
    """count distinct rings, ring 2 less often (its piece is the letter's own sign), outer to inner."""
    rings = list(RINGS)
    chosen = []
    for _ in range(count):
        ring = rng.choices(rings, [RING_CHANCE[r] for r in rings])[0]
        chosen.append(ring)
        rings.remove(ring)
    return sorted(chosen)


def piece_at(ring: int, angle: float, rng: random.Random) -> list[str]:
    """The item of the ring the thread crosses at the angle (the nearest), whole or a run of 1 to 3 letters around it."""
    middles = item_middles()[ring]
    place = int(np.argmin(np.abs((middles - angle + 180) % 360 - 180)))
    letters, letter_middles = item_letters(ring)[place]
    letters = list(letters)
    if rng.random() < 0.5 or len(letters) == 1:
        return letters

    hit = int(np.argmin(np.abs((letter_middles - angle + 180) % 360 - 180)))
    size = rng.randint(1, min(3, len(letters)))
    start = rng.randint(max(0, hit - size + 1), min(hit, len(letters) - size))
    return letters[start : start + size]


@functools.cache
def item_letters(ring: int) -> list[tuple[tuple[str, ...], np.ndarray]]:
    """Per place of the ring the first reading of its item as letters and the middle angle of every letter."""
    out = []
    for item in wheel.glyphs(ring):
        reading = ev.item_readings(item)[0]
        out.append(
            (
                reading.letters,
                np.array([ev.middle(a, b) for a, b, _, _ in reading.arcs]),
            )
        )
    return out


def slipped(letters: list[str], rng: random.Random) -> list[str]:
    return [
        rng.choice(SLIP_LETTERS) if rng.random() < SLIP else letter
        for letter in letters
    ]


def plant_variant(letters: list[str]) -> ev.Variant:
    """A planted word as the envelope's variant: its lattice over the index, the boundaries inside its a-family signs."""
    found = tuple(letters)
    return ev.Variant(
        0, "", found, a_family_inner(found), ev.lattice(found, ev.index())
    )


def a_family_inner(letters: tuple[str, ...]) -> frozenset[int]:
    """The boundaries inside the a-family signs of a run of letters (canon_alphabet.A_FAMILY: ai*[nr] | a[lm])."""
    inner: set[int] = set()
    k = 0
    while k < len(letters):
        if letters[k] != "a":
            k += 1
            continue
        end = k + 1
        while end < len(letters) and letters[end] == "i":
            end += 1
        if end < len(letters) and (
            letters[end] in ("n", "r") or (end == k + 1 and letters[end] in ("l", "m"))
        ):
            inner |= set(range(k + 1, end + 1))
            k = end + 1
            continue
        k += 1
    return frozenset(inner)


def cracker_plant(
    shape: Text, program: str, cut: str, seed: int
) -> list[list[tuple[ev.Variant, ...]]]:
    """The cracker's plant (plant.write) in the shape of the book, one setting of the cut per page, with slips."""
    ctx = sc.Context.of(
        rd.manuscript_sections(), lines=rd.manuscript_lines(), all_cuts=True
    )
    book = ctx.book(lamac.program_named(program))
    settings = st.settings()
    if len(settings) != len(book):
        raise ValueError(f"{len(settings)} settings against a code book of {len(book)}")

    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(pl.ALPHABET)
    plain = plain_letters() * 40
    shares = (
        np.bincount(plain[: pl.PAGE_LETTERS], minlength=pl.ALPHABET) / pl.PAGE_LETTERS
    )
    by_place = shares[np.argsort(permutation)]
    allowed = [
        t
        for t, setting in enumerate(settings)
        if setting.layout == cut
        and (book[t] >= 0).any()
        and pl.lost_share(book, t, by_place, None) <= LEFT_OUT_MAX
    ]
    if len(allowed) < 2:
        raise ValueError(
            f"{program} in cut {cut}: {len(allowed)} settings lose at most {LEFT_OUT_MAX} of the letters"
        )

    page_settings = [rng.choice(allowed) for _ in shape.units]
    sections = [paragraph for unit in shape.units for paragraph in unit.paragraphs]
    section_settings = [
        s for unit, s in zip(shape.units, page_settings) for _ in unit.paragraphs
    ]
    lengths = [
        [
            max(1, round(len(word.units) * (1 - CRACKER_FOREIGN)))
            for line in paragraph
            for word in line
        ]
        for paragraph in sections
    ]
    made = pl.write(
        ctx.universe,
        book,
        section_settings,
        lengths,
        plain[rng.randrange(8000) :],
        seed,
        CRACKER_ERRORS,
        CRACKER_FOREIGN,
        pl.UnitsOfPage.of(ctx.sections),
        permutation,
    )
    written = iter(made.sections)
    out = []
    for unit in shape.units:
        words = []
        for _ in unit.paragraphs:
            for chain in next(written):
                words.append(
                    (plant_variant(units_to_letters(alt[0][0][0] for alt in chain[0])),)
                )
        out.append(words)
    return out


def units_to_letters(units) -> list[str]:
    """The cracker's units as the envelope's letters: @169; a numbered sign, [k] a bench read e k e."""
    out: list[str] = []
    for unit in units:
        if unit.startswith("@"):
            number, rest = unit[1:].split(";", 1)
            out.append(chr(ev.PRIVATE_USE + int(number)))
            out += list(rest)
        elif unit.startswith("["):
            out += ["e", unit[1:-1], "e"]
        else:
            out.append(unit)
    return out


def classify_pairs(result: dict) -> dict[tuple[int, int], tuple[str, dict[str, float]]]:
    m1, n1, n3 = result["m1"], result["m1_n1"], result["m1_n3"]
    out = {}
    for k, pair in enumerate(PAIRS):
        z = {
            "book1": zscore(m1["book"][k], n1["book"][:, k]),
            "book3": zscore(m1["book"][k], n3["book"][:, k]),
            "gain1": zscore(m1["gain"][k], n1["gain"][:, k]),
            "gain3": zscore(m1["gain"][k], n3["gain"][:, k]),
        }
        if z["gain1"] >= Z and z["gain3"] >= Z:
            verdict = "turning"
        elif z["book1"] >= Z and z["book3"] >= Z:
            verdict = "fixed"
        else:
            verdict = "-"
        out[pair] = (verdict, z)
    return out


def classify_rings(
    result: dict,
) -> tuple[dict[int, tuple[bool, float]], dict[tuple[int, int], tuple[str, float]]]:
    m2, n3 = result["m2"], result["m2_n3"]
    rings = {
        ring: zscore(m2["gain"][ring - 1], n3["gain"][:, ring - 1]) for ring in RINGS
    }
    turning = {ring: (z >= Z, z) for ring, z in rings.items()}
    agree = {}
    for k, (a, b) in enumerate(PAIRS):
        if a == b:
            continue
        z = zscore(m2["agree"][k], n3["agree"][:, k])
        if turning[a][0] and turning[b][0]:
            verdict = "one disc" if z >= Z else "apart" if z < 1 else "-"
        else:
            verdict = "-"
        agree[a, b] = (verdict, z)
    return turning, agree


def zscore(value: float, null: np.ndarray) -> float:
    return float((value - null.mean()) / max(null.std(), NULL_SPREAD_FLOOR))


def predicted(
    cut: tuple[tuple[int, ...], ...],
) -> tuple[dict[int, bool], dict[tuple[int, int], str]]:
    """Per ring whether it turns (not on ring 1's disc), per pair of different rings `fixed` or `turning`."""
    disc_of = {ring: k for k, disc in enumerate(cut) for ring in disc}
    turns = {ring: disc_of[ring] != disc_of[1] for ring in RINGS}
    pairs = {
        (a, b): "fixed" if disc_of[a] == disc_of[b] else "turning"
        for a, b in PAIRS
        if a != b
    }
    return turns, pairs


def judge_cut(
    cut: tuple[tuple[int, ...], ...], pairs: dict, rings: dict, agree: dict
) -> tuple[list[str], list[str]]:
    """What the observations (only those over the rule) say of a cut: the agreements and the contradictions."""
    turns, pair_kinds = predicted(cut)
    disc_of = {ring: k for k, disc in enumerate(cut) for ring in disc}
    support, against = [], []
    for pair, kind in pair_kinds.items():
        seen = pairs[pair][0]
        if seen != "-":
            (support if seen == kind else against).append(
                f"M1 {pair[0]}-{pair[1]} {seen}"
            )
    for ring, (turning, _) in rings.items():
        if turning:
            (support if turns[ring] else against).append(f"M2 ring {ring} turns")
    for (a, b), (verdict, _) in agree.items():
        if verdict == "-":
            continue
        same = disc_of[a] == disc_of[b]
        (support if (verdict == "one disc") == same else against).append(
            f"M2 {a}-{b} {verdict}"
        )
    return support, against


def print_result(
    scope: str, kind: str, cut: str, share: float, shape: Text, result: dict
) -> None:
    title = {
        "manuscript": "MANUSCRIPT",
        "thread": f"THREAD PLANT cut {cut} share {share}",
        "cracker": f"CRACKER PLANT {cut}",
    }[kind]
    print(f"\n=== {scope}: {title} ===")
    print(f"shape: {shape.name}; {shape.describe}; units {len(shape.units)}")
    if kind == "thread":
        turns, kinds = predicted(CUTS[cut])
        print(
            f"truth: turning rings {[r for r, t in turns.items() if t] or 'none'}; pairs "
            + ", ".join(f"{a}-{b} {k}" for (a, b), k in kinds.items())
        )
    for weighting in WEIGHTINGS:
        found = result[weighting]
        print(
            f"\n-- {weighting}: words {found['words']}, with a decomposition {found['kept']}"
        )
        m1 = found["m1"]
        pairs = classify_pairs(found)
        print(
            "M1 pair  weight    book   z N1   z N3    gain   z N1   z N3  drawn  z N2  mode  verdict"
        )
        for k, pair in enumerate(PAIRS):
            verdict, z = pairs[pair]
            print(
                f"   {pair[0]}-{pair[1]}  {m1['weight'][k]:7.1f}  {m1['book'][k]:.3f} {z['book1']:6.1f} {z['book3']:6.1f}"
                f"  {m1['gain'][k]:+.3f} {z['gain1']:6.1f} {z['gain3']:6.1f}  {m1['drawn'][k]:.3f} {m1['drawn_z'][k]:5.1f}"
                f"  {m1['mode'][k]:4.0f}  {verdict}"
            )
        rings, agree = classify_rings(found)
        m2 = found["m2"]
        print("M2 ring  weight   gain   z N3  turns")
        for ring in RINGS:
            turning, z = rings[ring]
            print(
                f"   {ring}     {m2['weight'][ring - 1]:7.1f}  {m2['gain'][ring - 1]:+.3f} {z:6.1f}  {'yes' if turning else '-'}"
            )
        print("M2 pair  agree  z N3  verdict")
        for k, (a, b) in enumerate(PAIRS):
            if a == b:
                continue
            verdict, z = agree[a, b]
            print(f"   {a}-{b}  {m2['agree'][k]:.3f} {z:5.1f}  {verdict}")
        print("cuts:    support / against")
        for name, discs in CUTS.items():
            support, against = judge_cut(discs, pairs, rings, agree)
            print(
                f"   {name:7s} {len(support)} / {len(against)}   {'; '.join(against) if against else ''}"
            )


def print_power(jobs: list, results: list) -> None:
    """Per thread / cracker plant and weighting: how many of the true turning rings and pair kinds the rule got."""
    print("\n=== POWER: what the rule recovers on the plants ===")
    print(
        "scope  plant                          weighting  M1 pairs right/wrong/none  M2 turning rings found     cuts with no contradiction, most support"
    )
    for (scope, kind, cut, share), result in zip(jobs, results):
        if kind == "manuscript":
            continue
        if kind == "thread":
            truth = CUTS[cut]
        else:
            truth = CUTS[cut.split()[1]]
        turns, kinds = predicted(truth)
        for weighting in WEIGHTINGS:
            found = result[weighting]
            pairs = classify_pairs(found)
            rings, agree = classify_rings(found)
            m1 = Counter(
                (
                    "none"
                    if pairs[pair][0] == "-"
                    else "right" if pairs[pair][0] == kind_ else "wrong"
                )
                for pair, kind_ in kinds.items()
            )
            turning = [ring for ring in RINGS if turns[ring]]
            m2 = {
                "found": sum(rings[ring][0] for ring in turning),
                "of": len(turning),
                "false": sum(rings[ring][0] for ring in RINGS if not turns[ring]),
            }
            scores = {
                name: judge_cut(discs, pairs, rings, agree)
                for name, discs in CUTS.items()
            }
            clean = [name for name, (s, a) in scores.items() if not a]
            best = (
                max(clean, key=lambda name: len(scores[name][0]))
                if clean
                else "none clean"
            )
            ties = (
                [name for name in clean if len(scores[name][0]) == len(scores[best][0])]
                if clean
                else []
            )
            label = f"{kind} {cut} {share if kind == 'thread' else ''}".strip()
            print(
                f"{scope:5s}  {label:30s} {weighting:9s}  {m1['right']}/{m1['wrong']}/{m1['none']:<22}"
                f"  {m2['found']} of {m2['of']}, false {m2['false']:<14}  {'|'.join(ties) or best}"
            )


@dataclass
class Unit:
    """A unit of a text (a page, a paragraph): its name, its words, its paragraphs (the cracker writes by them)."""

    name: str
    words: list
    paragraphs: list | None = None

    def __post_init__(self) -> None:
        if self.paragraphs is None:
            self.paragraphs = [[self.words]]


@dataclass
class Text:
    name: str
    units: list[Unit]
    describe: str


@dataclass(frozen=True)
class WordLattice:
    """
    The lattice of one variant as edges (start, end, piece, cost). The cost of an edge is one scalar that orders a
    decomposition as the envelope does (pieces, cuts, a-family cuts, most whole items): COST_BASE**3 a piece,
    COST_BASE**2 a cut, COST_BASE an a-family cut (of the piece or a boundary inside a sign of the word), -1 a whole.
    """

    size: int
    starts: np.ndarray
    ends: np.ndarray
    pieces: np.ndarray
    costs: np.ndarray

    def paths(self, values: np.ndarray) -> np.ndarray:
        """[from, to]: the sum over paths of the product of the values of their edges; (I - A)^-1 of a DAG."""
        size = self.size + 1
        adjacency = np.zeros((size, size))
        adjacency[self.starts, self.ends] = values
        return np.linalg.inv(np.eye(size) - adjacency)

    def cheapest(self) -> tuple[np.ndarray, np.ndarray]:
        """[from, to]: the least cost of a path (inf: none) and how many paths have it."""
        size = self.size + 1
        costs = np.full((size, size), np.inf)
        counts = np.zeros((size, size))
        np.fill_diagonal(costs, 0.0)
        np.fill_diagonal(counts, 1.0)
        for k in np.argsort(self.ends, kind="stable"):
            start, end = self.starts[k], self.ends[k]
            via = costs[:, start] + self.costs[k]
            counts[:, end] = np.where(
                via < costs[:, end],
                counts[:, start],
                counts[:, end] + np.where(via == costs[:, end], counts[:, start], 0.0),
            )
            costs[:, end] = np.minimum(costs[:, end], via)
        return costs, counts


@dataclass(frozen=True)
class Record:
    """One word under one weighting: the expected weight of every pair of pieces (in order) and of every piece."""

    pairs: dict[tuple[int, int], float]
    pieces: dict[int, float]


@dataclass
class Entries:
    """The pairs of pieces of a text, sorted by unit, and the weight of every piece per unit."""

    units: int
    unit: np.ndarray
    first: np.ndarray
    second: np.ndarray
    weight: np.ndarray
    singles: np.ndarray
    words: int
    kept: int


if __name__ == "__main__":
    main()
