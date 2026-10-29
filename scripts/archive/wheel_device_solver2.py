"""
Can the wheel device be broken from its own output by the order of the units? (second breaker, 7 Oct 2026)

The first breaker (wheel_device_solver.py, FAKTA I41 and I49) looked for the wheel that makes the units read
most unevenly common, and failed: a wrong wheel scored better than the true one. This one looks for the wheel
under which the units read follow one another, which is what the plan needs: turn the device round and see
the order of speech come back.

What the breaker knows   What solver.observed() returns: for every written word its rest (the word without
    its start) and the turn of the wheel it was written under, and the order of the words in the lines. Not
    the wheel, not how common a rest is on the true wheel, not that the trial device gives a unit its place
    by how common it is. The truth is used for scoring only.
Model   A rest standing at cell c, written under turn s, is the unit c - s. An atom is a rest under one turn;
    two atoms of one rest are units a known distance apart, so the only unknowns are the distances between
    rests.
Measure   The likelihood of the pairs of neighbouring units in a line: every unit has its own distribution of
    the unit that follows, with a Dirichlet prior (BETA for every unit), and the measure is the logarithm of
    the marginal likelihood of the text, in nats. A rest not placed has each of its atoms as a unit of its own.
    Putting two atoms on one unit pays when they are followed and preceded by the same units.
Search   The commonest rests start as islands of one. Whole islands are moved onto each other and single
    rests are attached to islands; a move is taken only when its gain stands at least a threshold above the
    next best shift and above staying apart, the strongest first, and the threshold is lowered in steps
    (LEVELS). After every round each placed rest may move to a better cell. Islands of one are dropped in
    the end, so a rest with no evidence stays unread.
Scoring   The wheel is sought on the even lines and scored on the odd ones: the share of words read as the
    plain unit up to one common shift (and with every island allowed its own shift, and the share of words
    whose rest stands at its true distance on the wheel, which does not depend on the quarter), and the order
    of the units read (solver.order: information of neighbouring units over random pairing, millibits) next
    to that of the rests before breaking and of the plain units. The measure of the wheel found stands next
    to that of the same rests at their true places and of the whole true wheel: found below true means the
    search is stuck, found above true means the measure is wrong.
Controls   The same text with the rests dealt anew among the places (solver.dealt_anew): the breaker must
    find no order on the odd lines. The breaker with a wrong rule of turning (the row read backwards) must do
    clearly worse.
Cases   Latin and Italian in syllables, step 2 dealt, small and full turns, SIZES written words, the quarter
    of the page known and not known.

BETA and LEVELS were chosen on the Latin text with small turns, by the share read right; see the report.

Run from data/ (about half an hour in all; a language and a turning may be named to run a quarter of it):
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_solver2.py > wheel_device_solver2_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_solver2.py latin small
"""

from __future__ import annotations

import sys
import math
import time
import numpy
import corpus
import metrics
import wheel_device_trial as trial
import wheel_device_step2 as device
import wheel_device_solver as solver
from collections import Counter
from dataclasses import dataclass

SIZES = (12000, 24000, 48000)
TURNINGS = {"small": solver.SMALL, "full": solver.FULL}
LEAST = 3
SEED_LEAST = 12
BETA = 0.15
LEVELS = (28.0, 20.0, 14.0, 10.0, 7.0, 5.0)
ROUNDS = 40
LINE_FOR_SEEDS = 2000
TRACKED_ATOMS = 3000
PACK = 1 << 20
TURNS = 128

Word = tuple[str, ...]
Seen = list[list[tuple[Word, int]]]
Pairs = tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]


def main() -> None:
    languages = [name for name in trial.PLAIN if name in sys.argv[1:]] or list(trial.PLAIN)
    turnings = [name for name in TURNINGS if name in sys.argv[1:]] or list(TURNINGS)
    ring, table = ring_and_table()
    true_cell = {rest: cell for cell, rest in enumerate(ring)}
    rows = []
    for language in languages:
        plain = trial.units_of(trial.PLAIN[language].read_text().split(), "syllable")
        for turning in turnings:
            for size in SIZES:
                units = plain[:size]
                written, _ = device.write(units, TURNINGS[turning], ring, table)
                rank = {unit: place for place, (unit, _) in enumerate(Counter(units).most_common())}
                truth = [[rank[unit] for unit in units[start : start + trial.LINE]] for start in range(0, len(units), trial.LINE)]
                print(f"\n##### {language}, {turning} turns, {len(units)} written words, {len(rank)} different units")
                for quarters in (True, False):
                    case = solver.Case(f"{language} {turning} {len(units)} {'quarter known' if quarters else 'quarter not known'}", language, TURNINGS[turning], quarters=quarters)
                    seen = solver.observed(written, case)
                    print(f"  === the quarter of the page {'known' if quarters else 'not known'}")
                    broken = report("the breaker", seen, truth, true_cell)
                    dealt = report("control: rests dealt anew", solver.dealt_anew(seen), truth, None)
                    backwards = None
                    if quarters:
                        wrong = solver.Case(case.name, language, TURNINGS[turning], row=trial.ROW[::-1])
                        backwards = report("control: the row read backwards", solver.observed(written, wrong), truth, None)
                    rows.append((case.name, broken, dealt, backwards))

    print("\n##### table: odd lines (not used in the search); order in millibits")
    print(f"  {'case':44} {'read':>6} {'right':>6} {'islands':>8} {'wheel':>6} {'order':>6} {'rests':>6} {'plain':>6} | {'dealt: right':>12} {'order':>6} | {'backwards: right':>16} {'order':>6}")
    for name, broken, dealt, backwards in rows:
        tail = f"{backwards.right:16.1%} {backwards.order_read:6.0f}" if backwards else f"{'':16} {'':6}"
        print(f"  {name:44} {broken.read:6.1%} {broken.right:6.1%} {broken.right_by_island:8.1%} {broken.wheel_right:6.1%} {broken.order_read:6.0f} {broken.order_rests:6.0f} {broken.order_plain:6.0f} | {dealt.right:12.1%} {dealt.order_read:6.0f} | {tail}")


def ring_and_table() -> tuple[list[Word], device.Table]:
    text = corpus.paragraphs(metrics.LAYERS["written"], language="B")
    words = [word for paragraph in text for line in paragraph for word in line]
    ring = [rest for rest, _ in Counter(device.rest_of(word) for word in words if device.rest_of(word)).most_common()]
    elsewhere = Counter(device.rest_of(word) for paragraph in corpus.paragraphs(metrics.LAYERS["written"]) for line in paragraph for word in line if device.rest_of(word))
    ring += [rest for rest, _ in elsewhere.most_common() if rest not in set(ring)]
    return ring, device.start_table(text)


def report(name: str, seen: Seen, truth: list[list[int]], true_cell: dict[Word, int] | None) -> Outcome:
    """
    Break the wheel on the even lines, score it on the odd ones, print and return the scores.
    """
    train, held = seen[0::2], seen[1::2]
    train_truth, held_truth = truth[0::2], truth[1::2]
    started = time.time()
    text, wheel = break_wheel(train)
    took = time.time() - started

    place = {rest: int(wheel.place[number]) for number, rest in enumerate(text.rests) if wheel.place[number] >= 0}
    island = {rest: int(wheel.island[number]) for number, rest in enumerate(text.rests) if wheel.place[number] >= 0}
    train_read, held_read = read(train, place), read(held, place)
    words = sum(len(line) for line in held)
    shift = commonest([found - true for found, true in read_and_true(train_read, train_truth)])
    right = sum(1 for found, true in read_and_true(held_read, held_truth) if found - true == shift)
    shifts_of_island: dict[int, list[int]] = {}
    for (rest, _), found, true in read_true_and_seen(train, train_read, train_truth):
        shifts_of_island.setdefault(island[rest], []).append(found - true)

    own_shift = {number: commonest(shifts) for number, shifts in shifts_of_island.items()}
    right_by_island = sum(1 for (rest, _), found, true in read_true_and_seen(held, held_read, held_truth) if own_shift.get(island[rest]) == found - true)
    outcome = Outcome(
        read=sum(1 for line in held_read for unit in line if isinstance(unit, int)) / words,
        right=right / words,
        right_by_island=right_by_island / words,
        wheel_right=float("nan"),
        order_read=solver.order(held_read),
        order_rests=solver.order([[rest for rest, _ in line] for line in held]),
        order_plain=solver.order(held_truth),
    )
    sizes = sorted((len(members) for members in wheel.islands()), reverse=True)
    print(f"  {name}: {len(text.rests)} rests in the even lines, {text.seeds} start as islands; placed {len(place)} in islands of {sizes[:6]}; {took:.0f} s")
    print(f"    odd lines: read {outcome.read:.1%} of the words, as the plain unit {outcome.right:.1%} (every island its own shift {outcome.right_by_island:.1%}); order of the units read {outcome.order_read:7.1f} mbit, of the rests {outcome.order_rests:7.1f}, of the plain units {outcome.order_plain:7.1f}")
    if true_cell is None:
        print(f"    measure (nats): wheel found {value_of(text, wheel.place):.0f}, nothing placed {value_of(text, numpy.full(len(text.rests), -1)):.0f}")
        return outcome

    true_place = numpy.array([true_cell.get(rest, -1) for rest in text.rests])
    distance = commonest([place[rest] - true_cell[rest] for line in train for rest, _ in line if rest in place and rest in true_cell])
    outcome.wheel_right = sum(1 for line in held for rest, _ in line if rest in place and rest in true_cell and place[rest] - true_cell[rest] == distance) / words
    print(f"    words whose rest stands at its true distance on the wheel {outcome.wheel_right:.1%}")
    print(f"    measure (nats): wheel found {value_of(text, wheel.place):.0f}, the same rests at their true places {value_of(text, numpy.where(wheel.place >= 0, true_place, -1)):.0f}, the whole true wheel {value_of(text, true_place):.0f}, nothing placed {value_of(text, numpy.full(len(text.rests), -1)):.0f}", flush=True)
    return outcome


def read(seen: Seen, place: dict[Word, int]) -> list[list]:
    return [[place[rest] - turn if rest in place else ("?", rest) for rest, turn in line] for line in seen]


def read_and_true(read_lines: list[list], truth: list[list[int]]) -> list[tuple[int, int]]:
    return [(found, true) for found_line, true_line in zip(read_lines, truth) for found, true in zip(found_line, true_line) if isinstance(found, int)]


def read_true_and_seen(seen: Seen, read_lines: list[list], truth: list[list[int]]) -> list[tuple[tuple[Word, int], int, int]]:
    return [(word, found, true) for seen_line, found_line, true_line in zip(seen, read_lines, truth) for word, found, true in zip(seen_line, found_line, true_line) if isinstance(found, int)]


def commonest(values: list[int]) -> int | None:
    return Counter(values).most_common(1)[0][0] if values else None


def break_wheel(train: Seen) -> tuple[TrainingText, Wheel]:
    """
    The places of the rests on the wheel, found from the training lines alone.
    """
    text = TrainingText(train)
    wheel = Wheel(text)
    for rest in range(text.seeds):
        wheel.place[rest] = rest * text.gap
        wheel.island[rest] = rest

    wheel.lay_out()
    for level in LEVELS:
        for _ in range(ROUNDS):
            merged = merge_islands(wheel, level)
            attached = attach_rests(wheel, level)
            if not merged and not attached:
                break

            settle_rests(wheel)

    wheel.drop_lone_rests()

    return text, wheel


def merge_islands(wheel: Wheel, threshold: float) -> int:
    """
    Move whole islands onto other islands, the strongest join first, while the best shift of an island stands
    at least `threshold` above its next best shift and above staying apart.
    """
    merged = 0
    while True:
        offers = []
        for members in wheel.islands():
            weighed = wheel.weigh(members)
            offers.append((weighed.lead()[1], len(members), members))
            wheel.put_back(weighed, None)

        done = 0
        for margin, size, members in sorted(offers, key=lambda offer: -offer[0]):
            if margin < threshold:
                break
            if wheel.island[members[0]] < 0 or int((wheel.island == wheel.island[members[0]]).sum()) != size:
                continue

            weighed = wheel.weigh(members)
            shift, margin = weighed.lead()
            if margin < threshold:
                wheel.put_back(weighed, None)
                continue

            wheel.put_back(weighed, shift)
            done += 1

        merged += done
        if not done:
            return merged


def attach_rests(wheel: Wheel, threshold: float) -> int:
    offers = []
    for rest in numpy.flatnonzero(wheel.place < 0):
        weighed = wheel.weigh(numpy.array([rest]))
        offers.append((weighed.lead()[1], int(rest)))
        wheel.put_back(weighed, None)

    attached = 0
    for margin, rest in sorted(offers, reverse=True):
        if margin < threshold:
            break

        weighed = wheel.weigh(numpy.array([rest]))
        shift, margin = weighed.lead()
        if margin < threshold:
            wheel.put_back(weighed, None)
            continue

        wheel.put_back(weighed, shift)
        attached += 1

    return attached


def settle_rests(wheel: Wheel) -> int:
    """
    Every rest of an island of two or more moves to the cell where the measure is highest, if that is not
    where it stands.
    """
    sizes = Counter(wheel.island[wheel.place >= 0].tolist())
    moved = 0
    for rest in numpy.flatnonzero(wheel.place >= 0):
        if sizes[int(wheel.island[rest])] < 2:
            continue

        weighed = wheel.weigh(numpy.array([rest]))
        if not len(weighed.gain) or weighed.gain.max() <= weighed.stay + 1e-6:
            wheel.put_back(weighed, None)
            continue

        wheel.put_back(weighed, int(weighed.shifts[int(numpy.argmax(weighed.gain))]))
        moved += 1

    return moved


def value_of(text: TrainingText, cells: numpy.ndarray) -> float:
    """
    The measure for any placing of the rests (cells are any integers, below zero = not placed, every atom of
    such a rest a unit of its own), in nats.
    """
    placed = cells[text.rid] >= 0
    unit = numpy.where(placed, cells[text.rid] - text.turn, -1 - text.atom)
    _, joint = numpy.unique(unit[text.first] * (1 << 32) + unit[text.second], return_counts=True)
    _, row = numpy.unique(unit[text.first], return_counts=True)
    return float(text.G[joint].sum() - text.H[row].sum())


class TrainingText:
    """
    The training lines as arrays: the rest and the turn of every word, and the pairs of neighbours in a line.
    Rests seen fewer than LEAST times are left out and break the line.
    """

    def __init__(self, seen: Seen) -> None:
        counts = Counter(rest for line in seen for rest, _ in line)
        self.rests = [rest for rest, times in counts.most_common() if times >= LEAST]
        self.index = {rest: number for number, rest in enumerate(self.rests)}
        self.span = max(turn for line in seen for _, turn in line) + 1
        rid, turn, first, second = [], [], [], []
        for line in seen:
            before = -1
            for rest, turned in line:
                if rest not in self.index:
                    before = -1
                    continue

                rid.append(self.index[rest])
                turn.append(turned)
                if before >= 0:
                    first.append(before)
                    second.append(len(rid) - 1)
                before = len(rid) - 1

        self.rid = numpy.array(rid)
        self.turn = numpy.array(turn)
        self.first = numpy.array(first)
        self.second = numpy.array(second)
        count = len(self.rests)
        self.tokens = [numpy.flatnonzero(self.rid == rest) for rest in range(count)]
        self.alone = [self.pairs_of_one(rest) for rest in range(count)]

        self.gap = 2 * self.span + 2
        self.seeds = min(int((numpy.bincount(self.rid) >= SEED_LEAST).sum()), LINE_FOR_SEEDS // self.gap)
        self.cells = 2 * count + (self.seeds + 4) * self.gap
        self.limit = self.cells - self.span - 1
        self.width = self.cells + self.span
        keys, self.atom = numpy.unique(self.rid * TURNS + self.turn, return_inverse=True)
        self.void = self.width + min(len(keys), TRACKED_ATOMS)
        self.private = numpy.where(self.atom < TRACKED_ATOMS, self.width + self.atom, self.void)
        self.size = self.void + 1

        counted = numpy.arange(len(self.first) + 2)
        log_gamma = numpy.vectorize(math.lgamma)
        self.G = log_gamma(counted + BETA) - math.lgamma(BETA)
        self.H = log_gamma(counted + len(keys) * BETA) - math.lgamma(len(keys) * BETA)

    def pairs_of_one(self, rest: int) -> Pairs:
        before, after = self.rid[self.first], self.rid[self.second]
        return numpy.flatnonzero((after == rest) & (before != rest)), numpy.flatnonzero((before == rest) & (after != rest)), numpy.flatnonzero((before == rest) & (after == rest))


class Wheel:
    """
    The rests placed so far, as islands on one long row of cells, and the counts of neighbouring units that
    the placing gives. An island is a set of rests whose distances are settled; islands lie apart, so that
    they share no unit. A rest not placed has every one of its atoms as a unit of its own.
    """

    def __init__(self, text: TrainingText) -> None:
        self.text = text
        self.place = numpy.full(len(text.rests), -1)
        self.island = numpy.full(len(text.rests), -1)
        self.owner = numpy.full(text.cells, -1)
        self.unit = text.private.copy()
        self.joint = numpy.zeros((text.size, text.size), dtype=numpy.int16)
        self.row = numpy.zeros(text.size, dtype=numpy.int64)
        self.member = numpy.zeros(len(text.rests), dtype=bool)

    def islands(self) -> list[numpy.ndarray]:
        placed = numpy.flatnonzero(self.place >= 0)
        placed = placed[numpy.argsort(self.island[placed], kind="stable")]
        return numpy.split(placed, numpy.flatnonzero(numpy.diff(self.island[placed])) + 1) if len(placed) else []

    def drop_lone_rests(self) -> None:
        for members in self.islands():
            if len(members) == 1:
                self.place[members] = -1
                self.island[members] = -1

        self.lay_out()

    def lay_out(self) -> None:
        """
        Give every island its own stretch of the row, a gap apart, and count the units again.
        """
        text = self.text
        cursor = text.gap
        for members in sorted(self.islands(), key=len, reverse=True):
            self.place[members] += cursor - self.place[members].min()
            cursor = int(self.place[members].max()) + text.gap

        if cursor >= text.limit:
            raise ValueError(f"the islands need {cursor} cells and the row has {text.limit}")

        placed = self.place >= 0
        self.owner[:] = -1
        self.owner[self.place[placed]] = numpy.flatnonzero(placed)
        self.unit = numpy.where(placed[text.rid], self.place[text.rid] - text.turn + text.span, text.private)
        first, second = self.unit[text.first], self.unit[text.second]
        kept = (first != text.void) & (second != text.void)
        self.joint[:] = 0
        numpy.add.at(self.joint, (first[kept], second[kept]), 1)
        self.row = self.joint.sum(axis=1, dtype=numpy.int64)

    def crowded(self) -> bool:
        placed = numpy.flatnonzero(self.place >= 0)
        placed = placed[numpy.argsort(self.place[placed])]
        cells, islands = self.place[placed], self.island[placed]
        apart = numpy.diff(cells)[numpy.diff(islands) != 0]
        return bool((apart < self.text.gap - 1).any()) or cells[0] < self.text.span or cells[-1] >= self.text.limit - self.text.span

    def weigh(self, rests: numpy.ndarray) -> Weighed:
        """
        Lift the rests (one rest, or an island moved as a whole) off the counts and weigh every shift that
        puts them on free cells within reach of the rests that stay.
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
        shifts = shifts[~taken[target].any(axis=0) & near[target].any(axis=0)]
        home = self.units_at(rests, anchor)
        apart = home if placed else self.units_at(rests, numpy.array([text.cells - 1]))
        stay = float(self.gains(pairs, apart, numpy.zeros(1, dtype=int))[0])
        return Weighed(rests, old, anchor, pairs, shifts, self.gains(pairs, home, shifts), stay)

    def put_back(self, weighed: Weighed, shift: int | None) -> None:
        text = self.text
        rests = weighed.rests
        if shift is None:
            if weighed.old[0] >= 0:
                self.owner[weighed.old] = rests
            self.lift(weighed.pairs, 1)
            return

        cells = weighed.anchor + shift
        self.island[rests] = self.island_within_reach(cells)
        self.place[rests] = cells
        self.owner[cells] = rests
        for rest, cell in zip(rests, cells):
            self.unit[text.tokens[rest]] = cell - text.turn[text.tokens[rest]] + text.span

        self.lift(weighed.pairs, 1)
        if self.crowded():
            self.lay_out()

    def island_within_reach(self, cells: numpy.ndarray) -> int:
        span = self.text.span
        for cell in cells:
            owners = self.owner[max(0, cell - span + 1) : cell + span]
            if (owners >= 0).any():
                return int(self.island[owners[owners >= 0][0]])

        raise ValueError("no island within reach of the cells")

    def pairs_of(self, rests: numpy.ndarray) -> Pairs:
        text = self.text
        self.member[:] = False
        self.member[rests] = True
        before, after = self.member[text.rid[text.first]], self.member[text.rid[text.second]]
        return numpy.flatnonzero(after & ~before), numpy.flatnonzero(before & ~after), numpy.flatnonzero(before & after)

    def units_at(self, rests: numpy.ndarray, cells: numpy.ndarray) -> numpy.ndarray:
        text = self.text
        units = numpy.zeros(len(text.rid), dtype=int)
        for rest, cell in zip(rests, cells):
            units[text.tokens[rest]] = cell - text.turn[text.tokens[rest]] + text.span
        return units

    def lift(self, pairs: Pairs, sign: int) -> None:
        text = self.text
        for group in pairs:
            first, second = self.unit[text.first[group]], self.unit[text.second[group]]
            kept = (first != text.void) & (second != text.void)
            numpy.add.at(self.joint, (first[kept], second[kept]), sign)
            numpy.add.at(self.row, first[kept], sign)

    def gains(self, pairs: Pairs, home: numpy.ndarray, shifts: numpy.ndarray) -> numpy.ndarray:
        """
        The change of the measure when the lifted rests, whose words would be the units `home`, are put back
        moved by each of `shifts`.
        """
        text = self.text
        after, before, both = pairs
        gain = numpy.zeros(len(shifts))
        added: Counter = Counter()

        neighbour = self.unit[text.first[after]]
        key, times = numpy.unique(neighbour[neighbour != text.void] * PACK + home[text.second[after]][neighbour != text.void], return_counts=True)
        if len(key):
            seen = self.joint[(key // PACK)[:, None], (key % PACK)[:, None] + shifts[None, :]]
            gain += (text.G[seen + times[:, None]] - text.G[seen]).sum(axis=0)

        neighbour = self.unit[text.second[before]]
        key, times = numpy.unique(neighbour[neighbour != text.void] * PACK + home[text.first[before]][neighbour != text.void], return_counts=True)
        if len(key):
            seen = self.joint[(key % PACK)[:, None] + shifts[None, :], (key // PACK)[:, None]]
            gain += (text.G[seen + times[:, None]] - text.G[seen]).sum(axis=0)
            for unit, count in zip((key % PACK).tolist(), times.tolist()):
                added[unit] += count

        key, times = numpy.unique(home[text.first[both]] * PACK + home[text.second[both]], return_counts=True)
        if len(key):
            seen = self.joint[(key // PACK)[:, None] + shifts[None, :], (key % PACK)[:, None] + shifts[None, :]]
            gain += (text.G[seen + times[:, None]] - text.G[seen]).sum(axis=0)
            for unit, count in zip((key // PACK).tolist(), times.tolist()):
                added[unit] += count

        if added:
            units = numpy.array(list(added))
            counts = numpy.array(list(added.values()))
            rows = self.row[units[:, None] + shifts[None, :]]
            gain -= (text.H[rows + counts[:, None]] - text.H[rows]).sum(axis=0)

        return gain


@dataclass
class Weighed:
    rests: numpy.ndarray
    old: numpy.ndarray
    anchor: numpy.ndarray
    pairs: Pairs
    shifts: numpy.ndarray
    gain: numpy.ndarray
    stay: float

    def lead(self) -> tuple[int, float]:
        """
        The best shift, and how far its gain stands above the next best shift and above staying apart.
        """
        if not len(self.gain):
            return 0, -math.inf

        ranked = numpy.sort(self.gain)
        runner_up = max(float(ranked[-2]), self.stay) if len(ranked) > 1 else self.stay
        return int(self.shifts[int(numpy.argmax(self.gain))]), float(ranked[-1]) - runner_up


@dataclass
class Outcome:
    read: float
    right: float
    right_by_island: float
    wheel_right: float
    order_read: float
    order_rests: float
    order_plain: float


if __name__ == "__main__":
    main()
