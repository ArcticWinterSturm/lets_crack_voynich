"""
S9 (the heretic's K2): is the row the order of writing? The signs of the row in a word go up the row read from a
start; where the order turns back, the scribe went on into the next copy of the row (the row stands four times on
ring 2). The heretic read the row from `e` (`e 172 | o l d r v x k m f 169v t s 170 171 y`).

Measure   a word as its signs of the row (other units skipped, a repeat of the same sign skipped); A = share of the
          pairs of neighbours that go up the row from the start; passes = 1 + the turns back, per word.
Null      random orders of the 17 signs (DRAWS) x every one of the 17 starts. Uncorrected: the row of f57v from the
          start `e` against random orders from the place of `e`. Corrected (the start chosen by looking): the best
          start of the row of f57v against the best start of every random order. z on the corrected statistic.
Axes      reading canon / ee (common.py); place 16: e (on the row) / c (`e` off the row, skipped).
Control   planted text: the words of ZL A or B, the signs of the row of every word dealt at random into as many
          passes as the word has under the row of f57v from e, every pass sorted up a SECRET random order with a
          random start; the secret order must stand at corrected z >= 3, and the climb must find it. Negatives:
          the base (the secret order on the unplanted words) and every word sorted by an order of its own.
Beside    the best orders found by a climb (moves of one sign), their distance to the row; where the turns back fall:
          across the space (last sign of a word to the first of the next) and at the joints of the fewest pieces of
          the wheel (box.wheel.windows.fewest, I348) against the pairs that go up.
Merges    `f` and `p` one place.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/write_order.py
"""

from __future__ import annotations

import sys
import random
import argparse
import collections
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

import common
from box import control
from box.wheel import windows

SEED = 24_11_09
DRAWS = 4_000
SIZE = len(common.ROW)
LABEL = {label: k for k, label in enumerate(common.ROW)}
START_E = LABEL["16"]
PLANTS = 10
CLIMB_STARTS = 12
TURN_NULL = 200
HOLDS = "z >= 3"
PREDICTION = """The heretic (24 Nov, after looking, her tokenizer): pairs going up the row read from e 0.812 (14 of 3 000 random orders as
good), from o only 0.666; passes per word 1.61 (3 of 400 as few); the start chosen of 11 rotations, corrected p ~0.05 to
0.08. An earlier probe of b0 (20 Nov, start o, no rotation): 0.36 of the pairs against the row, 6 to 10 % of random
orders as good. If the row is the order of writing, the row of f57v at its best start stands at corrected z >= 3 in
his pages, ZL A and ZL B. My expectation, written before: the corrected test is weak (z 1 to 2), the uncorrected start
e strong; the best orders found put e first because e follows k/t and precedes d/y/o, i.e. word grammar, not the row."""
CHANGES = """A probe of power on his pages (500 draws) before this run: the plant then cut the signs of every word where they
turn back under the row of f57v and sorted the pieces by the secret order; the plant stood at z >= 3 in 2 of 10 and
the climb found orders above the secret one (0.78 to 0.86 against 0.77 to 0.80): the pieces kept the grammar of the
words. The plant now deals the signs of a word at random into its number of passes. The probe showed his pages: the
row from e 0.740, corrected z +1.5; turns at joints of the fewest wheel pieces 0.71 against ups 0.24."""


def main() -> None:
    args = parse_args()
    rule = control.Rule(
        holds=HOLDS,
        checks=(control.Check("plant", "plant", HOLDS, "at least 0.9"), control.Check("base", "base", HOLDS, "at most 0.1"), control.Check("garbled", "garbled", HOLDS, "at most 0.1")),
        power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.5),
        show=("A best", "start", "null mean", "z", "p corrected", "A from e", "p from e", "passes"),
        prediction=PREDICTION,
        changes=CHANGES,
    )
    run = control.Control("write_order", rule, measure, SEED, script=__file__, streams="row")
    sets = {(name, reading): common.text_set(name, reading) for reading in common.READINGS for name in args.sets}
    print(run.header(*dict.fromkeys(s.source for s in sets.values())))
    print(f"\nnull: {args.draws} random orders x 17 starts per row; plant: {PLANTS} texts with a secret order of writing\n")

    secrets = planted_controls(run, args)
    for reading in common.READINGS:
        for place16 in common.PLACE16:
            for name in args.sets:
                words = [w.units for w in sets[(name, reading)].words()]
                data = (pair_counts(words, place16), np.arange(SIZE), args.draws, passes_of(words, np.arange(SIZE), START_E, place16))
                if reading == "canon" and place16 == "e":
                    run.manuscript(name, data)
                else:
                    run.manuscript(f"{name} | {reading} | 16={place16}", data, verdict=False)
            print(f"  measured {reading} 16={place16}", file=sys.stderr, flush=True)

    print(run.report())
    print_climbs(run, secrets, args)
    print_turns(run, args)


def planted_controls(run: control.Control, args: argparse.Namespace) -> list[tuple[str, np.ndarray, int, list]]:
    secrets = []
    for k in range(PLANTS):
        rng = run.stream("plant", k)
        source = ("ZL A", "ZL B")[k % 2]
        base = [w.units for w in common.text_set(source, "canon").words()]
        secret = np.array(rng.sample(range(SIZE), SIZE))
        start = rng.randrange(SIZE)
        planted = [plant_word(units, secret, start, rng) for units in base]
        garbled = [plant_word(units, np.array(rng.sample(range(SIZE), SIZE)), rng.randrange(SIZE), rng) for units in base]
        name = f"plant {k} on {source}"
        for candidate, words in (("plant", planted), ("base", base), ("garbled", garbled)):
            run.candidate(candidate, name, (pair_counts(words, "e"), position_of(secret), args.draws, passes_of(words, position_of(secret), int(position_of(secret)[secret[start]]), "e")))
        secrets.append((name, secret, start, planted))
        print(f"  {name}", file=sys.stderr, flush=True)
    return secrets


def measure(data: tuple[np.ndarray, np.ndarray, int, float], rng: random.Random) -> dict:
    """data: pair counts, the position of every label in the order tested, draws, passes per word at the start e."""
    counts, position, draws, passes = data
    np_rng = np.random.default_rng(rng.getrandbits(64))
    null_positions = np.array([np_rng.permutation(SIZE) for _ in range(draws)])
    own = ascending(counts, position[None, :])[0]
    null = ascending(counts, null_positions)
    best_null = null.max(axis=1)
    mean, sd = best_null.mean(), best_null.std()
    from_e_null = null[np.arange(draws), null_positions[:, START_E]]
    own_e = own[position[START_E]]
    return {
        "A best": own.max(),
        "start": float(np.argmax(own)),
        "null mean": mean,
        "null sd": sd,
        "excess": own.max() - mean,
        "z": (own.max() - mean) / sd,
        "p corrected": (1 + (best_null >= own.max()).sum()) / (draws + 1),
        "A from e": own_e,
        "p from e": (1 + (from_e_null >= own_e).sum()) / (draws + 1),
        "passes": passes,
    }


def ascending(counts: np.ndarray, positions: np.ndarray) -> np.ndarray:
    """
    Share of the pairs going up, for every order (rows: the position of every label) and every start (columns:
    the start as a position on the cycle).
    """
    total = counts.sum()
    out = np.zeros((positions.shape[0], SIZE))
    for start in range(SIZE):
        rank = (positions - start) % SIZE
        up = rank[:, None, :] > rank[:, :, None]
        out[:, start] = (up * counts[None, :, :]).sum(axis=(1, 2)) / total
    return out


def row_signs(units: tuple[str, ...], place16: str) -> list[int]:
    out = []
    for unit in units:
        sign = common.sign_of(unit)
        if sign is None or (sign == "16" and place16 == "c"):
            continue
        label = LABEL[sign]
        if not out or out[-1] != label:
            out.append(label)
    return out


def pair_counts(words: list[tuple[str, ...]], place16: str) -> np.ndarray:
    counts = np.zeros((SIZE, SIZE))
    for units in words:
        signs = row_signs(units, place16)
        for a, b in zip(signs, signs[1:]):
            counts[a, b] += 1
    return counts


def passes_of(words: list[tuple[str, ...]], position: np.ndarray, start: int, place16: str) -> float:
    """Mean passes per word (words with at least one sign of the row) for the order at the start."""
    passes = [1 + turns(row_signs(units, place16), position, start) for units in words if row_signs(units, place16)]
    return float(np.mean(passes))


def turns(signs: list[int], position: np.ndarray, start: int) -> int:
    rank = [(position[s] - start) % SIZE for s in signs]
    return sum(b < a for a, b in zip(rank, rank[1:]))


def position_of(order: np.ndarray) -> np.ndarray:
    """order[k] = the label at position k -> position[label]."""
    position = np.empty(SIZE, dtype=int)
    position[order] = np.arange(SIZE)
    return position


def plant_word(units: tuple[str, ...], order: np.ndarray, start: int, rng: random.Random) -> tuple[str, ...]:
    """
    The word written as the hypothesis says: its signs of the row dealt at random into as many passes as the word
    has under the row of f57v from e, every pass sorted up the order from `start` (a sign at most once a pass); the
    signs go back into the places of the row signs in the word.
    """
    slots = [k for k, unit in enumerate(units) if common.sign_of(unit) is not None]
    if len(slots) < 2:
        return units

    signs = [units[k] for k in slots]
    passes = max(1 + turns(row_signs(units, "e"), np.arange(SIZE), START_E), max(collections.Counter(LABEL[common.sign_of(u)] for u in signs).values()))
    position = position_of(order)
    groups: list[list[str]] = [[] for _ in range(passes)]
    for unit in rng.sample(signs, len(signs)):
        free = [g for g in groups if all(common.sign_of(u) != common.sign_of(unit) for u in g)]
        rng.choice(free).append(unit)
    out = list(units)
    written = [u for g in groups if g for u in sorted(g, key=lambda u: (position[LABEL[common.sign_of(u)]] - start) % SIZE)]
    for slot, unit in zip(slots, written):
        out[slot] = unit
    return tuple(out)


def climb(counts: np.ndarray, rng: random.Random) -> tuple[list[int], float, int]:
    """The best cyclic order found by moving one sign at a time (best start), from CLIMB_STARTS random starts."""
    best_order, best_value, best_start = [], -1.0, 0
    for _ in range(CLIMB_STARTS):
        order = rng.sample(range(SIZE), SIZE)
        value = ascending(counts, position_of(np.array(order))[None, :])[0].max()
        improved = True
        while improved:
            improved = False
            trials = []
            for a in range(SIZE):
                for b in range(SIZE):
                    if a != b:
                        trial = list(order)
                        trial.insert(b, trial.pop(a))
                        trials.append(trial)
            values = ascending(counts, np.array([position_of(np.array(t)) for t in trials])).max(axis=1)
            k = int(np.argmax(values))
            if values[k] > value + 1e-12:
                order, value, improved = trials[k], float(values[k]), True
        if value > best_value:
            own = ascending(counts, position_of(np.array(order))[None, :])[0]
            best_order, best_value, best_start = order, value, int(np.argmax(own))
    return best_order, best_value, best_start


def spelled(order: list[int], start: int, used: set[int]) -> str:
    """The order from its start, the labels the text never writes in brackets."""
    turned = order[start:] + order[:start]
    return " ".join(common.ROW[k] if k in used else f"({common.ROW[k]})" for k in turned)


def kendall(order: list[int], start: int, used: set[int]) -> float:
    """Share of the pairs of written labels the order puts the other way than the row of f57v from e."""
    turned = [k for k in order[start:] + order[:start] if k in used]
    row = [k for k in list(range(START_E, SIZE)) + list(range(START_E)) if k in used]
    rank = {k: n for n, k in enumerate(row)}
    pairs = [(a, b) for n, a in enumerate(turned) for b in turned[n + 1 :]]
    return sum(rank[a] > rank[b] for a, b in pairs) / len(pairs)


def print_climbs(run: control.Control, secrets: list, args: argparse.Namespace) -> None:
    rng = run.stream("climb")
    print("\nCLIMB on the plants (must find the secret order; distance = share of pairs of written signs the other way)")
    for name, secret, start, planted in secrets[:4]:
        counts = pair_counts(planted, "e")
        used = {int(k) for k in np.nonzero(counts.sum(axis=0) + counts.sum(axis=1))[0]}
        order, value, found_start = climb(counts, rng)
        truth = ascending(counts, position_of(secret)[None, :])[0].max()
        secret_list = [int(k) for k in secret]
        turned = order[found_start:] + order[:found_start]
        secret_turned = secret_list[start:] + secret_list[:start]
        agree = [k for k in turned if k in used] == [k for k in secret_turned if k in used]
        print(f"  {name}: found {value:.4f}, secret {truth:.4f}, same order of written signs: {agree}")
    print("\nCLIMB on the manuscript (best orders found; the row of f57v from e for comparison)")
    for reading in common.READINGS:
        for place16 in common.PLACE16:
            for name in args.sets[:3]:
                words = [w.units for w in common.text_set(name, reading).words()]
                counts = pair_counts(words, place16)
                used = {int(k) for k in np.nonzero(counts.sum(axis=0) + counts.sum(axis=1))[0]}
                order, value, start = climb(counts, rng)
                row_value = ascending(counts, np.arange(SIZE)[None, :])[0]
                print(f"  {name:10} {reading:5} 16={place16}: best {value:.3f} [{spelled(order, start, used)}], distance to the row {kendall(order, start, used):.2f}; row from e {row_value[START_E]:.3f}, row best start {row_value.max():.3f} at {common.ROW[int(np.argmax(row_value))]}")


def print_turns(run: control.Control, args: argparse.Namespace) -> None:
    """
    Where the turns back fall, the row of f57v from e against TURN_NULL random orders at their best start: the
    share going up across the space (last sign of a word to the first of the next), and the share of turns minus
    the share of ups that have a joint of the fewest wheel pieces between the two signs.
    """
    rng = run.stream("turns")
    print(f"\nTURNS (canon, 16=e; the row of f57v from e against {TURN_NULL} random orders at their best start)")
    for name in args.sets[:3]:
        text = common.text_set(name, "canon")
        words = [word_signs(w.units) for line in text.lines for w in line]
        pairs = [(a, b) for line in text.lines for a, b in zip(line, line[1:])]
        spaces = [(sa[-1], sb[0]) for a, b in pairs if (sa := row_signs(a.units, "e")) and (sb := row_signs(b.units, "e")) and sa[-1] != sb[0]]
        own = turn_stats(words, spaces, np.arange(SIZE), START_E)
        null = []
        counts = pair_counts([w.units for w in text.words()], "e")
        for _ in range(TURN_NULL):
            position = position_of(np.array(rng.sample(range(SIZE), SIZE)))
            best = int(np.argmax(ascending(counts, position[None, :])[0]))
            null.append(turn_stats(words, spaces, position, best))
        null_arr = np.array(null)
        passes = collections.Counter(min(1 + turns([lab for _, lab in signs], np.arange(SIZE), START_E), 4) for signs, _ in words if signs)
        print(f"  {name}: words of 1 / 2 / 3 / 4+ passes {' / '.join(str(passes[n]) for n in (1, 2, 3, 4))}")
        for k, label in enumerate(("inside up", "across the space up", "turns at a joint", "ups at a joint", "turns minus ups at a joint")):
            column = null_arr[:, k]
            z = (own[k] - column.mean()) / column.std() if column.std() else float("nan")
            print(f"    {label:28} row {own[k]:.3f}   random orders {column.mean():.3f} sd {column.std():.3f}   z {z:+.2f}   as high {int((column >= own[k]).sum())}/{TURN_NULL}")


def word_signs(units: tuple[str, ...]) -> tuple[list[tuple[int, int]], set[int]]:
    """The signs of the row of a word with their unit index (a repeat skipped), and the cuts of its fewest wheel pieces."""
    pieces = windows.fewest(tuple(units))
    cuts, at = set(), 0
    for piece in pieces[:-1]:
        at += len(piece)
        cuts.add(at)
    signs: list[tuple[int, int]] = []
    for k, unit in enumerate(units):
        sign = common.sign_of(unit)
        if sign is not None and (not signs or signs[-1][1] != LABEL[sign]):
            signs.append((k, LABEL[sign]))
    return signs, cuts


def turn_stats(words: list, spaces: list[tuple[int, int]], position: np.ndarray, start: int) -> tuple[float, ...]:
    rank = (position - start) % SIZE
    up = turn = up_joint = turn_joint = 0
    for signs, cuts in words:
        for (i, a), (j, b) in zip(signs, signs[1:]):
            joint = any(i < c <= j for c in cuts)
            if rank[b] > rank[a]:
                up += 1
                up_joint += joint
            else:
                turn += 1
                turn_joint += joint
    across = sum(rank[b] > rank[a] for a, b in spaces) / max(1, len(spaces))
    tj, uj = turn_joint / max(1, turn), up_joint / max(1, up)
    return up / max(1, up + turn), across, tj, uj, tj - uj


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--sets", nargs="+", default=list(common.TEXT_SETS))
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
