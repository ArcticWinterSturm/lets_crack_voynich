"""
The description of seam_common.py on the manuscript, table by table. No reader, no registration, no verdict on
reading: counts and bits with nulls.

Question  is the prefix of a word the mark of the passage from the word before (seam_common, Question)?
Measure   decompose   the seam part by part under every cut of the start of a word (seam_common, Measure), with
                      the nulls `inner`, `prefix` and `control`; `--side tail` the same for the end of the word
          across      the seam from the tail of word i - 1 to the prefix of word i
          function    is the prefix a function of the end of the word before? I(prefix; a feature of the word
                      before) against I(prefix; the word's own core), how often each guesses the prefix on a page
                      left out, and the prefixes of the first word of a line and of a paragraph
          classes     the three classes of fact I427 and the alternation of fact I429 on cores
          vocabulary  how many words, cores and passages a stretch has
          pairs       which pairs the seam is made of: (last unit before, prefix) and (last unit before, first
                      unit of the core), the largest terms of the information first
          q_mark      the words that begin with `o` or `q o`: the share with `q` by the ending of the word before
                      and by the unit after the `o`, and which of the two the `q` goes by
          show        chosen lines word by word: prefix, core, end, and the prefix the end of the word before
                      would have one expect
Null      seam_common, Nulls; every number of `decompose` is over the mean of the null `lines`.
Control   none beyond the nulls: this is a description.
Merged    seam_common, Merged.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice:$W/2026-12-08_hledani:$W/2026-12-08_stav:$W/2026-12-09_sev"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_sev/seam_run.py decompose > results/2026-12-09_prefix_as_transition/decompose_run.txt
    (the same for `decompose --side tail`, across, function, classes, vocabulary, show)
"""

from __future__ import annotations

import argparse
import collections
from collections.abc import Iterator

import numpy as np

import pair_common as pair
import state_common as st
import seam_common as seam
from box import sources
from box.control import streams
from box.battery import edit_digits

SHOWN_LOCI = ("f66r.54", "f66r.55", "f57r.3", "f57r.4", "f57r.5", "f57r.6", "f76r.28")
SHOWN_CUTS = ("qo o", "qo o l y a")
ACROSS = (("dy y", "qo o"), ("dy y n l r s", "qo o"), ("dy y n l r s", "qo o l y"), ("dy y n l r s", "qo o l y a"))
CLASS_CUTS = ("word", "edit", "qo o", "qo o l y", "qo o l y a")
SAMPLES = 200
EVERYWHERE = "everywhere"
BODY_TAIL = "dy y n l r s"
PAIRS = 14
AFTER_O = ("tall", "l", "r", "d", "ch sh", "other")
LAG_DRAWS = 200


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("table", choices=sorted(TABLES))
    parser.add_argument("--stretches", nargs="+", default=list(seam.STRETCHES))
    parser.add_argument("--clean", nargs="+", default=list(seam.CLEAN), choices=seam.CLEAN)
    parser.add_argument("--side", default="prefix", choices=("prefix", "tail"))
    parser.add_argument("--draws", type=int, default=seam.DRAWS)
    parser.add_argument("--loci", nargs="+", default=list(SHOWN_LOCI))
    args = parser.parse_args()

    for line in TABLES[args.table](args):
        print(line, flush=True)


def texts(args: argparse.Namespace) -> Iterator[tuple[str, str, pair.Text]]:
    for stretch in args.stretches:
        for clean in args.clean:
            yield stretch, clean, seam.manuscript(stretch, clean)


def head(stretch: str, clean: str, text: pair.Text) -> str:
    pairs = len(seam.inside_lines(text.line))
    return f"== {stretch}, {clean}: {len(text.pages)} pages, {len(text)} words, {pairs} pairs inside lines"


def signed(value: float) -> str:
    return f"{value:+.3f}"


def decompose(args: argparse.Namespace) -> Iterator[str]:
    """The seam part by part (module, decompose)."""
    tail = args.side == "tail"
    mark, kernel = ("tail", "body") if tail else ("prefix", "core")
    yield from sources_of(args)
    yield (
        f"bits over the mean of the null `lines` ({args.draws} draws); E = the "
        + ("first unit of the word after" if tail else "last unit of the word before")
    )
    yield (
        f"columns: cut | words with a {mark} | seam I(E;F) | both I(E;{mark},{kernel}) | on the {mark} I(E;{mark}) | "
        f"on the {kernel} given the {mark} | on the {kernel}s alone | one unit deeper | share of `both` on the {mark} | "
        f"over null inner: on the {mark}, on the {kernel} given | kept by null prefix: on the {mark}, on the {kernel} "
        f"given; words it can move | kept by null stretch: the same three | control sets: how many; on the mark mean [min, max]; on the kernel given mean; "
        f"sets under the cut | within I({mark};{kernel}) text, null page"
    )
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        for how in seam.TAILS if tail else seam.CUTS:
            rng = streams.np_rng(seam.SEED, "decompose", args.side, stretch, clean, how)
            cutter = seam.tail_cutter(how) if tail else seam.prefix_cutter(how)
            found = seam.decomposed(text.units, text.line, text.page, cutter, rng, args.draws, backwards=tail)
            yield decomposed_row(how, found)


def decomposed_row(how: str, found: seam.Decomposed) -> str:
    both = found.over("both")
    on_mark = [one["to_mark"] for one in found.controls]
    on_kernel = [one["kernel_given"] for one in found.controls]
    control = "0 sets"
    if on_mark:
        under = sum(value < found.over("to_mark") for value in on_mark)
        control = (
            f"{len(on_mark)} sets; {signed(float(np.mean(on_mark)))} [{signed(min(on_mark))}, {signed(max(on_mark))}]; "
            f"{signed(float(np.mean(on_kernel)))}; {under} of {len(on_mark)}"
        )
    return " | ".join(
        (
            f"  {how:13}",
            f"{found.prefixed:.3f}",
            *(signed(found.over(part)) for part in seam.PARTS),
            f"{found.over('to_mark') / both:.2f}" if both > 0 else "nan",
            f"{signed(found.over('to_mark', 'inner'))}, {signed(found.over('kernel_given', 'inner'))}",
            f"{signed(found.kept('to_mark'))}, {signed(found.kept('kernel_given'))}; {found.movable:.2f}",
            (
                f"{signed(found.kept('to_mark', 'stretch'))}, {signed(found.kept('kernel_given', 'stretch'))}; "
                f"{found.movable_stretch:.2f}"
            ),
            control,
            f"{found.within:.3f}, {found.within_page:.3f}",
        )
    )


def sources_of(args: argparse.Namespace) -> Iterator[str]:
    for stretch in args.stretches:
        yield f"{stretch}: {seam.source_line(stretch)}"


def across(args: argparse.Namespace) -> Iterator[str]:
    """The seam from tail to prefix (module, across)."""
    yield from sources_of(args)
    yield f"bits over the mean of the null `lines` ({args.draws} draws)"
    yield "columns: tail / cut | unit to unit | tail to prefix | (body end, tail) to (prefix, core start) | beyond the two marks"
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        for tail, how in ACROSS:
            rng = streams.np_rng(seam.SEED, "across", stretch, clean, tail, how)
            found = seam.marks_across(text.units, text.line, tail, how, rng, args.draws)
            yield f"  {tail:13} / {how:11} | " + " | ".join(signed(value) for value in found.values())


def before_features(text: pair.Text) -> dict[str, np.ndarray]:
    """Per word what it hands on, by grain: its last unit, its ending in seven classes, the mask, its edit, itself."""
    return {
        "last unit": np.array([units[-1] for units in text.units], dtype=str),
        "end7": np.array([st.ending_of(units) for units in text.units], dtype=str),
        "mask": np.array([str(st.handed_on(units, "mask", "tall")) for units in text.units], dtype=str),
        "edit": np.array([str(edit_digits.edit(units)) for units in text.units], dtype=str),
        "word": np.array([seam.label(units) for units in text.units], dtype=str),
    }


def function(args: argparse.Namespace) -> Iterator[str]:
    """Is the prefix a function of the end of the word before (module, function)."""
    yield from sources_of(args)
    yield (
        f"inner words = words with a word before them in their line. I(prefix; X) in bits over a null ({args.draws} "
        "draws): for a feature of the word before the lines shuffled, for a feature of the word itself the prefixes "
        "dealt among the words of the page. `guessed` = the share of inner words of a page left out whose prefix is "
        "the most frequent one, in the other pages, after that feature."
    )
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        before = before_features(text)
        for how in seam.CUTS:
            rng = streams.np_rng(seam.SEED, "function", stretch, clean, how)
            cut = seam.cut_of(text.units, seam.prefix_cutter(how))
            yield from function_block(how, cut, before, text, rng, args.draws, clean)


def function_block(
    how: str,
    cut: seam.Cut,
    before: dict[str, np.ndarray],
    text: pair.Text,
    rng: np.random.Generator,
    draws: int,
    clean: str,
) -> Iterator[str]:
    inside = seam.inside_lines(text.line)
    mine = inside + 1
    prefix = cut.prefix[mine]
    own = {
        "first unit of the core": cut.core1,
        "class of the core": np.array([seam.core_class(unit) for unit in cut.core1], dtype=str),
        "whole core": cut.core,
    }
    orders = [seam.lines_order(text.line, rng) for _ in range(draws)]
    dealt = [seam.page_source(text.page, rng) for _ in range(draws)]
    yield f"  cut {how}: {cut.prefixed[mine].mean():.3f} of inner words prefixed, H(prefix) {seam.entropy(prefix):.3f} bits, {len(set(prefix))} prefixes"
    for name, feature in before.items():
        over = seam.bits(feature[inside], prefix) - np.mean(
            [seam.bits(feature[order][inside], cut.prefix[order][mine]) for order in orders]
        )
        yield f"    word before, {name:22} | {len(set(feature[inside])):5} values | I {signed(over)}"
    for name, feature in own.items():
        over = seam.bits(feature[mine], prefix) - np.mean(
            [seam.bits(feature[mine], cut.prefix[source][mine]) for source in dealt]
        )
        yield f"    word itself, {name:22} | {len(set(feature[mine])):5} values | I {signed(over)}"

    last, core = before["last unit"], cut.core1
    given_core = conditional(last[inside], core[mine], prefix) - np.mean(
        [conditional(last[order][inside], core[order][mine], cut.prefix[order][mine]) for order in orders]
    )
    given_last = conditional(core[mine], last[inside], prefix) - np.mean(
        [conditional(core[mine], last[inside], cut.prefix[source][mine]) for source in dealt]
    )
    yield f"    I(prefix; last unit before | first unit of the core) {signed(given_core)}; I(prefix; first unit of the core | last unit before) {signed(given_last)}"
    guessed = guesses(cut, last, text)
    yield "    guessed on a page left out: " + ", ".join(f"{name} {share:.3f}" for name, share in guessed.items())
    yield from positions(cut, text, rng, clean)


def conditional(one: np.ndarray, given: np.ndarray, target: np.ndarray) -> float:
    """I(target; one | given), plug-in."""
    return seam.bits(seam.joint(one, given), target) - seam.bits(given, target)


def guesses(cut: seam.Cut, last: np.ndarray, text: pair.Text) -> dict[str, float]:
    """
    Per predictor the share of inner words whose prefix it guesses, learned on the other pages: the most frequent
    prefix, after the last unit of the word before, by the first unit of the core, by both (an unseen pair falls
    back to the core, an unseen value to the most frequent prefix); and the first two on prefixed words only.
    """
    mine = seam.inside_lines(text.line) + 1
    keys = {
        "most frequent": np.full(len(mine), "", dtype=str),
        "after the last unit before": last[mine - 1],
        "by the first unit of the core": cut.core1[mine],
        "by both": seam.joint(last[mine - 1], cut.core1[mine]),
    }
    prefix, page, back = cut.prefix[mine], text.page[mine], cut.core1[mine]
    hits = {name: 0 for name in keys}
    hits_prefixed = 0
    for held in np.unique(page):
        learn, read = page != held, page == held
        common = collections.Counter(prefix[learn]).most_common(1)[0][0]
        by_core = most_frequent(back[learn], prefix[learn])
        for name, key in keys.items():
            table = most_frequent(key[learn], prefix[learn])
            guess = [table.get(one, by_core.get(core, common)) for one, core in zip(key[read], back[read])]
            right = np.array(guess, dtype=str) == prefix[read]
            hits[name] += int(right.sum())
            if name == "after the last unit before":
                hits_prefixed += int((right & (prefix[read] != seam.EMPTY)).sum())
    out = {name: count / len(mine) for name, count in hits.items()}
    out["after the last unit before, prefixed words only"] = hits_prefixed / max(1, int((prefix != seam.EMPTY).sum()))
    return out


def most_frequent(keys: np.ndarray, values: np.ndarray) -> dict[str, str]:
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for key, value in zip(keys, values):
        counts[key][value] += 1
    return {key: found.most_common(1)[0][0] for key, found in counts.items()}


def positions(cut: seam.Cut, text: pair.Text, rng: np.random.Generator, clean: str) -> Iterator[str]:
    """
    The prefixes of the first word of a paragraph, of the first word of another line and of the inner words: the
    shares, and how far each of the first two is from the inner words (half the sum of the absolute differences)
    against as many inner words drawn at random. A cleaned text has no first lines of paragraphs.
    """
    first_of_line = np.r_[True, text.line[1:] != text.line[:-1]]
    first_of_paragraph = np.r_[True, text.paragraph[1:] != text.paragraph[:-1]] & (clean == "raw")
    inner = cut.prefix[~first_of_line]
    places = {
        "first word of a paragraph": first_of_paragraph,
        "first word of another line": first_of_line & ~first_of_paragraph,
    }
    yield "    inner words: " + shares_line(inner)
    for name, where in places.items():
        mine = cut.prefix[where]
        if len(mine) < 2:
            continue

        apart = seam.shares_apart(mine, inner)
        drawn = [seam.shares_apart(rng.choice(inner, len(mine), replace=False), inner) for _ in range(SAMPLES)]
        yield (
            f"    {name}: {shares_line(mine)} | apart from the inner words {apart:.3f}, "
            f"random inner words {np.mean(drawn):.3f} (max {max(drawn):.3f}), above {sum(apart > one for one in drawn)} of {SAMPLES}"
        )


def shares_line(labels: np.ndarray, top: int = 7) -> str:
    counts = collections.Counter(labels.tolist())
    return f"{len(labels)} words: " + ", ".join(
        f"{name} {count / len(labels):.3f}" for name, count in counts.most_common(top)
    )


def uncut(units: seam.Units) -> tuple[seam.Units, seam.Units]:
    return (), units


def classes(args: argparse.Namespace) -> Iterator[str]:
    """The classes of facts I427 and I429 on cores (module, classes)."""
    yield from sources_of(args)
    yield (
        "per cut: (1) per class of the core's first unit, unprefixed and prefixed words apart: words | what stands "
        "after the first unit of the core: mask (a subsequence of `e e o d y` that keeps `y`), a (one unit of the "
        "family of `a`), none, other; (2) I(prefix; end kind | class) over the prefixes dealt inside page and class; "
        f"(3) the share of pairs of words of a line with the same label at lag 1, 2, 3: text, null inner ({LAG_DRAWS} "
        "draws), z; labels: the three classes (tall / ch, sh / other) of the first unit of the core, the prefix, "
        "prefixed or not"
    )
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        for how in CLASS_CUTS:
            rng = streams.np_rng(seam.SEED, "classes", stretch, clean, how)
            cutter = uncut if how == "word" else seam.prefix_cutter(how)
            yield from classes_block(how, cutter, text, rng, args.draws)


def classes_block(
    how: str, cutter: seam.Cutter, text: pair.Text, rng: np.random.Generator, draws: int
) -> Iterator[str]:
    cut = seam.cut_of(text.units, cutter)
    kind = np.array([seam.end_kind(cutter(units)[1][1:]) for units in text.units], dtype=str)
    group = np.array([seam.core_class(unit) for unit in cut.core1], dtype=str)
    yield f"  cut {how}"
    for name in seam.CLASSES:
        for prefixed in (False, True):
            mine = (group == name) & (cut.prefixed == prefixed)
            if mine.sum() < 20:
                continue

            shares = ", ".join(f"{one} {np.mean(kind[mine] == one):.3f}" for one in ("mask", "a", "none", "other"))
            yield f"    (1) {name:5} {'prefixed  ' if prefixed else 'unprefixed'} | {int(mine.sum()):5} | {shares}"
    if how != "word":
        cell = seam.numbered(seam.joint(text.page.astype(str), group))
        null = [conditional(cut.prefix[st.dealt_within(cell, rng)], group, kind) for _ in range(draws)]
        yield f"    (2) I(prefix; end kind | class) {signed(conditional(cut.prefix, group, kind) - float(np.mean(null)))}"
    labels = {
        "three classes": seam.three_classes(cut.core1),
        "prefix": cut.prefix,
        "prefixed or not": cut.prefixed.astype(str),
    }
    for name, found in labels.items():
        if how == "word" and name != "three classes":
            continue

        lags = seam.lagged(found, text.line, rng, LAG_DRAWS)
        row = "; ".join(f"lag {lag} {share:.4f} / {null:.4f} (z {z:+.1f})" for lag, (share, null, z) in lags.items())
        yield f"    (3) {name:15} | {row}"


def vocabulary(args: argparse.Namespace) -> Iterator[str]:
    """How many words, cores and passages (module, vocabulary)."""
    yield from sources_of(args)
    yield (
        "columns: cut | types of words | types of cores (under control sets of first units: mean) | prefixes | types "
        "of bodies (prefix and the tail `dy y n l r s` both cut) | words written once, cores written once (shares of "
        "tokens) | types that hold half / nine tenths of the tokens: words, cores | passages (last unit before, "
        "prefix): types seen, that hold nine tenths | H(word), H(core), H(prefix | core) bits | share of the grid "
        "cores x prefixes that is a word of the stretch"
    )
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        for how in seam.CUTS:
            rng = streams.np_rng(seam.SEED, "vocabulary", stretch, clean, how)
            yield vocabulary_row(how, text, rng)


def vocabulary_row(how: str, text: pair.Text, rng: np.random.Generator) -> str:
    cut = seam.cut_of(text.units, seam.prefix_cutter(how))
    words = np.array([" ".join(units) for units in text.units], dtype=str)
    bodies = {body_of(units, how) for units in text.units}
    control = [
        len(set(seam.cut_of(text.units, seam.control_cutter(chosen)).core))
        for chosen in seam.control_sets(cut, seam.CONTROL_SETS, rng)
    ]
    inside = seam.inside_lines(text.line)
    passages = collections.Counter(zip(cut.end[inside], cut.prefix[inside + 1]))
    word_counts = list(collections.Counter(words.tolist()).values())
    core_counts = list(collections.Counter(cut.core.tolist()).values())
    cores, prefixes = len(core_counts), len(set(cut.prefix))
    return " | ".join(
        (
            f"  {how:13}",
            f"{len(word_counts)}",
            f"{cores} ({np.mean(control):.0f})" if control else f"{cores} (no control set)",
            f"{prefixes}",
            f"{len(bodies)}",
            f"{word_counts.count(1) / len(text):.3f}, {core_counts.count(1) / len(text):.3f}",
            (
                f"{seam.covering(word_counts, 0.5)} / {seam.covering(word_counts, 0.9)}, "
                f"{seam.covering(core_counts, 0.5)} / {seam.covering(core_counts, 0.9)}"
            ),
            f"{len(passages)}, {seam.covering(list(passages.values()), 0.9)}",
            (
                f"{seam.entropy(words):.2f}, {seam.entropy(cut.core):.2f}, "
                f"{seam.entropy(seam.joint(cut.prefix, cut.core)) - seam.entropy(cut.core):.2f}"
            ),
            f"{len(set(zip(cut.prefix, cut.core))) / (cores * prefixes):.3f}",
        )
    )


def body_of(units: seam.Units, how: str) -> seam.Units:
    """A word without its prefix and without its tail `dy y n l r s`."""
    core = seam.cut_prefix(units, how)[1]
    return seam.cut_tail(core, BODY_TAIL)[0] if core else ()


def pairs(args: argparse.Namespace) -> Iterator[str]:
    """Which pairs the seam is made of (module, pairs)."""
    yield from sources_of(args)
    yield f"per pair: count, times over chance, its term of the plug-in information in bits; the {PAIRS} largest terms"
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        inside = seam.inside_lines(text.line)
        for how in SHOWN_CUTS:
            cut = seam.cut_of(text.units, seam.prefix_cutter(how))
            sides = {"prefix": cut.prefix[inside + 1], "first unit of the core": cut.core1[inside + 1]}
            for name, side in sides.items():
                yield f"  cut {how}: last unit of the word before > {name}"
                for left, right, count, lift, term in seam.pair_rows(cut.end[inside], side)[:PAIRS]:
                    yield f"    -{left:5} > {right:6} | {count:5} | {lift:5.2f} | {signed(term)}"


def q_mark(args: argparse.Namespace) -> Iterator[str]:
    """What the `q` before `o` goes by (module, q_mark)."""
    yield from sources_of(args)
    yield (
        "words of two units and more that begin with `o` once a first `q` is cut. Rows: the ending of the word "
        "before (^ = first word of a line); columns: the unit after the `o` (a tall sign / l / r / d / ch, sh / "
        "other) and all; a cell: the share of the words with `q` (words). Then, over the inner words, the bits the "
        f"`q` shares with each of the two, alone and with the other known, over the `q` dealt inside the page ({args.draws} draws)."
    )
    for stretch, clean, text in texts(args):
        yield head(stretch, clean, text)
        yield from q_block(text, streams.np_rng(seam.SEED, "q_mark", stretch, clean), args.draws)


def q_block(text: pair.Text, rng: np.random.Generator, draws: int) -> Iterator[str]:
    cut = seam.cut_of(text.units, seam.prefix_cutter("q"))
    first = np.r_[True, text.line[1:] != text.line[:-1]]
    endings = np.array([st.ending_of(units) for units in text.units], dtype=str)
    before = np.where(first, seam.START, np.concatenate([[seam.START], endings[:-1]]))
    after = np.array([after_o(unit) for unit in cut.core2], dtype=str)
    mine = (cut.core1 == "o") & (cut.core2 != seam.EMPTY)
    marked = cut.prefixed
    yield "    " + " " * 8 + " | ".join(f"{name:14}" for name in (*AFTER_O, "all"))
    for row in (seam.START, "dy", "y", "n", "l", "r", "s", "other", "all"):
        cells = []
        for column in (*AFTER_O, "all"):
            here = mine & ((before == row) | (row == "all")) & ((after == column) | (column == "all"))
            cells.append(f"{marked[here].mean():.2f} ({int(here.sum()):5})" if here.any() else " " * 12)
        yield f"    {row:6} | " + " | ".join(f"{cell:14}" for cell in cells)

    inner = mine & ~first
    q, end, unit = marked[inner].astype(str), before[inner], cut.core2[inner]
    cell = text.page[inner]
    found = q_bits(q, end, unit)
    null = [q_bits(q[st.dealt_within(cell, rng)], end, unit) for _ in range(draws)]
    yield (
        f"    {int(inner.sum())} inner words, {marked[inner].mean():.3f} with `q`, H(q) {seam.entropy(q):.3f} bits | "
        + " | ".join(f"{name} {signed(found[name] - float(np.mean([one[name] for one in null])))}" for name in found)
    )


def after_o(unit: str) -> str:
    if unit in edit_digits.TALL:
        return "tall"
    if unit in ("ch", "sh"):
        return "ch sh"
    return unit if unit in ("l", "r", "d") else "other"


def q_bits(q: np.ndarray, end: np.ndarray, unit: np.ndarray) -> dict[str, float]:
    return {
        "I(q; ending before)": seam.bits(q, end),
        "I(q; unit after o)": seam.bits(q, unit),
        "I(q; ending before | unit after o)": conditional(end, unit, q),
        "I(q; unit after o | ending before)": conditional(unit, end, q),
    }


def show(args: argparse.Namespace) -> Iterator[str]:
    """Chosen lines word by word (module, show)."""
    pages = sorted({locus.split(".")[0] for locus in args.loci})
    yield sources.banner(sources.pages(only=frozenset(pages)))
    yield (
        "raw text. Per word: the word | prefix | core | its last unit | after the last unit of the word before (^ = "
        "the start of the line): the prefix expected (its share there), the share of the prefix that stands | hit | "
        "before the first unit of the core: the prefix expected (its share), hit. The shares come from every other "
        "page of the same language of the manuscript."
    )
    for how in SHOWN_CUTS:
        yield f"== cut {how}"
        hits = total = common_hits = core_hits = 0
        for name in pages:
            page = sources.page(name)[0]
            learned = seam.manuscript(f"language {page.language} without {name}")
            table, by_core, common = passage_table(learned, how)
            read = seam.manuscript(f"page {name}")
            for locus in [one for one in args.loci if one.split(".")[0] == name]:
                yield f"  {locus}"
                before = seam.START
                for units in [units for units, at in zip(read.units, read.loci) if at == locus]:
                    prefix, core = seam.cut_prefix(units, how)
                    counts = table[before] or table[EVERYWHERE]
                    expected, count = counts.most_common(1)[0]
                    stands = seam.label(prefix)
                    hit = expected == stands
                    hits, total, common_hits = hits + hit, total + 1, common_hits + (common == stands)
                    cores = by_core[core[0] if core else seam.EMPTY] or table[EVERYWHERE]
                    from_core, core_count = cores.most_common(1)[0]
                    core_hits += from_core == stands
                    yield (
                        f"    {seam.label(units):12} | {stands:6} | {seam.label(core):10} | -{units[-1]:5} | after "
                        f"{before:5}: {expected:5} ({count / counts.total():.2f}), stands {counts[stands] / counts.total():.2f}"
                        f" | {'hit ' if hit else 'miss'} | before {core[0] if core else seam.EMPTY:4}: {from_core:5} "
                        f"({core_count / cores.total():.2f}), {'hit' if from_core == stands else 'miss'}"
                    )
                    before = units[-1]
        yield (
            f"  the prefix expected after the end of the word before stands: {hits} of {total} words; the prefix "
            f"expected before the first unit of the core: {core_hits} of {total}; the most frequent prefix alone: "
            f"{common_hits} of {total}"
        )


def passage_table(
    text: pair.Text, how: str
) -> tuple[dict[str, collections.Counter], dict[str, collections.Counter], str]:
    """
    Per last unit of the word before (START at the start of a line) the counts of the prefixes after it; per first
    unit of the core the counts of the prefixes before it; the most frequent prefix.
    """
    cut = seam.cut_of(text.units, seam.prefix_cutter(how))
    first = np.r_[True, text.line[1:] != text.line[:-1]]
    before = np.where(first, seam.START, np.concatenate([[seam.START], cut.end[:-1]]))
    table: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for key, prefix in zip(before, cut.prefix):
        table[key][prefix] += 1
        table[EVERYWHERE][prefix] += 1
    by_core: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for key, prefix in zip(cut.core1, cut.prefix):
        by_core[key][prefix] += 1
    return table, by_core, collections.Counter(cut.prefix.tolist()).most_common(1)[0][0]


TABLES = {
    "decompose": decompose,
    "across": across,
    "function": function,
    "classes": classes,
    "vocabulary": vocabulary,
    "pairs": pairs,
    "q_mark": q_mark,
    "show": show,
}

if __name__ == "__main__":
    main()
