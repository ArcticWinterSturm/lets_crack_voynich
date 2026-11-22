"""
Does the drawn wheel make more members of `pair` give their Latin back than a dealt one, and is -edy cut under one line?

Question  (A) round_trip_prefix's branch `two` under the rest pair writes more of his pages on the drawn wheel than on
          a dealt one (envelope_turns rank: 92 of 96 bases above every draw), but its members were compared on the
          dealt wheel only where they gave their Latin back on the drawn one. Fairly: every member of the same bases
          (envelope_turns path's, aim:plain.*, the q that pass sieve 0 on the drawn wheel) on the drawn wheel and on
          every dealt wheel, the same members on every wheel: how many give back >= LEAST_BACK, back's median and
          upper decile, how many letters a member loses. Is the drawn wheel's share above every draw, and by how
          much? Which pieces stand for two letters at one T on a dealt wheel and not on the drawn one?
          (B) Is shedy the prefix she + the pair d (the head of an item of ring 4) + y (the tail of an item of ring
          1), both cut at one standing of the wheel? Every word of his pages ending -eedy, -edy, -dy (and -ey, -ol,
          -aiin beside them) with every decomposition in the best bases of pair and pairgap: at which T is the end
          written, how many T does it take to write them all, and which items of ring 4 and ring 1 lie under the
          marks then.
Measure   (A) back of round_trip_prefix.Trial.round_trip (its code, the letters also counted one by one: a letter is
          lost when fewer than half of its tokens come back), per wheel over every member. The book: per role and T
          the letters whose piece another letter has at the same T (a collision: a reader with the aim at the plain
          letter knows T and cannot tell those letters apart), told by the whole items the cuts lie in.
          (B) a decomposition: a way through the word's lattice (envelope_turns.word_spans) by the roles of the book,
          the roles as the book's reader takes them, and a cell (T, letter) of the book for every piece; the end is
          the last piece, with its T, its delta (the place of the letter's sign minus T, mod 68) and its cuts a and
          b. The cover: the fewest T such that every word has a decomposition whose end is written at one of them
          (greedy, by tokens).
Null      the wheel dealt (box.wheel.dealt_items: rings 1, 3 and 4 each its items among its places, the items holding
          a mark kept), pooled (the items of rings 3 and 4 dealt among the places of both), the seeds of envelope_turns
          (its dealt wheels are these), and matched (each item only onto the place of an item of as many signs). The
          dealt and the pooled wheel lay an item over the arc of another place, so a short item's sign may span
          several signs of the row (widths: the width of every sign in signs of the row, on every wheel); matched
          keeps the widths about as drawn and moves only which item of a length stands where.
Control   (A) the back counted here is round_trip_prefix's own (tests). (B) the same code over the dealt wheels.
Merges    nothing beyond round_trip_prefix's: the canon with alternatives, a bench [X] as the bench or its signs.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py trips --source results/2026-11-22_envelope_turns_dealt/path --store results/2026-11-22_pair_readable/pair --minutes 28 > results/2026-11-22_pair_readable/pair_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py trips --source results/2026-11-22_envelope_turns_dealt/path_pairgap --ranked results/2026-11-22_envelope_turns_dealt/rank_pairgap/ranked.json --top 10 --store results/2026-11-22_pair_readable/pairgap --minutes 28 > results/2026-11-22_pair_readable/pairgap_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py ends --ranked results/2026-11-22_envelope_turns_dealt/rank/ranked.json --ranked results/2026-11-22_envelope_turns_dealt/rank_pairgap/ranked.json --store results/2026-11-22_edy_line/store > results/2026-11-22_edy_line/edy_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py widths --store results/2026-11-22_pair_readable/widths > results/2026-11-22_pair_readable/widths_run.txt
  (trips starts no wheel after --minutes and goes on from its store the next time; it prints what the store holds;
  the runs of 22 Nov 2026: pair --draws 10 --matched 6 --pooled 3, pairgap --top 5 --draws 10 --matched 5 --pooled 3,
  ends --matched 10.)
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import subprocess
import collections
import dataclasses
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from box import report
from box.wheel import cut
from box.wheel import dialing
from box.wheel import dealt_items
from analysis.kolo import envelope_turns as et
from bruteforcers.short_programs import round_trip as rt
from bruteforcers.short_programs import bench_sieve as bz
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import round_trip_prefix as rtp

DRAWN = "drawn"
DEALT = "dealt"
POOLED = "pooled"
MATCHED = "matched"
KINDS = (DEALT, POOLED, MATCHED)
WIDE = 1.5
NARROW = 0.67
WIDTH_RINGS = (1, 3, 4)
DRAWS = 10
WORKERS = 2
LOST_BELOW = 0.5
WEAK_BELOW = 0.9
SHOWN = 25
ENDINGS = ("eedy", "edy", "dy", "ey", "ol", "aiin")
LISTED_ENDS = ("eedy", "edy", "dy")
MAX_WAYS = 500
TOP_ENDS = 4
SHOWN_T = 8


def main() -> None:
    args = parse_args()
    {"trips": trips, "trip": trip_unit, "ends": ends, "end": end_unit, "widths": widths, "width": width_unit}[args.command](args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    commands = parser.add_subparsers(dest="command", required=True)
    tripper = commands.add_parser("trips", help="(A) every member of the bases on the drawn wheel and the dealt ones")
    tripper.add_argument("--source", required=True, help="envelope_turns path's store: its <tag>_in.json name the bases and members")
    tripper.add_argument("--ranked", help="ranked.json of envelope_turns rank: with --top, only its first bases")
    tripper.add_argument("--top", type=int, default=0)
    tripper.add_argument("--store", required=True)
    tripper.add_argument("--draws", type=int, default=DRAWS)
    tripper.add_argument("--pooled", type=int, default=DRAWS, help="draws of the pooled wheel")
    tripper.add_argument("--matched", type=int, default=0, help="draws of the wheel dealt among places of items as long")
    tripper.add_argument("--minutes", type=float, default=0, help="start no wheel after so many minutes (0: all)")
    tripper.add_argument("--workers", type=int, default=WORKERS)
    one = commands.add_parser("trip", help="one wheel and base of trips in this process")
    one.add_argument("--wheel", required=True)
    one.add_argument("--given", required=True, help="JSON {base: [members]}")
    one.add_argument("--out", required=True)
    ender = commands.add_parser("ends", help="(B) the ends of the -dy words and the others in the best bases, drawn and dealt")
    ender.add_argument("--ranked", action="append", required=True, help="ranked.json of envelope_turns rank (one per rest)")
    ender.add_argument("--top", type=int, default=3, help="the first bases of every ranking, and as many with a and b under one mark")
    ender.add_argument("--store", required=True)
    ender.add_argument("--draws", type=int, default=DRAWS)
    ender.add_argument("--workers", type=int, default=WORKERS)
    ender.add_argument("--matched", type=int, default=0, help="draws of the wheel dealt among places of items as long")
    end = commands.add_parser("end", help="one wheel of ends in this process")
    end.add_argument("--wheel", required=True)
    end.add_argument("--given", required=True, help="JSON {base: q label}")
    end.add_argument("--out", required=True)
    widener = commands.add_parser("widths", help="the width of the items' signs against the row's, drawn and on every null")
    widener.add_argument("--store", required=True)
    widener.add_argument("--draws", type=int, default=DRAWS)
    wide = commands.add_parser("width", help="one wheel of widths in this process")
    wide.add_argument("--wheel", required=True)
    wide.add_argument("--given", required=True, help="unused, for run_units")
    wide.add_argument("--out", required=True)
    return parser.parse_args()


def trips(args: argparse.Namespace) -> None:
    """Command trips (module, Question A): every wheel and base a process (trip), kept in the store."""
    store = Path(args.store)
    store.mkdir(parents=True, exist_ok=True)
    given = given_bases(Path(args.source), args.ranked, args.top)
    wheels = wheel_names(args.draws, args.pooled, args.matched)
    units = [(wheel, path, store / f"{tag}_{wheel}.json") for wheel in wheels for tag, path in given.items() if not (store / f"{tag}_{wheel}.json").exists()]
    deadline = time.time() + args.minutes * 60 if args.minutes else None
    progress = report.Progress(report.job_name(), total=len(units), part="trips", unit="wheel")
    left = run_units(units, "trip", deadline, progress, args.workers)
    progress.finish()
    print_trips(store, given, wheels, left)


def given_bases(source: Path, ranked: str | None, top: int) -> dict[str, Path]:
    """
    Per tag the <tag>_in.json of envelope_turns path's store, all of them or the first `top` of the ranking.

    Raises:
        ValueError: A base of the ranking's top missing from the source.
    """
    found = {path.name.removesuffix("_in.json"): path for path in sorted(source.glob("*_in.json"))}
    if not top:
        return found

    rows = json.loads(Path(ranked).read_text())[:top]
    missing = [row["base"] for row in rows if et.tag(row["base"]) not in found]
    if missing:
        raise ValueError(f"bases of the ranking not in {source}: {missing}")
    return {et.tag(row["base"]): found[et.tag(row["base"])] for row in rows}


def wheel_names(draws: int, pooled: int, matched: int = 0) -> list[str]:
    """The drawn wheel, then the dealt, the matched and the pooled draws (the order the units run in)."""
    return [DRAWN] + [f"{kind}.{et.SEED + k}" for kind, n in ((DEALT, draws), (MATCHED, matched), (POOLED, pooled)) for k in range(n)]


def run_units(units: list[tuple[str, Path, Path]], command: str, deadline: float | None, progress: report.Progress, workers: int = WORKERS) -> int:
    """Every unit (wheel, given, out) a process of its own, `workers` at once, none started after the deadline; how many were not started."""

    def one(unit: tuple[str, Path, Path]) -> bool:
        wheel, given, out = unit
        if deadline is not None and time.time() > deadline:
            return False

        subprocess.run([sys.executable, __file__, command, "--wheel", wheel, "--given", str(given), "--out", str(out)], check=True, stdout=subprocess.DEVNULL)
        progress.advance(1, out.name)
        return True

    with ThreadPoolExecutor(max_workers=workers) as pool:
        started = list(pool.map(one, units))
    return started.count(False)


def install(wheel: str) -> None:
    """
    The wheel of the name for this process: drawn, dealt.<seed>, pooled.<seed> or matched.<seed> (box.wheel.dealt_items.install).

    Raises:
        ValueError: Another name.
    """
    kind, _, seed = wheel.partition(".")
    if kind == DEALT:
        dealt_items.install(int(seed))
    elif kind == POOLED:
        dealt_items.install(int(seed), et.POOLED_RINGS, pooled=True)
    elif kind == MATCHED:
        dealt_items.install(int(seed), matched=True)
    elif wheel != DRAWN:
        raise ValueError(f"a wheel is {DRAWN} or one of {KINDS} with .<seed>, not {wheel!r}")


def trip_unit(args: argparse.Namespace) -> None:
    """Command trip: one wheel, one base: every member's back, lost, letters lost, and the collisions of the base's book."""
    install(args.wheel)
    trial = rtp.Trial(rtp.DRAW_SEED, rtp.NULL_DRAWS)
    ((base, names),) = json.loads(Path(args.given).read_text()).items()
    bound = trial.bound(base)
    members = {}
    for name in names:
        _, rules, stretch = rtp.member_named(name)
        members[name] = dataclasses.astuple(letters_trip(trial, bound, rules, stretch))
    out = {"wheel": args.wheel, "base": base, "members": members, "book": book_collisions(trial, base)}
    Path(args.out).write_text(json.dumps(out))


@dataclasses.dataclass(frozen=True)
class Trip:
    """A member's round trip: back and lost as round_trip_prefix's, per letter k the share of its tokens given back (-1: not in the text)."""

    back: float
    lost: float
    letters: tuple[float, ...]


def letters_trip(trial: rtp.Trial, bound: wr.Bound, rules: wr.Rules, stretch: str) -> Trip:
    """round_trip_prefix.Trial.trip_fields with every letter counted: the policy of the best back, back over all letters."""
    best: Trip | None = None
    for policy in rtp.policies(rules):
        text, starts = trial.written(bound, rules, stretch, "trip", policy)
        if not text.lines:
            one = Trip(0.0, 1.0, (0.0,) * rtp.st.NP)
        else:
            world_ = trial.world_of(bound)
            book = rt.Book(world_, rt.written_sections(text.lines), rules.q_prefix)
            machine = wr.given_reader(world_.universe, bound, rtp.FAMILY, rules)
            _, words = wr.read_given(book.context, machine, [starts[label] for label in book.labels])
            one = counted_trip(words, text)
        if best is None or one.back > best.back:
            best = one
    return best


def counted_trip(words: list[tuple[int, ...] | None], text: bz.Text) -> Trip:
    """
    back as bench_sieve.letters_back (a slip, or a word read to another length, gives none of its letters), and per
    letter the share of its tokens given back.

    Raises:
        ValueError: Another number of words read than written.
    """
    plain = [word for line in text.plain for word in line]
    if len(words) != len(plain):
        raise ValueError(f"{len(words)} words read of a text of {len(plain)} words")

    good: collections.Counter = collections.Counter()
    total: collections.Counter = collections.Counter()
    for got, true in zip(words, plain):
        total.update(true)
        if got is not None and len(got) == len(true):
            good.update(b for a, b in zip(got, true) if a == b)
    back = sum(good.values()) / max(1, sum(total.values()))
    letters = tuple(round(good[k] / total[k], 3) if total[k] else -1.0 for k in range(rtp.st.NP))
    return Trip(round(back, 4), round(text.lost, 4), letters)


def book_collisions(trial: rtp.Trial, base: str) -> dict:
    """
    Per role of the base's book: the cells that cut nothing, the cells whose piece another letter has at the same T,
    the T at which all 17 letters differ, and the colliding pieces told by the whole items their cuts lie in
    (piece | items of each letter, sorted) with the number of T they collide at.
    """
    bound = trial.bound(base)
    pieces = trial.world_of(bound).universe.pieces
    book = bound.books[rtp.FAMILY]
    wholes = role_wholes(base)
    wheel_pieces = rtp.world().universe.pieces
    out = []
    for role in range(book.shape[2]):
        cells = book[:, :, role]
        groups: collections.Counter = collections.Counter()
        colliding = distinct = 0
        for T in range(cells.shape[0]):
            letters: dict[int, list[int]] = collections.defaultdict(list)
            for L in range(cells.shape[1]):
                if cells[T, L] >= 0:
                    letters[int(cells[T, L])].append(L)
            shared = {piece: ls for piece, ls in letters.items() if len(ls) > 1}
            colliding += sum(len(ls) for ls in shared.values())
            distinct += not shared and sum(map(len, letters.values())) == cells.shape[1]
            for piece, ls in shared.items():
                items = sorted({"+".join("".join(wheel_pieces[int(whole[T, L])]) if whole[T, L] >= 0 else "-" for whole in wholes[role]) for L in ls})
                groups[f"{''.join(pieces[piece])} | {' '.join(items)}"] += 1
        out.append({"empty": int((cells < 0).sum()), "colliding": colliding, "distinct": distinct, "groups": dict(groups)})
    return {"cells": int(book.shape[0] * book.shape[1]), "roles": out}


def role_wholes(base: str) -> list[list[np.ndarray]]:
    """Per role of a base of `two` the [68, 17] whole items its cuts lie in (wheel piece ids, -1 none): the prefix, then a, b by the rest."""
    _, rest, quarter, dial, hold, prefix, first, second = base.split("|")
    quarter = int(quarter[1:])
    dial, hold = rtp.marker_of(dial[1:]), rtp.marker_of(hold[1:])

    def whole(name: str) -> np.ndarray:
        if "/" in name:
            ring1, ring3, split = name.split("/")
            return rtp.prefix_cells(f"{as_whole(ring1)}/{as_whole(ring3)}/{split}", quarter, dial, hold, True)
        return rtp.role_cells(rtp.Cut.named(as_whole(name)), quarter, dial, hold, True)

    a, b = first[1:], second[1:]
    roles = [[whole(prefix[1:])]]
    if rest == rtp.ONE:
        return roles + [[whole(a)]]
    if rest == rtp.NEXT:
        return roles + [[whole(a)], [whole(b)]]
    if rest == rtp.PAIR_SECOND:
        return roles + [[whole(a)], [whole(a), whole(b)]]
    return roles + [[whole(a), whole(b)]]


def as_whole(name: str) -> str:
    ring, place, _, cut_ring = name.split(".")
    return f"{ring}.{place}.whole.{cut_ring}"


def print_trips(store: Path, given: dict[str, Path], wheels: list[str], left: int) -> None:
    """(A) per wheel over the members, the drawn wheel against every null, per base, and the colliding pieces."""
    found = {wheel: {tag: json.loads(path.read_text()) for tag in given if (path := store / f"{tag}_{wheel}.json").exists()} for wheel in wheels}
    complete = [wheel for wheel in wheels if len(found[wheel]) == len(given)]
    if left:
        print(f"(A) {left} units not started (the time given); the wheels below are those the store holds for every base")
    if DRAWN not in complete:
        print(f"(A) the drawn wheel not done for every base yet ({len(found[DRAWN])} of {len(given)})")
        return

    names = sorted(name for one in found[DRAWN].values() for name in one["members"])
    rest = collections.Counter(base.split("|")[1] for base in (one["base"] for one in found[DRAWN].values()))
    print(f"(A) {len(given)} bases ({', '.join(f'{k} {n}' for k, n in rest.items())}), {len(names)} members, the same on every wheel; {len(complete)} wheels complete")
    print(
        f"  wheel          back>={rtp.LEAST_BACK}  share   back median  p90    max   | letters per member under {LOST_BELOW} / {WEAK_BELOW} back, mean | colliding cells of the book, role 0 / last role (share)"
    )
    stats = {wheel: wheel_stats(found[wheel], names) for wheel in complete}
    for wheel in complete:
        print(f"  {wheel:14s} {stats[wheel].line()}")
    drawn = stats[DRAWN]
    for kind in KINDS:
        draws = [stats[wheel] for wheel in complete if wheel.startswith(kind)]
        if not draws:
            continue
        shares = np.array([one.share for one in draws])
        print(
            f"  drawn against {len(draws)} {kind} wheels: share {drawn.share:.4f} against mean {shares.mean():.4f} (range {shares.min():.4f} to {shares.max():.4f}), "
            f"ratio {drawn.share / max(shares.mean(), 1e-9):.2f}; {int((shares < drawn.share).sum())} of {len(draws)} draws below the drawn; "
            f"back median {drawn.median:.4f} against {np.mean([one.median for one in draws]):.4f}, p90 {drawn.p90:.4f} against {np.mean([one.p90 for one in draws]):.4f}, "
            f"letters under {LOST_BELOW} back a member {drawn.lost_mean:.2f} against {np.mean([one.lost_mean for one in draws]):.2f}, under {WEAK_BELOW} {drawn.weak_mean:.2f} against {np.mean([one.weak_mean for one in draws]):.2f}"
        )
    print_bases(found, complete)
    print_letters(found, complete, names)
    print_collisions(found, complete)


@dataclasses.dataclass(frozen=True)
class WheelStats:
    passed: int
    share: float
    median: float
    p90: float
    most: float
    lost_mean: float
    weak_mean: float
    colliding: tuple[float, float]

    def line(self) -> str:
        return (
            f"{self.passed:5d}  {self.share:.4f}  {self.median:.4f}     {self.p90:.4f} {self.most:.4f} | {self.lost_mean:5.2f} / {self.weak_mean:5.2f}"
            f"                         | {self.colliding[0]:.4f} / {self.colliding[1]:.4f}"
        )


def wheel_stats(found: dict[str, dict], names: list[str]) -> WheelStats:
    rows = {name: row for one in found.values() for name, row in one["members"].items()}
    back = np.array([rows[name][0] for name in names])
    lost = np.array([sum(0 <= share < LOST_BELOW for share in rows[name][2]) for name in names])
    weak = np.array([sum(0 <= share < WEAK_BELOW for share in rows[name][2]) for name in names])
    passed = int((back >= rtp.LEAST_BACK).sum())
    colliding = tuple(np.mean([one["book"]["roles"][role]["colliding"] / one["book"]["cells"] for one in found.values()]) for role in (0, -1))
    return WheelStats(passed, passed / len(names), float(np.median(back)), float(np.quantile(back, 0.9)), float(back.max()), float(lost.mean()), float(weak.mean()), colliding)


def print_bases(found: dict[str, dict[str, dict]], complete: list[str]) -> None:
    """Per base the members past LEAST_BACK on the drawn wheel against the dealt and the pooled draws."""
    print(f"  per base: members past back on the drawn wheel; per null of {KINDS} present: mean, most, draws at or above; base")
    above = collections.Counter()
    for tag, one in sorted(found[DRAWN].items(), key=lambda kv: -passed_of(kv[1])):
        drawn = passed_of(one)
        told = []
        for kind in KINDS:
            draws = np.array([passed_of(found[wheel][tag]) for wheel in complete if wheel.startswith(kind)])
            if len(draws):
                told.append(f"{draws.mean():5.1f} {draws.max():3d} {int((draws >= drawn).sum()):2d}")
                above[kind] += int(drawn > draws.max())
        print(f"    {drawn:3d} of {len(one['members']):3d}; {'; '.join(told)}  {one['base']}")
    print("  bases with more members past back on the drawn wheel than on every draw: " + ", ".join(f"{kind} {n} of {len(found[DRAWN])}" for kind, n in above.items()))


def passed_of(one: dict) -> int:
    return sum(row[0] >= rtp.LEAST_BACK for row in one["members"].values())


def print_letters(found: dict[str, dict[str, dict]], complete: list[str], names: list[str]) -> None:
    """Which letters (the sign of the row at their place, the same in every quarter) members lose, drawn against the mean of every null."""
    row = [atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms][: rtp.st.NP]
    counts = {}
    for wheel in complete:
        rows = {name: r for one in found[wheel].values() for name, r in one["members"].items()}
        counts[wheel] = [sum(0 <= rows[name][2][k] < LOST_BELOW for name in names) for k in range(rtp.st.NP)]
    nulls = {kind: [wheel for wheel in complete if wheel.startswith(kind)] for kind in KINDS}
    nulls = {kind: draws for kind, draws in nulls.items() if draws}
    print(
        f"  members losing each letter (back of the letter under {LOST_BELOW}; letter k: the sign at place k of the row), drawn / "
        + " / ".join(f"{kind} mean over {len(d)}" for kind, d in nulls.items())
        + ":"
    )
    print("    " + ", ".join(f"{k}:{row[k]} {counts[DRAWN][k]} / " + " / ".join(f"{np.mean([counts[w][k] for w in d]):.0f}" for d in nulls.values()) for k in range(rtp.st.NP)))


def print_collisions(found: dict[str, dict[str, dict]], complete: list[str]) -> None:
    """The colliding pieces, summed over the bases: on the drawn wheel against the mean of every null, the pieces against the dealt and the matched."""
    nulls = {kind: [wheel for wheel in complete if wheel.startswith(kind)] for kind in KINDS}
    nulls = {kind: draws for kind, draws in nulls.items() if draws}
    for role, told in ((0, "the prefix (role 0)"), (-1, "the last role (a+b under pair)")):
        for apart, which in ((True, "two different items (two cuts, one piece)"), (False, "one item (the line on two places of it, or in a gap by the nearer item)")):
            drawn = collisions_of(found[DRAWN], role, apart)
            means = "; ".join(f"{kind} mean {np.mean([sum(collisions_of(found[w], role, apart).values()) for w in d]):.1f}" for kind, d in nulls.items())
            print(f"  {told}, {which}: (base, T) groups of letters sharing a piece, drawn {sum(drawn.values())}; {means}")
            for kind in (DEALT, MATCHED):
                if kind not in nulls:
                    continue
                draws = [collisions_of(found[wheel], role, apart) for wheel in nulls[kind]]
                pieces = {group.split(" | ")[0] for one in [drawn, *draws] for group in one}
                by_piece = {piece: (piece_count(drawn, piece), np.mean([piece_count(one, piece) for one in draws])) for piece in pieces}
                print(
                    f"    pieces the {kind} wheels make collide more (piece: drawn, {kind} mean): "
                    + ", ".join(f"{p} {a} {b:.1f}" for p, (a, b) in sorted(by_piece.items(), key=lambda kv: kv[1][0] - kv[1][1])[:SHOWN])
                )
                print(f"    pieces the drawn wheel makes collide more than {kind}: " + ", ".join(f"{p} {a} {b:.1f}" for p, (a, b) in sorted(by_piece.items(), key=lambda kv: kv[1][1] - kv[1][0])[:10]))
                print(f"    the commonest groups on {nulls[kind][0]} (piece | the whole items of the cuts of each letter): " + "; ".join(f"{g} x{n}" for g, n in draws[0].most_common(12)))
            print("    the commonest groups on the drawn wheel: " + "; ".join(f"{g} x{n}" for g, n in drawn.most_common(12)))


def collisions_of(by_tag: dict[str, dict], role: int, apart: bool) -> collections.Counter:
    """The collision groups of a role summed over the bases: those whose letters lie in two items or more (apart), or in one."""
    out: collections.Counter = collections.Counter()
    for one in by_tag.values():
        out.update({group: n for group, n in one["book"]["roles"][role]["groups"].items() if (len(group.split(" | ")[1].split()) > 1) == apart})
    return out


def piece_count(groups: collections.Counter, piece: str) -> int:
    return sum(n for group, n in groups.items() if group.split(" | ")[0] == piece)


def ends(args: argparse.Namespace) -> None:
    """Command ends (module, Question B): every wheel a process (end), kept in the store."""
    store = Path(args.store)
    store.mkdir(parents=True, exist_ok=True)
    rankings = [json.loads(Path(path).read_text()) for path in args.ranked]
    bases = chosen_bases(rankings, args.top)
    given = store / "bases.json"
    given.write_text(json.dumps(bases))
    wheels = wheel_names(args.draws, 0, args.matched)
    units = [(wheel, given, store / f"ends_{wheel}.json") for wheel in wheels if not (store / f"ends_{wheel}.json").exists()]
    progress = report.Progress(report.job_name(), total=len(units), part="ends", unit="wheel")
    run_units(units, "end", None, progress, args.workers)
    progress.finish()
    found = {wheel: json.loads((store / f"ends_{wheel}.json").read_text()) for wheel in wheels}
    print_ends(bases, found, wheels, set(chosen_bases(rankings, 1)))


def chosen_bases(rankings: list[list[dict]], top: int) -> dict[str, str]:
    """Per ranking its first `top` bases and its first `top` with a and b cut under one mark; each with the q of its best envelope."""
    out = {}
    for rows in rankings:
        one_mark = [row for row in rows if row["base"].split("|")[6][1:].rsplit(".", 2)[0] == row["base"].split("|")[7][1:].rsplit(".", 2)[0]]
        for row in rows[:top] + one_mark[:top]:
            out[row["base"]] = max(row["by_q"], key=row["by_q"].get)
    return out


def end_unit(args: argparse.Namespace) -> None:
    """Command end: one wheel: per base the words of the endings with their decompositions and ends."""
    install(args.wheel)
    trial = rtp.Trial(rtp.DRAW_SEED, rtp.NULL_DRAWS)
    prefixes = {rtp.q_label(prefix, False): prefix for prefix in rtp.ENVELOPE_PREFIXES}
    out = {}
    for base, q in json.loads(Path(args.given).read_text()).items():
        bound = trial.bound(base)
        world_ = trial.world_of(bound)
        book = trial.book(rt.BATTERY_TEXT, rt.STRETCHES[0], prefixes[q], world_)
        out[base] = {"words": ended_words(book, bound, world_), "b_by_T": b_by_turn(base)}
    Path(args.out).write_text(json.dumps(out))


def ended_words(book: rt.Book, bound: wr.Bound, world_: bz.World) -> list[dict]:
    """
    Every word of the book ending in one of ENDINGS: its form, the number of ways and of decompositions, and per way
    its pieces and the cells (T, letter) the end is written at, with the cuts there (module, Measure B).
    """
    cells = bound.books[rtp.FAMILY]
    roles = cells.shape[2]
    where = [collections.defaultdict(list) for _ in range(roles)]
    for T, L, role in zip(*np.nonzero(cells >= 0)):
        where[role][int(cells[T, L, role])].append((int(T), int(L)))
    pieces = world_.universe.pieces
    out = []
    for spanned in et.word_spans(book, world_):
        if not spanned.form.endswith(ENDINGS):
            continue
        ways = walked_ways(spanned.spans, spanned.end, roles, where)
        out.append(
            {
                "form": spanned.form,
                "ways": [
                    {
                        "pieces": ["".join(pieces[piece]) for piece, _ in way],
                        "roles": [role for _, role in way],
                        "end": where[way[-1][1]][way[-1][0]],
                        "cells": sum(len(where[role][piece]) for piece, role in way),
                    }
                    for way in ways
                ],
            }
        )
    return out


def walked_ways(spans: dict[int, list[tuple[int, int]]], end: int, roles: int, where: list[dict]) -> list[list[tuple[int, int]]]:
    """The ways through a word's spans whose every piece the book writes in its role (role 0, then 1, ... the last kept), MAX_WAYS at most."""
    out: list[list[tuple[int, int]]] = []
    stack: list[tuple[int, int, list[tuple[int, int]]]] = [(0, 0, [])]
    while stack and len(out) < MAX_WAYS:
        node, role, done = stack.pop()
        if node == end:
            out.append(done)
            continue
        for b, piece in spans.get(node, ()):
            if where[role].get(piece):
                stack.append((b, min(role + 1, roles - 1), done + [(piece, role)]))
    return out


def b_by_turn(base: str) -> dict:
    """The base's cut a and b of the last role per cell, and the whole items they lie in, as texts [68][17]; the places of the dial and the hold as drawn."""
    parts = base.split("|")
    quarter = int(parts[2][1:])
    dial, hold = rtp.marker_of(parts[3][1:]), rtp.marker_of(parts[4][1:])
    pieces = rtp.world().universe.pieces

    def texts(name: str) -> list[list[str]]:
        table = rtp.role_cells(rtp.Cut.named(name), quarter, dial, hold, True)
        return [["".join(pieces[int(p)]) if p >= 0 else "-" for p in row] for row in table]

    a, b = parts[6][1:], parts[7][1:]
    alone = rtp.alone_cells(parts[1], rtp.role_cells(rtp.Cut.named(a), quarter, dial, hold, True), rtp.Cut.named(b), quarter, dial, hold)
    b_texts = [["-" if alone[T, L] else one for L, one in enumerate(row)] for T, row in enumerate(texts(b))]
    angles = dialing.place_angles()
    drawn = {marker.describe(): int(np.argmin(np.abs((angles - marker.angle + 180) % 360 - 180))) for marker in (dial, hold)}
    return {"a": texts(a), "b": b_texts, "a_whole": texts(as_whole(a)), "b_whole": texts(as_whole(b)), "drawn_places": drawn, "quarter": quarter}


def print_ends(bases: dict[str, str], found: dict[str, dict], wheels: list[str], listed: set[str]) -> None:
    """(B) per base: the cover by T per ending against the dealt wheels; for the listed bases the -dy words and their ends, and b by T."""
    nulls = {kind: [wheel for wheel in wheels if wheel.split(".")[0] == kind] for kind in KINDS}
    for base, q in bases.items():
        drawn = found[DRAWN][base]
        b = drawn["b_by_T"]
        print(f"\n(B) {base} (q {q}); the marks as drawn lie on places {b['drawn_places']} of the row")
        if base in listed:
            print_listed(drawn, b)
        print("  the cover: the fewest T at which the end of every word of the ending is written (greedy by tokens); drawn, then the mean of every null:")
        for ending in ENDINGS:
            mine = cover(drawn["words"], ending, b)
            if not mine.tokens:
                print(f"    -{ending}: no word")
                continue
            print(f"    -{ending}: {mine.line()}")
            for kind, draws in nulls.items():
                others = [cover(found[wheel][base]["words"], ending, found[wheel][base]["b_by_T"]) for wheel in draws]
                if others:
                    print(
                        f"      {kind} over {len(others)}: written {np.mean([o.written for o in others]):.1f} of {mine.tokens} tokens (draws at or above the drawn {sum(o.written >= mine.written for o in others)}), "
                        f"T needed {np.mean([len(o.chosen) for o in others]):.1f}, the first 3 T cover {np.mean([o.share(3) for o in others]):.3f}, the first T {np.mean([o.share(1) for o in others]):.3f}"
                    )


def print_listed(drawn: dict, b: dict) -> None:
    """The -eedy, -edy, -dy words of the base, a form once: tokens, ways, and per way the pieces and the ends' T (delta, a+b, items)."""
    row = [atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms]
    short = [(T, sorted({(one, whole) for one, whole in zip(b["b"][T], b["b_whole"][T]) if 0 < len(one) <= 2 and one != "-"})) for T in range(wr.FAMILY)]
    print(
        "  b by T where it is one or two signs (T: the row's sign there, b of the whole item): "
        + ", ".join(f"T{T} {row[T]}: " + " ".join(f"{one} of {whole}" for one, whole in found) for T, found in short if found)
    )
    forms = collections.Counter(word["form"] for word in drawn["words"] if word["form"].endswith(LISTED_ENDS))
    print(f"  words ending -eedy / -edy / -dy: {sum(forms.values())} tokens, {len(forms)} forms")
    seen = set()
    for word in drawn["words"]:
        if word["form"] not in forms or word["form"] in seen:
            continue
        seen.add(word["form"])
        if not word["ways"]:
            print(f"    {word['form']} x{forms[word['form']]}: not written")
            continue
        shown = []
        for way in word["ways"][:TOP_ENDS]:
            ends_ = collections.defaultdict(set)
            for T, L in way["end"]:
                delta = (L + rtp.st.QUARTER * (b["quarter"] - 1) - T) % wr.FAMILY
                ends_[T].add(f"d{delta}:{b['a'][T][L]}+{b['b'][T][L]} ({b['a_whole'][T][L]} / {b['b_whole'][T][L]})")
            told = ", ".join(f"T{T} {' '.join(sorted(v))}" for T, v in sorted(ends_.items())[:SHOWN_T]) + (f", ... {len(ends_) - SHOWN_T} more T" if len(ends_) > SHOWN_T else "")
            shown.append(f"{' + '.join(way['pieces'])}: end at {len(ends_)} T: {told}")
        print(
            f"    {word['form']} x{forms[word['form']]}, {len(word['ways'])} ways: " + " | ".join(shown) + (f" | ... {len(word['ways']) - TOP_ENDS} more ways" if len(word["ways"]) > TOP_ENDS else "")
        )


@dataclasses.dataclass
class Cover:
    """The greedy cover of an ending: its tokens, those written, the T chosen with the tokens each adds and the cuts a+b of their ends there."""

    tokens: int
    written: int
    chosen: list[tuple[int, int, collections.Counter]]

    def share(self, k: int) -> float:
        return sum(n for _, n, _ in self.chosen[:k]) / max(1, self.tokens)

    def line(self) -> str:
        told = ", ".join(f"T{T} +{n} ({' '.join(f'{split} {m}' for split, m in splits.most_common(3))})" for T, n, splits in self.chosen[:SHOWN_T])
        return f"{self.tokens} tokens, {self.written} written ({self.written / self.tokens:.3f}); T needed {len(self.chosen)}; the first 3 T cover {self.share(3):.3f}; {told}"


def cover(words: list[dict], ending: str, b: dict) -> Cover:
    """
    The greedy cover of an ending's words (ending_of: -edy without -eedy, -dy without -edy) by the T their ends are
    written at; per T chosen the cuts a+b (b `-`: a alone) of the ends of the words it covers, a word once.
    """
    mine = [word for word in words if ending_of(word["form"]) == ending]
    ends_ = [collections.defaultdict(set) for _ in mine]
    for found, word in zip(ends_, mine):
        for way in word["ways"]:
            for T, L in way["end"]:
                found[T].add(f"{b['a'][T][L]}+{b['b'][T][L]}")
    left = [found for found in ends_ if found]
    chosen = []
    while left:
        counts = collections.Counter(T for found in left for T in found)
        T, n = min(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        chosen.append((T, n, collections.Counter(split for found in left if T in found for split in found[T])))
        left = [found for found in left if T not in found]
    return Cover(len(mine), sum(bool(found) for found in ends_), chosen)


def ending_of(form: str) -> str | None:
    """The first of ENDINGS the form ends in, the longer first (-eedy before -edy before -dy)."""
    return next((ending for ending in ENDINGS if form.endswith(ending)), None)


def widths(args: argparse.Namespace) -> None:
    """Command widths: per wheel (a process each, width) the width of every sign of rings 1, 3, 4 in signs of the row."""
    store = Path(args.store)
    store.mkdir(parents=True, exist_ok=True)
    wheels = wheel_names(args.draws, args.draws, args.draws)
    units = [(wheel, store, store / f"widths_{wheel}.json") for wheel in wheels if not (store / f"widths_{wheel}.json").exists()]
    progress = report.Progress(report.job_name(), total=len(units), part="widths", unit="wheel")
    run_units(units, "width", None, progress, 1)
    progress.finish()
    print(f"the width of a sign of an item in signs of the row (the arc of a sign / the mean arc of a sign of ring 2); wide over {WIDE}, narrow under {NARROW}")
    print("  wheel           ring: median, p10 - p90, wide, narrow (shares of the signs)")
    for kind in (DRAWN, *KINDS):
        found = [json.loads((store / f"widths_{wheel}.json").read_text()) for wheel in wheels if wheel.split(".")[0] == kind]
        told = []
        for ring in WIDTH_RINGS:
            values = np.concatenate([np.array(one["widths"][str(ring)]) for one in found])
            told.append(f"{ring}: {np.median(values):.2f}, {np.quantile(values, 0.1):.2f} - {np.quantile(values, 0.9):.2f}, {(values > WIDE).mean():.3f}, {(values < NARROW).mean():.3f}")
        print(f"  {kind:8s} x{len(found):2d}  " + "; ".join(told))
    first = json.loads((store / f"widths_{DEALT}.{et.SEED}.json").read_text())
    print(f"  the widest signs on {DEALT}.{et.SEED} (ring, item, width): " + ", ".join(f"r{ring} {text} {w:.1f}" for ring, text, w in first["widest"]))


def width_unit(args: argparse.Namespace) -> None:
    """Command width: one wheel: the widths of the signs of rings 1, 3, 4 and its widest signs."""
    install(args.wheel)
    row = cut.ring_atoms(dialing.ROW, cut.SIGN)
    unit = np.mean([(atom.end - atom.start) % 360 for atoms in row for atom in atoms])
    out: dict[str, list] = {}
    widest = []
    for ring in WIDTH_RINGS:
        for item in cut.items(ring):
            for atom in cut.atoms_of(item, cut.SIGN):
                w = ((atom.end - atom.start) % 360) / unit
                out.setdefault(str(ring), []).append(round(w, 3))
                widest.append((ring, item.text, round(w, 2)))
    Path(args.out).write_text(json.dumps({"widths": out, "widest": sorted(widest, key=lambda one: -one[2])[:SHOWN]}))


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
