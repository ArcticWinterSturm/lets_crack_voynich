"""
Does the lazy reader carry a state along the line under three discs, and where does it break (zadani_mene_disku 9 Nov
2026, the next round of 19:52, point 2, with Fable's refinement of 19:55). Built on four_discs (TieBook, Text, P_STEP,
P_FREE: the greedy reader's ties under a grouping) and box.wheel.moves.lazy_read.

Question  Is a word read with no turn (held: a tie of the greedy reader fits the state the line so far left) more
          often than when the words are shuffled in their line, or the lines on the page? And is the line break or
          the start of a paragraph a place where the reader must turn more often than at a space?
Measures  On the reading of a page under a grouping, from the left: held (no turn), readable (held, the fitting ties
          within one place of the row). A held word is one of (Fable 19:55):
            alpha  the previous word again, or it with one glyph more, less or other (edit distance <= 1 in EVA);
            beta   else a piece of its ties has the text of a piece of the previous word's ties on the same disc;
            gamma  the rest.
          The verdict on the state is gamma (held and gamma, per word) against the nulls. Breaks: per gap (the
          strongest boundary since the last word read: space, line, paragraph) whether the next word needs a turn;
          the contrast need(line) - need(space), need(paragraph) - need(space). Unique: a piece is unique when its
          text stands on one item of its disc only (wlr cuts); the share of unique pieces (singles and longer apart,
          ties weighted), and every measure again over words all of whose pieces in every tie are unique.
Nulls     the same code on: words shuffled in their line; lines shuffled on the page (paragraph starts stay where
          they are); for the contrasts also the gap kinds permuted over the gaps of the reading itself.
Power     P-step plants (four_discs.P_STEP: under 12|3|4 one disc a quarter between words, every line from a drawn
          start; the scribe writes for the greedy reader) in the layout of f66r, POWER_SEEDS seeds; a measure has
          power against a null when the seed's p < 0.01 in >= 0.8 of the seeds ('no' on the manuscript), 0.5-0.8
          'weak', below 0.5 'without power' (the mapping of (a)). Turn sizes are not measured (no power, 19:52).
Pages     f66r and f58r in his reading (box.sources.page), the three groupings of three discs; a verdict only under
          12|3|4 (the plant was written there), 1|23|4 and 1|2|34 beside it with no verdict; a P-free plant in the
          layout of the page beside the page.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/lazy_continuity.py power --rule lazy > results/2026-11-09_fewer_discs/power_continuity_lazy_run.txt
"""

from __future__ import annotations

import time
import argparse
import resource
import functools
import collections

import numpy as np

from box import report
from box.wheel import moves
from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope
from analysis.kolo import four_discs as fd

PLANTED = fd.PLANTED
GROUPINGS = thread.TWO_TURN_GROUPINGS
DRAWS = 200
LABEL_DRAWS = 2000
POWER_SEEDS = 10
POWER_SEED = 4000
P_GATE = 0.01
CLASSES = ("alpha", "beta", "gamma")
KEYS = ("held", "readable", "held alpha", "held beta", "held gamma", "u held", "u held gamma")
CONTRASTS = ("line - space", "paragraph - space", "u line - space")
NULL_NAMES = {"within": "words shuffled in the line", "lines": "lines shuffled on the page", "labels": "gap kinds permuted over the gaps"}
PREDICTION = (
    "predictions (before the run): Opus 19:52: continuity of f66r under 12|3|4 at the level of the words shuffled in the line; "
    "the break does not differ from the space. Fable 19:55: held 0.045-0.09 on the manuscript and on the shuffled words, p > 0.05 "
    "without alpha (with alpha p may fall below 0.05, then it is the repetition of neighbouring words, not the state); P-free "
    "within 0.03 of the manuscript; unique pieces: singles < 0.3, pieces of >= 2 letters > 0.7; line and paragraph breaks p > 0.05. "
    "Opus 19:55 agrees."
)


def main() -> None:
    args = parse_args()
    started = time.time()
    book = fd.TieBook(args.rule)
    if args.command == "power":
        power(args, book)
    else:
        pages(args, book)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"\n# time {time.time() - started:.0f} s (one process), peak memory {peak:.0f} MB")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    power_parser = commands.add_parser("power", help="P-step plants in the layout of f66r, seeds")
    power_parser.add_argument("--rule", default=readers.LAZY, choices=readers.TIE_RULES)
    power_parser.add_argument("--first-seed", type=int, default=0)
    power_parser.add_argument("--seeds", type=int, default=POWER_SEEDS)
    power_parser.add_argument("--draws", type=int, default=DRAWS)
    page_parser = commands.add_parser("page", help="the pages in his reading")
    page_parser.add_argument("--page", action="append", help="default f66r, f58r")
    page_parser.add_argument("--rule", default=readers.LAZY, choices=readers.TIE_RULES)
    page_parser.add_argument("--draws", type=int, default=DRAWS)
    page_parser.add_argument("--seed", type=int, default=fd.LAZY_SEED)
    return parser.parse_args()


def near(a: str, b: str) -> bool:
    """Edit distance <= 1 (one glyph more, less or other), on EVA."""
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    short, long_ = (a, b) if len(a) < len(b) else (b, a)
    return any(long_[:k] + long_[k + 1 :] == short for k in range(len(long_)))


@functools.cache
def copies_on_disc(letters: tuple[str, ...], grouping: str, d: int) -> int:
    """How many items of disc d carry a piece with these letters (wlr cuts)."""
    of = thread.ring_disc(grouping)
    return len({(s.ring, s.place) for s in thread.spots(letters, thread.PROTOTYPE_CUTS) if of[s.ring] == d})


class Words:
    """Per word type under a grouping and side: its ties (for lazy_read), the (disc, piece text) of its ties, and the unique pieces."""

    def __init__(self, book: fd.TieBook, grouping: str, side: str = thread.LEFT) -> None:
        self.book, self.grouping, self.side = book, grouping, side
        self.cache: dict[tuple[str, ...], tuple] = {}

    def of(self, spellings: tuple[str, ...]) -> tuple[moves.Ties, frozenset, bool, tuple[float, float, float, float]]:
        if spellings not in self.cache:
            found = self.book.found(spellings, self.grouping, self.side)
            ties = moves.ties_of(moves.readings(found, self.grouping), moves.disc_count(self.grouping))
            of = thread.ring_disc(self.grouping)
            pieces = frozenset((of[s.ring], s.letters) for c in found for s in c.spots)
            unique = bool(found) and all(copies_on_disc(s.letters, self.grouping, of[s.ring]) == 1 for c in found for s in c.spots)
            tally = [0.0, 0.0, 0.0, 0.0]
            for c in found:
                for s in c.spots:
                    k = 0 if len(s.letters) == 1 else 2
                    tally[k] += (copies_on_disc(s.letters, self.grouping, of[s.ring]) == 1) / len(found)
                    tally[k + 1] += 1 / len(found)
            self.cache[spellings] = (ties, pieces, unique, tuple(tally))
        return self.cache[spellings]


def measures(read: list[moves.LazyWord], words: list[tuple[str, tuple[str, ...]]], bounds: list[str], info: Words) -> tuple[dict[str, float], list[tuple[str, bool, bool]]]:
    """The measures of one reading (the module) and its gaps as (kind, needs a turn, next word unique)."""
    counts = collections.Counter()
    gaps = []
    strongest = None
    previous = None
    for word, (written, spellings), bound in zip(read, words, bounds):
        _, pieces, unique, _ = info.of(spellings)
        strongest = bound if strongest is None or fd.STRENGTH[bound] > fd.STRENGTH[strongest] else strongest
        counts["words"] += 1
        counts["u words"] += unique
        if word.kind == moves.HELD:
            if previous is not None and near(written, previous[0]):
                kind = "alpha"
            elif previous is not None and pieces & previous[1]:
                kind = "beta"
            else:
                kind = "gamma"
            counts["held"] += 1
            counts[f"held {kind}"] += 1
            counts["readable"] += not word.ambiguous
            counts["u held"] += unique
            counts["u held gamma"] += unique and kind == "gamma"
        if word.kind != moves.CRACK:
            if strongest != "start":
                gaps.append((strongest, not word.held, unique))
            strongest = None
        previous = (written, pieces)
    out = {key: counts[key] / max(1, counts["u words" if key.startswith("u ") else "words"]) for key in KEYS}
    out.update(contrasts(gaps))
    return out, gaps


def contrasts(gaps: list[tuple[str, bool, bool]]) -> dict[str, float]:
    def need(kind: str, only_unique: bool = False) -> float:
        found = [n for k, n, u in gaps if k == kind and (u or not only_unique)]
        return sum(found) / len(found) if found else float("nan")

    return {
        "line - space": need("line") - need("space"),
        "paragraph - space": need("paragraph") - need("space"),
        "u line - space": need("line", True) - need("space", True),
        "need space": need("space"),
        "need line": need("line"),
        "need paragraph": need("paragraph"),
    }


def label_null(gaps: list[tuple[str, bool, bool]], draws: int, rng: np.random.Generator) -> dict[str, list[float]]:
    kinds = [k for k, _, _ in gaps]
    out = collections.defaultdict(list)
    for _ in range(draws):
        shuffled = [kinds[i] for i in rng.permutation(len(kinds))]
        for key, value in contrasts([(k, n, u) for k, (_, n, u) in zip(shuffled, gaps)]).items():
            out[key].append(value)
    return out


def measured(text: fd.Text, info: Words, draws: int, rng: np.random.Generator) -> tuple[dict, dict]:
    """The measures of a text and of its nulls (words shuffled in the line, lines shuffled on the page, gap kinds permuted)."""
    n = moves.disc_count(info.grouping)
    words = text.words()
    bounds = text.boundaries()
    ties = [info.of(s)[0] for _, s in words]
    real, gaps = measures(moves.lazy_read(ties, n), words, bounds, info)
    lengths = [len(line) for line in text.lines]
    starts = np.cumsum([0] + lengths)
    nulls: dict[str, dict[str, list[float]]] = {"within": collections.defaultdict(list), "lines": collections.defaultdict(list)}
    for _ in range(draws):
        within = np.concatenate([starts[k] + rng.permutation(lengths[k]) for k in range(len(lengths))]).astype(int)
        order = rng.permutation(len(lengths))
        lined = np.concatenate([np.arange(starts[k], starts[k + 1]) for k in order]).astype(int)
        lined_bounds = fd.Text([text.lines[k] for k in order], text.opens).boundaries()
        for name, seq, b in (("within", within, bounds), ("lines", lined, lined_bounds)):
            found, _ = measures(moves.lazy_read([ties[i] for i in seq], n), [words[i] for i in seq], b, info)
            for key, value in found.items():
                nulls[name][key].append(value)
    nulls["labels"] = label_null(gaps, LABEL_DRAWS, rng)
    return real, nulls


def p_value(real: float, drawn: list[float]) -> float:
    drawn = [x for x in drawn if x == x]
    if real != real or not drawn:
        return float("nan")
    return (1 + sum(x >= real - 1e-12 for x in drawn)) / (1 + len(drawn))


def nulls_of(key: str) -> tuple[str, ...]:
    return ("within", "lines", "labels") if key in CONTRASTS else ("within", "lines")


def row(key: str, real: dict, nulls: dict) -> str:
    parts = [f"{name} {np.nanmedian(nulls[name][key]):.3f} p {p_value(real[key], nulls[name][key]):.3f}" for name in nulls_of(key) if nulls[name].get(key)]
    return f"{key:18s} {real[key]:+.3f} | " + "; ".join(parts)


def unique_shares(text: fd.Text, info: Words) -> str:
    tally = np.zeros(4)
    for _, s in text.words():
        tally += np.array(info.of(s)[3])
    words = text.words()
    unique = sum(info.of(s)[2] for _, s in words)
    return f"unique pieces (one item of their disc carries the text; ties weighted): singles {tally[0] / max(tally[1], 1e-9):.2f} of {tally[1]:.0f}, pieces of >= 2 letters {tally[2] / max(tally[3], 1e-9):.2f} of {tally[3]:.0f}; words all of whose pieces are unique {unique} of {len(words)}"


def crack_reason(book: fd.TieBook, spellings: tuple[str, ...], grouping: str) -> str:
    off = envelope.off_wheel(book.variants(spellings))
    if off:
        return f"a sign off the wheel: {' '.join(off)}"
    if not book.found(spellings, grouping, thread.LEFT, readers.LAZY):
        return f"no composition from one position under {grouping}"
    return "A3: no tie takes its single letters from the row"


def write_plant(layout: fd.Text, book: fd.TieBook, step: moves.Step, rng: np.random.Generator) -> tuple[fd.Text, str]:
    tally = collections.Counter()

    def accept(text: str, pieces: tuple) -> bool:
        ok = any(c.spots == pieces for c in book.found((text,), PLANTED, thread.LEFT))
        tally[ok] += 1
        return ok

    lines = []
    progress = report.Progress(report.job_name(), total=len(layout.lines), part="plant", unit="line")
    for line in layout.lines:
        written, _, _ = moves.planted_line(rng, [len(x) for x, _ in line], PLANTED, step, accept=accept)
        lines.append(written)
        progress.advance()
    progress.finish()
    said = f"the reader accepted {tally[True]} of {tally[True] + tally[False]} drawn words ({tally[True] / max(1, tally[True] + tally[False]):.2f})"
    return fd.Text([[(x, (x,)) for x in line] for line in lines], layout.opens), said


def header(args: argparse.Namespace) -> None:
    print(f"# continuity of the line and its breaks for the lazy reader (zadani_mene_disku 9 Nov 19:52, point 2; Fable 19:55): the greedy reader's ties (cuts wlr, one piece of an item), rule of ties {args.rule!r}, from the left, the state carried over the page (moves.lazy_read)")
    print("# held = no turn; readable = held and the fitting ties within one place of the row; held alpha/beta/gamma: the previous word again or one glyph off / a piece text shared with the previous word on the same disc / the rest; u = only words all of whose pieces are unique on their disc")
    print(f"# breaks: per gap the strongest boundary since the last word read; need = the next word needs a turn; contrasts need(line) - need(space), need(paragraph) - need(space); p one-sided (the value at or above the null), {args.draws} draws per null, {LABEL_DRAWS} for the gap kinds permuted")
    print(f"# {PREDICTION}")


def power(args: argparse.Namespace, book: fd.TieBook) -> None:
    layout, _ = fd.page_text("f66r")
    header(args)
    seeds = range(args.first_seed, args.first_seed + args.seeds)
    print(f"# power: P-step plants under {PLANTED} in the layout of f66r ({len(layout.lines)} lines, {sum(layout.opens)} paragraphs), {fd.P_STEP.name}; seeds {POWER_SEED + seeds.start}..{POWER_SEED + seeds.stop - 1}")
    print("# fixed before the run: per measure and null the share of seeds with p < 0.01 is the power; on the manuscript a negative is 'no' at >= 0.8, 'weak' at 0.5-0.8, 'without power' below 0.5")
    info = Words(book, PLANTED)
    hits: dict[tuple[str, str], list[float]] = collections.defaultdict(list)
    values: dict[str, list[float]] = collections.defaultdict(list)
    for seed in seeds:
        started = time.time()
        rng = np.random.default_rng(POWER_SEED + seed)
        text, said = write_plant(layout, book, fd.P_STEP, rng)
        real, nulls = measured(text, info, args.draws, rng)
        print(f"\n## seed {POWER_SEED + seed}: {said}; {unique_shares(text, info)}")
        for key in (*KEYS, *CONTRASTS):
            print("   " + row(key, real, nulls))
            values[key].append(real[key])
            for name in nulls_of(key):
                hits[key, name].append(p_value(real[key], nulls[name][key]))
        print(f"   [seed {POWER_SEED + seed}] {time.time() - started:.0f} s", flush=True)
    print(f"\n## power over {len(seeds)} seeds (share with p < {P_GATE}; median value; median p)")
    for key in (*KEYS, *CONTRASTS):
        parts = [f"{name} {np.mean([p < P_GATE for p in hits[key, name]]):.1f} (median p {np.nanmedian(hits[key, name]):.3f})" for name in nulls_of(key)]
        print(f"   {key:18s} median {np.nanmedian(values[key]):+.3f}: " + "; ".join(parts))


def pages(args: argparse.Namespace, book: fd.TieBook) -> None:
    header(args)
    for page in args.page or ("f66r", "f58r"):
        text, lines = fd.page_text(page)
        started = time.time()
        print(f"\n# {page}: his reading through box.sources.page ({lines[0][0].source.name}, {lines[0][0].source.reading}), {len(lines)} lines, {len(text.words())} words, {sum(text.opens)} paragraphs; a verdict only under {PLANTED}, the others beside it")
        rng = np.random.default_rng(args.seed)
        free, said = write_plant(text, book, fd.P_FREE, rng)
        for grouping in GROUPINGS:
            info = Words(book, grouping)
            real, nulls = measured(text, info, args.draws, rng)
            mark = "" if grouping == PLANTED else "  (no verdict)"
            print(f"\n## {page} under {grouping}{mark}: {unique_shares(text, info)}")
            for key in (*KEYS, *CONTRASTS):
                print("   " + row(key, real, nulls))
            print(f"   need space {real['need space']:.3f}, line {real['need line']:.3f}, paragraph {real['need paragraph']:.3f}")
            cracks = collections.Counter(f"{w} ({crack_reason(book, s, grouping)})" for w, s in text.words() if not len(info.of(s)[0].readings))
            print(f"   cracks ({sum(cracks.values())}): {', '.join(w + (f' x{c}' if c > 1 else '') for w, c in cracks.most_common())}")
            if grouping == PLANTED:
                found, _ = measures(moves.lazy_read([info.of(s)[0] for _, s in free.words()], moves.disc_count(PLANTED)), free.words(), free.boundaries(), info)
                print(f"   P-free in the layout of {page} ({said}): " + ", ".join(f"{key} {found[key]:.3f}" for key in KEYS))
        if page == "f66r":
            for number in fd.LAZY_LINES:
                fd.print_lazy_line(text, book, number, PLANTED, thread.LEFT)
        print(f"\n# {page}: {time.time() - started:.0f} s", flush=True)


if __name__ == "__main__":
    main()
