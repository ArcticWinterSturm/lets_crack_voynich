"""
An independent test on f49v of the subfamily of the carried state that came up repeatedly on f66r (lines that do
not open a paragraph, windows +-1, +-2, +-4): an ordinary sign of the column moves the beak of the active disc BACK
by k places of the row (rel_ccw, k = the sign's place in the row, o 1 ... 172 17, f/p 9), layout 12|3|4 (discs 3
and 4 turn, the row stands), a disc is picked only by x, all beaks back to the drawn position at a new paragraph.

Frozen     from f66r, before anything on f49v is measured: copy rel_ccw, layout 12|3|4, selector x only, paragraph
           reset; windows to hand ray, +-1, +-2 (where the control on f66r passed at least in part). Free, as on
           f66r: semantics (next | x names disc 3 | x names disc 4), the start disc, the row as an output ring.
Transfer   f49v has no x and other special signs (140, 192, 164), and a sign beside EVERY line (the signs are its
           odd loci f49v.1 ... .51, the lines its even loci f49v.2 ... .52), so a line without a sign (holds the
           state) does not occur. One choice, kept as an axis (the price of independence: 2 options): "none", no
           sign of f49v picks a disc (the start disc is moved all along); "numbered", 140, 192, 164 act as x. A
           sign off the row that does not pick a disc changes nothing.
           Members: 2 transfers x 3 semantics x 2 starts x 2 row x 3 windows = 72.
Measure    column_state's rebuilt measure: the words of a line that decompose wholly into pieces of the items to
           hand of its own state minus the mean over the states of the other lines of the same member; summed over
           the lines that do not open a paragraph (primary, the subset where the subfamily came up on f66r; the
           first lines are f49v.2, .28, .36) and, beside, over all lines.
Null       the column dealt over the lines in another order (the 26 signs permuted), the best member of the
           subfamily on each of NULL_DRAWS shuffles against the best on the true column; p = share of shuffles >=.
Success    registered in the box.control header before any row: p <= 0.05 on the primary subset; checks: a planted
           member found on top (with the same states) in at least 80 % of PLANTS planted texts and above the null
           in at least 80 %; a text planted from a shuffled column above the null in at most 20 %. If the checks
           fail, f49v has no power for this test and the manuscript row is not judged.
Plant      the shape of f49v (number and length of words of each line), a share of 0.3 of the words from pieces to
           hand of the planted member (window +-1, numbered, next, start disc 4, row not output) with the true
           column, the rest from pieces anywhere on rings 1, 3, 4.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/column_f49v.py [--plants N] [--null-draws N]
"""

from __future__ import annotations

import random
import argparse
import functools
import itertools
import statistics
from dataclasses import dataclass

import column_state as state
import column_common as common
from box import report
from box import control
from box.wheel import envelope
from box.sources import manuscript

PAGE = "f49v"
NUMBERED = ("@140;", "@192;", "@164;")
WINDOWS = ("ray", "1", "2")
TRANSFERS = ("none", "numbered")
SEMANTICS = (("next", -1), ("fixed", 0), ("fixed", 1))
LAYOUT = "12|3|4"
SHARE = 0.3
HOLDS = "p <= 0.05"
PROGRESS: report.Progress | None = None


@dataclass(frozen=True, slots=True)
class Member:
    window: str
    transfer: str
    semantics: str
    disc: int
    start: int
    row: bool

    def name(self) -> str:
        pick = "next" if self.semantics == "next" else f"x=disc {'34'[self.disc]}"
        return f"window {self.window} transfer {self.transfer} {pick} start disc {'34'[self.start]} row={'out' if self.row else 'in-only'}"


PLANTED = Member("1", "numbered", "next", -1, 1, False)


def main() -> None:
    global PROGRESS
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--plants", type=int, default=10, help="planted texts (and half as many from a shuffled column)"
    )
    parser.add_argument("--null-draws", type=int, default=200, help="shuffled columns per row")
    args = parser.parse_args()

    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("found", "plant", "found >= 1", "at least 0.8"),
            control.Check("over null", "plant", "p <= 0.05", "at least 0.8"),
            control.Check("shuffled", "plant from a shuffled column", "p <= 0.05", "at most 0.2"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference="plant", share=1.0),
        show=("value", "null mean", "null sd", "z", "p", "found", "value all", "p all"),
        prediction=(
            "the planted member is found on top and above the null in at least 8 of 10 planted texts, the text planted"
            " from a shuffled column stays under; f49v: the subfamily frozen on f66r is not expected to hold (on f66r"
            " it reached p 0.095 to 0.14 only, picked after looking), so a p <= 0.05 here would be new"
        ),
        changes="the subfamily, the transfer to f49v and the measure fixed after looking at f66r (column_state, runs of 24 Nov 2026)",
    )
    run = control.Control("column_f49v", rule, measure, seed=4924, script=__file__)
    page = f49v()
    print(
        f"{PAGE}: {len(page.lines)} lines, column {' '.join(page.column)}; paragraphs open at lines {sorted(page.firsts)}; subfamily {len(members())} members"
    )
    print(run.header(*(f"source: {source.name} sha256 {source.sha256[:12]}" for source in page.sources)))

    rows = args.plants + args.plants // 2 + 1
    PROGRESS = report.Progress(report.job_name(), total=rows * (1 + args.null_draws), part="row", unit="column")
    text = state.register(PAGE, page.text)
    planted_states = states(PLANTED, page.column, page)
    for k in range(args.plants):
        planted = state.register(f"plant {k}", plant(page, page.column, run.stream("plant", k)))
        row = run.candidate("plant", f"plant {k}", (planted, page, args.null_draws, planted_states))
        print(f"  plant {k}: {row.values}", flush=True)
    for k in range(args.plants // 2):
        shuffled = tuple(run.stream("shuffled column", k).sample(page.column, len(page.column)))
        planted = state.register(f"shuffled plant {k}", plant(page, shuffled, run.stream("shuffled plant", k)))
        row = run.candidate("plant from a shuffled column", f"shuffled {k}", (planted, page, args.null_draws, None))
        print(f"  plant from a shuffled column {k}: {row.values}", flush=True)
    row = run.manuscript(PAGE, (text, page, args.null_draws, None))
    print(f"  {PAGE}: {row.values}")
    for line in show_best(text, page):
        print(line)
    print(run.report())
    PROGRESS.finish()


@dataclass(frozen=True)
class F49v:
    text: tuple
    column: tuple[str, ...]
    paragraphs: tuple[int, ...]
    firsts: frozenset[int]
    sources: tuple

    @property
    def lines(self) -> tuple:
        return self.text


@functools.cache
def f49v() -> F49v:
    """His reading of f49v: lines of words as (letters, lattice) variants, the sign beside each line, the paragraphs."""
    page = manuscript.page(PAGE)[0]
    labels = {line[0].locus: line[0] for line in manuscript.page(PAGE, kind="L").lines()}
    text, column, paragraphs = [], [], []
    for number, paragraph in enumerate(page.paragraphs):
        for line in paragraph:
            sign = labels[f"{PAGE}.{int(line[0].locus.split('.')[1]) - 1}"]
            column.append(sign.written)
            paragraphs.append(number)
            text.append(tuple(tuple((v.letters, v.edges) for v in envelope.decompose(word).variants) for word in line))
    firsts = frozenset(k for k in range(len(text)) if k == 0 or paragraphs[k] != paragraphs[k - 1])
    sources = (page.paragraphs[0][0][0].source, next(iter(labels.values())).source)
    return F49v(tuple(text), tuple(column), tuple(paragraphs), firsts, sources)


@functools.cache
def members() -> tuple[Member, ...]:
    return tuple(
        Member(window, transfer, semantics, disc, start, row)
        for window, transfer, (semantics, disc), start, row in itertools.product(
            WINDOWS, TRANSFERS, SEMANTICS, (0, 1), (False, True)
        )
    )


def states(member: Member, column: tuple[str, ...], page: F49v) -> tuple[tuple[int | None, int | None], ...]:
    """The places of the beaks of discs 3 and 4 for each line (see the module); a sign acts before its line."""
    places: list[int | None] = [None, None]
    active = member.start
    out = []
    for line, sign in enumerate(column):
        if line in page.firsts:
            places, active = [None, None], member.start
        if member.transfer == "numbered" and sign in NUMBERED:
            active = (active + 1) % 2 if member.semantics == "next" else member.disc
        elif copies := common.copies(sign):
            now = 0 if places[active] is None else places[active]
            places[active] = (now - (copies[0] % 17 + 1)) % 68
        out.append(tuple(places))
    return tuple(out)


def keys_of(member: Member, column: tuple[str, ...], page: F49v) -> tuple[frozenset, ...]:
    rings = (1, 2, 3, 4) if member.row else common.OUTPUT_RINGS
    return tuple(common.ray_items(LAYOUT, places, rings, member.window) for places in states(member, column, page))


def measure(data, rng: random.Random) -> dict:
    """The best member on the true column against the best on shuffled columns; found: the planted states on top."""
    text, page, draws, planted = data
    best, top = search(text, page.column, page)
    best_all, _ = search(text, page.column, page, subset="all")
    PROGRESS.advance(1, text)
    null, null_all = [], []
    for _ in range(draws):
        shuffled = tuple(rng.sample(page.column, len(page.column)))
        null.append(search(text, shuffled, page)[0])
        null_all.append(search(text, shuffled, page, subset="all")[0])
        PROGRESS.advance(1, f"{text}, shuffle")
    found = (
        float("nan")
        if planted is None
        else float(
            any(
                m.window == PLANTED.window and m.row == PLANTED.row and states(m, page.column, page) == planted
                for m in top
            )
        )
    )
    mean, sd = statistics.fmean(null), statistics.stdev(null)
    return {
        "value": best,
        "null mean": mean,
        "null sd": sd,
        "excess": best - mean,
        "z": (best - mean) / sd if sd else float("nan"),
        "p": (1 + sum(n >= best for n in null)) / (1 + draws),
        "found": found,
        "value all": best_all,
        "p all": (1 + sum(n >= best_all for n in null_all)) / (1 + draws),
    }


def search(text: str, column: tuple[str, ...], page: F49v, subset: str = "not first") -> tuple[float, list[Member]]:
    scored = [(specific(text, keys_of(m, column, page), subset, page.firsts), m) for m in members()]
    best = max(s for s, _ in scored)
    return best, [m for s, m in scored if s == best]


@functools.lru_cache(maxsize=100000)
def specific(text: str, keys: tuple[frozenset, ...], subset: str, firsts: frozenset[int]) -> float:
    lines = tuple(k for k in range(len(keys)) if subset == "all" or k not in firsts)
    own = sum(state.line_score(text, line, keys[line]) for line in lines)
    others = sum(column_sum(text, key, lines) for key in keys) - own
    return own - others / (len(keys) - 1)


@functools.cache
def column_sum(text: str, key: frozenset, lines: tuple[int, ...]) -> int:
    return sum(state.line_score(text, line, key) for line in lines)


def plant(page: F49v, column: tuple[str, ...], rng: random.Random) -> tuple:
    """The shape of f49v, a share of the words from pieces to hand of the planted member under `column` (see the module)."""
    index = envelope.index()
    anywhere = sorted(
        {piece for key, found in common.item_pieces().items() if key[0] in common.OUTPUT_RINGS for piece in found}
    )
    out = []
    for line, keys in enumerate(keys_of(PLANTED, column, page)):
        hand = sorted({piece for key in keys for piece in common.item_pieces().get(key, ())})
        words = []
        for variants in page.text[line]:
            letters = state.spell(hand if rng.random() < SHARE else anywhere, len(variants[0][0]), rng)
            words.append(((letters, envelope.lattice(letters, index)),))
        out.append(tuple(words))
    return tuple(out)


def show_best(text: str, page: F49v) -> list[str]:
    best, top = search(text, page.column, page)
    out = [f"best on {PAGE} (not first lines) {best:+.1f}, {len(top)} members at the top, e.g. {top[0].name()}"]
    for line, places in enumerate(states(top[0], page.column, page)):
        beaks = ", ".join(
            f"disc {d} on {'drawn' if p is None else common.thread.row_place(p)}" for d, p in zip((3, 4), places)
        )
        keys = keys_of(top[0], page.column, page)[line]
        out.append(
            f"  {PAGE}.{2 * line + 2} [{page.column[line]}] {beaks} | words that go: {state.line_score(text, line, keys)} of {len(page.text[line])}"
        )
    return out


if __name__ == "__main__":
    main()
