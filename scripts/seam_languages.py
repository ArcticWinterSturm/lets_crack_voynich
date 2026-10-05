"""
The six languages with a seam in the range of the manuscript: is it the same thing? (RemoteFox, 5 Oct 2026)

In the unified measuring (scripts/metrics.py languages, FAKTA C14) six of 83 texts of languages have a seam (the
last glyph of a word says something about the first glyph of the next) inside the range of language B: Amharic,
Ge'ez, Maltese, Sardinian, Tagalog, Welsh. Five questions:

measures  The manuscript (B and A) against each of the six, both directions (metrics.similar), as written, glued
          by the habit of the manuscript and glued and cut again: which of the 36 measures agree. The nearest of
          the six against the nearest languages without a seam.
carriers  What makes the seam in each: the pairs "last glyph -> first glyph" that carry it, with the pairs of
          words behind them; the seam that is left when the boundaries touching a few named words are taken
          out; the boundaries written with a hyphen or an apostrophe (a clitic split off by the reading of
          words); the same in the other works of the language.
shape     The four properties of the seam of the manuscript, on every text: which side changes (the test of
          scripts/boundary_direction.py: inside one type of word, does the neighbour predict the variant; a
          variant is the first or the last glyph, and in a second reading a glyph that is there or is not);
          how deep it reaches (the last glyph against the second glyph of the next word given its first; the
          glyph before the last against the first glyph given the last); whether it breaks at a line end, a
          mark or a full stop; whether it is carried by the commonest words (the seam among the boundaries that
          touch none of the N commonest words).
script    Amharic and Ge'ez in the Ethiopic script (one sign = consonant + vowel) and transliterated into
          letters, one for a sound, by the Unicode names of the signs. The reverse: every text in Latin letters
          (the largest of each group) written in syllable signs (syllable_id.syllabify, one sign for a distinct
          syllable).
different What stays different: the tie between neighbouring words (word-bigram gain) as written, glued and cut,
          and the measures that put all six outside the range of B.

Measure of the seam: metrics.seam_bits on the words laid in lines as long as those of B (the stored measure),
and for parts of a text the same quantity on a list of boundaries: the information between the last and the
first glyph in bits, less its mean over SHUFFLES lists with the right sides shuffled inside blocks of BLOCK
boundaries. The conditional measures of depth take the same statistic on the words shuffled inside blocks.

Nulls and controls: the words shuffled (no seam may be left); the other works of the same language; for the
syllable signs the syllables shuffled inside every word (the length of the word stays, the place of a syllable
in its word goes); the manuscript through the same functions as the languages.

A text of a language is its first 20 000 words, lower case, accents taken off, as metrics.language_words reads
it; the boundaries are read from the same file (hyphen or apostrophe with no space = clitic, other mark, full
stop, line end, space). The manuscript is the text of paragraphs as written with the free variants merged
(metrics.sample_text). Nothing else is merged. The sample is one text a language with a few second works:
what is said of a language is said of that text.

The full measurements (9 s each) are kept in seam_languages/sources.jsonl and read from there the next time.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_languages.py > seam_languages_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import random
import metrics
import functools
import statistics
import unicodedata
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from syllable_id import syllabify
from boundary_direction import split_prefix
from boundary_direction import within_type_gain

STORE = Path("seam_languages")
KEPT = STORE / "sources.jsonl"
PERIOD = Path("period")
SIX = ("amharic", "geez", "maltese", "sardinian", "tagalog", "welsh")
LATIN_SIX = ("maltese", "sardinian", "tagalog", "welsh")
ETHIOPIC = ("amharic", "geez")
SHUFFLES = 5
BLOCK = 300
ENOUGH = 300
SHOWN_PAIRS = 8
SHOWN_WORDS = 4
COMMONEST = (10, 50, 200)
RIVALS = 3
CLUE_WORDS = 50
OTHER = ("<other>",)
VOWELS = "aeiouy"
STOPS = ".;:!?።፨፤"
APOSTROPHES = "'’ʼ`‘"
CLITIC = "-" + APOSTROPHES
WORD_SPACE = "፡"
SEAM = "seam (bits)"
SPREAD = "word length spread (all words)"
LENGTH = "word length"
GAIN = "word-bigram gain (bits)"
PREDICTOR = "last glyph / word as predictor"
SIXTH = "E"
VOWEL_NAMES = ("AA", "EE", "OA", "A", "U", "I", "E", "O")
NAMED = {
    "welsh": {
        "words that mutate the next word, and the article (chosen from knowledge of Welsh)": "y yr r a ac o i e ei yn ar at am gan heb wrth dan tros dros trwy drwy hyt hyd na ny ni neu pan dy vy fy",
    },
    "tagalog": {
        "the linker na and the marker ng (chosen from knowledge of Tagalog)": "na ng nang",
        "the short forms t and y of at and ay (chosen after seeing the pairs)": "t y at ay",
    },
    "sardinian": {
        "e / ed / et and chi / ch (chosen after seeing the pairs)": "e ed et chi ch",
        "the formula hat a, hant a (chosen after seeing the pairs)": "hat hant a",
    },
    "maltese": {
        "the article alone: l, il and its assimilated forms (chosen from knowledge of Maltese)": "l il ic id in ir is it ix iz",
    },
}

Word = tuple[str, ...]
Pair = tuple[str, str]
Split = tuple[Word, Word]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    texts = language_streams()
    own = {sample: manuscript_stream(sample) for sample in ("B", "A", "hand 1", "hand 2", "hand 3")}
    print("SEAM IN LANGUAGES: the six languages with a seam in the range of B against the manuscript")
    told_texts(texts, own)
    told_measures(texts)
    told_carriers(texts, own)
    told_shape(texts, own)
    told_script(texts)
    told_different(texts)


def language_streams() -> dict[str, list[Stream]]:
    """
    The works of the six languages with metrics.FLOOR words and more, the largest of each first: it is the one
    the stored measuring took.
    """
    out = {}
    for group in SIX:
        paths = sorted(PERIOD.glob(f"{group}_*.txt"), key=lambda path: -path.stat().st_size)
        streams = [language_stream(path, f"{group}_{rank}") for rank, path in enumerate(paths, 1)]
        out[group] = [stream for stream in streams if len(stream.words) >= metrics.FLOOR]
    return out


def language_stream(path: Path, label: str) -> Stream:
    """
    The words of a text as metrics.language_words reads them, with the kind of every boundary between them.
    """
    with path.open("rb") as file:
        text = file.read(metrics.LANGUAGE_BYTES).decode("utf-8", errors="ignore").lower()
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    found = list(re.finditer(r"[^\W\d_]+", text))[: metrics.LANGUAGE_WORDS]
    words = [tuple(match.group()) for match in found]
    if words != metrics.language_words(path):
        raise ValueError(f"{path}: the words differ from those of metrics.language_words")

    gaps = [kind_of(text[left.end() : right.start()]) for left, right in zip(found, found[1:])]
    return Stream(label, path.stem, words, gaps)


def kind_of(gap: str) -> str:
    """
    The kind of a boundary from what stands between two words. An apostrophe next to a space belongs to the
    spelling of a word (Maltese ta', jibqa') and is no mark; the Ethiopic word space is a space.
    """
    if any(c in STOPS for c in gap):
        return "stop"

    bare = gap.replace(WORD_SPACE, " ")
    marks = "".join(bare.split())
    if marks and not any(c.isspace() for c in bare):
        return "clitic" if all(c in CLITIC for c in marks) else "mark"

    if any(c not in APOSTROPHES for c in marks):
        return "mark"
    return "line" if "\n" in bare else "space"


def manuscript_stream(sample: str) -> Stream:
    words, gaps = [], []
    for paragraph in metrics.sample_text("written", sample):
        for line in filter(None, paragraph):
            words += line
            gaps += ["space"] * (len(line) - 1) + ["line"]
        gaps[-1] = "paragraph"
    return Stream(sample, f"manuscript {sample}", words, gaps[:-1])


def told_texts(texts: dict[str, list[Stream]], own: dict[str, Stream]) -> None:
    stored = {row["name"]: row for row in metrics.stored_languages()}
    bounds = metrics.ranges("written")
    print(f"\nTEXTS: range of B as written: seam {told_range(bounds[SEAM])}, spread of word length {told_range(bounds[SPREAD])}, word length {told_range(bounds[LENGTH])}")
    print("  seam = metrics.seam_bits on the words in lines as long as those of B; shuffled = the same with the words of the text shuffled; boundaries by kind, read from the file")
    print("  of first = the seam as a share of the entropy of the first glyph of a word (a script with more signs has more bits to tell)")
    print(f"  {'text':<46}{'words':>7}{'types':>7}{'glyphs':>7}{'seam':>8}{'stored':>8}{'shuffled':>9}{'of first':>10}{'length':>8}{'spread':>8}   boundaries")
    for group, streams in texts.items():
        for stream in streams:
            row = stored.get(stream.name, {}).get("natural")
            mixed = stream.words[:]
            random.Random(1).shuffle(mixed)
            kinds = Counter(stream.gaps)
            print(f"  {stream.name[:44]:<46}{len(stream.words):>7}{len(set(stream.words)):>7}{len({g for w in stream.words for g in w}):>7}{stored_seam(stream.words):>8.3f}{row[SEAM] if row else math.nan:>8.3f}{stored_seam(mixed):>9.3f}{stored_seam(stream.words) / first_entropy(stream.words):>10.1%}{mean_length(stream.words):>8.2f}{spread(stream.words):>8.2f}   " + ", ".join(f"{kind} {n}" for kind, n in kinds.most_common()))
    table = metrics.stored_table("written")
    for sample, stream in own.items():
        kinds = Counter(stream.gaps)
        print(f"  {stream.name:<46}{len(stream.words):>7}{len(set(stream.words)):>7}{len({g for w in stream.words for g in w}):>7}{table[SEAM][sample]:>8.3f}{'':>8}{'':>9}{table[SEAM][sample] / first_entropy(stream.words):>10.1%}{mean_length(stream.words):>8.2f}{spread(stream.words):>8.2f}   " + ", ".join(f"{kind} {n}" for kind, n in kinds.most_common()))


def told_range(bounds: tuple[float, float]) -> str:
    return f"{bounds[0]:.3f}..{bounds[1]:.3f}"


def stored_seam(words: list[Word]) -> float:
    return metrics.seam_bits([line for paragraph in metrics.in_lines_of_b(words) for line in paragraph])


def first_entropy(words: list[Word]) -> float:
    return entropy(Counter(w[0] for w in words))


def mean_length(words: list[Word]) -> float:
    return statistics.fmean(len(w) for w in words)


def spread(words: list[Word]) -> float:
    return statistics.pstdev(len(w) for w in words)


def told_measures(texts: dict[str, list[Stream]]) -> None:
    """
    Question 1: the 36 measures, the manuscript against each of the six in both directions.
    """
    b, a = metrics.manuscript_source("written", "B"), metrics.manuscript_source("written", "A")
    first = {group: streams[0] for group, streams in texts.items()}
    natural = {group: kept_source(stream.label, "natural", "written") for group, stream in first.items()}
    names = [name for name in b.whole if metrics.ranged("written", name)]
    print(f"\n\nMEASURES (question 1): the {len(names)} measures, the six as they are against the manuscript as written")
    print("  flags after a value: b = the text inside the range of B, B = language B inside the range of the text (the text and its halves), a and A the same for language A; † = a measure made for the glyphs of the manuscript")
    print(f"  {'measure':<34}{'B':>9}{'range of B':>20}{'A':>9}" + "".join(f"{group:>18}" for group in SIX))
    flags = {group: {name: flags_of(name, natural[group], b, a) for name in names} for group in SIX}
    for name in names:
        low, high = metrics.range_of([b.whole[name], b.halves[0][name], b.halves[1][name]])
        cells = "".join(f"{metrics.shown(natural[group].whole[name]) + ' ' + flags[group][name]:>18}" for group in SIX)
        print(f"  {(name + (' †' if name in metrics.SCRIPT_BOUND else ''))[:33]:<34}{metrics.shown(b.whole[name]):>9}{metrics.shown(low) + '..' + metrics.shown(high):>20}{metrics.shown(a.whole[name]):>9}{cells}")

    free = [name for name in names if name not in metrics.SCRIPT_BOUND]
    print(f"\n  counts of measures inside, of {len(names)} (in brackets without the {len(names) - len(free)} measures made for the glyphs, of {len(free)})")
    print("  scale, pieces of the manuscript against a range made from another piece: " + "; ".join(f"{label} {n}" for label, n in metrics.held_out("written").items()))
    print(f"  {'text':<34}{'form':>14}{'in B':>10}{'B in it':>10}{'in A':>10}{'A in it':>10}{'both ways with B':>18}")
    totals = {}
    for group in SIX:
        for form in ("natural", "glued", "cut"):
            if form == "cut" and group not in LATIN_SIX:
                continue

            stack = metrics.FORMS[form]
            mine = kept_source(first[group].label, form, stack)
            ours = (metrics.manuscript_source(stack, "B"), metrics.manuscript_source(stack, "A"))
            cells = [counts(reference, text, stack) for one in ours for reference, text in ((one, mine), (mine, one))]
            totals[group, form] = cells[0][0] + cells[1][0]
            print(f"  {first[group].name[:33]:<34}{form:>14}" + "".join(f"{f'{whole} ({bare})':>10}" for whole, bare in cells) + f"{totals[group, form]:>18}")

    print("\n  the other works of the six languages, as they are")
    for group, streams in texts.items():
        for stream in streams[1:]:
            mine = kept_source(stream.label, "natural", "written")
            cells = [counts(reference, text, "written") for one in (b, a) for reference, text in ((one, mine), (mine, one))]
            print(f"  {stream.name[:33]:<34}{'natural':>14}" + "".join(f"{f'{whole} ({bare})':>10}" for whole, bare in cells) + f"{cells[0][0] + cells[1][0]:>18}")

    told_rivals(b, totals)
    agreed = [name for name in names if all("b" in flags[group][name] for group in SIX)]
    never = [name for name in names if not any("b" in flags[group][name] for group in SIX)]
    print(f"\n  inside the range of B in all six: {', '.join(agreed) or '-'}")
    print(f"  inside the range of B in none of the six: {', '.join(never)}")
    for group in SIX:
        print(f"  {group}: inside the range of B: {', '.join(name for name in names if 'b' in flags[group][name])}")


def flags_of(name: str, text: metrics.Source, b: metrics.Source, a: metrics.Source) -> str:
    out = ""
    for letter, one in (("b", b), ("a", a)):
        out += letter if within(text.whole[name], one, name) else "."
        out += letter.upper() if within(one.whole[name], text, name) else "."
    return out


def within(value: float, reference: metrics.Source, name: str) -> bool:
    low, high = metrics.range_of([reference.whole[name], reference.halves[0][name], reference.halves[1][name]])
    return low <= value <= high


def counts(reference: metrics.Source, text: metrics.Source, stack: str) -> tuple[int, int]:
    held = metrics.similar(reference, text, stack).inside
    return len(held), len([name for name in held if name not in metrics.SCRIPT_BOUND])


def told_rivals(b: metrics.Source, totals: dict[tuple[str, str], int]) -> None:
    """
    The languages without a seam in the range of B that have the most measures inside it, measured with their
    halves so that the other direction can be asked too.
    """
    bounds = metrics.ranges("written")
    rows = [row for row in metrics.stored_languages() if row.get("natural") and not row.get("null")]
    inside = {row["name"]: len(metrics.inside(row["natural"], bounds)) for row in rows}
    seamed = {row["name"] for row in rows if bounds[SEAM][0] <= row["natural"][SEAM] <= bounds[SEAM][1]}
    ranked = sorted(rows, key=lambda row: -inside[row["name"]])
    print(f"\n  all {len(rows)} stored texts by the measures inside the range of B (as they are): " + "; ".join(f"{row['name'][:28]} {inside[row['name']]}{' (seam)' if row['name'] in seamed else ''}" for row in ranked[:10]))
    print("  the six among them: " + "; ".join(f"{row['name'][:28]} {inside[row['name']]} (place {ranked.index(row) + 1})" for row in ranked if row["name"] in seamed))
    without = sorted(inside[row["name"]] for row in rows if row["name"] not in seamed)
    print(f"  texts without a seam in the range: {len(without)}, measures inside: median {statistics.median(without):.0f}, highest {without[-1]}; the six: " + ", ".join(str(n) for n in sorted(inside[name] for name in seamed)))
    print("  the nearest without a seam, both directions:")
    best = 0
    for row in [row for row in ranked if row["name"] not in seamed][:RIVALS]:
        mine = kept_source(label_of(row["name"]), "natural", "written")
        forward, back = counts(b, mine, "written"), counts(mine, b, "written")
        best = max(best, forward[0] + back[0])
        print(f"    {row['name'][:44]:<46}in B {forward[0]} ({forward[1]}), B in it {back[0]} ({back[1]}), both ways {forward[0] + back[0]}; seam {row['natural'][SEAM]:.3f}")
    nearest = max(SIX, key=lambda group: totals[group, "natural"])
    print(f"  the nearest of the six, both ways with B: {nearest} {totals[nearest, 'natural']}; the nearest without a seam {best}")


def label_of(name: str) -> str:
    group = name.split("_")[0]
    paths = sorted(PERIOD.glob(f"{group}_*.txt"), key=lambda path: -path.stat().st_size)
    return f"{group}_{[path.stem for path in paths].index(name) + 1}"


def kept_source(label: str, form: str, stack: str, text: metrics.Text | None = None) -> metrics.Source:
    """
    A text measured whole and in its halves, read from the store when it was measured before. A text of a
    language is made by metrics.compared_source from its label (group_rank); another text is given.
    """
    for line in KEPT.read_text().splitlines() if KEPT.exists() else ():
        row = json.loads(line)
        if (row["label"], row["form"], row["stack"]) == (label, form, stack):
            return metrics.Source(label, row["whole"], tuple(row["halves"]))

    print(f"  measuring {label} {form} {stack}", file=sys.stderr, flush=True)
    if text is None:
        row = metrics.compared_source(("language", label, form, stack))
    else:
        found = metrics.source_of(label, text, stack)
        row = {"kind": "made", "label": label, "form": form, "stack": stack, "whole": found.whole, "halves": found.halves}
    with KEPT.open("a") as store:
        store.write(json.dumps(row) + "\n")
    return metrics.Source(label, row["whole"], tuple(row["halves"]))


def told_carriers(texts: dict[str, list[Stream]], own: dict[str, Stream]) -> None:
    """
    Question 2: the pairs of glyphs that carry the seam, the words behind them, and what is left without them.
    """
    print("\n\nCARRIERS (question 2): which pairs last glyph -> first glyph carry the seam")
    print("  share = the part of the raw information of the text that the pair holds (the raw information of a script with many signs is half chance: the column 'raw' against 'seam'); n = how many times, exp. = how many by chance; types = different pairs of words")
    for stream in [own["B"], own["A"], *(stream for streams in texts.values() for stream in streams)]:
        rng = random.Random(2)
        pairs = stream.pairs(stream.inside)
        group = stream.label.split("_")[0]
        print(f"\n  {stream.name}: {len(pairs)} boundaries{' inside lines' if stream.inside else ''}, raw {information(pairs):.3f} bits, seam {excess(pairs, rng):.3f}")
        told_pairs(stream, pairs)
        told_removed(stream, pairs, group, rng)
        if "clitic" in stream.gaps:
            told_clitics(stream, rng)
        if group == "tagalog":
            told_linker(stream)


def told_pairs(stream: Stream, pairs: list[tuple[Pair, int]]) -> None:
    glyphs = [pair for pair, _ in pairs]
    met, left, right = Counter(glyphs), Counter(a for a, _ in glyphs), Counter(b for _, b in glyphs)
    total = information(pairs)
    held = {pair: n / len(glyphs) * math.log2(n * len(glyphs) / (left[pair[0]] * right[pair[1]])) for pair, n in met.items()}
    behind: dict[Pair, Counter] = {}
    for pair, at in pairs:
        behind.setdefault(pair, Counter())[stream.words[at], stream.words[at + 1]] += 1
    top = sorted(held, key=lambda pair: -held[pair])[:SHOWN_PAIRS]
    print(f"    the {SHOWN_PAIRS} pairs with the most information hold {sum(held[pair] for pair in top) / total:.0%} of the raw information; the pairs with the same glyph on both sides {sum(n for (a, b), n in met.items() if a == b) / len(glyphs):.1%} of boundaries (by chance {sum(left[g] * right[g] for g in left) / len(glyphs) ** 2:.1%})")
    for pair in top:
        words = behind[pair].most_common(SHOWN_WORDS)
        print(f"    -{pair[0]} {pair[1]}-  {held[pair] / total:>4.0%}  n {met[pair]:>4}  exp. {left[pair[0]] * right[pair[1]] / len(glyphs):>5.0f}  types {len(behind[pair]):>4}  the commonest pair of words {words[0][1] / met[pair]:>4.0%}:  " + ", ".join(f"{''.join(a)} {''.join(b)} {n}" for (a, b), n in words))


def told_removed(stream: Stream, pairs: list[tuple[Pair, int]], group: str, rng: random.Random) -> None:
    whole = excess(pairs, rng)
    common = [word for word, _ in Counter(stream.words).most_common(max(COMMONEST))]
    sets = {f"the {n} commonest words": set(common[:n]) for n in COMMONEST}
    sets.update({label: {tuple(word) for word in words.split()} for label, words in NAMED.get(group, {}).items()})
    print(f"    without the boundaries that touch some words (the seam among the rest; carried = 1 - share of boundaries left x their seam / the seam of all, {whole:.3f}); the 10 commonest: " + " ".join("".join(word) for word in common[:10]))
    for label, words in sets.items():
        rest = [(pair, at) for pair, at in pairs if stream.words[at] not in words and stream.words[at + 1] not in words]
        touched = [(pair, at) for pair, at in pairs if stream.words[at] in words or stream.words[at + 1] in words]
        left = excess(rest, rng)
        print(f"      {label[:88]:<90} boundaries left {len(rest) / len(pairs):>4.0%}  seam among them {left:>6.3f}  among the taken out {excess(touched, rng):>6.3f}  carried {1 - len(rest) / len(pairs) * left / whole:>4.0%}")


def told_clitics(stream: Stream, rng: random.Random) -> None:
    """
    The boundaries written with a hyphen or an apostrophe and no space: a clitic that the reading of words
    splits off. How much of the seam sits there, and how often the two glyphs are the same (assimilation).
    """
    pairs = stream.pairs(None)
    joined = [(pair, at) for pair, at in pairs if stream.gaps[at] == "clitic"]
    apart = [(pair, at) for pair, at in pairs if stream.gaps[at] != "clitic"]
    if len(joined) < ENOUGH:
        print(f"    boundaries with a hyphen or an apostrophe: {len(joined)}, too few")
        return

    whole = excess(pairs, rng)
    same = sum(a == b for (a, b), _ in joined) / len(joined)
    elsewhere = sum(a == b for (a, b), _ in apart) / len(apart)
    before = Counter(stream.words[at] for _, at in joined).most_common(12)
    after = Counter(stream.words[at + 1] for _, at in joined).most_common(8)
    print(f"    boundaries with a hyphen or an apostrophe: {len(joined)} ({len(joined) / len(pairs):.0%}); seam there {excess(joined, rng):.3f}, among the other boundaries {excess(apart, rng):.3f} (carried {1 - len(apart) / len(pairs) * excess(apart, rng) / whole:.0%}); the same glyph on both sides {same:.1%}, at the other boundaries {elsewhere:.1%}")
    print("      words before: " + ", ".join(f"{''.join(word)} {n}" for word, n in before) + "; words after: " + ", ".join(f"{''.join(word)} {n}" for word, n in after))
    doubled = Counter((stream.words[at], stream.words[at + 1]) for (a, b), at in joined if a == b and len(stream.words[at]) > 1).most_common(8)
    print("      the same glyph on both sides, examples: " + ", ".join(f"{''.join(a)}-{''.join(b)} {n}" for (a, b), n in doubled))


def told_linker(stream: Stream) -> None:
    """
    Tagalog: how often the next word is na, by the end of the word before; and how many words end in -ng.
    """
    classes = {"a vowel": lambda w: w[-1] in VOWELS[:5], "-ng": lambda w: w[-2:] == ("n", "g"), "-n": lambda w: w[-1] == "n", "another consonant": lambda w: w[-1] not in VOWELS[:5] and w[-1] != "n" and w[-2:] != ("n", "g")}
    cells = []
    for label, belongs in classes.items():
        mine = [(a, b) for a, b in zip(stream.words, stream.words[1:]) if belongs(a) and len(a) > 2]
        cells.append(f"after {label} {sum(b == ('n', 'a') for _, b in mine)} of {len(mine)} ({sum(b == ('n', 'a') for _, b in mine) / len(mine):.1%})")
    print("    the next word is na, by the end of the word before (words of three letters and more): " + "; ".join(cells))
    long = [w for w in stream.words if len(w) > 3]
    print(f"    words of four letters and more that end in -ng: {sum(w[-2:] == ('n', 'g') for w in long) / len(long):.1%}; in a vowel {sum(w[-1] in VOWELS[:5] for w in long) / len(long):.1%}")


def information(pairs: list[tuple[Pair, int]]) -> float:
    return plain_information([pair for pair, _ in pairs])


def plain_information(pairs: list[Pair]) -> float:
    met, left, right = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    return sum(n / len(pairs) * math.log2(n * len(pairs) / (left[a] * right[b])) for (a, b), n in met.items())


def excess(pairs: list[tuple[Pair, int]], rng: random.Random) -> float:
    """
    The information between the two sides of a list of boundaries, less its mean with the right sides shuffled
    inside blocks of BLOCK boundaries; nan under ENOUGH boundaries.
    """
    if len(pairs) < ENOUGH:
        return math.nan

    glyphs = [pair for pair, _ in pairs]
    mixed = []
    for _ in range(SHUFFLES):
        right = []
        for start in range(0, len(glyphs), BLOCK):
            block = [b for _, b in glyphs[start : start + BLOCK]]
            rng.shuffle(block)
            right += block
        mixed.append(plain_information([(a, b) for (a, _), b in zip(glyphs, right)]))
    return plain_information(glyphs) - statistics.fmean(mixed)


def told_shape(texts: dict[str, list[Stream]], own: dict[str, Stream]) -> None:
    """
    Question 3: direction, depth, breaks and concentration of the seam, the manuscript and the languages by
    the same functions.
    """
    streams = [*own.values(), *(stream for found in texts.values() for stream in found)]
    print("\n\nSHAPE (question 3)")
    print("\n  DIRECTION: inside one type of word, the share of the errors of 'always the commonest variant' that the neighbour takes away (boundary_direction.within_type_gain; learned on even blocks of 280 words, scored on odd)")
    print("  start <- end before: the variant is the first glyph of the word (the rest is the type), the clue the last glyph of the word before. end <- start after: the variant is the last glyph, the clue the first glyph of the next word.")
    print("  dropped: the variant is a glyph that is there or is not (y / yr, at / t, e / ed, okedy / qokedy): a word is a variant of the word without its first (last) glyph when both stand in the text. In brackets the number of tested words; shuffled = the same on the words shuffled.")
    print(f"  start <- word before: the first glyph again, the clue is the whole word before when it is one of the {CLUE_WORDS} commonest (a mutation is set off by a word, a rule of sounds by a glyph).")
    print(f"  {'text':<40}{'start <- end before':>24}{'shuffled':>9}{'end <- start after':>24}{'shuffled':>9}{'dropped at the start':>24}{'shuffled':>9}{'dropped at the end':>24}{'shuffled':>9}{'start <- word before':>24}{'shuffled':>9}")
    for stream in streams:
        mixed = stream.words[:]
        random.Random(3).shuffle(mixed)
        cells = ""
        for test in direction_tests(stream.words):
            gain, n = test(stream.words)
            cells += f"{f'{gain:+.1%} ({n})':>24}{test(mixed)[0]:>+9.1%}"
        print(f"  {stream.name[:38]:<40}{cells}")
    for sample in ("B", "A"):
        gain, n = within_type_gain(own[sample].words, split_prefix, clue_before)
        print(f"  manuscript {sample}, the start as the project splits it (qo, o, y, d, s before the rest): start <- end before {gain:+.1%} ({n})")

    print("\n  what alternates: the types with the most variants told by the neighbour (variant: how many times, and the commonest neighbouring words)")
    for stream in [own["B"], *(found[0] for found in texts.values())]:
        tests = direction_tests(stream.words)
        for label, test, before in (("start, substituted", tests[0], True), ("start, dropped", tests[2], True), ("end, dropped", tests[3], False)):
            print(f"    {stream.name[:38]}, {label}: " + " | ".join(alternations(stream.words, test.split, before)))

    print("\n  DEPTH: bits above the same statistic on the words shuffled inside blocks. first = last glyph ~ first glyph of the next word; second = last glyph ~ second glyph of the next word, given its first;")
    print("  before the last = the glyph before the last ~ first glyph of the next word, given the last. A word of one glyph has an empty second glyph. In a language the whole word follows from the word before, so depth alone does not tell a seam from a tie of words.")
    print(f"  {'text':<40}{'first':>9}{'second':>9}{'before the last':>17}{'second / first':>16}")
    for stream in streams:
        found = depth(stream)
        print(f"  {stream.name[:38]:<40}{found['first']:>9.3f}{found['second']:>9.3f}{found['before']:>17.3f}{found['second'] / found['first']:>16.0%}")

    print("\n  BREAKS: the seam by the kind of boundary (bits above shuffled; in brackets the number of boundaries; - under 300)")
    kinds = ("space", "clitic", "mark", "stop", "line", "paragraph")
    print(f"  {'text':<40}" + "".join(f"{kind:>18}" for kind in kinds))
    for stream in streams:
        rng = random.Random(4)
        cells = ""
        for kind in kinds:
            pairs = stream.pairs((kind,))
            cells += f"{'-' if len(pairs) < ENOUGH else f'{excess(pairs, rng):.3f} ({len(pairs)})':>18}"
        print(f"  {stream.name[:38]:<40}{cells}")

    print("\n  CONCENTRATION: the seam among the boundaries that touch none of the N commonest words (in brackets: that seam as a share of the seam of all boundaries; the share of boundaries left),")
    print("  and the share of the seam carried by the N commonest (1 - share of boundaries left x their seam / the seam of all); the 10 commonest touch 1 - left of the boundaries")
    print(f"  {'text':<40}{'all':>8}" + "".join(f"{'without ' + str(n):>24}" for n in COMMONEST) + f"{'carried by 10':>15}{'by 50':>8}{'by 200':>8}")
    for stream in streams:
        rng = random.Random(5)
        pairs = stream.pairs(stream.inside)
        whole = excess(pairs, rng)
        common = [word for word, _ in Counter(stream.words).most_common(max(COMMONEST))]
        cells, carried = "", []
        for n in COMMONEST:
            taken = set(common[:n])
            rest = [(pair, at) for pair, at in pairs if stream.words[at] not in taken and stream.words[at + 1] not in taken]
            left = excess(rest, rng)
            cells += f"{f'{left:.3f} ({left / whole:.0%}; {len(rest) / len(pairs):.0%})':>24}"
            carried.append(1 - len(rest) / len(pairs) * left / whole)
        print(f"  {stream.name[:38]:<40}{whole:>8.3f}{cells}{carried[0]:>15.0%}{carried[1]:>8.0%}{carried[2]:>8.0%}")


def direction_tests(words: list[Word]) -> list[DirectionTest]:
    known = set(words)
    common = {word for word, _ in Counter(words).most_common(CLUE_WORDS)}
    return [
        DirectionTest(first_glyph, clue_before),
        DirectionTest(last_glyph, clue_after),
        DirectionTest(lambda word: dropped_start(word, known), clue_before),
        DirectionTest(lambda word: dropped_end(word, known), clue_after),
        DirectionTest(first_glyph, lambda previous, following: previous if previous in common else OTHER),
    ]


def first_glyph(word: Word) -> Split | None:
    return (word[1:], word[:1]) if len(word) > 2 else None


def last_glyph(word: Word) -> Split | None:
    return (word[:-1], word[-1:]) if len(word) > 2 else None


def dropped_start(word: Word, known: set[Word]) -> Split:
    if len(word) > 1 and word[1:] in known:
        return word[1:], word[:1]
    return word, ()


def dropped_end(word: Word, known: set[Word]) -> Split:
    if len(word) > 1 and word[:-1] in known:
        return word[:-1], word[-1:]
    return word, ()


def clue_before(previous: Word | None, following: Word | None) -> str:
    return previous[-1] if previous else "#"


def clue_after(previous: Word | None, following: Word | None) -> str:
    return following[0] if following else "#"


def alternations(words: list[Word], split, before: bool, shown: int = 3) -> list[str]:
    """
    The types of word whose variant the neighbouring glyph tells best: for each variant how many times it
    stands and the two commonest neighbouring words.
    """
    by_type: dict[Word, list[tuple[Word, str, Word]]] = {}
    for at, word in enumerate(words):
        parts = split(word)
        neighbour = at - 1 if before else at + 1
        if parts is None or not 0 <= neighbour < len(words):
            continue

        clue = words[neighbour][-1] if before else words[neighbour][0]
        by_type.setdefault(parts[0], []).append((parts[1], clue, words[neighbour]))

    scored = []
    for stem, found in by_type.items():
        variants = Counter(variant for variant, _, _ in found)
        if len(variants) < 2 or variants.most_common(2)[1][1] < 5:
            continue

        scored.append((len(found) * plain_information([(variant, clue) for variant, clue, _ in found]), stem, found, variants))
    out = []
    for _, stem, found, variants in sorted(scored, key=lambda item: -item[0])[:shown]:
        cells = []
        for variant, n in variants.most_common(3):
            beside = Counter(neighbour for mine, _, neighbour in found if mine == variant).most_common(2)
            form = "".join(variant + stem if before else stem + variant)
            cells.append(f"{form} {n} ({'after' if before else 'before'} " + ", ".join(f"{''.join(w)} {k}" for w, k in beside) + ")")
        out.append("; ".join(cells))
    return out or ["-"]


def depth(stream: Stream) -> dict[str, float]:
    kinds = stream.inside
    rng = random.Random(6)
    real = depth_statistics(stream.words, stream.gaps, kinds)
    mixed = []
    for _ in range(SHUFFLES):
        words = []
        for start in range(0, len(stream.words), BLOCK):
            block = stream.words[start : start + BLOCK]
            rng.shuffle(block)
            words += block
        mixed.append(depth_statistics(words, stream.gaps, kinds))
    return {key: real[key] - statistics.fmean(found[key] for found in mixed) for key in real}


def depth_statistics(words: list[Word], gaps: list[str], kinds: tuple[str, ...] | None) -> dict[str, float]:
    rows = [(a[-2] if len(a) > 1 else "", a[-1], b[0], b[1] if len(b) > 1 else "") for a, b, gap in zip(words, words[1:], gaps) if kinds is None or gap in kinds]
    return {
        "first": plain_information([(last, first) for _, last, first, _ in rows]),
        "second": conditional_information([(last, first, second) for _, last, first, second in rows]),
        "before": conditional_information([(before, last, first) for before, last, first, _ in rows]),
    }


def conditional_information(rows: list[tuple[str, str, str]]) -> float:
    """
    I(x; z | y) of rows (x, y, z), in bits.
    """
    return entropy(Counter((x, y) for x, y, _ in rows)) + entropy(Counter((y, z) for _, y, z in rows)) - entropy(Counter(rows)) - entropy(Counter(y for _, y, _ in rows))


def entropy(met: Counter) -> float:
    total = sum(met.values())
    return -sum(n / total * math.log2(n / total) for n in met.values())


def told_script(texts: dict[str, list[Stream]]) -> None:
    """
    Question 4: the Ethiopic script against its transliteration, and the languages in Latin letters written in
    syllable signs.
    """
    bounds = metrics.ranges("written")
    table = metrics.stored_table("written")
    print("\n\nSCRIPT (question 4): Amharic and Ge'ez in signs and in letters")
    print("  a sign is read by its Unicode name, ETHIOPIC SYLLABLE <consonant><vowel>: the consonant is one letter (a W after another consonant is a second letter, the glottal and the pharyngeal sign are consonants),")
    print("  the vowel one letter by its order: A = 1st, U = 2nd, I = 3rd, AA = 4th, EE = 5th, E = 6th, O = 7th, OA. The 6th order is the consonant alone or with a short vowel; both readings are measured: 'bare' writes the consonant alone, 'with e' writes the short vowel every time.")
    told_signs([stream for group in ETHIOPIC for stream in texts[group]])
    print(f"\n  range of B: seam {told_range(bounds[SEAM])}, word length {told_range(bounds[LENGTH])}, spread {told_range(bounds[SPREAD])}, bits per glyph {told_range(bounds['bits per glyph'])}; B itself: {table[SEAM]['B']:.3f}, {table[LENGTH]['B']:.2f}, {table[SPREAD]['B']:.2f}, {table['bits per glyph']['B']:.2f}, {len({g for w in manuscript_stream('B').words for g in w})} glyphs")
    print(f"  {'text':<34}{'form':>12}{'glyphs':>8}{'seam':>8}{'shuffled':>10}{'length':>8}{'spread':>8}{'in the range: seam, length, spread':>38}")
    for group in ETHIOPIC:
        for stream in texts[group]:
            forms = {"signs": stream.words, "bare": [letters_of(word, False) for word in stream.words], "with e": [letters_of(word, True) for word in stream.words]}
            for form, words in forms.items():
                print(f"  {stream.name[:32]:<34}{form:>12}{told_form(words, bounds)}")
    print("\n  the two largest texts measured whole in letters (the 36 measures against the range of B as written)")
    for group in ETHIOPIC:
        stream = texts[group][0]
        signs = kept_source(stream.label, "natural", "written")
        cells = [f"signs {len(metrics.similar(metrics.manuscript_source('written', 'B'), signs, 'written').inside)}"]
        for form, full in (("bare", False), ("with e", True)):
            text = metrics.as_text(metrics.in_lines_of_b([letters_of(word, full) for word in stream.words]))
            mine = kept_source(f"{stream.label} {form}", "natural", "written", text)
            cells.append(f"{form} {len(metrics.similar(metrics.manuscript_source('written', 'B'), mine, 'written').inside)} (bits per glyph {mine.whole['bits per glyph']:.2f}, word-bigram gain {mine.whole[GAIN]:.3f}, last glyph / word as predictor {mine.whole[PREDICTOR]:.2f})")
        print(f"    {stream.name}: " + "; ".join(cells) + f"; signs: bits per glyph {signs.whole['bits per glyph']:.2f}, word-bigram gain {signs.whole[GAIN]:.3f}, last glyph / word as predictor {signs.whole[PREDICTOR]:.2f}")

    print("\n  where the seam of the signs sits: the two halves of the last sign against the two halves of the first sign of the next word (bits above shuffled)")
    print(f"  {'text':<34}{'sign ~ sign':>13}{'cons. ~ cons.':>15}{'vowel ~ cons.':>15}{'cons. ~ vowel':>15}{'vowel ~ vowel':>15}{'vowel ~ sign':>14}{'sign ~ cons.':>14}")
    for group in ETHIOPIC:
        for stream in texts[group]:
            print(f"  {stream.name[:32]:<34}" + "".join(f"{value:>{width}.3f}" for value, width in zip(halves_of_signs(stream), (13, 15, 15, 15, 15, 14, 14))))

    told_syllable_signs(bounds)


def told_signs(streams: list[Stream]) -> None:
    met = Counter(g for stream in streams for word in stream.words for g in word)
    consonants, vowels, other = Counter(), Counter(), Counter()
    for sign, n in met.items():
        parts = parts_of(sign)
        if parts is None:
            other[sign] += n
            continue

        consonants[parts[0]] += n
        vowels[parts[1]] += n
    total = sum(met.values())
    print(f"  signs in the {len(streams)} texts: {len(met)} different; consonants read from the names ({len(consonants)}): " + " ".join(f"{name.strip().lower()}:{n}" for name, n in consonants.most_common()))
    print("  vowel orders (share of signs): " + ", ".join(f"{name} {n / total:.1%}" for name, n in vowels.most_common()) + f"; signs that are not syllables {sum(other.values()) / total:.2%} ({' '.join(list(other)[:12])})")
    sample = streams[0].words[40:48]
    print("  example (Amharic): " + "; ".join(f"{''.join(word)} = {'-'.join(letters_of(word, False))} / {'-'.join(letters_of(word, True))}" for word in sample))


@functools.lru_cache(maxsize=None)
def parts_of(sign: str) -> tuple[str, str] | None:
    """
    Consonant and vowel of an Ethiopic sign from its Unicode name; None for a sign that is not a syllable.
    """
    name = unicodedata.name(sign, "")
    if not name.startswith("ETHIOPIC SYLLABLE "):
        return None

    name = name.removeprefix("ETHIOPIC SYLLABLE ")
    for cut in range(1, len(name)):
        if name[cut:] in VOWEL_NAMES:
            return name[:cut], name[cut:]
    raise ValueError(f"no vowel in the name of {sign}: {name}")


def letters_of(word: Word, full: bool) -> Word:
    out: list[str] = []
    for sign in word:
        parts = parts_of(sign)
        if parts is None:
            out.append(sign)
            continue

        consonant, vowel = parts[0].strip().lower(), parts[1].lower()
        out += [consonant[:-1], "w"] if len(consonant) > 1 and consonant.endswith("w") else [consonant]
        if vowel != SIXTH.lower() or full:
            out.append(vowel)
    return tuple(out)


def told_form(words: list[Word], bounds: dict[str, tuple[float, float]]) -> str:
    mixed = words[:]
    random.Random(1).shuffle(mixed)
    seam, length, wide = stored_seam(words), mean_length(words), spread(words)
    inside = [bounds[name][0] <= value <= bounds[name][1] for name, value in ((SEAM, seam), (LENGTH, length), (SPREAD, wide))]
    return f"{len({g for w in words for g in w}):>8}{seam:>8.3f}{stored_seam(mixed):>10.3f}{length:>8.2f}{wide:>8.2f}{', '.join('yes' if one else 'no' for one in inside):>38}"


def halves_of_signs(stream: Stream) -> list[float]:
    rng = random.Random(7)
    rows = []
    for at, (a, b) in enumerate(zip(stream.words, stream.words[1:])):
        last, first = parts_of(a[-1]), parts_of(b[0])
        if last and first:
            rows.append((a[-1], b[0], *last, *first, at))
    views = ((0, 1), (2, 4), (3, 4), (2, 5), (3, 5), (3, 1), (0, 4))
    return [excess([((row[x], row[y]), row[-1]) for row in rows], rng) for x, y in views]


def told_syllable_signs(bounds: dict[str, tuple[float, float]]) -> None:
    """
    The reverse: the largest text of every group in Latin letters written in syllable signs, one sign for a
    distinct syllable. Controls: the syllables shuffled inside every word; the words shuffled.
    """
    rows = [row for row in metrics.stored_languages() if row.get("glued by rank") and row.get("latin") and not row.get("null")]
    print(f"\n  THE REVERSE: {len(rows)} texts in Latin letters (the largest of every group) written in syllable signs (syllable_id.syllabify at the vowels {VOWELS}; a sign = a distinct syllable)")
    print("  controls: the syllables shuffled inside every word (the length of the word stays); the words shuffled")
    print(f"  {'text':<44}{'letters: seam':>14}{'length':>8}{'spread':>8} |{'signs':>7}{'seam':>8}{'length':>8}{'spread':>8} |{'syllables shuffled':>20}{'words shuffled':>16}")
    found = []
    for row in sorted(rows, key=lambda row: row["name"]):
        words = metrics.language_words(PERIOD / f"{row['name']}.txt")
        signs = [tuple(syllabify("".join(word), VOWELS)) for word in words]
        rng = random.Random(row["name"])
        inside = [tuple(rng.sample(word, len(word))) for word in signs]
        mixed = signs[:]
        rng.shuffle(mixed)
        one = (row["name"], stored_seam(words), mean_length(words), spread(words), len({g for w in signs for g in w}), stored_seam(signs), mean_length(signs), spread(signs), stored_seam(inside), stored_seam(mixed))
        found.append(one)
        if row["group"] in (*SIX, "latin", "italian", "oldczech", "enhg", "castilian", "me", "hawaiian", "vietnamese", "finnish", "turkish", "hungarian"):
            print(f"  {one[0][:42]:<44}{one[1]:>14.3f}{one[2]:>8.2f}{one[3]:>8.2f} |{one[4]:>7}{one[5]:>8.3f}{one[6]:>8.2f}{one[7]:>8.2f} |{one[8]:>20.3f}{one[9]:>16.3f}")
    print(f"  {'median of ' + str(len(found)) + ' texts':<44}" + f"{statistics.median(r[1] for r in found):>14.3f}{statistics.median(r[2] for r in found):>8.2f}{statistics.median(r[3] for r in found):>8.2f} |{statistics.median(r[4] for r in found):>7.0f}{statistics.median(r[5] for r in found):>8.3f}{statistics.median(r[6] for r in found):>8.2f}{statistics.median(r[7] for r in found):>8.2f} |{statistics.median(r[8] for r in found):>20.3f}{statistics.median(r[9] for r in found):>16.3f}")
    low, high = bounds[SEAM]
    print(f"  seam in the range of B ({told_range(bounds[SEAM])}): in letters {sum(low <= r[1] <= high for r in found)} of {len(found)}, in syllable signs {sum(low <= r[5] <= high for r in found)}, above the range in signs {sum(r[5] > high for r in found)}; with the syllables shuffled inside words {sum(low <= r[8] <= high for r in found)} in the range and {sum(r[8] > high for r in found)} above")
    low, high = bounds[SPREAD]
    print(f"  spread of word length in the range of B ({told_range(bounds[SPREAD])}): in letters {sum(low <= r[3] <= high for r in found)} of {len(found)}, in syllable signs {sum(low <= r[7] <= high for r in found)}, under the range in signs {sum(r[7] < low for r in found)}")
    low, high = bounds[LENGTH]
    print(f"  word length in the range of B ({told_range(bounds[LENGTH])}): in letters {sum(low <= r[2] <= high for r in found)} of {len(found)}, in syllable signs {sum(low <= r[6] <= high for r in found)}, under the range in signs {sum(r[6] < low for r in found)}")
    print(f"  different syllable signs in a text: from {min(r[4] for r in found)} to {max(r[4] for r in found)}; the seam in signs is higher than in letters in {sum(r[5] > r[1] for r in found)} of {len(found)} texts, the lowest in signs {min(r[5] for r in found):.3f}")
    print(f"  the seam in signs over the seam in letters: median {statistics.median(r[5] / r[1] for r in found):.2f} times; the seam with the syllables shuffled inside words over the seam in signs: median {statistics.median(r[8] / r[5] for r in found):.0%}")
    both = [r[0] for r in found if bounds[SEAM][0] <= r[5] <= bounds[SEAM][1] and bounds[SPREAD][0] <= r[7] <= bounds[SPREAD][1]]
    print(f"  seam and spread both in the range of B in syllable signs: {len(both)} of {len(found)}: {', '.join(both) or '-'}")

    b = metrics.manuscript_source("written", "B")
    print("  two texts in syllable signs measured whole (the 36 measures against the range of B as written):")
    for label in ("latin_1", "italian_1"):
        group, rank = label.split("_")
        path = sorted(PERIOD.glob(f"{group}_*.txt"), key=lambda path: -path.stat().st_size)[int(rank) - 1]
        signs = [tuple(syllabify("".join(word), VOWELS)) for word in metrics.language_words(path)]
        mine = kept_source(f"{label} syllable signs", "natural", "written", metrics.as_text(metrics.in_lines_of_b(signs)))
        held = metrics.similar(b, mine, "written").inside
        print(f"    {path.stem}: {len(held)} inside; seam {mine.whole[SEAM]:.3f}, bits per glyph {mine.whole['bits per glyph']:.2f}, word length {mine.whole[LENGTH]:.2f}, spread {mine.whole[SPREAD]:.2f}, word-bigram gain {mine.whole[GAIN]:.3f}; inside: {', '.join(held)}")


def told_different(texts: dict[str, list[Stream]]) -> None:
    """
    Question 5: the tie between neighbouring words in the three forms, and the measures that keep all six out.
    """
    stored = {row["name"]: row for row in metrics.stored_languages()}
    written, careful = metrics.ranges("written"), metrics.ranges("careful")
    table, cut_table = metrics.stored_table("written"), metrics.stored_table("careful")
    rows = [row for row in stored.values() if row.get("glued by rank") and not row.get("null")]
    latin = [row for row in rows if row.get("cut")]
    print("\n\nDIFFERENT (question 5): the tie between neighbouring words (word-bigram gain, bits) as written, glued by the habit of the manuscript, glued and cut again")
    print(f"  manuscript B as written {table[GAIN]['B']:.4f} (range {written[GAIN][0]:.4f}..{written[GAIN][1]:.4f}), A {table[GAIN]['A']:.4f}; B carefully cut {cut_table[GAIN]['B']:.4f} (range {careful[GAIN][0]:.4f}..{careful[GAIN][1]:.4f})")
    print(f"  {'text':<34}{'natural':>9}{'glued':>9}{'cut':>9}{'glued/natural':>15}{'cut/natural':>13}{'natural / top of B':>20}{'cut / top of careful B':>24}{'by rank: glued':>16}{'cut':>8}")
    for group in SIX:
        row = stored[texts[group][0].name]
        cut = row.get("cut")
        print(f"  {row['name'][:32]:<34}{row['natural'][GAIN]:>9.3f}{row['glued'][GAIN]:>9.3f}{told_cut(cut):>9}{row['glued'][GAIN] / row['natural'][GAIN]:>15.0%}{told_ratio(cut, row['natural'][GAIN]):>13}{row['natural'][GAIN] / written[GAIN][1]:>19.0f}x{told_ratio(cut, careful[GAIN][1], times=True):>24}{row['glued by rank'][GAIN]:>16.3f}{told_cut(row.get('cut by rank')):>8}")
    print(f"  all {len(rows)} largest texts: natural median {statistics.median(row['natural'][GAIN] for row in rows):.3f}, lowest {min(row['natural'][GAIN] for row in rows):.3f}; glued/natural median {statistics.median(row['glued'][GAIN] / row['natural'][GAIN] for row in rows):.0%}, from {min(row['glued'][GAIN] / row['natural'][GAIN] for row in rows):.0%} to {max(row['glued'][GAIN] / row['natural'][GAIN] for row in rows):.0%}; cut/natural ({len(latin)} in Latin letters) median {statistics.median(row['cut'][GAIN] / row['natural'][GAIN] for row in latin):.0%}, from {min(row['cut'][GAIN] / row['natural'][GAIN] for row in latin):.0%} to {max(row['cut'][GAIN] / row['natural'][GAIN] for row in latin):.0%}")
    ratios = sorted(row["glued"][GAIN] / row["natural"][GAIN] for row in rows)
    print("  place of the six by glued/natural among the " + str(len(rows)) + " (1 = loses the most): " + ", ".join(f"{group} {ratios.index(stored[texts[group][0].name]['glued'][GAIN] / stored[texts[group][0].name]['natural'][GAIN]) + 1}" for group in SIX))

    print("\n  measures that put the six outside the range of B (as they are, against the table as written), with the value of B and of each of the six; † = made for the glyphs of the manuscript")
    names = [name for name in written if not any(written[name][0] <= stored[texts[group][0].name]["natural"][name] <= written[name][1] for group in SIX)]
    print(f"  {'measure':<34}{'B':>9}{'range of B':>20}" + "".join(f"{group:>11}" for group in SIX))
    for name in names:
        print(f"  {(name + (' †' if name in metrics.SCRIPT_BOUND else ''))[:33]:<34}{metrics.shown(table[name]['B']):>9}{metrics.shown(written[name][0]) + '..' + metrics.shown(written[name][1]):>20}" + "".join(f"{metrics.shown(stored[texts[group][0].name]['natural'][name]):>11}" for group in SIX))
    print(f"  {len(names)} measures of {len(written)} keep all six out; without the measures made for the glyphs {len([name for name in names if name not in metrics.SCRIPT_BOUND])} of {len([name for name in written if name not in metrics.SCRIPT_BOUND])}")


def told_cut(values: dict[str, float] | None) -> str:
    return f"{values[GAIN]:.3f}" if values else "-"


def told_ratio(values: dict[str, float] | None, against: float, times: bool = False) -> str:
    if not values:
        return "-"
    return f"{values[GAIN] / against:.0f}x" if times else f"{values[GAIN] / against:.0%}"


@dataclass
class DirectionTest:
    """
    One reading of "which side changes": how a word splits into type and variant, and which glyph of which
    neighbour is the clue.
    """

    split: object
    clue: object

    def __call__(self, words: list[Word]) -> tuple[float, int]:
        return within_type_gain(words, self.split, self.clue)


@dataclass
class Stream:
    """
    The words of a text in order, with the kind of the boundary behind every word but the last.
    """

    label: str
    name: str
    words: list[Word]
    gaps: list[str]

    @property
    def inside(self) -> tuple[str, ...] | None:
        """
        The kinds of boundary the seam is taken on: inside lines in the manuscript, every boundary in a language.
        """
        return ("space",) if self.name.startswith("manuscript") else None

    def pairs(self, kinds: tuple[str, ...] | None) -> list[tuple[Pair, int]]:
        """
        (last glyph, first glyph) and the place of the first word, for the boundaries of the given kinds.
        """
        return [((a[-1], b[0]), at) for at, (a, b, gap) in enumerate(zip(self.words, self.words[1:], self.gaps)) if kinds is None or gap in kinds]


if __name__ == "__main__":
    main()
