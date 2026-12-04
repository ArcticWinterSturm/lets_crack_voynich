"""
Is the ending of a word (`dy` against `y`) a choice per word, or a setting held along a stretch of text and switched
by a jump? Hypothesis (a colleague's, not measured before): the ending is not a choice per word but a setting (which
piece of the item is under the mark), held along a stretch and switched by a jump, not by a drift; then there is no
message in the ending. The cheaper reading that has to fall first: the ending goes with the stem of the word after
(I414) and a "stretch" is a stretch of the same neighbours; so the verdict is read over the null that holds the stem
after.

Measure   ending_common.py: pairs of words of the same free stem on a page, their agreement in the ending by distance
          and by the break between them, in the shape of meze_line_unit.py (the tool of I394), whose `pooled` is
          called as it is. Values: hold, the drops at a line's and at a paragraph's break at the same distance, the
          fall with distance.
Nulls     by the same code, the endings dealt among the words of the same stem within the page: a (no more held),
          n (the same stem after; the verdict), s (the same place in the line and seam), sn (the same stem before
          and after).
Control   box.control, registered before the manuscript: planted texts on the words, stems and shape of B hand 2
          (ending_common, Plants), 5 % local slips, 20 of each: a choice per word must be read as a choice, a jump
          as a jump, a drift as a drift.
Merged    what the level merges (stem_common); the first reading of a word; the two families of endings (`y` /
          `dy`, `ain` / `aiin`) are never mixed.

Run from data/ (README of data/results/2026-12-04_ending_held_by_stretch has every line):
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part counts
"""

from __future__ import annotations

import math
import random
import argparse
import statistics
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import ending_common as endings
import edit_capacity as capacity
from box import control
from box import sources

SEED = 120405
ROWS_DIR = "results/2026-12-04_ending_held_by_stretch"
UNITS = {"B hand 2": ("B", "2"), "B hand 3": ("B", "3"), "B hands 2 and 3": ("B", "23"), "A hand 1": ("A", "1")}
MAIN_UNIT = "B hand 2"
MAIN_LEVEL = "N4"
MAIN_FAMILY = "y"
LEVELS = ("N4", "N3")
PARTS = ("counts", "plants-1", "plants-2", "plants-3", "manuscript")
PLANT_ROWS = tuple(f"rows_{part}.json" for part in PARTS[1:4])
DRAWS = 1000
PLANT_DRAWS = 200
PLANTS = 20
POWER = 18
SEEN = 0.01
SHAPE = 0.05
REPEAT = 0.1
SPREAD = 2.0
HIDDEN = 25
WEAK_HOLDS = (0.5, 0.3)
WEAK_SPREAD = 1.0
STEPS = (2, 4)
JUMPS = tuple(f"jump {stretch}" for stretch in endings.STRETCHES)
DRIFTS = tuple(f"drift {stretch}" for stretch in endings.STRETCHES)
WORDS = {
    "choice": "A CHOICE PER WORD",
    "jump": "HELD ALONG A STRETCH WITH A JUMP",
    "drift": "A DRIFT",
    "undecided": "UNDECIDED",
}


@dataclass(frozen=True)
class Case:
    """A text to measure: the pairs of a family at a level, against `nulls`, `draws` times; curve: keep the table too."""

    corpus: edit.Corpus
    level: str = MAIN_LEVEL
    family: str = MAIN_FAMILY
    skip: str = "nothing"
    nulls: tuple[str, ...] = ("a", "n")
    draws: int = PLANT_DRAWS
    curve: bool = False


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=PARTS, required=True)
    parser.add_argument("--rows-dir", default=ROWS_DIR, help="where the rows of the parts are kept")
    args = parser.parse_args()

    texts = {name: sources.pages(language=language, hands=hands) for name, (language, hands) in UNITS.items()}
    shape = edit.manuscript_corpus(MAIN_UNIT, texts[MAIN_UNIT])
    run = control.Control(
        "ending_held_by_stretch", registered_rule(), measure, seed=SEED, script=__file__, streams="row"
    )
    print(sources.banner(*texts.values()))
    print(
        run.header(
            f"family modules: ending_common.py sha256 {capacity.sha(endings.__file__)}, meze_line_unit.py sha256"
            f" {capacity.sha(endings.line_unit.__file__)}"
        )
    )
    print(f"\nPART {args.part}")

    rows_dir = Path(args.rows_dir)
    if args.part == "counts":
        counts_part(texts)
        return

    if args.part == "manuscript":
        for name in PLANT_ROWS:
            run.rows.extend(capacity.kept_rows(rows_dir / name, run.sha))
    known = len(run.rows)
    if args.part == "manuscript":
        manuscript_part(run, texts)
    else:
        plants_part(run, args.part, shape)

    capacity.keep_rows(rows_dir / f"rows_{args.part}.json", run.sha, run.rows[known:])
    verdict = run.verdict()
    print(run.report(verdict))
    if args.part == "manuscript":
        print(gate(run, verdict))


def registered_rule() -> control.Rule:
    return control.Rule(
        holds="jump >= 1",
        checks=(
            control.Check("choice is a choice", ("choice",), "choice >= 1", "at least 0.9"),
            control.Check("choice is not held", ("choice",), "held >= 1", "at most 0.1"),
            *(control.Check(f"{name} is a jump", (name,), "jump >= 1", "at least 0.9") for name in JUMPS),
            *(control.Check(f"{name} is a drift", (name,), "drift >= 1", "at least 0.9") for name in DRIFTS),
            *(control.Check(f"{name} is not a jump", (name,), "jump >= 1", "at most 0.1") for name in DRIFTS),
        ),
        power=None,
        show=("pairs", "hold", "hold mean n", "hold p n", "drops b", "drops p b", "distance fall p n", "jump", "drift"),
        prediction=(
            "Question: is the ending of a word (dy against y) a choice per word, or a setting held along a stretch of"
            " text and switched by a jump? Hypothesis under test: a setting, held along a stretch and switched by a"
            " jump, not by a drift. The cheaper reading that has to fall first: the ending goes with the stem of the"
            " word after (I414), a stretch is a stretch of the same neighbours; so what is held is read over null n."
            " Main variant (one, fixed here): unit B hand 2, stem N4, family y (stems written with both y and dy),"
            " pairs of words of the same stem on one page 1 to 10 words apart, in the table of meze_line_unit.py"
            " (I394) with the stem as a condition. Values: hold = the share of pairs with the same ending at"
            " distances 2 to 10; line drop = meze_line_unit.pooled(one line, across a line's break, own_page),"
            " paragraph drop = the same call (across a line's break, across a paragraph's break) on distances 1 to 30"
            " in steps of 3, both of the agreement over what two words of that stem drawn from the page would have;"
            " drops = the larger of the two in spreads of the null; distance fall = the share at 2 to 10 minus the"
            " share at 21 to 60 words on the page. Nulls by the same code. Endings dealt among the words of the same"
            " stem within the page: a no more held, n the same stem after, s the same place in the line and the same"
            " first unit of the word after, sn the same stem before and after. Null b for the drops: nothing dealt,"
            " the breaks of lines and paragraphs of every page shifted along its words by a random number of words"
            " (it keeps what is held and takes away only where the breaks stand). 1000 draws for the manuscript, 200"
            " for planted texts; p = (1 + nulls >= value) / (1 + draws)."
            " Verdict in words at the main variant: 'A CHOICE PER WORD' when hold has p > 0.05 over null n; 'HELD"
            " ALONG A STRETCH WITH A JUMP' when hold has p <= 0.01 over null n and drops has p <= 0.01 over null b;"
            " 'A DRIFT' when hold has p <= 0.01 over null n, drops has p > 0.01 over null b and distance fall has"
            " p <= 0.05 over null n; UNDECIDED otherwise. What the words do not say: a jump whose stretches do not"
            " start with a line, and a setting followed too loosely for its drop to be seen, are read as a drift"
            " (shown as `hidden` and as the jumps at hold 0.5 and 0.3): 'jump' means a jump at a line's or a"
            " paragraph's start, 'drift' means held, local and not dropping at the breaks. Beside, no verdict: nulls"
            " a, s and sn (if the main word says held and null sn or s takes the hold, the report says so), the"
            " drops over null n, B hand 3, B hands 2 and 3, A hand 1, stem N3, the family ain / aiin apart, pairs"
            " without the first and last words of lines, pairs without first lines of paragraphs (I395: the first"
            " line of a paragraph is another regime, a paragraph drop can be that), near (neighbours in a line),"
            " unanimous groups of five. Control on the words, stems and shape of B hand 2, 20 texts of each: choice"
            " (a word of null n, then the ending of the word before repeated at 0.1, over the strength of I413)"
            " read as a choice in at least 18 and held in at most 2; jump line, jump 3 lines, jump paragraph (hold"
            " 1, 5 % local slips) each read as a jump in at least 18; drift line, drift 3 lines, drift paragraph"
            " (the logit of the share of the long ending walks with a memory of one line, three lines, one"
            " paragraph of words, spread 2, 5 % slips) each read as a drift in at least 18 and as a jump in at most"
            " 2. Shown, no check: choice at repeat 0.3 and 0, hidden (stretches of 25 words blind to the lines),"
            " jumps at hold 0.5 and 0.3, drifts at spread 1, and the six jumps and drifts on every 2nd and every 4th"
            " page (the size the measure needs). Counts first: a unit is measured only when it has at least as many"
            " pairs as the smallest size at which all six are read right in 18 of 20; otherwise it is not measured"
            " and the report says so. Expected before the run (planted texts and counts only): hand 2 has 2377"
            " pairs, 103 of them across a paragraph's break within 10 words and 944 within 30; lines with five words"
            " of one stem are 8 in hand 2, so a line cannot be judged by its unanimity and the pairs carry the"
            " measure; a planted jump stands at hold 0.67 to 0.93 against 0.61 to 0.80 of null n, which can move the"
            " ending of 46 % of the words; I413 and I394 say the manuscript holds the ending weakly (about one point"
            " of agreement), so the expected word is A CHOICE PER WORD or A DRIFT, and a setting followed at 0.3 is"
            " expected to be under the reach of the measure."
        ),
        changes=(
            "built on planted texts and on counts of stems and pairs only; no agreement of endings of the manuscript"
            " was measured by this code before. Two probes of one planted text of each kind (100 draws) and three"
            " pilots of the 140 registered planted texts came first. After the first probe the paragraph drop was"
            " moved from distances 1 to 10 (103 pairs across a paragraph's break) to 1 to 30 in steps of 3, and a"
            " fall with distance inside classes of breaks, which did not see the planted drifts, was replaced by the"
            " fall between 2 to 10 and 21 to 60 words. After the second the two drops were joined into one test."
            " Pilot 1 (drops over null n, p <= 0.01 for a jump, p > 0.1 for a drift): jump 3 lines read as a jump"
            " in 15 of 20, the drifts as drifts in 12 to 15 of 20; a threshold could not mend it (at 0.05 a drift of"
            " one line was a jump in 4 of 20), because what is held clusters the agreements and a dealing of endings"
            " shows a drop narrower than it is. So the drops got their own null b (shifted breaks). Pilot 2: jumps"
            " 20 of 20 each, drifts as jumps 0 to 1 of 20, drifts as drifts 17, 17, 19 (their drops leaned up:"
            " pairs in a line and across a break are not of the same stems). The drops were moved to the agreement"
            " over the page's own (own_page of the tool). Pilot 3: the same counts, the p of the drops of the"
            " drifts now spread evenly; the band 0.01 to 0.05 between jump and drift, which takes 1 to 2 texts of 20"
            " by chance alone, was dropped, and the limit of the choice moved from 0.1 to 0.05 (18 of 20 is what a"
            " true null gives at 0.1). The families of endings were split before the registration: the main"
            " variant is y / dy, ain / aiin is a row beside."
        ),
    )


def measure(case: Case, rng: random.Random) -> dict:
    field = endings.field_of(case.corpus, case.level)
    gauge = endings.gauge_of(field, case.family, case.skip)
    draws = np.random.default_rng(rng.getrandbits(64))
    out: dict[str, float] = {**endings.sizes(gauge), **endings.measured(gauge, case.nulls, case.draws, draws)}
    out.update(words_of(out))
    if case.curve:
        out.update(curve_values(gauge, draws))
    return out


def words_of(values: dict) -> dict[str, int]:
    """The word of the registration as flags: the hold and the fall over null n, the drops over null b."""
    hold, both, fall = values["hold p n"], values["drops p b"], values["distance fall p n"]
    held = hold <= SEEN
    return {
        "held": int(held),
        "choice": int(hold > SHAPE),
        "jump": int(held and both <= SEEN),
        "drift": int(held and both > SEEN and fall <= SHAPE),
    }


def word_of(values: dict) -> str:
    return next((name for name in ("choice", "jump", "drift") if values[name]), "undecided")


def curve_values(gauge: endings.Gauge, rng: np.random.Generator, draws: int = 200) -> dict[str, float]:
    """The table by kind and distance: pairs, the share with the same ending, and the mean of null n."""
    field = gauge.field
    out = {}
    for wide in (False, True):
        real = gauge.counts(field.long, wide)
        dealt = np.mean(
            [gauge.counts(field.long[endings.phrases.dealt(field.groups["n"], rng)], wide) for _ in range(draws)],
            axis=0,
        )
        for k, kind in enumerate(endings.KINDS):
            for d in range(1, endings.DISTANCES + 1):
                tag = f"{'wide' if wide else 'curve'} {kind} {d}"
                out[f"{tag} pairs"] = int(real[k, d, 1])
                out[f"{tag} share"] = float(real[k, d, 0] / real[k, d, 1]) if real[k, d, 1] else math.nan
                out[f"{tag} null n"] = float(dealt[k, d, 0] / real[k, d, 1]) if real[k, d, 1] else math.nan
    return out


def counts_part(texts: dict) -> None:
    """How much there is to count with, stems only: no ending is compared."""
    print(
        "COUNTS (stems only; which stems are free is read from the list of endings a stem takes, no ending is"
        f" compared). segments with {endings.LEAST} words or more of one stem: segments / (segment, stem) groups."
        f" pairs = words of the same free stem on a page; near = 1 to {endings.DISTANCES} words apart, wide = 1 to"
        f" {endings.WIDE}, beyond = {endings.BEYOND} to {endings.FAR}; by kind: one line / across a line's break /"
        " across a paragraph's break."
    )
    for name, text in texts.items():
        corpus = edit.manuscript_corpus(name, text)
        for level in LEVELS:
            print(counts_block(corpus, level))
    shape = edit.manuscript_corpus(MAIN_UNIT, texts[MAIN_UNIT])
    for step in STEPS:
        print(counts_block(endings.every_nth_page(shape, step), MAIN_LEVEL, f" (every {step}. page)"))


def counts_block(corpus: edit.Corpus, level: str, note: str = "") -> str:
    field = endings.field_of(corpus, level)
    head = (
        f"\n{corpus.name}{note}, stem {level}: {len(field.stem)} words, {len(set(field.line.tolist()))} lines,"
        f" {len(set(field.paragraph.tolist()))} paragraphs, {len(set(field.page.tolist()))} pages"
    )
    lines = [head]
    cells = []
    for segment in endings.SEGMENTS:
        found, groups = endings.stem_group_count(field, segment)
        cells.append(f"{segment} {found} / {groups}")
    lines.append(f"  segments with {endings.LEAST}+ words of one stem: " + ", ".join(cells))
    for family in endings.FAMILIES:
        gauge = endings.gauge_of(field, family)
        size = endings.sizes(gauge)
        usable = endings.usable_words(field, family)
        lines.append(
            f"  family {family}: {len(set(field.stem[usable].tolist()))} free stems, {int(usable.sum())} words; pairs"
            f" near {size['pairs']} ({' / '.join(str(size[f'pairs {kind}']) for kind in endings.KINDS)}), wide"
            f" {' / '.join(str(size[f'pairs wide {kind}']) for kind in endings.KINDS)}, beyond {size['pairs beyond']};"
            f" groups of {endings.LEAST}+ free words of one stem: "
            + ", ".join(f"{segment} {size[f'groups {segment}']}" for segment in endings.SEGMENTS)
        )
    return "\n".join(lines)


def lengths_of(shape: edit.Corpus) -> dict[str, float]:
    """The mean number of words of a line, of three lines and of a paragraph of the shape."""
    words = len(shape.tokens)
    line = words / len({token.line for token in shape.tokens})
    return {"line": line, "3 lines": 3 * line, "paragraph": words / len({token.paragraph for token in shape.tokens})}


def planted(
    run: control.Control, kind: str, k: int, shape: edit.Corpus, hold: float = 1.0, spread: float = SPREAD
) -> edit.Corpus:
    """
    A planted text of a registered kind on `shape`.

    Raises:
        ValueError: A kind that is neither a jump nor a drift.
    """
    rng = run.stream("plant", kind, hold, spread, len(shape.tokens), k)
    family, stretch = kind.split(" ", 1)
    if family == "jump":
        return endings.jump(kind, shape, endings.stretch_keys(shape, stretch), hold, rng)
    if family != "drift":
        raise ValueError(f"unknown plant {kind!r}")
    return endings.drift(kind, shape, lengths_of(shape)[stretch], spread, rng)


def plants_part(run: control.Control, part: str, shape: edit.Corpus) -> None:
    found = lengths_of(shape)
    print(
        f"PLANTS on the words, stems and shape of {MAIN_UNIT}: {len(shape.tokens)} words; stem {MAIN_LEVEL}, family"
        f" {MAIN_FAMILY}; {PLANT_DRAWS} draws a null; words of a line {found['line']:.1f}, of three"
        f" {found['3 lines']:.1f}, of a paragraph {found['paragraph']:.1f}; word = the word of the registration"
    )
    for k in range(PLANTS):
        if part == "plants-1":
            text = endings.choice("choice", shape, REPEAT, run.stream("plant", "choice", REPEAT, k))
            planted_row(run, "choice", k, Case(text))
            for kind in (*JUMPS, *DRIFTS):
                planted_row(run, kind, k, Case(planted(run, kind, k, shape)))
        elif part == "plants-2":
            for repeat in (0.3, 0.0):
                text = endings.choice("choice", shape, repeat, run.stream("plant", "choice", repeat, k))
                planted_row(run, f"choice at repeat {repeat}", k, Case(text))
            rng = run.stream("plant", "hidden", k)
            text = endings.jump("hidden", shape, endings.hidden_keys(shape, HIDDEN, rng), 1.0, rng)
            planted_row(run, f"hidden {HIDDEN}", k, Case(text))
            for kind in JUMPS:
                for hold in WEAK_HOLDS:
                    planted_row(run, f"{kind} at hold {hold}", k, Case(planted(run, kind, k, shape, hold=hold)))
            for kind in DRIFTS:
                text = planted(run, kind, k, shape, spread=WEAK_SPREAD)
                planted_row(run, f"{kind} at spread {WEAK_SPREAD}", k, Case(text))
        else:
            for step in STEPS:
                thin = endings.every_nth_page(shape, step)
                for kind in (*JUMPS, *DRIFTS):
                    planted_row(run, f"{kind} on every {step}. page", k, Case(planted(run, kind, k, thin)))


def planted_row(run: control.Control, name: str, k: int, case: Case) -> None:
    values = run.candidate(name, f"draw {k}", case).values
    print(f"  {name:34} draw {k:<3} {value_line(values, ('a', 'n'))}", flush=True)


def value_line(values: dict, nulls: tuple[str, ...]) -> str:
    cells = [f"pairs {values['pairs']}"]
    for name in ("near", "hold", "line drop", "paragraph drop", "distance fall"):
        of_nulls = ", ".join(
            f"{null} {values[f'{name} mean {null}']:+.3f} (p {values[f'{name} p {null}']:.3f})" for null in nulls
        )
        cells.append(f"{name} {values[name]:+.3f}: {of_nulls}")
    cells.append(
        "drops "
        + ", ".join(
            f"{null} {values[f'drops {null}']:+.1f} (p {values[f'drops p {null}']:.3f})" for null in (*nulls, "b")
        )
    )
    return " | ".join(cells) + f" | {WORDS[word_of(values)]}"


def needed_pairs(run: control.Control) -> tuple[int | None, list[str]]:
    """
    The smallest size at which the six registered jumps and drifts are all read right in POWER of PLANTS.

    Returns:
        The median number of pairs of the planted texts of that size (None: at no size), and a line per size.
    """
    sizes = {"every page": "", **{f"every {step}. page": f" on every {step}. page" for step in STEPS}}
    needed, lines = None, []
    for label, tail in sizes.items():
        right, pairs = [], []
        for kind in (*JUMPS, *DRIFTS):
            rows = [row.values for row in run.rows if row.kind == "candidate" and row.name == kind + tail]
            right.append(sum(row[kind.split(" ", 1)[0]] for row in rows))
            pairs.extend(row["pairs"] for row in rows)
        size = int(statistics.median(pairs))
        lines.append(
            f"  {label}: {size} pairs; read right of {PLANTS}: "
            + ", ".join(f"{kind} {n}" for kind, n in zip((*JUMPS, *DRIFTS), right))
        )
        if min(right) >= POWER:
            needed = size
    return needed, lines


def manuscript_part(run: control.Control, texts: dict) -> None:
    failed = run.verdict().failed
    if failed:
        print(f"THE CONTROL FAILED ({', '.join(failed)}): THE MANUSCRIPT IS NOT MEASURED")
        return

    needed, lines = needed_pairs(run)
    print("COUNTS GATE: the size the measure needs (planted texts, every kind read right in at least 18 of 20)")
    print("\n".join(lines))
    if needed is None:
        print("COUNTS GATE: at no size are all six read right; THE MANUSCRIPT IS NOT MEASURED")
        return

    print(f"COUNTS GATE: a unit is measured when it has at least {needed} pairs")
    nulls = endings.NULLS
    rows = [(MAIN_UNIT, MAIN_LEVEL, MAIN_FAMILY, "nothing")]
    rows += [(name, MAIN_LEVEL, MAIN_FAMILY, "nothing") for name in UNITS if name != MAIN_UNIT]
    rows += [(name, "N3", MAIN_FAMILY, "nothing") for name in UNITS]
    rows += [(name, MAIN_LEVEL, "ain", "nothing") for name in UNITS]
    rows += [(MAIN_UNIT, MAIN_LEVEL, MAIN_FAMILY, skip) for skip in endings.SKIPS[1:]]
    for name, level, family, skip in rows:
        corpus = edit.manuscript_corpus(name, texts[name])
        label = f"{name} {level} {family}" + (f" without {skip}" if skip != "nothing" else "")
        size = endings.sizes(endings.gauge_of(endings.field_of(corpus, level), family, skip))["pairs"]
        if size < needed:
            print(f"\nUNIT {label}: {size} pairs, fewer than {needed}: NOT MEASURED")
            continue

        case = Case(corpus, level, family, skip, nulls, DRAWS, curve=True)
        main = (name, level, family, skip) == rows[0]
        values = run.manuscript(label, case, verdict=main).values
        print(f"\nUNIT {label}{' (the main variant)' if main else ''}: {WORDS[word_of(values)]}")
        print(unit_table(values, nulls), flush=True)


def unit_table(values: dict, nulls: tuple[str, ...]) -> str:
    lines = [
        f"  pairs near {values['pairs']} ("
        + " / ".join(str(values[f"pairs {kind}"]) for kind in endings.KINDS)
        + f"), beyond {values['pairs beyond']}; groups of {endings.LEAST}+: "
        + ", ".join(f"{segment} {values[f'groups {segment}']}" for segment in endings.SEGMENTS)
        + "; movable "
        + ", ".join(f"{null} {values[f'movable {null}']:.2f}" for null in nulls)
    ]
    for name in endings.VALUES:
        cells = [f"{null} {values[f'{name} mean {null}']:+.4f} (p {values[f'{name} p {null}']:.3f})" for null in nulls]
        lines.append(f"    {name:20} {values[name]:+.4f}   nulls: " + ", ".join(cells))
    lines.append(
        f"    {'drops':20}           nulls: "
        + ", ".join(
            f"{null} {values[f'drops {null}']:+.2f} (p {values[f'drops p {null}']:.3f})" for null in (*nulls, "b")
        )
    )
    lines.append(
        "    over null b (breaks shifted): "
        + ", ".join(
            f"{name} {values[f'{name} mean b']:+.4f} (p {values[f'{name} p b']:.3f})"
            for name in ("line drop", "paragraph drop")
        )
    )
    for tag, step in (("curve", 1), ("wide", endings.STEP)):
        lines.append(f"    share of pairs with the same ending by distance (steps of {step}): share, null n, pairs")
        for kind in endings.KINDS:
            cells = []
            for d in range(1, endings.DISTANCES + 1):
                pairs = values[f"{tag} {kind} {d} pairs"]
                cells.append(
                    f"{values[f'{tag} {kind} {d} share']:.2f}/{values[f'{tag} {kind} {d} null n']:.2f}/{pairs}"
                    if pairs
                    else "-"
                )
            lines.append(f"      {kind:9} " + " ".join(cells))
    return "\n".join(lines)


def gate(run: control.Control, verdict) -> str:
    """The verdict in the words of the registration."""
    main = next((row.values for row in run.rows if row.kind == "manuscript"), None)
    if main is None:
        return "GATE: THE MANUSCRIPT WAS NOT MEASURED (too few pairs)"

    head = (
        f"GATE {MAIN_UNIT} {MAIN_LEVEL} {MAIN_FAMILY}, {main['pairs']} pairs: hold {main['hold']:.4f} against"
        f" {main['hold mean n']:.4f} of null n (p {main['hold p n']:.3f}); drops {main['drops b']:+.2f} over null b (p"
        f" {main['drops p b']:.3f}): line drop {main['line drop']:+.4f} against {main['line drop mean b']:+.4f} (p"
        f" {main['line drop p b']:.3f}), paragraph drop {main['paragraph drop']:+.4f} against"
        f" {main['paragraph drop mean b']:+.4f} (p {main['paragraph drop p b']:.3f}); distance fall"
        f" {main['distance fall']:+.4f} against {main['distance fall mean n']:+.4f} of null n (p"
        f" {main['distance fall p n']:.3f})"
    )
    lines = [head]
    lines.append(
        "  beside, the hold and the fall over the other nulls: "
        + "; ".join(
            f"{null}: hold {main[f'hold mean {null}']:.4f} (p {main[f'hold p {null}']:.3f}), fall p"
            f" {main[f'distance fall p {null}']:.3f}"
            for null in ("a", "s", "sn")
        )
    )
    word = "UNDECIDED (the control failed)" if verdict.word == "control failed" else WORDS[word_of(main)]
    lines.append(f"GATE: {word}")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
