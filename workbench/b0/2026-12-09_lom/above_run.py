"""
The description of above_common.py on the manuscript, table by table. No reader, no registration, no verdict on
reading: shares of kept seams with nulls.

Question  does the item of ring 1 that lies above the inner item whose end was just written start the next word
          (above_common, module)? The test the free turn cannot swallow: at the turn that lays the `y` of
          `oteeody` under `qokar`, do the other ends have the stems of what lies above THEIR items after them?
Measure   table     per turn and inner item with an end the book writes: what lies above its start, middle and end
                    and which start of a word that foretells
          measure   the measures (a) to (d) of above_common per stretch, text and form: the drawn wheel, and its
                    difference from the mean of every null with how many draws it stands above
          carriers  which pairs (end -> start) the kept seams of the held-out pages are, drawn wheel against the
                    nulls of wheels, each at its own turn
          pairs     the four pairs of fact I441 (`-y` -> core on `k`, `-ain` -> core on `ch`, `-al` -> core on
                    `d`, `-y` -> `q-`): what lies above the items of those ends at the turns round 63 to 65
          show      chosen lines word by word: the end and its inner items, what lies above them, the foretold
                    starts, what stands
          reader    an outside reader's forecast, to be reproduced: without `-y` -> `q-` the other ends are kept
                    no more often than on dealt wheels, at the turns that lay `oteeody` under `qokar` and over
                    all turns (nulls `slip` and `inner slip`); and how often `ch-` / `sh-` follows `-n` / `-l`
Null      above_common, Nulls: WHEEL_DRAWS draws of every null of wheels, TEXT_DRAWS of `order` and `table`, each
          with its own search of the turn.
Control   none beyond the nulls and the tests (test_above_common.py): this is a description.
Merged    above_common, Merged.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice:$W/2026-12-08_hledani:$W/2026-12-08_stav:$W/2026-12-08_jednotky:$W/2026-12-08_slozeni:$W/2026-12-09_sev:$W/2026-12-09_lom"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_lom/above_run.py measure > results/2026-12-09_end_sets_next_start/measure_run.txt
    (the same for table, `table --turns all`, carriers, pairs, show, reader; `all` writes every table into the folder)
"""

from __future__ import annotations

import time
import argparse
import functools
import collections
from pathlib import Path
from collections.abc import Iterator

import numpy as np

import beat_common as beat
import above_common as above
from box.wheel import two_discs

WHEEL_DRAWS = 20
TEXT_DRAWS = 50
READER_DRAWS = 50
READER_NULLS = ("slip", "inner slip")
READER_TURNS = (61, 62, 63, 64, 65)
SHOWN = {
    above.TUTORIAL: ("f66r.50", "f66r.51", "f66r.52", "f66r.53", "f66r.54", "f66r.55", "f66r.56")
    + ("f57r.3", "f57r.4", "f57r.5", "f57r.6", "f88v.15", "f88v.16"),
}
PAIR_TURNS = (60, 61, 62, 63, 64, 65, 66)
PAIR_ENDS = {
    "-y": ("oteeody", "otey", "ofchey", "chety", "sheky", "y"),
    "-ain": ("daiin", "chedaiin", "aiin"),
    "-al": ("dal", "deeodal", "otodal", "otal"),
}
WANTED = {
    "-y > k": ("-y", ("k", "ok", "qok")),
    "-y > q": ("-y", ("q",)),
    "-ain > ch": ("-ain", ("ch",)),
    "-al > d": ("-al", ("d",)),
}
CARRIED = 12
CARRIER_NULLS = ("matched", "inner matched", "inner slip")
HANDS = ("hand 2", "hand 3")
OUT = Path(__file__).resolve().parents[3] / "data" / "results" / "2026-12-09_end_sets_next_start"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("table", choices=[*sorted(TABLES), "all"])
    parser.add_argument("--stretches", nargs="+", default=list(above.STRETCHES), choices=above.STRETCHES)
    parser.add_argument("--clean", nargs="+", default=list(above.CLEAN), choices=list(above.CLEAN))
    parser.add_argument("--forms", nargs="+", default=list(above.FORMS), choices=above.FORMS)
    parser.add_argument("--turns", default="under", choices=("under", "all"))
    parser.add_argument("--out", type=Path, default=OUT, help="the folder `all` writes every table into")
    args = parser.parse_args()

    if args.table == "all":
        write_all(args)
        return

    for line in TABLES[args.table](args):
        print(line, flush=True)


def write_all(args: argparse.Namespace) -> None:
    """Every table into its own file of the folder, the table of all turns besides."""
    args.out.mkdir(parents=True, exist_ok=True)
    for name, turns in [*((name, "under") for name in TABLES), ("table", "all")]:
        args.turns = turns
        started = time.monotonic()
        path = args.out / f"{name}{'_all' if turns == 'all' else ''}_run.txt"
        with path.open("w") as out:
            for line in TABLES[name](args):
                print(line, file=out, flush=True)
        print(f"{path.name}: {time.monotonic() - started:.0f} s", flush=True)


def predictions(args: argparse.Namespace) -> Iterator[str]:
    discs = drawn()
    lies = above.above(discs)
    outer = ["".join(signs) for signs in discs.items(two_discs.OUTER_RING)]
    tails = above.tails_of(discs)
    counts = {hand: end_counts(hand) for hand in HANDS}
    written = sorted((set(counts["hand 2"]) | set(counts["hand 3"]) | set(end_counts(above.TUTORIAL))) - {""})
    turns = range(above.PLACES) if args.turns == "all" else above.UNDER_QOKAR

    yield "what lies above an inner item with an end the book writes, and the start of a word that foretells"
    yield f"tolerance {above.TOLERANCE} of a place of the row ({above.PLACE_DEGREES * above.TOLERANCE:.2f} degrees) | - = a gap of ring 1"
    yield "ends: the keys of the ends of words (hand 2 / hand 3, 12 pages each, cleaned text) whose items this one is among"
    for turn in turns:
        yield ""
        yield f"turn {turn} (dial on {discs.row[turn]} q{turn // two_discs.LETTERS + 1}, {above.turn_degrees(discs, turn):.2f} degrees)"
        yield f"  {'ring item':<14} {'above start':<18} {'above middle':<18} {'above end':<18} ends"
        for at, (ring, _, signs) in enumerate(above.inner_items(discs)):
            mine = [key for key in written if at in tails[key]]
            if not mine:
                continue

            found = [" ".join(outer[o] for o in np.flatnonzero(lies[turn, form, at])) or "-" for form in range(3)]
            ends = " ".join(f"{key} {counts['hand 2'][key]}/{counts['hand 3'][key]}" for key in mine)
            yield f"  r{ring} {''.join(signs):<11} {found[0]:<18} {found[1]:<18} {found[2]:<18} {ends}"


def measures(args: argparse.Namespace) -> Iterator[str]:
    yield f"measures of above_common (module, Measure) | nulls of wheels {WHEEL_DRAWS} draws, of the text {TEXT_DRAWS}"
    yield "per null: the drawn wheel minus the mean of the null (above how many of its draws)"
    for stretch, clean, text, words, seams in texts(args):
        table = above.kept_table(drawn(), words.keys)
        excess = above.excess_of(text, above.null_rng("lines", 0, text.name))
        yield ""
        yield (
            f"== {stretch} | {clean} | {len(text)} words, {len(seams.end)} neighbours, with an end and a start "
            f"{int(seams.keyed.sum())}, yq {int((seams.yq & seams.keyed).sum())} | positive excess of the book's "
            f"table {excess.total:.0f} neighbours"
        )
        yield f"   {above.source_line(stretch)}"
        for form in args.forms:
            text_measures = above.measured(table, form, seams, excess)
            yield (
                f"  form {form} | turn of the hand {above.hand_turn(table, form, seams)} | excess on kept "
                f"{text_measures['excess on kept']:.3f}, neighbours kept {text_measures['neighbours kept']:.3f}"
            )
            yield f"    {'measure':<14} {'drawn':>7}  " + "  ".join(f"{null:>19}" for null in above.NULLS)
            nulls = {
                null: [
                    above.null_measured(null, draw, text, words, form, table, excess) for draw in range(draws_of(null))
                ]
                for null in above.NULLS
            }
            for measure in above.MEASURES:
                cells = [against(text_measures[measure], [one[measure] for one in nulls[null]]) for null in above.NULLS]
                yield f"    {measure:<14} {text_measures[measure]:>+7.3f}  " + "  ".join(
                    f"{cell:>19}" for cell in cells
                )


def carriers(args: argparse.Namespace) -> Iterator[str]:
    yield "the kept seams of the held-out pages by (end -> start), each wheel at its own turn of the hand"
    yield f"drawn count / mean count of the null over {WHEEL_DRAWS} draws; the {CARRIED} largest differences either way"
    for stretch, clean, text, words, seams in texts(args):
        held = seams.held[seams.keyed]
        table = above.kept_table(drawn(), words.keys)
        for form in args.forms:
            turn = above.hand_turn(table, form, seams)
            mine = above.kept_by_keys(table, form, seams, turn, held)
            for null in CARRIER_NULLS:
                mean: collections.Counter = collections.Counter()
                for draw in range(WHEEL_DRAWS):
                    dealt = above.wheel_table(null, draw, words.keys)
                    mean.update(above.kept_by_keys(dealt, form, seams, above.hand_turn(dealt, form, seams), held))
                rows = sorted(
                    ((mine[pair] - mean[pair] / WHEEL_DRAWS, pair) for pair in set(mine) | set(mean)), reverse=True
                )
                yield ""
                yield (
                    f"== {stretch} | {clean} | form {form} | drawn turn {turn} | against {null}: "
                    f"{sum(mine.values())} kept against {sum(mean.values()) / WHEEL_DRAWS:.1f} of {int(held.sum())}"
                )
                for title, part in (("more on the drawn wheel", rows[:CARRIED]), ("less", rows[::-1][:CARRIED])):
                    yield f"  {title}: " + "; ".join(
                        f"-{words.keys.ends[end]} > {words.keys.starts[start]}- {mine[(end, start)]} / {mean[(end, start)] / WHEEL_DRAWS:.1f}"
                        for _, (end, start) in part
                    )


def four_pairs(args: argparse.Namespace) -> Iterator[str]:
    discs = drawn()
    lies = above.above(discs)
    outer = ["".join(signs) for signs in discs.items(two_discs.OUTER_RING)]
    inner = above.inner_items(discs)
    yield "the four pairs of fact I441 on the drawn wheel: what lies above the items of the end, and whether an item of the wanted stem is among it"
    yield "core on `k` = an item of ring 1 that begins with k, ok or qok; ring 1 has no item that begins with ch: " + (
        " ".join(name for name in outer if name.startswith("ch")) or "none"
    )
    for turn in PAIR_TURNS:
        for form in args.forms:
            yield ""
            yield f"turn {turn} | form {form}"
            met = met_above(turn, form)
            for end, names in PAIR_ENDS.items():
                for at, (ring, _, signs) in enumerate(inner):
                    if "".join(signs) in names:
                        found = [outer[o] for o in np.flatnonzero(lies[turn, above.FORMS.index(form), at])]
                        yield f"    {end:<5} r{ring} {''.join(signs):<9} under {' '.join(found) or '-'}"
            yield "  foretold: " + "; ".join(
                f"{name} {'yes (' + ' '.join(sorted(hit)) + ')' if (hit := {item for item in met[end] if item.startswith(stems)}) else 'no'}"
                for name, (end, stems) in WANTED.items()
            )

    yield ""
    yield "over all 68 turns: at how many a pair is foretold, and with `-y > q` at the same turn"
    for form in args.forms:
        told = {
            name: np.array(
                [any(item.startswith(stems) for item in met_above(turn, form)[end]) for turn in range(above.PLACES)]
            )
            for name, (end, stems) in WANTED.items()
        }
        yield f"  form {form}: " + "; ".join(
            f"{name} {int(hit.sum())} (with -y > q {int((hit & told['-y > q']).sum())})" for name, hit in told.items()
        )
        yield f"    -y > q at turns {' '.join(map(str, np.flatnonzero(told['-y > q'])))}"


@functools.cache
def met_above(turn: int, form: str) -> dict[str, frozenset[str]]:
    """Per end of PAIR_ENDS the items of ring 1 that lie above any of its inner items at a turn."""
    discs = drawn()
    lies = above.above(discs)[turn, above.FORMS.index(form)]
    outer = ["".join(signs) for signs in discs.items(two_discs.OUTER_RING)]
    return {
        end: frozenset(
            outer[o]
            for at, (_, _, signs) in enumerate(above.inner_items(discs))
            if "".join(signs) in names
            for o in np.flatnonzero(lies[at])
        )
        for end, names in PAIR_ENDS.items()
    }


def shown(args: argparse.Namespace) -> Iterator[str]:
    discs = drawn()
    lies = above.above(discs)
    outer = ["".join(signs) for signs in discs.items(two_discs.OUTER_RING)]
    inner = ["".join(signs) for _, _, signs in above.inner_items(discs)]
    tails, heads = above.tails_of(discs), above.heads_of(discs)
    text = above.manuscript(above.TUTORIAL, "raw")
    words = above.worded(text, discs)
    seams = above.seams_of(text, words)
    table = above.kept_table(discs, words.keys)
    ends, starts = above.word_keys(text, discs)

    yield "lines word by word (raw text): the end of the word before and its inner items, what lies above them, what stands"
    yield "per line the turn that keeps most seams of its paragraph; `under` = the same among the turns that lay oteeody under qokar"
    for form in args.forms:
        found = above.kept(table, form, seams)
        keyed = np.flatnonzero(seams.keyed)
        under = above.under_turns(discs, form)
        for locus in SHOWN[above.TUTORIAL]:
            at_line = [at for at, one in enumerate(text.loci) if one == locus]
            mine = seams.paragraph[keyed] == text.paragraph[at_line[0]]
            sums = found[:, mine].sum(axis=1)
            turn, under_turn = int(sums.argmax()), int(under[sums[under].argmax()])
            yield ""
            yield (
                f"{locus} | form {form} | paragraph: best turn {turn} keeps {int(sums[turn])} of {int(mine.sum())}, "
                f"under turn {under_turn} keeps {int(sums[under_turn])}"
            )
            for at in at_line[1:]:
                before, word = "".join(text.units[at - 1]), "".join(text.units[at])
                if not ends[at - 1] or not starts[at]:
                    why = "no end on the inner disc" if not ends[at - 1] else "no start on ring 1"
                    yield f"    {before:<12} -{ends[at - 1] or '?':<6} > {word:<12} {starts[at] or '?':<6}- | {why}"
                    continue

                below = sorted(tails[ends[at - 1]])
                for name, one in (("best", turn), ("under", under_turn))[: 1 + (turn != under_turn)]:
                    over = sorted(
                        {o for item in below for o in np.flatnonzero(lies[one, above.FORMS.index(form), item])}
                    )
                    kept = bool(set(over) & heads[starts[at]])
                    yield (
                        f"    {before:<12} -{ends[at - 1]:<6} > {word:<12} {starts[at]:<6}- | {name:<5} {one:>2} | "
                        f"{'KEPT' if kept else 'no  '} | end of {' '.join(sorted({inner[item] for item in below}))} | "
                        f"above: {' '.join(outer[o] for o in over) or '-'}"
                    )


def reader(args: argparse.Namespace) -> Iterator[str]:
    discs = drawn()
    yield "an outside reader's forecast, reproduced: the seams without `-y` > `q-` on the cleaned text"
    yield f"the share of them kept, drawn wheel against {READER_DRAWS} draws of a null of wheels: above how many draws the drawn wheel stands"
    yield "under = the turns that lay the form's point of oteeody under qokar on the wheel itself; 61-65 = those turns on the drawn wheel against `under` of the null"
    for hand in HANDS:
        text = above.manuscript(hand, "clean")
        words = above.worded(text, discs)
        seams = above.seams_of(text, words)
        table = above.kept_table(discs, words.keys)
        rest = int((seams.keyed & ~seams.yq).sum())
        yield ""
        yield f"== {hand} | {len(seams.end)} neighbours inside lines, with an end and a start {int(seams.keyed.sum())}, of them rest {rest}"
        yield "   " + follows(text)
        for form in args.forms:
            under = above.under_turns(discs, form)
            at_under, everywhere = above.rest_shares(table, form, seams, under)
            fixed = above.rest_shares(table, form, seams, np.array(READER_TURNS))[0]
            yield f"  form {form} | drawn under turns {' '.join(map(str, under))}: {at_under:.3f} | turns 61-65: {fixed:.3f} | all turns: {everywhere:.3f}"
            for null in READER_NULLS:
                drawn_shares = []
                for draw in range(READER_DRAWS):
                    dealt = beat.wheel(null, draw)
                    drawn_shares.append(
                        above.rest_shares(
                            above.wheel_table(null, draw, words.keys), form, seams, above.under_turns(dealt, form)
                        )
                    )
                null_under, null_all = (np.array(column) for column in zip(*drawn_shares))
                yield (
                    f"    {null:<11} under {against(at_under, null_under)} | 61-65 {against(fixed, null_under)} | "
                    f"all turns {against(everywhere, null_all)}"
                )


def follows(text) -> str:
    """How often a word on `ch-` or `sh-` stands after a word on `-n` and on `-l` inside a line."""
    inside = above.seam.inside_lines(text.line)
    counts = collections.Counter(
        ("".join(text.units[at])[-1], text.units[at + 1][0])
        for at in inside
        if text.units[at + 1][0] in ("ch", "sh") and "".join(text.units[at])[-1] in "nl"
    )
    return "after -n: ch- {} sh- {} | after -l: ch- {} sh- {}".format(
        counts[("n", "ch")], counts[("n", "sh")], counts[("l", "ch")], counts[("l", "sh")]
    )


def texts(args: argparse.Namespace) -> Iterator[tuple]:
    for stretch in args.stretches:
        for clean in args.clean:
            text = above.manuscript(stretch, clean)
            words = above.worded(text, drawn())
            yield stretch, clean, text, words, above.seams_of(text, words)


@functools.cache
def drawn() -> two_discs.Discs:
    return two_discs.Discs.drawn()


@functools.cache
def end_counts(stretch: str) -> collections.Counter:
    return collections.Counter(above.word_keys(above.manuscript(stretch, "clean"), drawn())[0])


def draws_of(null: str) -> int:
    return WHEEL_DRAWS if null in above.WHEEL_NULLS else TEXT_DRAWS


def against(value: float, null: list[float] | np.ndarray) -> str:
    """The value minus the mean of the null and above how many of its draws it stands; `-` where either is undefined."""
    null = np.asarray(null, dtype=float)
    if np.isnan(value) or np.isnan(null).all():
        return "-"
    return f"{value - np.nanmean(null):+.3f} ({int((value > null).sum())} of {len(null)})"


TABLES = {
    "table": predictions,
    "measure": measures,
    "carriers": carriers,
    "pairs": four_pairs,
    "show": shown,
    "reader": reader,
}

if __name__ == "__main__":
    main()
