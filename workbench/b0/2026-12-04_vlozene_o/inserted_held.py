"""
On f66r the words on `-eody` against `-edy` are 0 : 9 on lines .50 to .53 and 7 : 1 on lines .54 and .55 (I371). Is
the `o` inserted before `dy` a SETTING of a stretch (another item of the wheel under the mark, taken by every word of
the stretch), or only a BATCH of one body written again (`qokeeody qokeody qokeody qokeeody`)? The cheaper reading
that has to fall first is the batch (I413, I415 post hoc). What tells them apart is agreement ACROSS DIFFERENT
bodies: a setting puts the `o` into the words of other bodies nearby, a batch does not.

Measure   inserted_common.py: pairs of words with the sign (… run of `e` + (`o`) + `dy`) of DIFFERENT bodies on a
          page, 1 to 10 words apart; `both` = the share of pairs with the `o` in both words. The same for pairs of
          the SAME body, apart. The table, the drops and the nulls are ending_common.py's (the tool of I415), with
          the agreement of a pair changed to "both have the `o`".
Nulls     by the same code, the `o` dealt among the words of the same body within the page: n (the same body of
          the word after), a (no more held), s (place in the line and seam), sn (both neighbours); null c (the
          order of the `o` of every body of a page turned along its words: it keeps the batches of a body); null b
          (the breaks of lines and paragraphs shifted) for the drops at a line's and a paragraph's break. The
          verdict of different bodies is read over c; n stands beside it in every table.
Control   box.control, registered before the manuscript: planted texts on the words, bodies and shape of the main
          unit (inserted_common, Plants), 5 % local slips, 20 of each: a choice per word and a batch of one body
          must not be read as a setting; a setting of a line, of two lines and of a paragraph must be, kept fully
          and kept by half.
Merged    what the level N4 merges (stem_common); the first reading of a word; the inserted `o` is taken out of
          the body.

Run from data/ (README of data/results/2026-12-04_inserted_o_across_bodies has every line):
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_vlozene_o/inserted_held.py --part counts
"""

from __future__ import annotations

import random
import argparse
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import ending_common as endings
import edit_capacity as capacity
import inserted_common as inserted
from box import control
from box import sources

SEED = 120406
ROWS_DIR = "results/2026-12-04_inserted_o_across_bodies"
UNITS = {
    "B hand 2": ("B", "2"),
    "B hand 3": ("B", "3"),
    "B hands 2 and 3": ("B", "23"),
    "B all hands": ("B", None),
}
MAIN_UNIT = "B hands 2 and 3"
PARTS = ("counts", "plants-1", "plants-2", "plants-3", "plants-4", "plants-5", "manuscript")
PLANT_ROWS = tuple(f"rows_{part}.json" for part in PARTS[1:6])
DRAWS = 1000
PLANT_DRAWS = 200
PLANTS = 20
POWER = 18
SILENT = 2
SEEN = 0.01
CLEAR = 0.05
HALF = 0.5
THIN = 2
PLANT_NULLS = ("n", "c")
TOP = 15
BATCHES = tuple(f"batch {stretch}" for stretch in inserted.STRETCHES)
SETTINGS = tuple(f"setting {stretch}" for stretch in inserted.STRETCHES)
HALF_SETTINGS = tuple(f"{name} at hold {HALF}" for name in SETTINGS)
QUIET = ("choice", *BATCHES)
LOUD = (*SETTINGS, *HALF_SETTINGS)
PREDICTION = (
    "Question: on f66r the words on -eody against -edy are 0 : 9 on lines .50 to .53 and 7 : 1 on .54 and .55 (I371)."
    " Is the o inserted before dy a SETTING of a stretch of text (another item of the wheel under the mark, taken by"
    " every word of the stretch), or only a BATCH of one body written again (qokeeody qokeody qokeody qokeeody)? The"
    " cheaper reading that has to fall first is the batch (I413, I415 post hoc). Sign: a word that ends on a run of e"
    " + (o) + d y; it has the o or it has not. Body: the stem N4 of the word with that o taken out. A setting"
    " predicts that words of OTHER bodies near a word with the o have it too, more often than the page gives; a"
    " batch predicts agreement inside one body only. Main variant (one, fixed here): unit B hands 2 and 3 together,"
    " pairs of words with the sign, of DIFFERENT bodies that the unit writes both ways, on one page, 1 to 10 words"
    " apart; value `both` = the share of those pairs with the o in both words ('both without' is not counted: the o"
    " is rare). The same value for pairs of the SAME body, apart. Nulls by the same code, the bodies stay. Null c,"
    " the null of the verdict of different bodies: nothing is dealt, the words of every body of a page keep the"
    " order of their o and it is turned along them by a random number of words of that body; it keeps every batch"
    " of a body and takes away only where the batches of different bodies stand against each other. Nulls of"
    " dealing, the o dealt among the words of the same body within the page: n only among words whose word after in"
    " the line has the same body (the null of the same body, and beside c in every table of different bodies), a no"
    " more held, s the same place in the line and the same first unit of the word after, sn the same body before"
    " and after. Null b (the breaks of lines and paragraphs of a page shifted along its words) for the drop of"
    " `both` at a line's and at a paragraph's break at the same distance. 1000 draws for the manuscript, 200 for"
    " planted texts; p = (1 + nulls >= value) / (1 + draws). Verdict in words at the main variant: 'A SETTING ACROSS"
    " BODIES' when `both` of different bodies has p <= 0.01 over null c; 'ONLY A BATCH OF A BODY' when it has p >"
    " 0.05 over null c and `both` of the same body has p <= 0.01 over null n; 'UNDECIDED (NOTHING HELD)' when the"
    " first has p > 0.05 and the second p > 0.05; UNDECIDED otherwise. If the word is a setting and `both` of"
    " different bodies has p > 0.05 over null n, the report says so beside the word. Beside, no verdict: nulls n,"
    " a, s, sn, the drops over null b, the fall with distance, B hand 2, B hand 3 and all hands of B (with f66r,"
    " hand 5, the page the question comes from: it is not in the main unit) when the unit has the size, the main"
    " unit without the first and last words of lines and without first lines of paragraphs. The size gate is on the"
    " unit, not on a row: a unit is measured when it has at least as many pairs of different bodies as the smallest"
    " shape (the main unit, every 2nd page of it) on which every registered planted text is read right; the size of"
    " a shape is its own number of pairs of different bodies, not that of the texts planted on it."
    " Control on the words, bodies and shape of B hands 2 and 3, 5 % local slips, 20 texts of each: choice (the o of"
    " a word of null n, so it carries what the o has with the body of the word after); batch line, batch 2 lines,"
    " batch paragraph (every stretch and body draws on its own, kept fully): each read as a setting in at most 2 of"
    " 20; setting line, setting 2 lines, setting paragraph (one draw per stretch for all its bodies), kept fully"
    " and kept by half: each read as a setting in at least 18 of 20. If a batch is not told from a setting the"
    " manuscript is not measured. Shown, no check: how many batches are read as a batch, batches kept by half, and"
    " all ten kinds on every 2nd page. Expected before the run (planted texts and counts only): B hands 2 and 3"
    " have 250 words on -eody and 3780 on -edy, 31 free bodies, 5786 pairs of different bodies of which 514 have the"
    " o in one word at least, and 1441 pairs of the same body (96 with the o); a planted setting kept fully gives"
    " `both` 0.032 to 0.055 against 0.024 to 0.042 of null n, kept by half 0.011 to 0.026 against 0.006 to 0.012 of"
    " null c; I413 and I415 say what is held in the manuscript is the word written again within four words, so the"
    " expected word is ONLY A BATCH OF A BODY or UNDECIDED, not a setting."
)
CHANGES = (
    "built on counts (words on -eody and -edy by body, hand and page, pairs of bodies; no agreement of the manuscript"
    " was measured) and on planted texts only. Probe 1 (inserted_probe.py, 6 texts of each kind, 100 draws, verdict"
    " over null n at 0.01): one hand is not enough: a setting kept by half was read as a setting in 1, 1 and 3 of 6"
    " texts (line, 2 lines, paragraph) on B hand 2 and in 3, 2 and 1 of 6 on B hand 3, on B hands 2 and 3 together"
    " in 5, 6 and 4 of 6; no batch and no choice was read as a setting on the joint unit (0 of 42). So the main unit"
    " is B hands 2 and 3. THIS IS THE SECOND REGISTRATION. The first (rule sha256 2492935a…, the verdict over null"
    " n alone at 0.025) failed its control in its first part and the manuscript was not measured: choice was read"
    " as a setting in 1 of 20, batch line in 0, batch 2 lines in 0, batch paragraph in 3 of 20 (2 allowed); its"
    " printout is kept as first_registration_plants_1_run.txt. Why: words clustered in batches spread the"
    " agreement across bodies wider than a dealing of the o shows (the p of batch paragraph over null n ran from"
    " 0.005 to 0.995). So null c was added: it keeps the batches and turns them against each other. Probes of 20"
    " texts and 200 draws under the larger p of n and c (probe_second_run.txt, probe_third_run.txt): batch"
    " paragraph read as a setting in 2 and 0 of 20, setting paragraph kept by half in 19 of 20, setting line kept"
    " by half in 14 and 17 of 20, under the 18 the brief asks for. The p of each null alone (probe_third_run.txt):"
    " over null c alone setting line kept by half has p 0.005 in 20 of 20 texts, batch paragraph p 0.14 to 0.99,"
    " choice p 0.20 to 0.92; over null n alone setting line kept by half is under 0.025 in 17 of 20. Null n moves"
    " only the words that have another word of their body with the same body after, so it is the one that takes"
    " the reach, and alone it is not valid against batches. The verdict of different bodies is therefore read"
    " over null c alone, at the limits 0.01 and 0.05; null n, the main null of the brief, stands beside it in every"
    " table and the report says so when the two disagree. 'A batch is read as a batch' is not among the checks: the"
    " brief asks only that a batch is not read as a setting, and batches kept by half are under the reach of the"
    " pairs of the same body (0 to 4 of 6). THIS IS THE THIRD REGISTRATION. The second (rule sha256 216bcfad…)"
    " passed its control (choice 0, batches 0, 1 and 2, settings kept fully and by half 20 of 20 each), but its"
    " size gate compared a unit with the median number of pairs of the PLANTED texts (about 6000: a planted setting"
    " makes more bodies free) and not with the pairs of the shape they were planted on (5786), so it would have"
    " refused the very unit the control ran on; the manuscript was not measured under it. Only the gate is changed"
    " here (the size of a shape is its own number of pairs); the planted texts have the same seed and streams."
)
WORDS = {
    "setting": "A SETTING ACROSS BODIES",
    "batch": "ONLY A BATCH OF A BODY",
    "nothing": "UNDECIDED (NOTHING HELD)",
    "undecided": "UNDECIDED",
}


@dataclass(frozen=True)
class Case:
    """A text to measure against `nulls`, `draws` times; skip: words left out of the pairs; curve: keep the table."""

    corpus: edit.Corpus
    skip: str = "nothing"
    nulls: tuple[str, ...] = PLANT_NULLS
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
        "inserted_o_across_bodies", registered_rule(), measure, seed=SEED, script=__file__, streams="row"
    )
    print(sources.banner(*texts.values()))
    print(
        run.header(
            f"family modules: inserted_common.py sha256 {capacity.sha(inserted.__file__)}, ending_common.py sha256"
            f" {capacity.sha(endings.__file__)}, meze_line_unit.py sha256 {capacity.sha(endings.line_unit.__file__)}"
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
        holds="setting >= 1",
        checks=(
            *(control.Check(f"{name} is not a setting", (name,), "setting >= 1", "at most 0.1") for name in QUIET),
            *(control.Check(f"{name} is a setting", (name,), "setting >= 1", "at least 0.9") for name in LOUD),
        ),
        power=None,
        show=("pairs", "both", "both mean c", "both p c", "both p n", "same both", "same both p n", "setting", "batch"),
        prediction=PREDICTION,
        changes=CHANGES,
    )


def measure(case: Case, rng: random.Random) -> dict:
    field = inserted.field_of(case.corpus)
    draws = np.random.default_rng(rng.getrandbits(64))
    out: dict[str, float] = {}
    for bodies, tag in zip(inserted.BODIES, ("", "same ")):
        gauge = inserted.gauge_of(field, bodies, case.skip)
        found = {**inserted.sizes(gauge), **inserted.measured(gauge, case.nulls, case.draws, draws)}
        if case.curve:
            found.update(curve_values(gauge, draws))
        out.update({tag + name: value for name, value in found.items()})
    out.update(words_of(out))
    return out


def words_of(values: dict) -> dict[str, int]:
    """
    The word of the registration as flags: `both` of different bodies over null c (the batches of a body kept),
    `both` of the same body over null n.
    """
    across, within = values["both p c"], values["same both p n"]
    return {
        "setting": int(across <= SEEN),
        "batch": int(across > CLEAR and within <= SEEN),
        "nothing": int(across > CLEAR and within > CLEAR),
    }


def word_of(values: dict) -> str:
    return next((name for name in ("setting", "batch", "nothing") if values[name]), "undecided")


def curve_values(gauge: inserted.BothGauge, rng: np.random.Generator, draws: int = 200) -> dict[str, float]:
    """The table by kind and distance: pairs, pairs with the `o` in both words, and the mean of null n."""
    field = gauge.field
    real = gauge.counts(field.long)
    dealt = np.mean([gauge.counts(field.long[inserted.drawn(field, "n", rng)]) for _ in range(draws)], axis=0)
    out = {}
    for k, kind in enumerate(inserted.KINDS):
        for d in range(1, inserted.DISTANCES + 1):
            out[f"curve {kind} {d} pairs"] = int(real[k, d, 1])
            out[f"curve {kind} {d} both"] = int(real[k, d, 0])
            out[f"curve {kind} {d} null n"] = float(dealt[k, d, 0])
    return out


def counts_part(texts: dict) -> None:
    """How much there is to count with. Nothing here says where on a page a word with the `o` stands."""
    print(
        "COUNTS. sign = a word ending on a run of e + (o) + dy; body = its stem N4 without that o; a body is free"
        " when the unit writes it with and without the o. Pairs = two words with the sign, of free bodies, on one"
        f" page, 1 to {inserted.DISTANCES} words apart (one line / across a line's break / across a paragraph's"
        " break); 'with o' = pairs with the o in at least one word."
    )
    for name, text in texts.items():
        print(counts_block(edit.manuscript_corpus(name, text)))
    whole = edit.manuscript_corpus("B all hands", texts["B all hands"])
    hand_of = {page.name: page.hand for page in texts["B all hands"]}
    print(tally("\nB all hands by hand", whole, lambda token: hand_of[token.page]))
    print(tally("\nB all hands by body", whole, lambda token: " ".join(inserted.body_of(token.units)), TOP))
    print(tally("\nB all hands by page", whole, lambda token: f"{token.page} (hand {hand_of[token.page]})", TOP))
    shape = edit.manuscript_corpus(MAIN_UNIT, texts[MAIN_UNIT])
    print(counts_block(endings.every_nth_page(shape, THIN), f" (every {THIN}. page)"))


def counts_block(corpus: edit.Corpus, note: str = "") -> str:
    field = inserted.field_of(corpus)
    usable = inserted.usable_words(field)
    signs = field.long
    lines = [
        f"\n{corpus.name}{note}: {len(signs)} words, {len(set(field.line.tolist()))} lines,"
        f" {len(set(field.paragraph.tolist()))} paragraphs, {len(set(field.page.tolist()))} pages;"
        f" -eody {int((signs == 1).sum())}, -edy {int((signs == 0).sum())} (share of the o"
        f" {inserted.share_of_sign(corpus):.4f}); bodies with the sign {len(set(field.stem[signs >= 0].tolist()))},"
        f" free {len(set(field.stem[usable].tolist()))} with {int(usable.sum())} words"
        f" ({int((signs[usable] == 1).sum())} with the o)"
    ]
    for bodies in inserted.BODIES:
        size = inserted.sizes(inserted.gauge_of(field, bodies))
        lines.append(
            f"  pairs of {bodies} bodies: {size['pairs']} ("
            + " / ".join(str(size[f"pairs {kind}"]) for kind in inserted.KINDS)
            + f"), with o {size['pairs with o']}; {inserted.BEYOND} to {inserted.FAR} words apart"
            f" {size['pairs beyond']}"
        )
    return "\n".join(lines)


def tally(head: str, corpus: edit.Corpus, key, top: int | None = None) -> str:
    """Words on -eody and on -edy by `key`, the keys with the most -eody first."""
    found: dict = collections.defaultdict(lambda: [0, 0])
    for token in corpus.tokens:
        sign = inserted.sign_of(token.units)
        if sign >= 0:
            found[key(token)][1 - sign] += 1
    ordered = sorted(found.items(), key=lambda item: (-item[1][0], -item[1][1], item[0]))
    cells = [f"{name} {with_o} : {without}" for name, (with_o, without) in ordered[:top]]
    tail = f" (the first {top} of {len(ordered)})" if top and len(ordered) > top else ""
    return f"{head}, -eody : -edy{tail}:\n  " + "\n  ".join(cells)


def planted(run: control.Control, kind: str, k: int, shape: edit.Corpus, hold: float = 1.0) -> edit.Corpus:
    """
    A planted text of a registered kind on `shape`.

    Raises:
        ValueError: A kind that is none of choice, batch and setting.
    """
    rng = run.stream("plant", kind, hold, len(shape.tokens), k)
    if kind == "choice":
        return inserted.choice(kind, shape, rng)

    family, stretch = kind.split(" ", 1)
    if family not in ("batch", "setting"):
        raise ValueError(f"unknown plant {kind!r}")
    return inserted.held(kind, shape, stretch, hold, family == "setting", rng)


def plants_part(run: control.Control, part: str, shape: edit.Corpus) -> None:
    words = len(shape.tokens)
    print(
        f"PLANTS on the words, bodies and shape of {MAIN_UNIT}: {words} words, share of the o"
        f" {inserted.share_of_sign(shape):.4f}; {PLANT_DRAWS} draws a null; words of a line"
        f" {words / len({token.line for token in shape.tokens}):.1f}, of a paragraph"
        f" {words / len({token.paragraph for token in shape.tokens}):.1f}; word = the word of the registration"
    )
    thin = endings.every_nth_page(shape, THIN)
    for k in range(PLANTS):
        if part == "plants-1":
            for kind in QUIET:
                planted_row(run, kind, k, Case(planted(run, kind, k, shape)))
        elif part == "plants-2":
            for kind in SETTINGS:
                planted_row(run, kind, k, Case(planted(run, kind, k, shape)))
        elif part == "plants-3":
            for kind in SETTINGS:
                planted_row(run, f"{kind} at hold {HALF}", k, Case(planted(run, kind, k, shape, hold=HALF)))
        elif part == "plants-4":
            for kind in (*QUIET, *SETTINGS):
                planted_row(run, f"{kind} on every {THIN}. page", k, Case(planted(run, kind, k, thin)))
        else:
            for kind in SETTINGS:
                text = planted(run, kind, k, thin, hold=HALF)
                planted_row(run, f"{kind} at hold {HALF} on every {THIN}. page", k, Case(text))
            for kind in BATCHES:
                planted_row(run, f"{kind} at hold {HALF}", k, Case(planted(run, kind, k, shape, hold=HALF)))


def planted_row(run: control.Control, name: str, k: int, case: Case) -> None:
    values = run.candidate(name, f"draw {k}", case).values
    print(f"  {name:44} draw {k:<3} {value_line(values, PLANT_NULLS)}", flush=True)


def value_line(values: dict, nulls: tuple[str, ...]) -> str:
    cells = []
    for tag, label in (("", "different"), ("same ", "same")):
        of_nulls = ", ".join(
            f"{null} {values[f'{tag}both mean {null}']:.4f} (p {values[f'{tag}both p {null}']:.3f})" for null in nulls
        )
        cells.append(f"{label}: pairs {values[f'{tag}pairs']}, both {values[f'{tag}both']:.4f}: {of_nulls}")
    cells.append(f"drops b {values['drops b']:+.1f} (p {values['drops p b']:.3f})")
    return " | ".join(cells) + f" | {WORDS[word_of(values)]}"


def needed_pairs(run: control.Control, shapes: dict[str, int]) -> tuple[int | None, list[str]]:
    """
    The smallest shape on which every registered planted text is read right: the quiet ones as a setting in at most
    SILENT of PLANTS, the settings in at least POWER.

    Args:
        run: The run with the rows of the planted texts.
        shapes: Per tail of the names of the rows of a shape ("" for the main unit) the number of pairs of
            different bodies of that shape itself (a planted setting makes more bodies free, so the planted texts
            have more pairs than the shape they stand on).

    Returns:
        The number of pairs of the smallest such shape (None: on no shape), and a line per shape.
    """
    needed, lines = None, []
    for tail, size in shapes.items():
        read = {}
        for kind in (*QUIET, *LOUD):
            rows = [row.values for row in run.rows if row.kind == "candidate" and row.name == kind + tail]
            read[kind] = sum(row["setting"] for row in rows)
        lines.append(
            f"  {'the main unit' if not tail else tail.strip()}: {size} pairs; read as a setting of {PLANTS}: "
            + ", ".join(f"{kind} {n}" for kind, n in read.items())
        )
        right = all(read[kind] <= SILENT for kind in QUIET) and all(read[kind] >= POWER for kind in LOUD)
        if right and (needed is None or size < needed):
            needed = size
    return needed, lines


def pairs_of_shape(corpus: edit.Corpus) -> int:
    return inserted.sizes(inserted.gauge_of(inserted.field_of(corpus), "different"))["pairs"]


def manuscript_part(run: control.Control, texts: dict) -> None:
    failed = run.verdict().failed
    if failed:
        print(f"THE CONTROL FAILED ({', '.join(failed)}): THE MANUSCRIPT IS NOT MEASURED")
        return

    shape = edit.manuscript_corpus(MAIN_UNIT, texts[MAIN_UNIT])
    thin = endings.every_nth_page(shape, THIN)
    needed, lines = needed_pairs(run, {"": pairs_of_shape(shape), f" on every {THIN}. page": pairs_of_shape(thin)})
    print("COUNTS GATE: the size the measure needs (pairs of different bodies of the shape the texts are planted on)")
    print("\n".join(lines))
    if needed is None:
        print("COUNTS GATE: at no size is every planted text read right; THE MANUSCRIPT IS NOT MEASURED")
        return

    print(f"COUNTS GATE: a unit is measured when it has at least {needed} pairs of different bodies (the gate is on")
    print("  the unit: its rows without edge words and without first lines are measured with it)")
    rows = [(MAIN_UNIT, "nothing")]
    rows += [(name, "nothing") for name in UNITS if name != MAIN_UNIT]
    rows += [(MAIN_UNIT, skip) for skip in endings.SKIPS[1:]]
    for name, skip in rows:
        corpus = edit.manuscript_corpus(name, texts[name])
        label = name + (f" without {skip}" if skip != "nothing" else "")
        size = pairs_of_shape(corpus)
        if size < needed:
            print(f"\nUNIT {label}: the unit has {size} pairs, fewer than {needed}: NOT MEASURED")
            continue

        main = (name, skip) == rows[0]
        values = run.manuscript(label, Case(corpus, skip, inserted.NULLS, DRAWS, curve=True), verdict=main).values
        print(f"\nUNIT {label}{' (the main variant)' if main else ''}: {WORDS[word_of(values)]}")
        print(unit_table(values, inserted.NULLS), flush=True)


def unit_table(values: dict, nulls: tuple[str, ...]) -> str:
    lines = []
    for tag, label in (("", "different"), ("same ", "same")):
        lines.append(
            f"  pairs of {label} bodies: {values[f'{tag}pairs']} ("
            + " / ".join(str(values[f"{tag}pairs {kind}"]) for kind in inserted.KINDS)
            + f"), with o in one at least {values[f'{tag}pairs with o']}, in both {values[f'{tag}pairs both o']};"
            f" {inserted.BEYOND} to {inserted.FAR} apart {values[f'{tag}pairs beyond']}; movable "
            + ", ".join(f"{null} {values[f'{tag}movable {null}']:.2f}" for null in nulls)
        )
        for name in inserted.VALUES:
            cells = [
                f"{null} {values[f'{tag}{name} mean {null}']:+.5f} (p {values[f'{tag}{name} p {null}']:.3f})"
                for null in nulls
            ]
            lines.append(f"    {name:16} {values[tag + name]:+.5f}   nulls: " + ", ".join(cells))
        lines.append(
            f"    over null b (breaks shifted): drops {values[f'{tag}drops b']:+.2f} (p"
            f" {values[f'{tag}drops p b']:.3f}), "
            + ", ".join(
                f"{name} {values[f'{tag}{name} mean b']:+.5f} (p {values[f'{tag}{name} p b']:.3f})"
                for name in ("line drop", "paragraph drop")
            )
        )
        lines.append("    pairs with the o in both words by distance: found / mean of null n / pairs")
        for kind in inserted.KINDS:
            cells = []
            for d in range(1, inserted.DISTANCES + 1):
                pairs = values[f"{tag}curve {kind} {d} pairs"]
                found, null = values[f"{tag}curve {kind} {d} both"], values[f"{tag}curve {kind} {d} null n"]
                cells.append(f"{found}/{null:.1f}/{pairs}" if pairs else "-")
            lines.append(f"      {kind:9} " + " ".join(cells))
    return "\n".join(lines)


def gate(run: control.Control, verdict) -> str:
    """The verdict in the words of the registration."""
    main = next((row.values for row in run.rows if row.kind == "manuscript"), None)
    if main is None:
        return "GATE: THE MANUSCRIPT WAS NOT MEASURED"

    lines = [
        f"GATE {MAIN_UNIT}: pairs of different bodies {main['pairs']}, with the o in both {main['pairs both o']}:"
        f" both {main['both']:.5f} against {main['both mean n']:.5f} of null n (p {main['both p n']:.3f}) and"
        f" {main['both mean c']:.5f} of null c (p {main['both p c']:.3f}); pairs of"
        f" the same body {main['same pairs']}, with the o in both {main['same pairs both o']}: both"
        f" {main['same both']:.5f} against {main['same both mean n']:.5f} of null n (p {main['same both p n']:.3f})"
    ]
    lines.append(
        "  beside, both of different / of the same bodies over the other nulls: "
        + "; ".join(
            f"{null}: {main[f'both mean {null}']:.5f} (p {main[f'both p {null}']:.3f}) /"
            f" {main[f'same both mean {null}']:.5f} (p {main[f'same both p {null}']:.3f})"
            for null in ("a", "s", "sn")
        )
    )
    lines.append(
        f"  beside, the drops of different bodies over null b: {main['drops b']:+.2f} (p {main['drops p b']:.3f});"
        f" the fall with distance {main['distance fall']:+.5f} against {main['distance fall mean n']:+.5f} of null n"
        f" (p {main['distance fall p n']:.3f})"
    )
    word = "UNDECIDED (the control failed)" if verdict.word == "control failed" else WORDS[word_of(main)]
    if main["setting"] and main["both p n"] > CLEAR:
        word += f"; over null n, which holds the body of the word after, it is not (p {main['both p n']:.3f})"
    lines.append(f"GATE: {word}")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
