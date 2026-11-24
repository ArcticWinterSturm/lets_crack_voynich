"""
S13 (wall P10; I219, I220): is the length of a run of `e` and the number of `i` a carrier (a free choice the
context does not tell) or orthography (the neighbours tell it)? `qokeeody` / `qokeody` / `qokedy` on f66r.

Runs      e: every maximal run of `e` (canon; or ee: `ch` = `e e`, bench `cXh` = `X e e`), length 1 / 2 / 3 / 4+;
          i: the number of `i` in a unit of the family `a` (0 to 3: `an` `ain` `aiin` `aiiin`, `ar` `air` ...).
Context   c1 = the unit before; c2 = c1 + the unit after (for i: the end of the unit, `n` `r` `l` `m`, and the unit
          after it); c3 = c2 + where the run starts in the word (0, 1, 2, 3+); c4 = c3 + the rest of the word (the
          word with the run cut out).
Measure   held-out cross-entropy of the length (bits a run): a model learned on every other page (counts with back
          off to the shorter context), scored on the pages left out, both ways. free share = H(L | c3) / H(L) held
          out: 0 = the neighbours tell the length, 1 = they tell nothing. Beside, against the null of the lengths
          dealt again among the runs of the same c3 (the whole text, NULL draws): I(L; page | c3), I(L; rest of the
          word | c3), I(L; length of the run before in the line | c3), as the excess over the null and its z.
Control   manuscript-shaped plants on the runs of ZL A / ZL B (the runs and their contexts kept, the lengths set):
          orthography (the commonest length of the c3 of the run), carrier (the length = 1 + a Latin letter's index
          mod 3, the letters of a Latin text in reading order), page (orthography, and on every page one context in
          three set to a length of the page's own, must be seen by the page measure); the lengths dealt among all
          runs (free, beside).
Merges    `f` and `p` stay apart here (they are units, not places).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/run_length.py
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import collections
from pathlib import Path
from dataclasses import dataclass
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).parent))

import common
from box import control
from box import sources

SEED = 24_11_13
NULL = 200
BETA = 2.0
LEVELS = ("c0", "c1", "c2", "c3", "c4")
KINDS = ("e canon", "e ee", "i")
HOLDS = "free share >= 0.5"
PREDICTION = """The heretic's wall P10: the count of e and i holds the page (I219, I220), so it may be a carrier the canon throws away
(a run of e read as a repeated sign). If it is a carrier, more than half of the entropy of the length survives the
neighbours and the place in the word held out (free share >= 0.5). My expectation, written before: e is mostly told by
its neighbours (free share 0.3 to 0.5, after k and before o/y the length still varies), i is told by its end (n vs r)
less than e; the page adds a little beyond the context (I219), the run before in the line adds a little (babble)."""
CHANGES = """A probe on his pages before this run (rule sha 775c6c15): the check 'page plant has free share under 0.5' failed
(0.88 to 1.07): a length set per page is free of the neighbours when whole pages are held out, so the page plant is
told by the page measure, not by the free share; the check is now 'page plant at page z >= 3'. The probe showed his
pages: free share 1.19 (406 runs, the held-out model pays for its contexts), ee 0.95, i 0.70."""


@dataclass(frozen=True)
class Run:
    length: int
    before: str
    after: str
    start: int
    rest: str
    page: str
    line: int
    slot: int
    word: str
    locus: str


def main() -> None:
    args = parse_args()
    rule = control.Rule(
        holds=HOLDS,
        checks=(control.Check("carrier", "carrier", HOLDS, "at least 0.9"), control.Check("orthography", "orthography", HOLDS, "at most 0.1"), control.Check("page", "page", "page z >= 3", "at least 0.9")),
        power=None,
        show=("H c0", "H c2", "H c3", "H c4", "free share", "page z", "rest z", "before z", "runs"),
        prediction=PREDICTION,
        changes=CHANGES,
    )
    run = control.Control("run_length", rule, measure, SEED, script=__file__, streams="row")
    sets = {(name, reading): common.text_set(name, reading) for reading in common.READINGS for name in args.sets}
    print(run.header(*dict.fromkeys(s.source for s in sets.values())))
    print(f"\nnull: {NULL} deals of the lengths inside every c3; held out: every other page\n")

    latin = latin_letters()
    for k in range(4):
        source = ("ZL A", "ZL B")[k % 2]
        base = runs_of_text(common.text_set(source, "canon"), "e canon")
        rng = run.stream("plant", k)
        for name, runs in plants(base, latin, rng).items():
            run.candidate(name, f"plant {k} on {source}", runs)
        print(f"  plant {k}", file=sys.stderr, flush=True)

    for kind in KINDS:
        for name in args.sets:
            runs = runs_of_text(sets[(name, "ee" if kind == "e ee" else "canon")], kind)
            if kind == "e canon":
                run.manuscript(name, runs)
            else:
                run.manuscript(f"{name} | {kind}", runs, verdict=False)
        print(f"  measured {kind}", file=sys.stderr, flush=True)

    print(run.report())
    print_contexts()
    print_example()


def measure(runs: list[Run], rng: random.Random) -> dict:
    out = {f"H {level}": held_out(runs, level) for level in LEVELS}
    out["free share"] = out["H c3"] / out["H c0"] if out["H c0"] else math.nan
    groups = collections.defaultdict(list)
    for k, r in enumerate(runs):
        groups[key(r, "c3")].append(k)
    previous = run_before(runs)
    for name, value in (("page", lambda r, k: r.page), ("rest", lambda r, k: r.rest), ("before", lambda r, k: previous[k])):
        real = information(runs, groups, [r.length for r in runs], [value(r, k) for k, r in enumerate(runs)])
        null = []
        for _ in range(NULL):
            dealt = [r.length for r in runs]
            for members in groups.values():
                lengths = [dealt[k] for k in members]
                rng.shuffle(lengths)
                for k, length in zip(members, lengths):
                    dealt[k] = length
            null.append(information(runs, groups, dealt, [value(r, k) for k, r in enumerate(runs)]))
        mean = sum(null) / len(null)
        sd = math.sqrt(sum((x - mean) ** 2 for x in null) / (len(null) - 1))
        out[f"{name} excess"] = real - mean
        out[f"{name} z"] = (real - mean) / sd if sd else math.nan
    out["runs"] = float(len(runs))
    return out


def held_out(runs: list[Run], level: str) -> float:
    """Cross-entropy (bits a run) of the length on the pages left out, the model learned on the others, both ways."""
    pages = sorted({r.page for r in runs})
    half = {p: n % 2 for n, p in enumerate(pages)}
    values = sorted({r.length for r in runs})
    bits, count = 0.0, 0
    for fold in (0, 1):
        train = [r for r in runs if half[r.page] != fold]
        test = [r for r in runs if half[r.page] == fold]
        tables = {lv: collections.defaultdict(collections.Counter) for lv in LEVELS[: LEVELS.index(level) + 1]}
        for r in train:
            for lv in tables:
                tables[lv][key(r, lv)][r.length] += 1
        for r in test:
            p = backed_off(r, level, tables, values)
            bits -= math.log2(p)
            count += 1
    return bits / count if count else math.nan


def backed_off(r: Run, level: str, tables: dict, values: list[int]) -> float:
    p = 1 / len(values)
    for lv in LEVELS[: LEVELS.index(level) + 1]:
        counts = tables[lv].get(key(r, lv), collections.Counter())
        n = sum(counts.values())
        p = (counts[r.length] + BETA * p) / (n + BETA)
    return p


def key(r: Run, level: str) -> tuple:
    return {"c0": (), "c1": (r.before,), "c2": (r.before, r.after), "c3": (r.before, r.after, min(r.start, 3)), "c4": (r.before, r.after, min(r.start, 3), r.rest)}[level]


def information(runs: list[Run], groups: dict, lengths: list[int], values: list) -> float:
    """Plug-in I(length; value | c3) in bits a run."""
    total = len(runs)
    out = 0.0
    for members in groups.values():
        n = len(members)
        joint = collections.Counter((lengths[k], values[k]) for k in members)
        pl = collections.Counter(lengths[k] for k in members)
        pv = collections.Counter(values[k] for k in members)
        out += sum(c * math.log2(c * n / (pl[a] * pv[b])) for (a, b), c in joint.items()) / total
    return out


def run_before(runs: list[Run]) -> list[str]:
    """The length of the last run of an earlier word in the same line, '-' when there is none."""
    out, done, current = [], {}, {}
    for r in runs:
        line = r.line
        slot, length = current.get(line, (-1, None))
        if slot != r.slot and length is not None:
            done[line] = length
        out.append(str(done.get(line, "-")))
        current[line] = (r.slot, r.length)
    return out


def runs_of_text(text: common.TextSet, kind: str) -> list[Run]:
    out = []
    for n, line in enumerate(text.lines):
        for slot, w in enumerate(line):
            out += runs_of_word(w, n, slot, kind)
    return out


def runs_of_word(w: common.Word, line: int, slot: int, kind: str) -> list[Run]:
    units = w.units
    out = []
    if kind == "i":
        for k, unit in enumerate(units):
            if not unit.startswith("a") or not set(unit[1:]) <= set("inrlm"):
                continue

            end = unit[-1] if unit[-1] not in "ai" else ""
            after = units[k + 1] if k + 1 < len(units) else "$"
            out.append(Run(min(unit.count("i"), 3), units[k - 1] if k else "^", f"{end}|{after}", k, " ".join(units[:k] + (f"a*{end}",) + units[k + 1 :]), w.page, line, slot, w.written, w.locus))
        return out

    k = 0
    while k < len(units):
        if units[k] != "e":
            k += 1
            continue

        start = k
        while k < len(units) and units[k] == "e":
            k += 1
        out.append(Run(min(k - start, 4), units[start - 1] if start else "^", units[k] if k < len(units) else "$", start, " ".join(units[:start] + ("*",) + units[k:]), w.page, line, slot, w.written, w.locus))
    return out


def plants(base: list[Run], latin: str, rng: random.Random) -> dict[str, list[Run]]:
    groups = collections.defaultdict(collections.Counter)
    for r in base:
        groups[key(r, "c3")][r.length] += 1
    commonest = {k: c.most_common(1)[0][0] for k, c in groups.items()}
    orthography = [replace(r, length=commonest[key(r, "c3")]) for r in base]

    offset = rng.randrange(len(latin) - len(base))
    carrier = [replace(r, length=1 + (ord(latin[offset + n]) - ord("a")) % 3) for n, r in enumerate(base)]

    own = {}
    for r in base:
        if r.page not in own:
            own[r.page] = (rng.choice([1, 2, 3]), {k for k in commonest if rng.random() < 1 / 3})
    page = [replace(r, length=own[r.page][0]) if key(r, "c3") in own[r.page][1] else o for r, o in zip(base, orthography)]

    lengths = [r.length for r in base]
    rng.shuffle(lengths)
    dealt = [replace(r, length=length) for r, length in zip(base, lengths)]
    return {"carrier": carrier, "orthography": orthography, "page": page, "dealt": dealt}


def latin_letters() -> str:
    return "".join(ch for words in sources.corpora.words("latin") for w in words for ch in w if "a" <= ch <= "z")


def print_contexts() -> None:
    """The commonest contexts of a run of e (canon) in his pages and ZL B: lengths 1 / 2 / 3 / 4+ and their entropy."""
    print("\nCONTEXTS of a run of e (canon; before _ after): lengths 1 / 2 / 3 / 4+, entropy in bits")
    for name in ("his pages", "ZL A", "ZL B"):
        runs = runs_of_text(common.text_set(name, "canon"), "e canon")
        table = collections.defaultdict(collections.Counter)
        for r in runs:
            table[(r.before, r.after)][r.length] += 1
        print(f"  {name}")
        for (before, after), c in sorted(table.items(), key=lambda kv: -sum(kv[1].values()))[:12]:
            n = sum(c.values())
            h = -sum(v / n * math.log2(v / n) for v in c.values())
            print(f"    {before:>4} _ {after:<4} {n:5}: {' / '.join(str(c[k]) for k in (1, 2, 3, 4)):22} H {h:.2f}")


def print_example() -> None:
    """f66r: every k_o and k_d run with its line, place in the line, the run before in the line, and the word."""
    print("\nf66r: runs of e between k and o or d (canon), in the order of the page: line, word, length, the run before in the line")
    runs = [r for r in runs_of_text(common.text_set("his pages", "canon"), "e canon") if r.page == "f66r"]
    before = run_before(runs)
    for r, b in zip(runs, before):
        if r.before == "k" and r.after in ("o", "d"):
            print(f"  {r.locus:8} word {r.slot + 1:2} {r.word:12} k_{r.after} {r.length}  before {b}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sets", nargs="+", default=list(common.TEXT_SETS))
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
