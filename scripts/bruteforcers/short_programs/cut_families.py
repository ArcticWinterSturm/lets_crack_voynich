"""
Fixed cuts as families (RemoteFox 3 Nov 2026: "souhlasím že bysme měli používat pevný řez, akorát nevím který", "nevím jak
vezmeš v textu věci jako oil když nemůžeš udělat divné řezy", "v textu pak kolem toho budou okainy ... kde to zase používá
skoro celá slova"). A fixed cut: inside a program the item under the thread is always cut by the same rule (steps.
FIXED_CUTS); every rule is a family of its own, none is chosen here. Free cuts (any span through the thread, any span) stand
beside them as the reference that reads anything.

Question  For every rule: how many words of f58r can the programs that copy with it write, under some setting; in how many
          ways (pieces); do oil, okain, qokain, qokaiin, daiin, chol, shol go, and does one program under one setting write
          oil together with okain or qokain? The same for cuts driven by a state (the first piece of a word by one rule,
          the rest by another; two rules taking turns letter by letter).
Text      his reading of f58r (box.sources, unsure "defined"), words as chains of the wheel's units (sh and ch signs of
          the wheel, vm2.lattices profile wheel), every spelling he wrote; the test words spelled the same way.
Measure   a word is writable when some program (1 to 3 steps, rule P-A, gap rule `letter`) under some setting in one
          quarter (`fixed quarter`) has pieces that spell it; `quarter per letter` lets every letter take any quarter (the
          bound of every walk and of `any`). Ways: the decompositions of the word into the pieces of one such (program,
          setting, quarter); `unique` = some writing (program, setting, quarter) has exactly one, `only one` = all have
          one. `all pieces`: the decompositions into every piece the rule can write anywhere (the wheel's freedom).
Null      none: a count of what a rule can write, no claim about a cipher.
Control   whole items over all pieces must give README's 61.4 % of the tokens (Řezy, kontrolní číslo).
Merges    the words' spellings and the readings of their units (the envelope) are one word.

Neighbours: words of f58r next to each other (reading order, across lines inside a paragraph) that differ only in the
number of e or i (the same word with every e and i taken out), the material of the e/i step (FAKTA I219, I220, I224).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/cut_families.py coverage > results/2026-11-03_short_programs_cuts/coverage_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/cut_families.py neighbours > results/2026-11-03_short_programs_cuts/ei_neighbours.tsv
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import resource
import itertools
import multiprocessing
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import sources
from vm2 import lattices
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac

CUT_FILE = "short_programs_w1cut.json"
COST_FILTER = 10
COST_SCORE = 1
COST_SEED = 5
PRACTICAL_RULES = ("unit", "afterx", "last2")
PRACTICAL_DRAWS = (("favourable", (1, 2)), ("valid", (11, 12)))
TEST_WORDS = ("oil", "okain", "qokain", "qokaiin", "daiin", "chol", "shol")
PAIRS_WITH_OIL = ("okain", "qokain", "qokaiin")
WHOLE = ("item", "sign", "run")
REFERENCE = ("thread", "free")
MAIN = ("item", "sign") + st.BY_THREAD
CAP = 1 << 20
CHUNK = 20000
NEIGHBOUR_REACH = 3


def main() -> None:
    args = parse_args()
    rules = args.rules.split(",") if args.rules else None
    if args.command == "neighbours":
        neighbours()
    elif args.command == "list":
        write_list(rules)
    elif args.command == "cost":
        cost(args.workers)
    elif args.command == "practical":
        practical_cuts(rules or list(PRACTICAL_RULES), args.workers, args.results)
    else:
        coverage(rules, args.state)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("coverage", "neighbours", "list", "cost", "practical"))
    p.add_argument("--rules", default="", help="only these rules, comma separated (a probe)")
    p.add_argument("--state", action="store_true", help="also the cuts driven by a state (MAIN x MAIN)")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument(
        "--results", default="practical_cuts_rows.jsonl", help="practical: one line per plant, a rerun goes on"
    )
    return p.parse_args()


def practical_cuts(rules: list[str], workers: int, results: str) -> None:
    """
    practical.py on plants written with a fixed cut: the gate program copying by the rule, favourable and valid draws, no
    slips; the cracker reads the space of fixed quarters through the same rule (the rule's family: every program of the
    list copying by it) and does not know the program, the key or the settings.
    """
    from bruteforcers.short_programs import practical as pr

    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    print(pr.THRESHOLD, flush=True)
    print(
        "prediction: as practical.py's fixed cuts (before, after: 3/3 readable at place 1 on favourable draws); valid draws as the whole items', some fail on collisions",
        flush=True,
    )
    cases = [
        pr.Case(f"cut {rule} {draw[:3]}", draw, pr.FIXED_PLANT, seed, False, rule, rule)
        for rule in rules
        for draw, seeds in PRACTICAL_DRAWS
        for seed in seeds
    ]
    done = pr.load_done(results)
    todo = [c for c in cases if pr.case_name(c) not in done]
    rows = [r for r in done.values() if r["name"] in {pr.case_name(c) for c in cases}]
    print(f"plants: {len(cases)}, to do {len(todo)}", flush=True)
    with multiprocessing.Pool(workers, pr.init_worker, maxtasksperchild=4) as pool, open(results, "a") as out:
        for row in pool.imap_unordered(pr.run_case, todo):
            rows.append(row)
            out.write(json.dumps(row) + "\n")
            out.flush()
            pr.print_case(row)
    pr.print_summary(rows)


def write_list(only: list[str] | None) -> None:
    """
    The programs with a fixed cut as their output, the gap rule `letter`, books distinct from each other and from the
    whole-item list (short_programs_w1.json): scripts/short_programs_w1cut.json, per rule; the bases of the walks.
    """
    wheel = st.Wheel(fixed_cuts=True)
    composer = st.Composer(wheel)
    seen = {st.fingerprint(composer.codebook(lamac.program_named(p["name"]))) for p in lamac.wave_programs()}
    turned = {
        lamac.rotations_fingerprint(composer.codebook(lamac.program_named(f"any+{base}")))
        for base in lamac.wave_bases()
    }
    rules = only or list(st.FIXED_CUTS)
    programs: list[dict] = []
    bases: list[str] = []
    counts = {rule: {"no setting": 0, "identity": 0, "same": 0} for rule in rules}
    started = time.perf_counter()
    for k, steps in enumerate(chains()):
        positions = {inp: composer.position(inp, steps) for inp in st.INPUTS}
        for inp, rule in itertools.product(st.INPUTS, rules):
            program = st.Program(inp, steps, rule)
            book = composer.cut_book_at(positions[inp], st.Program(inp, steps, "item"), rule)
            if not (book >= 0).any():
                counts[rule]["no setting"] += 1
                continue
            if st.identity(wheel, book):
                counts[rule]["identity"] += 1
                continue
            print_of = st.fingerprint(book)
            if print_of in seen:
                counts[rule]["same"] += 1
                continue
            seen.add(print_of)
            programs.append(
                {
                    "name": program.name,
                    "rule": rule,
                    "cost": program.cost,
                    "choices": program.choices,
                    "settings": int((book >= 0).any((1, 2)).sum()),
                    "strict_settings": int((book >= 0).any(2).all(1).sum()),
                    "same_sign": st.finds_the_same_sign(steps),
                }
            )
            if inp == "any":
                rotated = lamac.rotations_fingerprint(book)
                if rotated not in turned:
                    turned.add(rotated)
                    bases.append("+".join(steps + (rule,)))
        if k % 500 == 0:
            print(
                f"# chains {k} {time.perf_counter() - started:.0f} s, programs {len(programs)}",
                file=sys.stderr,
                flush=True,
            )
    data = {
        "gap": "letter",
        "angle_rings": st.angle_rings.fingerprint(),
        "counts": counts,
        "programs": programs,
        "bases": bases,
    }
    path = Path(__file__).resolve().parents[2] / CUT_FILE
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(
        f"{path.name}: {len(programs)} programs, {len(bases)} bases of the walks; walks to period {st.MAX_PERIOD}: {len(st.walks())}"
    )
    print("rule | fixed quarter | any | bases | no setting, identity, same as another book")
    for rule in rules:
        mine = [p for p in programs if p["rule"] == rule]
        fixed = sum(p["choices"] == 1 for p in mine)
        mine_bases = sum(b.endswith(f"+{rule}") for b in bases)
        print(f"{rule:11s} | {fixed:6d} | {len(mine) - fixed:6d} | {mine_bases:5d} | {counts[rule]}", flush=True)


def cut_wave(rule: str | None = None) -> dict:
    data = json.loads(job.bundle_file(CUT_FILE).read_text())
    if rule is not None:
        data["programs"] = [p for p in data["programs"] if p["rule"] == rule]
        data["bases"] = [b for b in data["bases"] if b.endswith(f"+{rule}")]
    return data


def cost(workers: int) -> None:
    """
    Core-hours per family of fixed cuts on one x86 core, as wave_cost.py: per rule the fixed quarter and `any`, and over
    all rules the walks by family (bases x walks); a sample of COST_FILTER cheap stages per family, COST_SCORE full records
    per family, the full record's time pooled over the families of one kind (a fixed cut's book is an ordinary book).
    """
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    rng = random.Random(COST_SEED)
    data = cut_wave()
    families = []
    for rule in st.FIXED_CUTS:
        mine = [p["name"] for p in data["programs"] if p["rule"] == rule]
        rng.shuffle(mine)
        families.append((f"{rule} fixed quarter + any", len(mine), mine[:COST_FILTER]))
    by_family: dict[str, list[st.Walk]] = {}
    for walk in st.walks():
        by_family.setdefault(walk.family, []).append(walk)
    for name, walks in by_family.items():
        names = [lamac.walk_program(rng.choice(walks).name, rng.choice(data["bases"])).name for _ in range(COST_FILTER)]
        families.append((f"walks: {name}", len(data["bases"]) * len(walks), names))
    measured = []
    with multiprocessing.Pool(workers, cost_worker) as pool:
        for name, count, names in families:
            cheap = pool.map(cheap_of, names)
            live = [c[0] for c in cheap if c[2] is None]
            scored = pool.map(score_of, live[:COST_SCORE])
            measured.append((name, count, cheap, live, scored))
            print(f"# {name}: cheap {len(cheap)}, live {len(live)}, full {[round(s[0]) for s in scored]}", flush=True)
    pooled = {}
    for kind in ("walks", "fixed"):
        times = [
            s[0] for name, _, _, _, scored in measured for s in scored if name.startswith("walks") == (kind == "walks")
        ]
        pooled[kind] = sum(times) / max(1, len(times))
    print(
        f"full record pooled over the families: fixed quarter + any {pooled['fixed']:.0f} s, walks {pooled['walks']:.0f} s",
        flush=True,
    )
    total = 0.0
    for name, count, cheap, live, scored in measured:
        share = len(live) / max(1, len(cheap))
        seconds = sum(c[1] for c in cheap) / max(1, len(cheap))
        mean = pooled["walks" if name.startswith("walks") else "fixed"]
        memory = max((s[1] for s in scored), default=0)
        hours = count * (seconds + share * mean) / 3600
        total += hours
        print(
            f"{name:46s} programs {count:8d} | cheap {seconds:5.2f} s, passes {share:.2f} | full {mean:6.0f} s pooled, peak {memory} MB | {hours:9.1f} core-hours",
            flush=True,
        )
    print(f"everything above: {total:.0f} core-hours", flush=True)


_COST: dict = {}


def cost_worker() -> None:
    _COST["ctx"] = sc.Context.of(
        rd.manuscript_sections(), wheel=st.Wheel(fixed_cuts=True), lines=rd.manuscript_lines(), all_cuts=True
    )


def cheap_of(name: str) -> tuple[str, float, str | None]:
    ctx = _COST["ctx"]
    program = lamac.program_named(name)
    started = time.perf_counter()
    book = ctx.book(program)
    if not (book >= 0).any():
        return name, time.perf_counter() - started, "no setting"
    shape = sc.output_shape(sc.flat_reading(ctx, book, program, ctx.reader(program)))
    return name, time.perf_counter() - started, sc.why_dropped(shape)


def score_of(name: str) -> tuple[float, int]:
    started = time.perf_counter()
    sc.score_program(_COST["ctx"], lamac.program_named(name))
    return time.perf_counter() - started, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


def chains() -> list[tuple[str, ...]]:
    """Every chain of 1 to 3 steps the list has (bench2 only last, rule P-A)."""
    out = []
    for n in range(1, st.MAX_STEPS + 1):
        for steps in itertools.product(st.STEPS, repeat=n):
            if "bench2" in steps[:-1] or not st.goes_through_another_ring(steps):
                continue
            out.append(steps)
    return out


@dataclass
class Rows:
    """Distinct piece sets of one rule over every (program, setting, quarter) alive: fixed quarter, and per letter."""

    fixed: set[tuple[int, ...]]
    loose: set[tuple[int, ...]]


def book_of(composer: st.Composer, pos: st.Position, steps: tuple[str, ...], rule: str) -> np.ndarray:
    """[settings, 17, 4, cuts] of the rule over the input `any` (the four quarters), the gap rule `letter` per quarter."""
    wheel = composer.wheel
    if rule in WHOLE:
        book = st.finish(wheel, pos, rule).reshape(len(wheel.settings), st.NP, st.QUARTERS, 1)
    else:
        flat = composer.cut_book_at(pos, st.Program("any", steps, "item"), rule, "letter")
        book = flat.reshape(len(wheel.settings), st.NP, st.QUARTERS, -1)
    alive = (book >= 0).any(3).sum(1) >= st.MIN_LETTERS
    return np.where(alive[:, None, :, None], book, -1)


def rows_of(book: np.ndarray) -> tuple[list[tuple[int, ...]], list[tuple[int, ...]]]:
    """The distinct piece sets of a book: per (setting, quarter), and per setting over the four quarters."""
    fixed = np.sort(book.transpose(0, 2, 1, 3).reshape(book.shape[0] * st.QUARTERS, -1), axis=1)
    loose = np.sort(book.reshape(book.shape[0], -1), axis=1)
    out = []
    for table in (fixed, loose):
        table = table[(table >= 0).any(1)]
        out.append([tuple(x for x in row.tolist() if x >= 0) for row in np.unique(table, axis=0)])
    return out[0], out[1]


def collect(composer: st.Composer, rules: list[str]) -> dict[str, Rows]:
    found = {rule: Rows(set(), set()) for rule in rules}
    all_chains = chains()
    started = time.perf_counter()
    for k, steps in enumerate(all_chains):
        pos = composer.position("any", steps)
        for rule in rules:
            fixed, loose = rows_of(book_of(composer, pos, steps, rule))
            found[rule].fixed.update(fixed)
            found[rule].loose.update(loose)
        if k % 500 == 0:
            print(f"# chains {k}/{len(all_chains)} {time.perf_counter() - started:.0f} s", file=sys.stderr, flush=True)
    return found


class Words:
    """Word types as graphs over the universe's pieces (reading.Coverage), counted in ways per piece set."""

    def __init__(self, universe: rd.Universe, page: rd.Page) -> None:
        cov = rd.Coverage(universe, page)
        self.size = cov.size
        self.types = cov.types
        self.word_type = cov.word_type

    def ways(self, has: np.ndarray, first: np.ndarray | None = None) -> np.ndarray:
        """[rows, types]: decompositions of every type into the rows' pieces; first: the first piece from another set."""
        out = np.zeros((has.shape[0], len(self.types)), dtype=np.int64)
        for ty, (end, spans) in enumerate(self.types):
            count = np.zeros((has.shape[0], end + 1), dtype=np.int64)
            count[:, 0] = 1
            for a, b, piece in spans:
                pieces = first if a == 0 and first is not None else has
                count[:, b] = np.minimum(count[:, b] + count[:, a] * pieces[:, piece], CAP)
            out[:, ty] = count[:, end]
        return out

    def alternating(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """[rows, types]: decompositions whose pieces take turns between the sets a and b, starting with either."""
        out = np.zeros((a.shape[0], len(self.types)), dtype=np.int64)
        for ty, (end, spans) in enumerate(self.types):
            next_a = np.zeros((a.shape[0], end + 1), dtype=np.int64)
            next_b = np.zeros((a.shape[0], end + 1), dtype=np.int64)
            next_a[:, 0] = next_b[:, 0] = 1
            for x, y, piece in spans:
                next_b[:, y] = np.minimum(next_b[:, y] + next_a[:, x] * a[:, piece], CAP)
                next_a[:, y] = np.minimum(next_a[:, y] + next_b[:, x] * b[:, piece], CAP)
            out[:, ty] = np.minimum(next_a[:, end] + next_b[:, end], CAP)
        return out


def matrix(rows: list[tuple[int, ...]], size: int) -> np.ndarray:
    has = np.zeros((len(rows), size), dtype=np.int64)
    for k, row in enumerate(rows):
        has[k, list(row)] = 1
    return has


@dataclass
class Tally:
    """Per type: written by some row, the fewest and most ways over the rows that write it; rows writing it."""

    written: np.ndarray
    fewest: np.ndarray
    most: np.ndarray

    @classmethod
    def empty(cls, types: int) -> Tally:
        return cls(np.zeros(types, bool), np.full(types, CAP, np.int64), np.zeros(types, np.int64))

    def add(self, ways: np.ndarray) -> None:
        self.written |= (ways > 0).any(0)
        self.fewest = np.minimum(self.fewest, np.where(ways > 0, ways, CAP).min(0))
        self.most = np.maximum(self.most, ways.max(0))


def tally_of(words: Words, rows: list[tuple[int, ...]], how) -> Tally:
    out = Tally.empty(len(words.types))
    for at in range(0, len(rows), CHUNK):
        out.add(how(rows[at : at + CHUNK]))
    return out


def shares(words: Words, tally: Tally) -> dict[str, float]:
    """Over the page's tokens: writable, unique (some writing row one way), only one (every writing row one way)."""
    t = words.word_type
    return {
        "writable": float(tally.written[t].mean()),
        "unique": float((tally.written & (tally.fewest == 1))[t].mean()),
        "only_one": float((tally.written & (tally.most == 1))[t].mean()),
    }


def all_pieces(words: Words, rows: set[tuple[int, ...]]) -> dict[str, float]:
    """Decompositions into every piece the rule writes anywhere: tokens writable, one way, the median of ways."""
    union = np.zeros((1, words.size), dtype=np.int64)
    for row in rows:
        union[0, list(row)] = 1
    ways = words.ways(union)[0][words.word_type]
    written = ways[ways > 0]
    return {
        "writable": float((ways > 0).mean()),
        "one_way": float((ways == 1).mean()),
        "median": float(np.median(written)) if len(written) else 0.0,
    }


def together(test: Words, rows: list[tuple[int, ...]], first: np.ndarray | None = None) -> dict[str, bool]:
    """Per test word whether some row writes it, and whether one row writes oil together with each of PAIRS_WITH_OIL."""
    written = np.zeros(len(TEST_WORDS), bool)
    pairs = {w: False for w in PAIRS_WITH_OIL}
    for at in range(0, len(rows), CHUNK):
        has = matrix(rows[at : at + CHUNK], test.size)
        ways = test.ways(has, first) > 0
        by_word = ways[:, test.word_type]
        written |= by_word.any(0)
        oil = TEST_WORDS.index("oil")
        for w in PAIRS_WITH_OIL:
            pairs[w] |= bool((by_word[:, oil] & by_word[:, TEST_WORDS.index(w)]).any())
    return {w: bool(x) for w, x in zip(TEST_WORDS, written)} | {f"oil+{w}": pairs[w] for w in PAIRS_WITH_OIL}


def coverage(only: list[str] | None, state: bool) -> None:
    text = sources.page(rd.PAGE)
    print(sources.banner(text), flush=True)
    wheel = st.Wheel(fixed_cuts=True)
    wheel.add_cuts(REFERENCE)
    universe = rd.Universe.of(wheel)
    composer = st.Composer(wheel)
    page = rd.page_of(universe, rd.manuscript_sections(), lines=rd.manuscript_lines())
    words = Words(universe, page)
    test_sections = [[lattices.chains_of_spellings((w,), bench_units=True) for w in TEST_WORDS]]
    test = Words(universe, rd.page_of(universe, test_sections))
    rules = only or list(WHOLE + st.FIXED_CUTS + REFERENCE)
    if state:
        rules = list(dict.fromkeys(rules + list(MAIN)))
    print(
        f"universe {len(universe.pieces)} pieces; tokens {len(words.word_type)}, types {len(words.types)}; chains {len(chains())}",
        flush=True,
    )
    found = collect(composer, rules)

    print(
        "\nrule | words in Czech | rows fixed / per letter | fixed quarter: writable, unique, only one | quarter per letter: writable, unique, only one | all pieces: writable, one way, median ways | test words (+ written, - not) | one row writes oil with"
    )
    for rule in rules:
        rows = found[rule]
        fixed_rows, loose_rows = sorted(rows.fixed), sorted(rows.loose)
        fixed = shares(words, tally_of(words, fixed_rows, lambda r: words.ways(matrix(r, words.size))))
        loose = shares(words, tally_of(words, loose_rows, lambda r: words.ways(matrix(r, words.size))))
        wheelwide = all_pieces(words, rows.fixed)
        tests = together(test, fixed_rows)
        marks = " ".join(("+" if tests[w] else "-") + w for w in TEST_WORDS)
        pairs = " ".join(w for w in PAIRS_WITH_OIL if tests[f"oil+{w}"]) or "none"
        print(
            f"{rule:11s} | {st.CUT_WORDS.get(rule, rule)} | {len(fixed_rows)} / {len(loose_rows)} | "
            f"{fixed['writable']:.3f} {fixed['unique']:.3f} {fixed['only_one']:.3f} | "
            f"{loose['writable']:.3f} {loose['unique']:.3f} {loose['only_one']:.3f} | "
            f"{wheelwide['writable']:.3f} {wheelwide['one_way']:.3f} {wheelwide['median']:.0f} | {marks} | {pairs}",
            flush=True,
        )
    if state:
        state_driven(composer, words, test)


def state_driven(composer: st.Composer, words: Words, test: Words) -> None:
    """
    Cuts driven by a state, fixed quarter: `start A, then B` (the first piece of every word by A, the rest by B; a reset
    at the word) and `A/B by letter` (the rules take turns letter by letter, any start: the bound of a free phase).
    """
    print(
        "\nstate | A | B | fixed quarter: writable, unique, only one | test words | one row writes oil with", flush=True
    )
    for kind, pairs in (
        ("start", [(a, b) for a in MAIN for b in MAIN if a != b]),
        ("turns", list(itertools.combinations(MAIN, 2))),
    ):
        for a, b in pairs:
            rows = paired_rows(composer, a, b)
            if kind == "start":
                how = lambda r: words.ways(matrix([x[1] for x in r], words.size), matrix([x[0] for x in r], words.size))
            else:
                how = lambda r: words.alternating(
                    matrix([x[0] for x in r], words.size), matrix([x[1] for x in r], words.size)
                )
            got = shares(words, tally_of(words, rows, how))
            tests = paired_tests(test, rows, kind)
            marks = " ".join(("+" if tests[w] else "-") + w for w in TEST_WORDS)
            with_oil = " ".join(w for w in PAIRS_WITH_OIL if tests[f"oil+{w}"]) or "none"
            print(
                f"{kind:5s} | {a:10s} | {b:10s} | {got['writable']:.3f} {got['unique']:.3f} {got['only_one']:.3f} | {marks} | {with_oil}",
                flush=True,
            )


_PAIRED: dict = {}


def paired_rows(composer: st.Composer, a: str, b: str) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Distinct (pieces of A, pieces of B) of one program under one setting and quarter, both rules alive there."""
    key = (a, b) if a < b else (b, a)
    if key not in _PAIRED:
        found: set = set()
        for steps in chains():
            pos = composer.position("any", steps)
            book_a = book_of(composer, pos, steps, key[0])
            book_b = book_of(composer, pos, steps, key[1])
            fa = book_a.transpose(0, 2, 1, 3).reshape(book_a.shape[0] * st.QUARTERS, -1)
            fb = book_b.transpose(0, 2, 1, 3).reshape(book_b.shape[0] * st.QUARTERS, -1)
            both = np.concatenate([np.sort(fa, 1), np.full((len(fa), 1), -2), np.sort(fb, 1)], axis=1)
            both = both[(fa >= 0).any(1) & (fb >= 0).any(1)]
            for row in np.unique(both, axis=0).tolist():
                cut = row.index(-2)
                found.add((tuple(x for x in row[:cut] if x >= 0), tuple(x for x in row[cut + 1 :] if x >= 0)))
        _PAIRED[key] = sorted(found)
    rows = _PAIRED[key]
    return rows if key == (a, b) else [(y, x) for x, y in rows]


def paired_tests(test: Words, rows: list, kind: str) -> dict[str, bool]:
    written = np.zeros(len(TEST_WORDS), bool)
    pairs = {w: False for w in PAIRS_WITH_OIL}
    oil = TEST_WORDS.index("oil")
    for at in range(0, len(rows), CHUNK):
        part = rows[at : at + CHUNK]
        a, b = matrix([x[0] for x in part], test.size), matrix([x[1] for x in part], test.size)
        ways = test.ways(b, a) if kind == "start" else test.alternating(a, b)
        by_word = (ways > 0)[:, test.word_type]
        written |= by_word.any(0)
        for w in PAIRS_WITH_OIL:
            pairs[w] |= bool((by_word[:, oil] & by_word[:, TEST_WORDS.index(w)]).any())
    return {w: bool(x) for w, x in zip(TEST_WORDS, written)} | {f"oil+{w}": pairs[w] for w in PAIRS_WITH_OIL}


def skeleton(spelling: str) -> str:
    return spelling.replace("e", "").replace("i", "")


def neighbours() -> None:
    """Words of a paragraph up to NEIGHBOUR_REACH apart (reading order) that differ only in their e and i (some spelling)."""
    page = sources.page(rd.PAGE)
    text = page[0]
    print(f"# {sources.banner(page)}")
    print(
        f"# words of f58r up to {NEIGHBOUR_REACH} apart in a paragraph, equal with every e and i taken out, not equal"
    )
    print("distance\tparagraph\tlocus_a\tword_a\tlocus_b\tword_b\ta\tb\te_a\te_b\ti_a\ti_b\tsame_line")
    pairs = 0
    for p, paragraph in enumerate(text.paragraphs, start=1):
        flat = [(k, w) for k, line in enumerate(paragraph, start=1) for w in line]
        for at, (line_a, a) in enumerate(flat):
            for gap in range(1, NEIGHBOUR_REACH + 1):
                if at + gap >= len(flat):
                    break
                line_b, b = flat[at + gap]
                for x, y in itertools.product(a.variants, b.variants):
                    if x != y and skeleton(x) == skeleton(y):
                        pairs += gap == 1
                        print(
                            f"{gap}\t{p}\t{a.locus}\t{a.index}\t{b.locus}\t{b.index}\t{x}\t{y}\t{x.count('e')}\t{y.count('e')}\t"
                            f"{x.count('i')}\t{y.count('i')}\t{line_a == line_b}"
                        )
                        break
    print(f"# next to each other (distance 1): {pairs}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
