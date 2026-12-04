"""
When the same run of consecutive stems stands at two places on DIFFERENT pages, do the adjustments (prefix, runs of
`e`, ending) agree there more often than chance? One question that tells two readings of "carrier stem and
adjustment" apart: H1 (the stem is a carrier, the message sits in the adjustment independently of it: agreement at
chance) and H2 (a letter is carried by stem and adjustment together, a repeated phrase is a repeated text: the
adjustments come back with the stems).

Measure   phrase_common.py: over all pairs of places of the same run of stems on different pages, `positions` = the
          share of positions with the same adjustment, `phrases` = the share of pairs with the same adjustment at
          every position. Axes: stem N4 and N3, runs of 2, 3 and 4 stems, B hand 2, B hand 3, B hands 2 and 3, A
          hand 1, the whole adjustment and each component, the scopes of phrase_common.
Nulls     by the same code: a = adjustments dealt among words of the same stem within the page, s = the same only
          among words with the same stem before. Beside: n (the same stem after), p (the same place in the line).
Control   box.control, registered before the manuscript: planted texts on the words, stems and shape of B hand 2
          (phrase_common, Plants); H1 must be silent, H2 must be seen, the mix and the power at the size of the
          manuscript are shown.
Merged    what the level merges (stem_common); the first reading of a word.

Run from data/ (README of data/results/2026-12-04_repeated_stem_runs has every line):
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part counts
"""

from __future__ import annotations

import math
import random
import argparse
import itertools
import statistics
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import phrase_common as phrases
import edit_capacity as capacity
from box import control
from box import sources
from analysis.stranka import bifolio_page_memory

SEED = 120404
ROWS_DIR = "results/2026-12-04_repeated_stem_runs"
UNITS = {"B hands 2 and 3": ("B", "23"), "B hand 2": ("B", "2"), "B hand 3": ("B", "3"), "A hand 1": ("A", "1")}
MAIN_UNIT = "B hands 2 and 3"
MAIN_LEVEL = "N4"
SIGN_ROWS = ("B hand 2 N4", "B hand 3 N4", "B hands 2 and 3 N3")
PLANT_UNIT = "B hand 2"
PARTS = ("counts", "plants-1", "plants-2", "plants-3", "plants-4", "manuscript", "beside")
PLANT_ROWS = tuple(f"rows_{part}.json" for part in PARTS[1:5])
DRAWS = 500
PLANT_DRAWS = 200
PLANT_LENGTHS = (3, 2)
CHANCE_DRAWS = 20
PLANTS = 20
POWER = 18
SEEN = 0.01
CHANCE = 0.1
BUDGETS = (100, 50, 25, 10)
COPIED = (0.02, 0.05, 0.1, 0.2)
LANGUAGE_TEXTS = 4
MAIN_VALUE = "other pages whole positions"
H1_KINDS = ("H1 uniform", "H1 drawn", "H1 line state")


@dataclass(frozen=True)
class Case:
    """
    A text to measure: its runs of `lengths` stems against `nulls`, `draws` times. full: every scope and component
    (else the main scope and the whole adjustment); budget: thin the runs to that many pairs of the main scope.
    """

    unit: phrases.Unit
    lengths: tuple[int, ...] = PLANT_LENGTHS
    nulls: tuple[str, ...] = phrases.NULLS
    draws: int = PLANT_DRAWS
    full: bool = False
    budget: int | None = None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=PARTS, required=True)
    parser.add_argument("--rows-dir", default=ROWS_DIR, help="where the rows of the parts are kept")
    args = parser.parse_args()

    texts = {name: sources.pages(language=language, hands=hands) for name, (language, hands) in UNITS.items()}
    shape = edit.manuscript_corpus(PLANT_UNIT, texts[PLANT_UNIT])
    latin = long_enough(len(shape.tokens))
    run = control.Control("repeated_stem_runs", registered_rule(), measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(*texts.values(), *(text.source for text in latin)))
    print(
        run.header(
            f"family modules: phrase_common.py sha256 {capacity.sha(phrases.__file__)}, edit_common.py sha256"
            f" {capacity.sha(edit.__file__)}"
        )
    )
    print(f"\nPART {args.part}")

    rows_dir = Path(args.rows_dir)
    order = PARTS.index(args.part)
    for name in PLANT_ROWS[: max(order - 1, 0)] if order < 5 else PLANT_ROWS:
        run.rows.extend(capacity.kept_rows(rows_dir / name, run.sha))
    known = len(run.rows)
    quire_of = {page: place.quire for page, place in bifolio_page_memory.bind().items()}

    if args.part == "counts":
        counts_part(run, texts, shape, latin, quire_of)
        return

    if args.part.startswith("plants"):
        plants_part(run, args.part, shape, latin, quire_of)
    elif args.part == "manuscript":
        for name in (MAIN_UNIT, "B hand 2", "B hand 3"):
            unit_rows(run, name, texts[name], quire_of)
    else:
        unit_rows(run, "A hand 1", texts["A hand 1"], quire_of)
        language_rows(run, shape, latin, quire_of)

    capacity.keep_rows(rows_dir / f"rows_{args.part}.json", run.sha, run.rows[known:])
    verdict = run.verdict()
    print(run.report(verdict))
    if args.part == "manuscript":
        print(gate(run, verdict))


def long_enough(size: int) -> list:
    """The first PLANTS Latin texts of box.sources that have at least `size` words."""
    found = [text for text in sources.corpora.texts("latin") if len(latin_words(text.name)) >= size]
    return found[:PLANTS]


def latin_words(name: str) -> list[str]:
    return next(sources.corpora.words("latin", only=name))


def registered_rule() -> control.Rule:
    return control.Rule(
        holds="L3 p both <= 0.01",
        checks=(
            control.Check("H2 seen, runs of 2", ("H2 chunk",), "L2 p both <= 0.01", "at least 0.9"),
            control.Check("H1 silent, runs of 3", H1_KINDS, "L3 p both <= 0.01", "at most 0.1"),
            control.Check("H1 silent, runs of 2", H1_KINDS, "L2 p both <= 0.01", "at most 0.1"),
        ),
        power=None,
        show=(
            "L3 pairs other pages",
            f"L3 {MAIN_VALUE}",
            f"L3 {MAIN_VALUE} mean a",
            "L3 p both",
            "L2 pairs other pages",
            f"L2 {MAIN_VALUE}",
            "L2 p both",
        ),
        prediction=(
            "Question: when the same run of consecutive stems of a line stands at two places on different pages, do"
            " the adjustments (prefix, runs of e, ending) agree there over chance? H1: the stem is a carrier and the"
            " message sits in the adjustment independently of it: agreement at chance. H2: a letter is carried by"
            " stem and adjustment together, a repeated phrase is a repeated text: the adjustments come back with the"
            " stems. Main value (one, fixed here): `positions` = the share of the positions with the same whole"
            " adjustment over all pairs of places of the same run of stems on different pages, runs not all of"
            " single-adjustment stems; unit B hands 2 and 3, stem N4, runs of 3 stems; runs of 2 when the planted"
            " H2 is seen at runs of 3 in fewer than 18 of 20 texts (that fallback is the rule, so runs of 3 are"
            " not a check of the control). Two places on the same page are not counted."
            " Nulls by the same code: a = the adjustments dealt among the words of the same stem within the page,"
            " s = the same only among words with the same stem before in the line; 500 draws for the manuscript,"
            " 200 for planted texts; p = (1 + nulls >= value) / (1 + draws); `p both` = the larger of p a and p s."
            " Verdict in words: 'H2: THE ADJUSTMENTS COME BACK WITH THE STEMS' when p both < 0.01 at the main"
            " variant and the excess over both nulls is positive in B hand 2 (N4), in B hand 3 (N4) and at N3 (B"
            " hands 2 and 3), at the same length; 'H1: THE ADJUSTMENTS DO NOT COME BACK WITH THE STEMS' when p a"
            " > 0.1 and p s > 0.1 and the planted H2 is seen in at least 18 of 20 texts at that length;"
            " UNDECIDED otherwise; 'THE TEST HAS NO POWER' when the planted H2 is seen in fewer than 18 of 20 at"
            " both lengths. Control on the words, stems and shape of B hand 2, 5 % local slips: H1 uniform, H1"
            " drawn (the stems stay, the adjustment is independent of the place) and H1 line state (a wanted word"
            " per stem held along the line at 0.3, no repeated text) seen in at most 10 % of 60 texts; H2 chunk (Latin cut into pieces of three letters, a table piece -> word of the hand by rank of"
            " frequency) seen in at least 18 of 20 at runs of 2; at runs of 3 it decides the main length. Planted texts"
            " are measured at runs of 3 and 2. Shown, no check: H2 word (the piece is a Latin"
            " word), the mix (half of the words of H2 redrawn), H2 chunk thinned to 100 / 50 / 25 / 10 pairs, and"
            " `copied`: on the very stems of B hand 2 with independent adjustments, a share 0.02 to 0.2 of the"
            " places of repeated runs of 3, and apart of runs of 2, copied from another page (the smallest share"
            " of repeated text the test sees at the size of the manuscript). Beside, no verdict: `phrases`, each component alone, N3, runs of"
            " 2 and 4, the hands apart, A hand 1, same page other line, pages of the same quire against other"
            " quires, nulls n (same stem after) and p (same place in the line), Latin itself cut into stem and"
            " ending. Variants printed for the manuscript: 2 levels x 3 lengths x 4 units x 4 components x 2"
            " measures x 4 scopes = 768 values; one p decides. Expected before the run (stems counted, no"
            " adjustment of the manuscript looked at): B hand 2 has more repeated runs of stems than the encoded"
            " Latin (runs of 3: 1344 pairs of places against about 200), because a few stems are very frequent; the"
            " planted H2 stands at positions 0.89 against 0.50 at runs of 3, the mix at 0.57 against 0.49. From the"
            " first registration (below): the main length is expected to be 2. `phrases`"
            " is lifted over null a by a state held along a line (I413) without any repeated text, `positions` is"
            " not, hence the verdict on `positions`. An adjustment that depends on the neighbouring stem (seam)"
            " lifts `positions` over null a without H2; null s holds the stem before, null n (beside) the stem"
            " after."
        ),
        changes=(
            "built on planted texts and on counts of stems only; no agreement of adjustments of the manuscript was"
            " measured by this code before. After the first look at the counts and at one planted text the nulls n"
            " and p were added beside and the `copied` text was added for the power at the size of the manuscript;"
            " after a probe of 12 planted texts with a state held along the line (positions over null a at p <="
            " 0.01 in 0 of 12 at hold 0.3 and 0.6, phrases in 2 of 12 at 0.6) that text was added to the checks."
            " The measure, the main variant and the verdict were not changed. A first registration (rule sha256"
            " 04870804...) measured the planted texts only, no manuscript (kept as first_plants_*_run.txt): H1"
            " seen in 0 of 60 texts at both lengths; H2 chunk seen in 20 of 20 at runs of 2 and in 16 of 20 at runs"
            " of 3 (against null a alone 20 of 20; null s can move 0.22 of the positions of the planted text, which"
            " has a median of 308 pairs). That registration listed 'H2 seen, runs of 3' among the checks of the"
            " box, against its own rule, which falls back to runs of 2 in that case: the box would have called the"
            " control failed whatever the manuscript says. The check was taken out; the rule of the verdict is word"
            " for word the same. Also since then: planted texts are measured at runs of 3 and 2 only (4 dropped),"
            " `copied` was added for runs of 2 (part plants-4), and the gate prints the other length beside."
        ),
    )


def measure(case: Case, rng: random.Random) -> dict:
    draws = np.random.default_rng(rng.getrandbits(64))
    groups = {null: phrases.null_groups(case.unit, null) for null in case.nulls}
    out: dict[str, float] = {}
    for length in case.lengths:
        runs = phrases.runs_of(case.unit, length)
        if case.budget is not None:
            runs = phrases.thinned(runs, case.budget, draws)
        out.update(length_values(case, runs, groups, draws))
    return out


def length_values(case: Case, runs: phrases.Runs, groups: dict[str, np.ndarray], draws: np.random.Generator) -> dict:
    """The values of one length of a case, every key starting with `L<length>`."""
    tag = f"L{runs.length}"
    pairs = phrases.scope_pairs(runs)
    out: dict[str, float] = {
        f"{tag} places": len(runs.start),
        f"{tag} runs": phrases.repeated_runs(runs),
        f"{tag} fixed runs": runs.fixed[0],
        f"{tag} fixed pairs": runs.fixed[1],
        **{f"{tag} pairs {scope}": pairs[scope] for scope in phrases.SCOPES},
        **{f"{tag} movable {null}": phrases.movable(group, runs) for null, group in groups.items()},
    }
    value = phrases.agreement(case.unit, runs)
    nulls = {
        null: np.array([phrases.agreement(case.unit, runs, phrases.dealt(group, draws)) for _ in range(case.draws)])
        for null, group in groups.items()
    }
    for (s, scope), (c, component), (m, name) in itertools.product(
        enumerate(phrases.SCOPES), enumerate(phrases.COMPONENTS), enumerate(phrases.MEASURES)
    ):
        if not case.full and (s or c):
            continue
        key = f"{tag} {scope} {component} {name}"
        out[key] = float(value[s, c, m])
        for null, found in nulls.items():
            of_null = found[:, s, c, m]
            out[f"{key} mean {null}"] = float(of_null.mean())
            out[f"{key} sd {null}"] = float(of_null.std(ddof=1))
            out[f"{key} p {null}"] = math.nan if math.isnan(out[key]) else phrases.p_value(out[key], of_null)
    main = f"{tag} {MAIN_VALUE}"
    out[f"{tag} p both"] = max(out[f"{main} p {null}"] for null in phrases.NULLS)
    for null in phrases.NULLS:
        out[f"{tag} excess {null}"] = out[main] - out[f"{main} mean {null}"]
    return out


def counts_part(run: control.Control, texts: dict, shape: edit.Corpus, latin: list, quire_of: dict) -> None:
    """How many runs of stems come back, in the manuscript, in Latin cut alike and in the planted H2; no adjustments."""
    print(
        "COUNTS of runs of consecutive stems of a line (stems only, no adjustment is compared). places = runs of that"
        " length in the text; runs on two pages = different runs that stand on two different pages or more; pairs ="
        " pairs of places of the same run; fixed = runs all of single-adjustment stems (left out of the measure,"
        " counted apart); chance = the same counts with the words dealt over the whole unit, mean of"
        f" {CHANCE_DRAWS} draws."
    )
    rng = np.random.default_rng(run.stream("counts").getrandbits(64))
    for name, text in texts.items():
        corpus = edit.manuscript_corpus(name, text)
        for level in phrases.LEVELS:
            unit = phrases.unit_of(corpus, level, quire_of)
            print(f"\n{name}, stem {level}: {len(unit.stem)} words, {len(set(unit.page.tolist()))} pages")
            for length in phrases.LENGTHS:
                print(counts_line(length, phrases.repeat_counts(unit, length), chance_counts(unit, length, rng)))

    print(
        f"\nLATIN on the lines and pages of {PLANT_UNIT} ({len(shape.tokens)} words), stem = the word without the"
        f" longest listed ending (edit_common.suffix_split), {len(latin)} texts; median [min, max] over the texts"
    )
    language = [phrases.unit_of(latin_corpus(text.name, shape), None, quire_of) for text in latin]
    summarised(language, rng)
    print(
        f"\nPLANTED H2 chunk on {PLANT_UNIT} (Latin in pieces of three letters -> words of the hand), stem N4,"
        f" {len(latin)} texts; median [min, max]"
    )
    plants = [
        phrases.unit_of(h2_text(run, "chunk", k, text.name, shape, mix=False), "N4", quire_of)
        for k, text in enumerate(latin)
    ]
    summarised(plants, rng)


def counts_line(length: int, found: dict[str, int], chance: dict[str, float]) -> str:
    return (
        f"  runs of {length}: places {found['places']}, runs on two pages {found['runs on two pages']}"
        f" (chance {chance['runs on two pages']:.1f}), pairs other pages {found['pairs other pages']}"
        f" (chance {chance['pairs other pages']:.1f}), same page other line {found['pairs same page other line']},"
        f" same quire other page {found['pairs same quire other page']}, other quires {found['pairs other quires']};"
        f" fixed: {found['fixed runs on two pages']} runs, {found['fixed pairs other pages']} pairs"
    )


def chance_counts(unit: phrases.Unit, length: int, rng: np.random.Generator, draws: int = CHANCE_DRAWS) -> dict:
    found = [phrases.repeat_counts(phrases.dealt_stems(unit, rng), length) for _ in range(draws)]
    return {key: statistics.fmean(one[key] for one in found) for key in found[0]}


def summarised(units: list[phrases.Unit], rng: np.random.Generator) -> None:
    for length in phrases.LENGTHS:
        found = [phrases.repeat_counts(unit, length) for unit in units]
        chance = [chance_counts(unit, length, rng, draws=1) for unit in units]
        cells = []
        for key in ("runs on two pages", "pairs other pages"):
            values = [one[key] for one in found]
            dealt = statistics.fmean(one[key] for one in chance)
            cells.append(f"{key} {statistics.median(values):.0f} [{min(values)}, {max(values)}] (chance {dealt:.1f})")
        print(f"  runs of {length}: {', '.join(cells)}")


def latin_corpus(name: str, shape: edit.Corpus) -> edit.Corpus:
    return edit.language_corpus(
        name, latin_words(name), shape, lambda word: edit.suffix_split(word, edit.LATIN_SUFFIXES)
    )


def h2_text(run: control.Control, pieces: str, k: int, name: str, shape: edit.Corpus, mix: bool) -> edit.Corpus:
    """Planted H2 (or the mix) of Latin text `name` on `shape`, with ERRORS of the words redrawn."""
    written = phrases.encoded(f"H2 {pieces} {name}", phrases.pieces_of(latin_words(name), pieces), shape)
    share = phrases.ERRORS + (1 - phrases.ERRORS) * phrases.MIX * mix
    return phrases.redrawn(written.name, written, shape, share, run.stream("plant", pieces, mix, k))


def plants_part(run: control.Control, part: str, shape: edit.Corpus, latin: list, quire_of: dict) -> None:
    hand = phrases.unit_of(shape, MAIN_LEVEL, quire_of)
    print(
        f"PLANTS on the words, stems and shape of {PLANT_UNIT}: {len(shape.tokens)} words; stem {MAIN_LEVEL};"
        f" {PLANT_DRAWS} draws a null; seen = p both <= {SEEN}"
    )
    if part == "plants-1":
        for k in range(PLANTS):
            rng = run.stream("plant", "H1", k)
            uniform = edit.planted("message", shape, rng)[0]
            drawn = phrases.redrawn(f"H1 drawn {k}", shape, shape, 1.0, rng)
            planted_row(run, "H1 uniform", f"draw {k}", Case(phrases.unit_of(uniform, MAIN_LEVEL, quire_of)))
            planted_row(run, "H1 drawn", f"draw {k}", Case(phrases.unit_of(drawn, MAIN_LEVEL, quire_of)))
            state = phrases.line_state(f"H1 line state {k}", shape, shape, rng)
            planted_row(run, "H1 line state", f"draw {k}", Case(phrases.unit_of(state, MAIN_LEVEL, quire_of)))
    elif part == "plants-2":
        for k, text in enumerate(latin):
            for pieces in phrases.PIECES:
                for mix in (False, True):
                    plant = h2_text(run, pieces, k, text.name, shape, mix)
                    name = f"{'mix' if mix else 'H2'} {pieces}"
                    planted_row(run, name, text.name, Case(phrases.unit_of(plant, MAIN_LEVEL, quire_of)))
    elif part == "plants-4":
        runs = phrases.runs_of(hand, 2)
        for k in range(PLANTS):
            base = phrases.redrawn(f"H1 drawn {k}", shape, shape, 1.0, run.stream("plant", "copied", k))
            rng = run.stream("plant", "copied 2", k)
            for share in COPIED:
                copy = phrases.copied(f"copied 2 at {share} {k}", base, hand, runs, share, rng)
                planted_row(run, f"copied 2 at {share}", f"draw {k}", Case(phrases.unit_of(copy, MAIN_LEVEL, quire_of)))
    else:
        runs = phrases.runs_of(hand, 3)
        for k, text in enumerate(latin):
            plant = phrases.unit_of(h2_text(run, "chunk", k, text.name, shape, mix=False), MAIN_LEVEL, quire_of)
            for budget in BUDGETS:
                planted_row(run, f"H2 chunk at {budget} pairs", text.name, Case(plant, lengths=(3,), budget=budget))
            rng = run.stream("plant", "copied", k)
            base = phrases.redrawn(f"H1 drawn {k}", shape, shape, 1.0, rng)
            for share in COPIED:
                copy = phrases.copied(f"copied 3 at {share} {k}", base, hand, runs, share, rng)
                planted_row(run, f"copied 3 at {share}", f"draw {k}", Case(phrases.unit_of(copy, MAIN_LEVEL, quire_of)))


def planted_row(run: control.Control, name: str, text: str, case: Case) -> None:
    values = run.candidate(name, text, case).values
    cells = [
        f"L{length}: pairs {values[f'L{length} pairs other pages']}, positions"
        f" {values[f'L{length} {MAIN_VALUE}']:.4f}, null a {values[f'L{length} {MAIN_VALUE} mean a']:.4f}"
        f" (p {values[f'L{length} {MAIN_VALUE} p a']:.3f}), null s {values[f'L{length} {MAIN_VALUE} mean s']:.4f}"
        f" (p {values[f'L{length} {MAIN_VALUE} p s']:.3f})"
        for length in case.lengths
    ]
    print(f"  {name:22} {text:44} " + " | ".join(cells), flush=True)


def unit_rows(run: control.Control, name: str, text, quire_of: dict) -> None:
    corpus = edit.manuscript_corpus(name, text)
    for level in phrases.LEVELS:
        unit = phrases.unit_of(corpus, level, quire_of)
        nulls = (*phrases.NULLS, *phrases.BESIDE_NULLS)
        case = Case(unit, lengths=phrases.LENGTHS, nulls=nulls, draws=DRAWS, full=True)
        row = run.manuscript(f"{name} {level}", case, verdict=name == MAIN_UNIT and level == MAIN_LEVEL)
        print(f"\nUNIT {name}, stem {level}: {len(unit.stem)} words, {len(set(unit.page.tolist()))} pages")
        print(unit_table(row.values, case.nulls), flush=True)


def unit_table(values: dict, nulls: tuple[str, ...]) -> str:
    lines = []
    for length in phrases.LENGTHS:
        tag = f"L{length}"
        lines.append(
            f"  runs of {length}: {values[f'{tag} places']} places, {values[f'{tag} runs']} runs on two pages or more;"
            f" left out as fixed {values[f'{tag} fixed runs']} runs ({values[f'{tag} fixed pairs']} pairs); movable "
            + ", ".join(f"{null} {values[f'{tag} movable {null}']:.2f}" for null in nulls)
        )
        for scope in phrases.SCOPES:
            lines.append(f"    {scope}: {values[f'{tag} pairs {scope}']} pairs")
            for component in phrases.COMPONENTS:
                if scope != phrases.MAIN_SCOPE and component != "whole":
                    continue
                for name in phrases.MEASURES:
                    key = f"{tag} {scope} {component} {name}"
                    cells = [
                        f"{null} {values[f'{key} mean {null}']:.4f} (p {values[f'{key} p {null}']:.3f})"
                        for null in nulls
                    ]
                    lines.append(f"      {component:7} {name:9} {values[key]:.4f}   nulls: " + ", ".join(cells))
    return "\n".join(lines)


def language_rows(run: control.Control, shape: edit.Corpus, latin: list, quire_of: dict) -> None:
    print(f"\nLATIN itself on the lines and pages of {PLANT_UNIT}: stem = word without ending, adjustment = ending")
    for text in latin[:LANGUAGE_TEXTS]:
        unit = phrases.unit_of(latin_corpus(text.name, shape), None, quire_of)
        planted_row(run, "latin stem and ending", text.name, Case(unit))


def gate(run: control.Control, verdict) -> str:
    """The verdict in words of the registration."""
    seen = {
        length: sum(row.values[f"L{length} p both"] <= SEEN for row in run.rows if row.name == "H2 chunk")
        for length in (3, 2)
    }
    lines = [
        f"GATE power: planted H2 chunk seen in {seen[3]} of {PLANTS} at runs of 3, {seen[2]} of {PLANTS} at runs of 2"
    ]
    length = 3 if seen[3] >= POWER else 2 if seen[2] >= POWER else None
    if length is None:
        return "\n".join([*lines, "GATE: THE TEST HAS NO POWER"])

    rows = {row.name: row.values for row in run.rows if row.kind in ("manuscript", "beside")}
    main = rows[f"{MAIN_UNIT} {MAIN_LEVEL}"]
    key = f"L{length} {MAIN_VALUE}"
    signs = {name: min(rows[name][f"L{length} excess {null}"] for null in phrases.NULLS) for name in SIGN_ROWS}
    p_a, p_s = main[f"{key} p a"], main[f"{key} p s"]
    if verdict.word == "control failed":
        word = "UNDECIDED (the control failed)"
    elif max(p_a, p_s) < SEEN and all(found > 0 for found in signs.values()):
        word = "H2: THE ADJUSTMENTS COME BACK WITH THE STEMS"
    elif min(p_a, p_s) > CHANCE:
        word = "H1: THE ADJUSTMENTS DO NOT COME BACK WITH THE STEMS"
    else:
        word = "UNDECIDED"
    lines.append(f"GATE {MAIN_UNIT} {MAIN_LEVEL}, {gate_line(main, length)}")
    lines.append(
        "  smaller excess over nulls a and s: " + ", ".join(f"{name} {found:+.4f}" for name, found in signs.items())
    )
    lines.append(f"  beside, the other length: {gate_line(main, 5 - length)}")
    lines.append(f"GATE: {word}")
    return "\n".join(lines)


def gate_line(values: dict, length: int) -> str:
    key = f"L{length} {MAIN_VALUE}"
    return (
        f"runs of {length}, {values[f'L{length} pairs other pages']} pairs of places on different pages: positions"
        f" {values[key]:.4f}, null a {values[f'{key} mean a']:.4f} (p {values[f'{key} p a']:.3f}), null s"
        f" {values[f'{key} mean s']:.4f} (p {values[f'{key} p s']:.3f}); beside null n {values[f'{key} mean n']:.4f}"
        f" (p {values[f'{key} p n']:.3f}), null p {values[f'{key} mean p']:.4f} (p {values[f'{key} p p']:.3f})"
    )


if __name__ == "__main__":
    main()
