"""
The capacity of the adjustment. Hypothesis "carrier stem and adjustment": the wheel gives the base of a word (the
stem) and the message sits in how the stem is adjusted (prefix, runs of `e`, ending). How many bits of choice are
left in the adjustment among words of the same stem once what predicts it is taken off, and is that more or less
than what is left in the ending of a word of a natural language measured by the same code?

Measure   edit_common.py: bits per word of a component left on held-out pages, under six groups of conditions in a
          fixed order (stem, place, first line, adaptive page | seam, previous adjustment) and each alone on top of
          the stem; the whole adjustment by the chain rule. The first four are the SURROUNDINGS; the last two are
          EARLIER CIPHERTEXT, a state and not surroundings for a cipher whose state is the sign just written, and are
          never mixed into the number the verdict stands on.
Value     share = the bits of the whole adjustment left after the surroundings over the bits left after the stem
          alone; beside it the same after the earlier ciphertext too, the bits, and the bits over log2(23) = letters
          of a 23-sign alphabet per word.
Null      none drawn: the reference is a natural language by the same code (Latin, the ending by a list of
          suffixes, laid on the lines of B hand 2), its spread over folds and texts.
Verdict   written before, per unit (B hand 2, B hand 3): z language = (share of the unit - mean share of the Latin
          texts) / sqrt(sd of the unit over its folds squared + sd over all folds of all Latin texts squared).
          MORE SPELLING THAN LANGUAGE when z <= -2, CARRIES MORE THAN AN ENDING when z >= 2, LIKE LANGUAGE between;
          only with the control passed.
Control   box.control, registered before anything of the manuscript is measured; the planted texts of edit_common
          on the words and shape of B hand 2 must come back: the whole adjustment after the surroundings within
          0.15 of the upper bound of the planted entropy for `environment` (planted 0), `message` and `half`, and
          after everything for those and `previous` (planted 0). `page` is shown, not checked: its planted entropy is
          given the wish of the page, which the model has to guess from the earlier lines.
Parts     the run is cut so that no part runs long; every part prints the same registration and keeps its rows in
          rows_<part>.json, read by the later parts only when the registration is the same: plants -> language
          (four times: --language latin / italian with --split suffix / cut) -> manuscript (B hand 2, B hand 3;
          verdict) -> beside (B hands 2 and 3 together, A).
Babble    two consecutive words of a line with the same stem: how many, which component differs, and the bits of
          the adjustment of the second given the stem and the adjustment of the first (set `stem & previous`).
Merged    as edit_common: the stem N4 of stem_common, the first reading of a word.

Run from data/ (--part plants, four times language, manuscript, beside):
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part plants > results/2026-12-04_stem_edit_capacity/plants_run.txt
"""

from __future__ import annotations

import json
import math
import random
import hashlib
import argparse
import functools
import statistics
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import stem_common as stems
from box import control
from box import sources
from box.control.run import Row

SEED = 1204
PARTS = ("plants", "language", "manuscript", "beside")
ROWS_DIR = "results/2026-12-04_stem_edit_capacity"
TOLERANCE = 0.15
HOLDS = "z language <= -2"
RETURNED = f"|error| <= {TOLERANCE}"
RETURNED_ALL = f"|error all| <= {TOLERANCE}"
LANGUAGES = ("latin", "italian")
SPLITS = ("suffix", "cut")
REFERENCE = "latin suffix"
LANGUAGES_BESIDE = ("latin cut", "italian suffix", "italian cut")
LANGUAGE_ROWS = tuple(f"language_{language}_{split}" for language in LANGUAGES for split in SPLITS)
ROWS_BEFORE = {
    "plants": (),
    "language": ("plants",),
    "manuscript": ("plants", *LANGUAGE_ROWS),
    "beside": ("plants", *LANGUAGE_ROWS, "manuscript"),
}
FREQUENT = 10
LETTER_BITS = math.log2(23)
PLANT_SETS = (edit.UPPER, edit.AFTER_SURROUNDINGS, edit.AFTER_ALL)
CASCADES: dict[str, edit.Cascade] = {}


@dataclass(frozen=True)
class Case:
    """A text to measure: the planted entropy when there is one, the sets, the reference (mean, sd) of the language."""

    corpus: edit.Corpus
    truth: dict[str, float] | None = None
    sets: tuple[str, ...] = tuple(edit.SETS)
    reference: tuple[float, float] | None = None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=PARTS, required=True)
    parser.add_argument("--plants", type=int, default=2, help="planted texts of each kind")
    parser.add_argument("--texts", type=int, default=4, help="texts of each language")
    parser.add_argument("--language", choices=LANGUAGES, default="latin", help="the language of --part language")
    parser.add_argument("--split", choices=SPLITS, default="suffix", help="the cut of a word of --part language")
    parser.add_argument("--rows-dir", default=ROWS_DIR, help="where the rows of the parts are kept")
    args = parser.parse_args()

    hand_2 = sources.pages(language="B", hands="2")
    shape = edit.manuscript_corpus("B hand 2", hand_2)
    units = {
        "manuscript": {"B hand 2": hand_2, "B hand 3": sources.pages(language="B", hands="3")},
        "beside": {
            "B hands 2 and 3": sources.pages(language="B", hands="23"),
            "A hand 1": sources.pages(language="A", hands="1"),
        },
    }.get(args.part, {})
    texts = [text.source for language in LANGUAGES for text in chosen_texts(language, args.texts)]
    run = control.Control("stem_edit_capacity", registered_rule(), measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(hand_2, *units.values(), *texts))
    print(
        run.header(
            f"family modules: edit_common.py sha256 {sha(edit.__file__)}, stem_common.py sha256 {sha(stems.__file__)}"
        )
    )
    print(f"\nPART {args.part}" + (f" {args.language} {args.split}" if args.part == "language" else ""))

    rows_dir = Path(args.rows_dir)
    own = f"language_{args.language}_{args.split}" if args.part == "language" else args.part
    for earlier in ROWS_BEFORE[args.part]:
        run.rows.extend(kept_rows(rows_dir / f"rows_{earlier}.json", run.sha))
    known = len(run.rows)

    if args.part == "plants":
        plants_part(run, shape, args.plants)
    elif args.part == "language":
        language_part(run, shape, args.language, args.split, args.texts)
    else:
        manuscript_part(run, units, verdict=args.part == "manuscript")

    keep_rows(rows_dir / f"rows_{own}.json", run.sha, run.rows[known:])
    verdict = run.verdict()
    print(run.report(verdict))
    if args.part in ("manuscript", "beside"):
        print(gate(run, verdict))


def registered_rule() -> control.Rule:
    return control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("surroundings", ("environment", "message", "half"), RETURNED, "every"),
            control.Check("everything", ("environment", "previous", "message", "half"), RETURNED_ALL, "every"),
        ),
        power=None,
        show=(
            "upper",
            "after surroundings",
            "share",
            "sd share",
            "after all",
            "share all",
            "planted",
            "error",
            "error all",
        ),
        prediction=(
            "share = bits of the whole adjustment (prefix, runs of e, ending; chain rule) left on held-out pages"
            " after the SURROUNDINGS (stem, place in the line, first line of the paragraph, adaptive page: the"
            " running frequencies of the adjustments in the earlier lines of the page and paragraph) over the bits"
            " left after the stem alone. The EARLIER CIPHERTEXT (seam, adjustment of the word before) is a state"
            " and is reported beside as `share all`, never in the verdict. error = (returned after the"
            " surroundings - planted) / upper, error all the same after everything. Reference: Latin texts, stem ="
            " word without the longest listed suffix, adjustment = the suffix, laid on the lines of B hand 2, the"
            " same code. z language = (share of the unit - mean share of the reference texts) / sqrt(sd over the"
            " five folds of the unit squared + sd over all folds of all reference texts squared). Per unit (B hand"
            " 2, B hand 3): MORE SPELLING THAN LANGUAGE when z language <= -2, CARRIES MORE THAN AN ENDING when z"
            " language >= 2, LIKE LANGUAGE between; a word only with the control passed (the planted entropy of"
            f" environment, message and half back within {TOLERANCE} of the upper bound after the surroundings,"
            " and of those and previous after everything). Italian and the neutral cut (last two letters) are"
            " shown beside. Expected: the manuscript a little under Latin (share 0.85 to 0.95 against 0.95 to 1.0),"
            " since the number of e goes with the page (I219) and the first word of a line differs (I388), while a"
            " language laid on foreign lines has no place and little page; the prefix nearly free (I388), the"
            " ending the least free. The estimate reads high by up to about 0.13 of the upper bound on planted"
            " texts of this size; the language is read by the same estimate."
        ),
        changes=(
            "the tool was built on planted texts only; nothing of the manuscript was measured by this code before."
            " Two looks at planted texts changed it: the shape of the stem (head, last unit, has e) and the"
            " conditions taken together with the stem and the shape were added after `environment` came back at"
            " 0.24 of the upper bound and `message` 0.18 over the planted entropy; a stronger L2 was added to the"
            " choice and the tolerance of the control was set to 0.15 after `half` came back 0.125 over. A first"
            " registration (rule sha256 9b87047d...) measured the plants only (plants_first_run.txt, passed); its"
            " language part did not finish one text in nine minutes and printed nothing, so values of conditions"
            " a text has fewer than five times are now dropped and the plants are measured again. One Latin text"
            " timed after that gave more bits after the page than after the stem alone (2.89 against 2.65): a"
            " group without information added noise, which would lift the share of the language over 1 and make"
            " the manuscript look lower than it is; so for every set the model taken is now the best on the"
            " validation fold among the set and the sets before it. The"
            " design was changed before any registration: surroundings and earlier ciphertext apart, the page"
            " adaptive (earlier lines only), the threshold against a natural language instead of fixed shares."
        ),
    )


def measure(case: Case, rng: random.Random) -> dict:
    found = edit.cascade(case.corpus, sets=case.sets)
    CASCADES[case.corpus.name] = found
    upper = found.bits("whole", edit.UPPER)
    after = found.bits("whole", edit.AFTER_SURROUNDINGS)
    after_all = found.bits("whole", edit.AFTER_ALL)
    shares = found.fold_shares("whole", edit.AFTER_SURROUNDINGS)
    planted = case.truth["whole"] if case.truth else math.nan
    out = {
        "words": float(len(case.corpus.tokens)),
        "upper": upper,
        "after surroundings": after,
        "after all": after_all,
        "share": after / upper,
        "share all": after_all / upper,
        "sd share": statistics.stdev(shares),
        "fold shares": shares,
        "planted": planted,
        "error": (after - planted) / upper,
        "error all": (after_all - planted) / upper,
        "z language": math.nan,
    }
    if case.reference:
        mean, sd = case.reference
        out["z language"] = z_against(out["share"], out["sd share"], mean, sd)
    for component in case.corpus.components:
        for name in PLANT_SETS:
            out[f"{component} {name}"] = found.bits(component, name)
        if case.truth:
            out[f"{component} planted"] = case.truth[component]
    return out


def z_against(share: float, sd: float, mean: float, sd_reference: float) -> float:
    """The difference of the shares in units of the two spreads together; infinite when neither spreads."""
    spread = math.hypot(sd, sd_reference)
    if spread:
        return (share - mean) / spread
    return math.copysign(math.inf, share - mean) if share != mean else 0.0


def plants_part(run: control.Control, shape: edit.Corpus, count: int) -> None:
    print(
        "PLANTS on the words and shape of B hand 2: planted bits per word, returned after the stem alone (upper),"
        " after the surroundings, after everything; whole adjustment, then prefix / e / ending"
    )
    for kind in edit.PLANT_KINDS:
        for k in range(count):
            plant, truth = edit.planted(kind, shape, run.stream("plant", kind, k))
            row = run.candidate(kind, f"{kind} {k}", Case(plant, truth, PLANT_SETS))
            print(plant_line(kind, k, row.values), flush=True)


def plant_line(kind: str, k: int, values: dict) -> str:
    parts = "  ".join(
        f"{component} {values[f'{component} planted']:.3f} -> {values[f'{component} {edit.UPPER}']:.3f} /"
        f" {values[f'{component} {edit.AFTER_SURROUNDINGS}']:.3f} / {values[f'{component} {edit.AFTER_ALL}']:.3f}"
        for component in edit.COMPONENTS
    )
    return (
        f"  {kind:12s} {k}: whole {values['planted']:.3f} -> {values['upper']:.3f} / {values['after surroundings']:.3f}"
        f" / {values['after all']:.3f}  error {values['error']:+.3f}, after all {values['error all']:+.3f}  | {parts}"
    )


def chosen_texts(language: str, count: int) -> list:
    """`count` texts of a language spread evenly over its texts in name order."""
    found = sources.corpora.texts(language)
    return found[:: max(1, len(found) // count)][:count]


def language_part(run: control.Control, shape: edit.Corpus, language: str, split: str, count: int) -> None:
    print(
        f"LANGUAGE laid on the lines of B hand 2 ({len(shape.tokens)} words): the ending of a word; bits after the"
        " stem alone, after the surroundings, after everything"
    )
    cut = (
        functools.partial(edit.suffix_split, suffixes=edit.SUFFIXES[language]) if split == "suffix" else edit.cut_split
    )
    for text in chosen_texts(language, count):
        words = next(sources.corpora.words(language, only=text.name))
        corpus = edit.language_corpus(f"{language} {split} {text.name}", words, shape, cut)
        row = run.candidate(f"{language} {split}", text.name, Case(corpus))
        print(
            f"  {language} {split:7s} {text.name:50s} upper {row.values['upper']:.3f}  after surroundings"
            f" {row.values['after surroundings']:.3f} (share {row.values['share']:.3f}, sd {row.values['sd share']:.3f})"
            f"  after all {row.values['after all']:.3f} (share {row.values['share all']:.3f})",
            flush=True,
        )
        print_cascade(CASCADES.pop(corpus.name), {"all words": None})


def reference_of(run: control.Control, name: str = REFERENCE) -> tuple[float, float]:
    """
    The mean share of the texts of a language row and the sd over all folds of all its texts.

    Raises:
        ValueError: No row of that name (the language part was not run).
    """
    rows = [row.values for row in run.rows if row.kind == "candidate" and row.name == name]
    if not rows:
        raise ValueError(f"no rows of {name!r}: run --part language first")
    folds = [share for row in rows for share in row["fold shares"]]
    return statistics.fmean(row["share"] for row in rows), statistics.stdev(folds)


def manuscript_part(run: control.Control, units: dict[str, sources.manuscript.Text], verdict: bool) -> None:
    reference = reference_of(run)
    print(f"REFERENCE {REFERENCE}: mean share {reference[0]:.3f}, sd over the folds of its texts {reference[1]:.3f}")
    for name in LANGUAGES_BESIDE:
        mean, sd = reference_of(run, name)
        print(f"  beside {name}: mean share {mean:.3f}, sd {sd:.3f}")
    for name, text in units.items():
        corpus = edit.manuscript_corpus(name, text)
        row = run.manuscript(name, Case(corpus, reference=reference), verdict=verdict)
        found = CASCADES[name]
        print(
            f"\nUNIT {name}: {len(corpus.tokens)} words, {len({token.page for token in corpus.tokens})} pages; whole"
            f" adjustment upper {row.values['upper']:.3f} bits, after the surroundings {row.values['after surroundings']:.3f}"
            f" (share {row.values['share']:.3f}, sd over folds {row.values['sd share']:.3f}, z language"
            f" {row.values['z language']:+.2f}), after the earlier ciphertext too {row.values['after all']:.3f} (share"
            f" {row.values['share all']:.3f}); letters of 23 per word {row.values['after surroundings'] / LETTER_BITS:.2f}"
            f" and {row.values['after all'] / LETTER_BITS:.2f}",
            flush=True,
        )
        for other in (REFERENCE, *LANGUAGES_BESIDE):
            mean, sd = reference_of(run, other)
            print(f"  z against {other}: {z_against(row.values['share'], row.values['sd share'], mean, sd):+.2f}")
        print_cascade(found, masks_of(corpus))
        print_babble(found)


def masks_of(corpus: edit.Corpus) -> dict[str, np.ndarray | None]:
    wheel = edit.wheel_mask(corpus)
    counts = collections.Counter(token.stem for token in corpus.tokens)
    frequent = np.array([counts[token.stem] >= FREQUENT for token in corpus.tokens])
    return {
        "all words": None,
        "words with the stem of an item of rings 1, 3, 4": wheel,
        "words with another stem": ~wheel,
        f"words whose stem the unit has {FREQUENT} times or more": frequent,
        "babble: second of two consecutive words with the same stem": edit.babble_mask(corpus),
    }


def print_cascade(found: edit.Cascade, masks: dict[str, np.ndarray | None]) -> None:
    """Per mask the bits left under every set measured: the components, their sum, the chain, the share of the upper."""
    components = found.corpus.components
    chained = len(components) > 1
    for title, mask in masks.items():
        words = len(found.fold) if mask is None else int(mask.sum())
        if not words:
            continue
        print(
            f"    {title} ({words}): bits per word left; share = of what the stem alone leaves (of the chain where it"
            " was measured, else of the sum); shared = sum - whole; taken = what the condition takes off the sum, in"
            " order, or alone on top of the stem"
        )
        head = "".join(f"{component:>9}" for component in components)
        print(f"      {'conditions':22}{head}{'sum':>9}{'whole':>9}{'share':>8}{'shared':>8}{'taken':>8}")
        upper = {target: found.bits(target, edit.UPPER, mask) for target in (*components, "whole")}
        names = [name for name in edit.SETS if (components[0], name) in found.loss]
        before = None
        for name in names:
            bits = [found.bits(component, name, mask) for component in components]
            total = sum(bits)
            has_chain = (edit.chain_targets(components)[-1], name) in found.loss
            whole = found.bits("whole", name, mask) if has_chain else math.nan
            value = whole if chained else total
            share = (value / upper["whole"]) if has_chain else total / sum(upper[c] for c in components)
            if name in edit.ALONE:
                taken = sum(upper[c] for c in components) - total
            else:
                taken = math.nan if before is None else before - total
                before = total
            cells = "".join(f"{x:9.3f}" for x in bits)
            print(
                f"      {name:22}{cells}{total:9.3f}{fmt(whole):>9}{share:8.3f}{fmt(total - whole):>8}{fmt(taken):>8}"
            )
        if mask is None:
            fell = [f"{target} under {name} -> {used}" for (target, name), used in found.used.items() if used != name]
            print(f"      a smaller set predicted better and was taken: {'; '.join(fell) or 'nowhere'}")
        if chained and mask is None:
            for name in edit.CHAIN_SETS:
                if (edit.chain_targets(components)[-1], name) not in found.loss:
                    continue
                targets = edit.chain_targets(components)
                first = found.bits(components[1], name) - found.bits(targets[1], name)
                second = found.bits(components[2], name) - found.bits(targets[2], name)
                print(
                    f"      shared under {name}: prefix with e {first:+.3f} bits, ending with prefix and e {second:+.3f}"
                )


def print_babble(found: edit.Cascade) -> None:
    """Babble: the pairs of consecutive words with the same stem, what differs between them, and the bits."""
    corpus = found.corpus
    mask = edit.babble_mask(corpus)
    kinds: collections.Counter = collections.Counter()
    pairs: collections.Counter = collections.Counter()
    for at in np.flatnonzero(mask):
        first, second = corpus.tokens[at - 1], corpus.tokens[at]
        differs = [name for c, name in enumerate(corpus.components) if first.parts[c] != second.parts[c]]
        kinds["the same word" if not differs else f"only {differs[0]}" if len(differs) == 1 else "more than one"] += 1
        pairs[first.written, second.written] += 1
    total = int(mask.sum())
    print(
        f"    BABBLE {corpus.name}: {total} pairs of consecutive words with the same stem among {len(corpus.tokens)} words"
    )
    if not total:
        return

    for kind, count in kinds.most_common():
        print(f"      {kind:16s} {count:5d}  {count / total:.3f}")
    alone = "stem & previous"
    for target in (*corpus.components, "whole"):
        if target == "whole":
            line = f"upper {found.bits(target, edit.UPPER, mask):.3f}, after everything {found.bits(target, edit.AFTER_ALL, mask):.3f}"
        else:
            line = (
                f"stem alone {found.bits(target, edit.UPPER, mask):.3f}, stem and the adjustment of the first word"
                f" {found.bits(target, alone, mask):.3f}, after everything {found.bits(target, edit.AFTER_ALL, mask):.3f}"
            )
        print(f"      bits of the second word, {target}: {line}")
    print("      most frequent pairs: " + ", ".join(f"{a} {b} ({count})" for (a, b), count in pairs.most_common(12)))


def gate(run: control.Control, verdict) -> str:
    lines = []
    for row in run.rows:
        if row.kind not in ("manuscript", "beside"):
            continue
        z = row.values["z language"]
        if verdict.word == "control failed":
            word = "UNDECIDED (the control failed)"
        else:
            word = (
                "MORE SPELLING THAN LANGUAGE"
                if z <= -2
                else "CARRIES MORE THAN AN ENDING" if z >= 2 else "LIKE LANGUAGE"
            )
        note = "" if row.kind == "manuscript" else " (beside, no verdict)"
        lines.append(
            f"GATE {row.name}{note}: share {row.values['share']:.3f} (sd {row.values['sd share']:.3f}), z language {z:+.2f},"
            f" {row.values['after surroundings']:.3f} bits = {row.values['after surroundings'] / LETTER_BITS:.2f} letters of 23"
            f" per word after the surroundings, {row.values['after all']:.3f} bits after the earlier ciphertext too: {word}"
        )
    return "\n".join(lines)


def keep_rows(path: Path, registration: str, rows: list[Row]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    found = [{"kind": row.kind, "name": row.name, "text": row.text, "values": row.values} for row in rows]
    path.write_text(json.dumps({"rule sha256": registration, "rows": found}, indent=1) + "\n")


def kept_rows(path: Path, registration: str) -> list[Row]:
    """
    The rows an earlier part measured under the same registration.

    Raises:
        ValueError: Rows of another registration.
    """
    found = json.loads(path.read_text())
    if found["rule sha256"] != registration:
        raise ValueError(f"{path}: rows of registration {found['rule sha256']}, this run is {registration}")
    return [Row(row["kind"], row["name"], row["text"], row["values"]) for row in found["rows"]]


def fmt(x: float) -> str:
    return "-" if math.isnan(x) else f"{x:.3f}"


def sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    main()
