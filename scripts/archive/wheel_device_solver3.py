"""
The second breaker of the wheel device with the page as one more unknown and a measure weighed against chance
(7 Oct 2026, follows wheel_device_solver2.py and docs/pozorovani/lamac_kola_2.md)

The second breaker read the device when it knew the quarter of the page and had some 48 000 words, and failed
without the quarter (0 to 5.5 % right). Two things are added here, each measured on its own.

The shift of the page (block "pages")   When the quarter is not known the breaker sees only the place of the
    inner wheel, and a rest at cell c written under the seen turn t on a page with shift z is the unit
    c - t - z. The breaker knows the rule (a page of PAGE lines has one of QUARTERS settings, a quarter_turn
    apart) but not the setting of any page. It sorts the pages into QUARTERS groups by what they write
    (page_groups; likelihood of the units alone and in neighbouring pairs, a rest not on the wheel counting
    as itself under that turn). Then it seeks a wheel with no shifts at all, gives the groups the settings
    in the order likeliest under that wheel and lets single pages move (page_shifts), seeks the wheel with
    those shifts, sets the pages again, and so on (at most ALTERNATIONS times, until no page moves; the
    last wheel is the one scored).
    The wheel is sought with the measure of the second breaker, which is the one that works on long texts.
The measure weighed against chance (block "frequency")   As before the pairs of neighbouring units in a line,
    but the prior of what follows a unit is proportional to how common the following unit is (ALPHA times
    its share) and the likelihood of the units taken singly is taken off: the measure is how much better the
    pairs predict the text than the counts of the units do (nats). A pair seen again counts for much when the
    following unit is rare and for little when it is common. The search is that of the second breaker, but
    an island moved as a whole may let go of a few rests that land on taken cells (one in CLASH). The gain
    of a move is exact but for the cells already standing in a column whose count the move changes; those
    are taken as cells seen twice. value_of is exact and is what the report compares. The quarter is known.
Spread (block "spread")   SPREAD cases on three splits of the lines into halves: even and odd, two random.
Scoring   As before: the wheel (and the shifts of the pages) from one half of the lines, scored on the other
    half: words read as the plain unit up to one common shift, order of the units read (millibits) next to
    the rests and the plain units, the measure of the wheel found next to the true one.
Controls   Rests dealt anew (must find no order on the held lines); the row read backwards (must do clearly
    worse; run where the quarter is known).
Parameters   ALPHA and LEVELS were chosen on one case, TUNED_ON, by the share read right; every other case
    is scored with them untouched. The block "pages" uses the second breaker as it stands.

Run from data/ (about two hours of one core; a language, a turning or a block may be named to run a part,
for example `... wheel_device_solver3.py latin small pages`):
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_solver3.py > wheel_device_solver3_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import numpy
import random
import itertools
import wheel_device_trial as trial
import wheel_device_step2 as device
import wheel_device_solver as solver
import wheel_device_solver2 as second
from typing import Callable
from collections import Counter
from dataclasses import dataclass

SIZES = (12000, 24000, 48000)
TURNINGS = {"small": solver.SMALL, "full": solver.FULL}
BLOCKS = ("frequency", "pages", "spread")
TUNED_ON = "latin, small turns, 24 000 words, the quarter known, even and odd lines"
SPREAD = (("latin", "small", 48000, "pages"), ("italian", "full", 48000, "pages"), ("latin", "small", 24000, "frequency"), ("italian", "small", 48000, "second"))
DEALS = (0, 1, 2)
ALPHA = 300.0
LEVELS = (10.0, 7.0, 5.0, 3.5, 2.5, 1.8, 1.2)
CLASH = 8
ALTERNATIONS = 5
SWEEPS = 8
STARTS = 6
GROUPS_APART = 1000
UNIT_PRIOR = 0.5
PAIR_PRIOR = 5.0
CHUNK = 3_000_000

Word = tuple[str, ...]
Seen = list[list[tuple[Word, int]]]
Pairs = tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]
Halves = tuple[list[int], list[int]]


def main() -> None:
    languages = [name for name in trial.PLAIN if name in sys.argv[1:]] or list(trial.PLAIN)
    turnings = [name for name in TURNINGS if name in sys.argv[1:]] or list(TURNINGS)
    blocks = [name for name in BLOCKS if name in sys.argv[1:]] or list(BLOCKS)
    ring, table = second.ring_and_table()
    true_cell = {rest: cell for cell, rest in enumerate(ring)}
    uniform = Measure("the measure of the second breaker", second.break_wheel, second.value_of)
    weighed = Measure("the measure weighed against chance", break_wheel, value_of)
    print(f"ALPHA {ALPHA}, LEVELS {LEVELS}; chosen on: {TUNED_ON}")
    rows = []
    for language in languages:
        plain = trial.units_of(trial.PLAIN[language].read_text().split(), "syllable")
        for turning in turnings:
            steps = tuple(quarter * device.TURNS[turning][0] for quarter in range(trial.QUARTERS))
            for size in SIZES:
                written, truth = written_and_truth(plain[:size], turning, ring, table)
                name = f"{language} {turning} {len(plain[:size])}"
                known = solver.observed(written, solver.Case(name, language, TURNINGS[turning]))
                unknown = solver.observed(written, solver.Case(name, language, TURNINGS[turning], quarters=False))
                backwards = solver.observed(written, solver.Case(name, language, TURNINGS[turning], row=trial.ROW[::-1]))
                halves = halves_of(len(known), 0)
                if "frequency" in blocks:
                    print(f"\n##### {name}, the quarter known, {weighed.name}")
                    rows.append((f"{name} frequency", report("the breaker", known, truth, halves, true_cell, None, weighed), report("control: rests dealt anew", solver.dealt_anew(known), truth, halves, None, None, weighed), report("control: the row read backwards", backwards, truth, halves, None, None, weighed)))

                if "pages" in blocks:
                    print(f"\n##### {name}, the quarter not known, the shifts of the pages sought, {uniform.name}")
                    rows.append((f"{name} pages", report("the breaker", unknown, truth, halves, true_cell, steps, uniform), report("control: rests dealt anew", solver.dealt_anew(unknown), truth, halves, None, steps, uniform), None))

                for deal in DEALS if "spread" in blocks else ():
                    for kind in [kind for spread_language, spread_turning, spread_size, kind in SPREAD if (spread_language, spread_turning, spread_size) == (language, turning, size)]:
                        print(f"\n##### spread: {name}, {kind}, {'even and odd lines' if deal == 0 else f'random halves {deal}'}")
                        seen, sought, measure = {"pages": (unknown, steps, uniform), "frequency": (known, None, weighed), "second": (known, None, uniform)}[kind]
                        rows.append((f"{name} {kind}, halves {deal}", report("the breaker", seen, truth, halves_of(len(seen), deal), true_cell, sought, measure), None, None))

    print("\n##### table: held lines (not used in the search); order in millibits")
    print(f"  {'case':38} {'read':>6} {'right':>6} {'islands':>8} {'wheel':>6} {'pages':>6} {'order':>6} {'rests':>6} {'plain':>6} | {'dealt: right':>12} {'order':>6} | {'backwards: right':>16} {'order':>6}")
    for name, broken, dealt, wrong in rows:
        middle = f"{dealt.right:12.1%} {dealt.order_read:6.0f}" if dealt else f"{'':12} {'':6}"
        tail = f"{wrong.right:16.1%} {wrong.order_read:6.0f}" if wrong else ""
        print(f"  {name:38} {broken.read:6.1%} {broken.right:6.1%} {broken.right_by_island:8.1%} {broken.wheel_right:6.1%} {broken.pages_right:6.1%} {broken.order_read:6.0f} {broken.order_rests:6.0f} {broken.order_plain:6.0f} | {middle} | {tail}")


def written_and_truth(units: list[str], turning: str, ring: list[Word], table: device.Table) -> tuple[list[list[Word]], list[list[int]]]:
    written, _ = device.write(units, TURNINGS[turning], ring, table)
    rank = {unit: place for place, (unit, _) in enumerate(Counter(units).most_common())}
    return written, [[rank[unit] for unit in units[start : start + trial.LINE]] for start in range(0, len(units), trial.LINE)]


def halves_of(lines: int, deal: int) -> Halves:
    """
    The numbers of the lines the wheel is sought on and of the lines it is scored on.
    """
    if deal == 0:
        return list(range(0, lines, 2)), list(range(1, lines, 2))

    numbers = list(range(lines))
    random.Random(deal).shuffle(numbers)
    return sorted(numbers[: (lines + 1) // 2]), sorted(numbers[(lines + 1) // 2 :])


def report(name: str, seen: Seen, truth: list[list[int]], halves: Halves, true_cell: dict[Word, int] | None, steps: tuple[int, ...] | None, measure: Measure) -> Outcome:
    """
    Break the wheel on one half of the lines (with the shifts of the pages, when `steps` says they are not
    known), score it on the other half, print and return the scores.
    """
    train_numbers, held_numbers = halves
    train = [seen[number] for number in train_numbers]
    train_pages = [number // trial.PAGE for number in train_numbers]
    started = time.time()
    shifts = {page: 0 for page in range(len(seen) // trial.PAGE + 1)}
    place: dict[Word, int] = {}
    of_page: dict[int, Seen] = {}
    for line, page in zip(train, train_pages):
        of_page.setdefault(page, []).append(line)

    proposed = page_groups(of_page, steps) if steps else {}
    for turn in range(ALTERNATIONS + 1):
        text, wheel = measure.break_wheel(turned(train, train_pages, shifts))
        place = {rest: int(wheel.place[number]) for number, rest in enumerate(text.rests) if wheel.place[number] >= 0}
        if not steps or turn == ALTERNATIONS:
            break

        again = {**shifts, **page_shifts(of_page, place, proposed, steps)}
        if again == shifts:
            break

        shifts, proposed = again, {page: again[page] for page in of_page}

    took = time.time() - started
    island = {rest: int(wheel.island[number]) for number, rest in enumerate(text.rests) if wheel.place[number] >= 0}
    train = turned(train, train_pages, shifts)
    held = turned([seen[number] for number in held_numbers], [number // trial.PAGE for number in held_numbers], shifts)
    train_truth, held_truth = [truth[number] for number in train_numbers], [truth[number] for number in held_numbers]
    train_read, held_read = second.read(train, place), second.read(held, place)
    words = sum(len(line) for line in held)
    shift = second.commonest([found - true for found, true in second.read_and_true(train_read, train_truth)])
    shifts_of_island: dict[int, list[int]] = {}
    for (rest, _), found, true in second.read_true_and_seen(train, train_read, train_truth):
        shifts_of_island.setdefault(island[rest], []).append(found - true)

    own_shift = {number: second.commonest(found) for number, found in shifts_of_island.items()}
    outcome = Outcome(
        read=sum(1 for line in held_read for unit in line if isinstance(unit, int)) / words,
        right=sum(1 for found, true in second.read_and_true(held_read, held_truth) if found - true == shift) / words,
        right_by_island=sum(1 for (rest, _), found, true in second.read_true_and_seen(held, held_read, held_truth) if own_shift.get(island[rest]) == found - true) / words,
        wheel_right=float("nan"),
        pages_right=float("nan"),
        order_read=solver.order(held_read),
        order_rests=solver.order([[rest for rest, _ in line] for line in held]),
        order_plain=solver.order(held_truth),
    )
    if steps:
        quarter = {page: (page % trial.QUARTERS) * steps[1] for page in set(train_pages)}
        common = second.commonest([shifts[page] - quarter[page] for page in quarter])
        outcome.pages_right = sum(1 for page in quarter if shifts[page] - quarter[page] == common) / len(quarter)

    sizes = sorted((len(members) for members in wheel.islands()), reverse=True)
    print(f"  {name}: {len(text.rests)} rests in the lines searched, {text.seeds} start as islands; placed {len(place)} in islands of {sizes[:6]}; {took:.0f} s")
    print(f"    held lines: read {outcome.read:.1%} of the words, as the plain unit {outcome.right:.1%} (every island its own shift {outcome.right_by_island:.1%}); order of the units read {outcome.order_read:7.1f} mbit, of the rests {outcome.order_rests:7.1f}, of the plain units {outcome.order_plain:7.1f}")
    if steps:
        print(f"    pages given the right shift (up to one common shift) {outcome.pages_right:.1%}")
    if true_cell is None:
        print(f"    measure (nats): wheel found {measure.value_of(text, wheel.place):.0f}, nothing placed {measure.value_of(text, numpy.full(len(text.rests), -1)):.0f}", flush=True)
        return outcome

    true_place = numpy.array([true_cell.get(rest, -1) for rest in text.rests])
    distance = second.commonest([place[rest] - true_cell[rest] for line in train for rest, _ in line if rest in place and rest in true_cell])
    outcome.wheel_right = sum(1 for line in held for rest, _ in line if rest in place and rest in true_cell and place[rest] - true_cell[rest] == distance) / words
    print(f"    words whose rest stands at its true distance on the wheel {outcome.wheel_right:.1%}")
    print(f"    measure (nats): wheel found {measure.value_of(text, wheel.place):.0f}, the same rests at their true places {measure.value_of(text, numpy.where(wheel.place >= 0, true_place, -1)):.0f}, the whole true wheel {measure.value_of(text, true_place):.0f}, nothing placed {measure.value_of(text, numpy.full(len(text.rests), -1)):.0f}", flush=True)
    return outcome


def turned(seen: Seen, pages: list[int], shifts: dict[int, int]) -> Seen:
    return [[(rest, turn + shifts[page]) for rest, turn in line] for line, page in zip(seen, pages)]


def page_groups(of_page: dict[int, Seen], steps: tuple[int, ...]) -> dict[int, int]:
    """
    A first setting for every page, found without any wheel: the pages are sorted into as many groups as
    there are settings, by which rests they write under which seen turn (several starts from pages far apart,
    the likeliest sorting kept), and the groups are then given the settings in the likeliest order.
    """
    apart = tuple(group * GROUPS_APART for group in range(len(steps)))
    sortings = []
    for start in range(STARTS):
        sorting = settle_pages(of_page, {}, pages_far_apart(of_page, apart, random.Random(start)), apart)
        sortings.append((likelihood_of_all(of_page, {}, sorting), start, sorting))

    sorting = max(sortings)[2]
    return likeliest_order(of_page, {}, {page: steps[apart.index(group)] for page, group in sorting.items()}, steps)


def pages_far_apart(of_page: dict[int, Seen], labels: tuple[int, ...], dealer: random.Random) -> dict[int, int]:
    kinds = len({(rest, turn) for lines in of_page.values() for line in lines for rest, turn in line})
    chosen: list[PageCounts] = []
    fit: dict[int, list[float]] = {page: [] for page in of_page}
    seed = dealer.choice(sorted(of_page))
    for _ in labels:
        counts = PageCounts(kinds)
        counts.add(units_of(of_page[seed], {}, 0), 1)
        chosen.append(counts)
        for page, lines in of_page.items():
            fit[page].append(counts.likelihood(units_of(lines, {}, 0)) / max(1, sum(len(line) for line in lines)))

        seed = min(of_page, key=lambda page: max(fit[page]))

    return {page: labels[fit[page].index(max(fit[page]))] for page in of_page}


def page_shifts(of_page: dict[int, Seen], place: dict[Word, int], shifts: dict[int, int], steps: tuple[int, ...]) -> dict[int, int]:
    """
    The settings of the pages given the wheel found so far: first the pages that share a setting are moved
    together to the likeliest order of settings, then page after page moves to its likeliest setting.
    """
    return settle_pages(of_page, place, likeliest_order(of_page, place, shifts, steps), steps)


def likeliest_order(of_page: dict[int, Seen], place: dict[Word, int], shifts: dict[int, int], steps: tuple[int, ...]) -> dict[int, int]:
    orders = []
    for order in itertools.permutations(steps):
        swapped = {page: order[steps.index(shift)] for page, shift in shifts.items()}
        orders.append((likelihood_of_all(of_page, place, swapped), order == steps, order, swapped))
    return max(orders)[3]


def likelihood_of_all(of_page: dict[int, Seen], place: dict[Word, int], shifts: dict[int, int]) -> float:
    read = [units_of(lines, place, shifts[page]) for page, lines in of_page.items()]
    counts = PageCounts(len({unit for lines in read for line in lines for unit in line}))
    for lines in read:
        counts.add(lines, 1)
    return sum(counts.likelihood(lines) for lines in read)


def settle_pages(of_page: dict[int, Seen], place: dict[Word, int], shifts: dict[int, int], steps: tuple[int, ...]) -> dict[int, int]:
    """
    Page after page is taken out of the counts, tried under every step and put back under the one that makes
    its words likeliest given the other pages, until no page moves. A word is the unit its rest gives on the
    wheel, or, when the rest is not placed, the rest under that turn.
    """
    shifts = dict(shifts)
    counts = PageCounts(len({(rest, turn + step) for lines in of_page.values() for line in lines for rest, turn in line for step in steps}))
    for page, lines in of_page.items():
        counts.add(units_of(lines, place, shifts[page]), 1)

    order = sorted(of_page)
    random.Random(1).shuffle(order)
    for _ in range(SWEEPS):
        moved = 0
        for page in order:
            counts.add(units_of(of_page[page], place, shifts[page]), -1)
            best = max(steps, key=lambda step: (counts.likelihood(units_of(of_page[page], place, step)), step == shifts[page]))
            moved += best != shifts[page]
            shifts[page] = best
            counts.add(units_of(of_page[page], place, best), 1)

        if not moved:
            break

    return shifts


def units_of(lines: Seen, place: dict[Word, int], shift: int) -> list[list]:
    return [[place[rest] - turn - shift if rest in place else (rest, turn + shift) for rest, turn in line] for line in lines]


def break_wheel(train: Seen) -> tuple[second.TrainingText, FrequencyWheel]:
    """
    The places of the rests on the wheel, found from the given lines alone, by the measure weighed against
    chance.
    """
    text = second.TrainingText(train)
    wheel = FrequencyWheel(text)
    for rest in range(text.seeds):
        wheel.place[rest] = rest * text.gap
        wheel.island[rest] = rest

    wheel.lay_out()
    for level in LEVELS:
        for _ in range(second.ROUNDS):
            merged = second.merge_islands(wheel, level)
            attached = second.attach_rests(wheel, level)
            if not merged and not attached:
                break

            second.settle_rests(wheel)

    wheel.drop_lone_rests()
    return text, wheel


def value_of(text: second.TrainingText, cells: numpy.ndarray) -> float:
    """
    The measure weighed against chance for any placing of the rests (cells below zero = not placed), counted
    exactly, in nats.
    """
    placed = cells[text.rid] >= 0
    _, unit = numpy.unique(numpy.where(placed, cells[text.rid] - text.turn, -1 - text.atom), return_inverse=True)
    first, follower = unit[text.first], unit[text.second]
    kinds = int(unit.max()) + 1
    cell, seen = numpy.unique(first * kinds + follower, return_counts=True)
    beta = ALPHA * numpy.bincount(follower, minlength=kinds)[cell % kinds] / len(first)
    again = seen > 1
    log_gamma = numpy.vectorize(math.lgamma)
    pairs = log_gamma(seen[again] + beta[again]) - log_gamma(1 + beta[again]) - (seen[again] - 1) * numpy.log(beta[again])
    return float(pairs.sum() - row_costs(len(first))[numpy.bincount(first)].sum())


def row_costs(pairs: int) -> numpy.ndarray:
    """
    What a unit followed n times pays for not being followed the way the counts of the units alone say.
    """
    return numpy.concatenate([[0.0, 0.0], numpy.cumsum(numpy.log1p(numpy.arange(1, pairs + 1) / ALPHA))])


def surprise(seen: numpy.ndarray, times: numpy.ndarray, beta: numpy.ndarray) -> numpy.ndarray:
    """
    The gain of `times` more words on cells already seen `seen` times, summed over the cells: one column of
    the result for every shift.
    """
    total = numpy.log1p(seen / beta).sum(axis=0)
    for more in range(1, int(times.max()) if len(times) else 0):
        rows = times > more
        total += numpy.log1p((seen[rows] + more) / beta[rows]).sum(axis=0)
    return total


class FrequencyWheel(second.Wheel):
    """
    The wheel of the second breaker with the measure weighed against chance: next to the counts of the pairs
    it keeps, for every unit, how often it follows another (col) and after how many different units (kinds).
    """

    def __init__(self, text: second.TrainingText) -> None:
        super().__init__(text)
        self.col = numpy.zeros(text.size, dtype=numpy.int64)
        self.kinds = numpy.zeros(text.size, dtype=numpy.int64)
        self.weight = ALPHA / len(text.first)
        self.row_cost = row_costs(len(text.first))

    def lay_out(self) -> None:
        super().lay_out()
        self.col = self.joint.sum(axis=0, dtype=numpy.int64)
        self.kinds = numpy.count_nonzero(self.joint, axis=0).astype(numpy.int64)

    def weigh(self, rests: numpy.ndarray) -> second.Weighed:
        """
        As in the second breaker, but an island moved as a whole may land with a few of its rests on cells
        that are taken (one in CLASH of them); those rests are let go when the island is put back.
        """
        text = self.text
        old = self.place[rests].copy()
        placed = bool(old[0] >= 0)
        anchor = old if placed else numpy.zeros(1, dtype=int)
        pairs = text.alone[int(rests[0])] if len(rests) == 1 else self.pairs_of(rests)
        self.lift(pairs, -1)
        if placed:
            self.owner[old] = -1

        taken = self.owner >= 0
        near = numpy.convolve(taken, numpy.ones(2 * text.span - 1), "same") > 0
        shifts = numpy.arange(-int(anchor.min()), text.limit - int(anchor.max()))
        target = anchor[:, None] + shifts[None, :]
        shifts = shifts[(taken[target].sum(axis=0) <= len(rests) // CLASH) & near[target].any(axis=0)]
        home = self.units_at(rests, anchor)
        apart = home if placed else self.units_at(rests, numpy.array([text.cells - 1]))
        stay = float(self.gains(pairs, apart, numpy.zeros(1, dtype=int))[0])
        return second.Weighed(rests, old, anchor, pairs, shifts, self.gains(pairs, home, shifts), stay)

    def put_back(self, weighed: second.Weighed, shift: int | None) -> None:
        text = self.text
        if shift is None:
            super().put_back(weighed, None)
            return

        cells = weighed.anchor + shift
        clash = self.owner[cells] >= 0
        for rest in weighed.rests[clash]:
            self.place[rest] = -1
            self.island[rest] = -1
            self.unit[text.tokens[rest]] = text.private[text.tokens[rest]]

        rests, cells = weighed.rests[~clash], cells[~clash]
        self.island[rests] = self.island_within_reach(cells)
        self.place[rests] = cells
        self.owner[cells] = rests
        for rest, cell in zip(rests, cells):
            self.unit[text.tokens[rest]] = cell - text.turn[text.tokens[rest]] + text.span

        self.lift(weighed.pairs, 1)
        if self.crowded():
            self.lay_out()

    def lift(self, pairs: Pairs, sign: int) -> None:
        text = self.text
        flat = self.joint.reshape(-1)
        for group in pairs:
            first, follower = self.unit[text.first[group]], self.unit[text.second[group]]
            kept = (first != text.void) & (follower != text.void)
            first, follower = first[kept], follower[kept]
            cells = numpy.unique(first * text.size + follower)
            before = flat[cells] > 0
            numpy.add.at(self.joint, (first, follower), sign)
            numpy.add.at(self.row, first, sign)
            numpy.add.at(self.col, follower, sign)
            numpy.add.at(self.kinds, cells % text.size, (flat[cells] > 0).astype(numpy.int64) - before)

    def gains(self, pairs: Pairs, home: numpy.ndarray, shifts: numpy.ndarray) -> numpy.ndarray:
        """
        The change of the measure when the lifted rests, whose words would be the units `home`, are put back
        moved by each of `shifts`.
        """
        text = self.text
        after, before, both = pairs
        pack = second.PACK
        neighbour = self.unit[text.first[after]]
        after_key, after_times = numpy.unique(neighbour[neighbour != text.void] * pack + home[text.second[after]][neighbour != text.void], return_counts=True)
        neighbour = self.unit[text.second[before]]
        before_key, before_times = numpy.unique(home[text.first[before]][neighbour != text.void] * pack + neighbour[neighbour != text.void], return_counts=True)
        both_key, both_times = numpy.unique(home[text.first[both]] * pack + home[text.second[both]], return_counts=True)
        gain = numpy.zeros(len(shifts))

        joined, of_key = numpy.unique(numpy.concatenate([after_key % pack, both_key % pack]), return_inverse=True)
        if len(joined):
            arriving = numpy.bincount(of_key, weights=numpy.concatenate([after_times, both_times]))
            standing = self.col[joined[:, None] + shifts[None, :]]
            beta = self.weight * (standing + arriving[:, None])
            old = self.weight * numpy.maximum(standing, 1)
            again = standing - self.kinds[joined[:, None] + shifts[None, :]]
            gain += (again * (numpy.log((beta + 1) / (old + 1)) - numpy.log(beta / old))).sum(axis=0)
            for start in range(0, len(after_key), max(1, CHUNK // max(1, len(shifts)))):
                rows = slice(start, start + max(1, CHUNK // max(1, len(shifts))))
                seen = self.joint[(after_key[rows] // pack)[:, None], (after_key[rows] % pack)[:, None] + shifts[None, :]]
                gain += surprise(seen, after_times[rows], beta[of_key[: len(after_key)][rows]])

            if len(both_key):
                seen = self.joint[(both_key // pack)[:, None] + shifts[None, :], (both_key % pack)[:, None] + shifts[None, :]]
                gain += surprise(seen, both_times, beta[of_key[len(after_key) :]])

        if len(before_key):
            followers, of_key = numpy.unique(before_key % pack, return_inverse=True)
            beta = self.weight * (self.col[followers] + numpy.bincount(of_key, weights=before_times))
            for start in range(0, len(before_key), max(1, CHUNK // max(1, len(shifts)))):
                rows = slice(start, start + max(1, CHUNK // max(1, len(shifts))))
                seen = self.joint[(before_key[rows] // pack)[:, None] + shifts[None, :], (before_key[rows] % pack)[:, None]]
                gain += surprise(seen, before_times[rows], beta[of_key[rows]][:, None])

        leading, of_key = numpy.unique(numpy.concatenate([before_key // pack, both_key // pack]), return_inverse=True)
        if len(leading):
            more = numpy.bincount(of_key, weights=numpy.concatenate([before_times, both_times])).astype(numpy.int64)
            rows = self.row[leading[:, None] + shifts[None, :]]
            gain -= (self.row_cost[rows + more[:, None]] - self.row_cost[rows]).sum(axis=0)

        return gain


class PageCounts:
    """
    How often every unit and every pair of neighbouring units stands on the pages counted in.
    """

    def __init__(self, kinds: int) -> None:
        self.kinds = kinds
        self.unit: Counter = Counter()
        self.pair: Counter = Counter()
        self.words = 0

    def add(self, lines: list[list], sign: int) -> None:
        for line in lines:
            for unit in line:
                self.unit[unit] += sign
            for pair in zip(line, line[1:]):
                self.pair[pair] += sign
            self.words += sign * len(line)

    def likelihood(self, lines: list[list]) -> float:
        total = 0.0
        for line in lines:
            alone = [(self.unit[unit] + UNIT_PRIOR) / (self.words + UNIT_PRIOR * self.kinds) for unit in line]
            total += math.log(alone[0])
            for pair, share in zip(zip(line, line[1:]), alone[1:]):
                total += math.log((self.pair[pair] + PAIR_PRIOR * share) / (self.unit[pair[0]] + PAIR_PRIOR))
        return total


@dataclass(frozen=True)
class Measure:
    name: str
    break_wheel: Callable[[Seen], tuple[second.TrainingText, second.Wheel]]
    value_of: Callable[[second.TrainingText, numpy.ndarray], float]


@dataclass
class Outcome:
    read: float
    right: float
    right_by_island: float
    wheel_right: float
    pages_right: float
    order_read: float
    order_rests: float
    order_plain: float


if __name__ == "__main__":
    main()
