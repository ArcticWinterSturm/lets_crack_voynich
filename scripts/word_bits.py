"""
How many bits does one unit of the text carry, form by form, and how much of the small core is made by the cut? (RemoteFox, 6 Oct 2026)

A quick count of 6 Oct (docs/pozorovani/bucket_korpus.md, "Kolik nese jedna jednotka") said: after the last cut the core of a word of
language B has only 13 equally common choices, against 25 in the text as written. The cuts make units without a
core (a piece cut off a word is a word of its own), so part of that fall is the cut and not the text. The bucket
form (scripts/corpus.py, layer bucket) glues such pieces back to their words. This script takes the count again
on every form and says how much of the fall is left when a unit is one bucket.

Measure   The entropy of the unit in bits and its chain by scripts/word_parts.parts: the beginning; the core
          when the beginning is known; the ending when the beginning and the core are known. The three add up
          to the entropy of the unit. For every part 2^H (the number of equally common choices with the same
          uncertainty) and the number of different values; the three commonest cores; the share of units
          without a core ("-" of word_parts.parts; a beginning that stands alone counts as a core there).
Forms     The six forms of scripts/metrics.py: written, clean, careful, loose, standing, bucket. And three
          variants made here from the table of the corpus, to see what the choices of the bucket form do: the
          pieces glued and nothing cut; the bucket form with pieces written together in more than 60 %; the
          bucket form with every word of the pattern that is mostly written together taken for a piece, with a
          core or without (the rule without its condition). The bucket form is also made here again from the
          cut into standing words and must come out as the layer of the table.
Samples   Language B and hands 1, 2, 3 of the text of paragraphs, the first SIZE units (all of them where
          there are fewer). And the same on the dense text: the lines of paragraphs that no drawing breaks.
Null      None: this is a description, not a test. It says nothing about whether a unit is a bucket; the
          bucket form is built on that model, so the question is circular there (docs/pozorovani/bucket_korpus.md).
Controls  (1) The five rows of the quick count for B must come out (REFERENCE, to TOLERANCE). (2) The size of
          the sample: the entropy counted from frequencies is too low, more so with more different values. It
          is counted again with the correction of Miller and Madow (+ (K - 1) / (2 N ln 2); for a part of the
          chain the difference of two corrected entropies) and with every text cut down to the same number of
          units, the smallest in its table. The script says whether a difference between forms changes.
Merged    The free variants, as the corpora are read: t->k, f->p, sh->ch, cth->ckh, cfh->cph, ii/iii->i.

Predicted before the first run: in the bucket form of B the core lies between the text as written and the cut
into standing words, nearer to the written (4.2 to 4.4 bits, 18 to 21 choices), and 17 to 19 % of the units have
no core (written 16 %, standing 23 %); so most of the fall from 25 to 13 choices is the cut.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/word_bits.py > word_bits_run.txt
"""

from __future__ import annotations

import math
import corpus
import metrics
from word_parts import parts
from collections import Counter
from dataclasses import dataclass

SIZE = 20_000
FORMS = ("written", "clean", "careful", "loose", "standing", "bucket")
GLUED_ONLY = "pieces glued, nothing cut"
STRICTER = "bucket, pieces over 60 %"
EVERY = "bucket, pieces with a core too"
VARIANTS = (GLUED_ONLY, STRICTER, EVERY)
SAMPLES = {"B": {"language": "B"}, "hand 1": {"hands": "1"}, "hand 2": {"hands": "2"}, "hand 3": {"hands": "3"}}
WHOLE = "the whole text of paragraphs"
DENSE = "the dense text (lines of paragraphs that no drawing breaks)"
TEXTS = {WHOLE: {}, DENSE: {"broken": False}}
ANSWERED = ("written", "clean", GLUED_ONLY, "standing", "bucket", STRICTER, EVERY)
COMPARED = (("standing", "written"), ("bucket", "written"), ("bucket", "standing"), ("bucket", "clean"))
REFERENCE = {
    "written": (8.91, 2.05, 4.64, 2.22),
    "clean": (8.72, 2.01, 4.48, 2.23),
    "careful": (7.50, 1.92, 3.41, 2.16),
    "loose": (7.38, 2.00, 3.15, 2.24),
    "standing": (7.94, 1.97, 3.68, 2.29),
}
TOLERANCE = 0.005
STRICT = 0.6
SHOWN = 3
EMPTY = "-"
CORE = 2

Word = tuple[str, ...]


def main() -> None:
    made = variants()
    found = {}
    for text, broken in TEXTS.items():
        units = {(sample, form): units_of(form, {**where, **broken}, made) for sample, where in SAMPLES.items() for form in (*FORMS, *VARIANTS)}
        for sample, where in SAMPLES.items():
            if units[sample, "bucket"] != glued_units({**where, **broken}, "standing_stem", made["bucket"]):
                raise ValueError(f"{text}, {sample}: the layer bucket of the table is not the bucket form made from the cut into standing words")

        equal = min(SIZE, *(len(words) for words in units.values()))
        found[text] = {key: (bits_of(words[:SIZE]), bits_of(words[:equal])) for key, words in units.items()}
        told_tables(text, found[text], units, equal)

    told_reference(found[WHOLE])
    told_correction(found)
    told_answer(found)


def variants() -> dict[str, frozenset[Word]]:
    """
    The pieces of the bucket form and of its variants, learned as scripts/corpus.py learns them: on the text of
    paragraphs without noise.
    """
    text = [token for token in corpus.tokens() if token.kind == "P" and token.noise == "-"]
    met = corpus.glued_ahead(corpus.stems_of(corpus.writing(text)))
    pieces = {"bucket": corpus.pieces_of(met), GLUED_ONLY: corpus.pieces_of(met), STRICTER: corpus.pieces_of(met, STRICT), EVERY: corpus.mostly_glued(met)}
    print(f"UNITS: the entropy of one unit and of its beginning, core and ending; the first {SIZE} units of a sample, free variants merged")
    print(f"  pieces of the bucket form ({len(pieces['bucket'])}): {' '.join(sorted(''.join(piece) for piece in pieces['bucket']))}")
    print(f"  pieces over {STRICT:.0%} ({len(pieces[STRICTER])}): {' '.join(sorted(''.join(piece) for piece in pieces[STRICTER]))}; with a core too: {len(pieces[EVERY])}")
    return pieces


def units_of(form: str, where: dict, made: dict[str, frozenset[Word]]) -> list[Word]:
    if form in metrics.LAYERS:
        text = corpus.paragraphs(metrics.LAYERS[form] + ("merged",), **where)
        return [word for paragraph in text for line in paragraph for word in line]
    return glued_units(where, "stem" if form == GLUED_ONLY else "standing_stem", made[form])


def glued_units(where: dict, column: str, pieces: frozenset[Word]) -> list[Word]:
    """
    A sample of the text of paragraphs with the pieces glued to their neighbours in every piece of writing, the
    way the layer bucket is made; column says what a written word is cut into before (standing_stem: into
    standing words, stem: not at all).
    """
    out = []
    for paragraph in corpus.paragraph_tokens(**where):
        for line in paragraph:
            for part in corpus.writing([token for token in line if token.noise == "-"]):
                out += [corpus.glyphs_of(bucket.text, True) for bucket in corpus.buckets_of([getattr(token, column).split() for token in part], pieces)]
    return out


def bits_of(words: list[Word]) -> UnitBits:
    cut = [parts(word) for word in words]
    seen = (Counter(cut), Counter(part[0] for part in cut), Counter(part[:2] for part in cut))
    cores = Counter(part[1] for part in cut)
    return UnitBits(
        len(words),
        chain(seen, entropy),
        chain(seen, corrected),
        (len(seen[0]), len(seen[1]), len(cores), len({part[2] for part in cut})),
        cores[EMPTY] / len(words),
        [(core, n / len(words)) for core, n in cores.most_common(SHOWN)],
        abs(entropy(Counter(words)) - entropy(seen[0])),
    )


def chain(seen: tuple[Counter, Counter, Counter], measure) -> tuple[float, float, float, float]:
    """
    The unit, the beginning, the core when the beginning is known, the ending when both are known.
    """
    whole, first, two = (measure(counts) for counts in seen)
    return whole, first, two - first, whole - two


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(n / total * math.log2(n / total) for n in seen.values())


def corrected(seen: Counter) -> float:
    return entropy(seen) + (len(seen) - 1) / (2 * sum(seen.values()) * math.log(2))


def told_tables(text: str, found: dict, units: dict, equal: int) -> None:
    print(f"\n{text.upper()}")
    print(f"  units in the sample (all of them, the forms in the order {', '.join(FORMS)}): " + "; ".join(f"{sample} " + " / ".join(str(len(units[sample, form])) for form in FORMS) for sample in SAMPLES))
    for sample in SAMPLES:
        print(f"\n  {sample}; in brackets the number of equally common choices and the number of different values; then the same with the correction of Miller and Madow, and on the first {equal} units")
        print(f"  {'form':<32}{'units':>6}{'unit':>7}{'beginning':>18}{'core':>22}{'ending':>18}{'no core':>9}   {'commonest cores':<34}|{'corrected: unit':>16}{'beg.':>6}{'core':>6}{'end.':>6} |{'equal size: unit':>17}{'beg.':>6}{'core':>6}{'end.':>6}{'no core':>9}")
        for form in (*FORMS, *VARIANTS):
            first, second = found[sample, form]
            cells = "".join(f"{f'{bits:.2f} ({2**bits:.0f} of {kinds})':>{width}}" for bits, kinds, width in zip(first.plain[1:], first.different[1:], (18, 22, 18)))
            cores = ", ".join(f"{core} {share:.0%}" for core, share in first.commonest)
            print(f"  {form:<32}{first.units:>6}{first.plain[0]:>7.2f}{cells}{first.bare:>9.1%}   {cores:<34}|{first.corrected[0]:>16.2f}" + "".join(f"{bits:>6.2f}" for bits in first.corrected[1:]) + f" |{second.plain[0]:>17.2f}" + "".join(f"{bits:>6.2f}" for bits in second.plain[1:]) + f"{second.bare:>9.1%}")
    print(f"  the unit as a word and as its three parts: the entropy differs by at most {max(first.apart for first, _ in found.values()):.4f} bits")


def told_reference(found: dict) -> None:
    print(f"\nREFERENCE: the quick count of 6 Oct for B (unit / beginning / core / ending) against this script, {WHOLE}")
    worst = 0.0
    for form, quick in REFERENCE.items():
        mine = found["B", form][0].plain
        worst = max(worst, *(abs(a - b) for a, b in zip(mine, quick)))
        print(f"  {form:<10}" + " / ".join(f"{value:.2f}" for value in quick) + "   here " + " / ".join(f"{value:.2f}" for value in mine) + "   largest difference " + f"{max(abs(a - b) for a, b in zip(mine, quick)):.3f}")
    print(f"  the five rows come out {'the same' if worst <= TOLERANCE + 1e-9 else 'DIFFERENT'} (largest difference {worst:.3f}, rounding allows {TOLERANCE})")


def told_correction(found: dict) -> None:
    print("\nCORRECTION: the difference of the core between two forms in bits, as counted / corrected by Miller and Madow / on texts of the same size; and the share of units without a core as counted / on the same size")
    moved, turned = 0.0, 0
    for text, rows in found.items():
        print(f"  {text}")
        for sample in SAMPLES:
            cells = []
            for one, other in COMPARED:
                (a, a_equal), (b, b_equal) = rows[sample, one], rows[sample, other]
                three = (a.plain[CORE] - b.plain[CORE], a.corrected[CORE] - b.corrected[CORE], a_equal.plain[CORE] - b_equal.plain[CORE])
                moved = max(moved, max(three) - min(three))
                turned += len({value > 0 for value in three}) > 1
                cells.append(f"{one} - {other} " + " / ".join(f"{value:+.2f}" for value in three))
            bare = "; ".join(f"{form} {rows[sample, form][0].bare:.1%} / {rows[sample, form][1].bare:.1%}" for form in ("written", "standing", "bucket"))
            print(f"    {sample:<7}" + "; ".join(cells) + f"   | no core: {bare}")
    print(f"  a difference between two forms moves by at most {moved:.2f} bits with the estimate, and changes its sign in {turned} of {len(found) * len(SAMPLES) * len(COMPARED)} comparisons")


def told_answer(found: dict) -> None:
    print("\nANSWER: how much of \"the core has 13 equally common choices after the cut\" is the cut? The core in bits, in equally common choices (corrected in brackets), and the share of units without a core")
    for text, rows in found.items():
        print(f"  {text}")
        print(f"    {'':<8}" + "".join(f"{form[:30]:>32}" for form in ANSWERED))
        for sample in SAMPLES:
            print(f"    {sample:<8}" + "".join(f"{f'{row.plain[CORE]:.2f} = {2 ** row.plain[CORE]:.0f} ({2 ** row.corrected[CORE]:.0f}), {row.bare:.0%}':>32}" for row in (rows[sample, form][0] for form in ANSWERED)))
        for sample in SAMPLES:
            written, standing, bucket, glued = (rows[sample, form][0] for form in ("written", "standing", "bucket", GLUED_ONLY))
            fall = written.plain[CORE] - standing.plain[CORE]
            kept = written.plain[CORE] - bucket.plain[CORE]
            print(f"    {sample:<8}from written to standing the core falls by {fall:.2f} bits ({2 ** written.plain[CORE]:.0f} -> {2 ** standing.plain[CORE]:.0f} choices); in the bucket form by {kept:.2f} ({2 ** bucket.plain[CORE]:.0f} choices): {kept / fall:.0%} of the fall is left, {1 - kept / fall:.0%} was units without a core made by the cut; with the pieces glued and nothing cut the core has {2 ** glued.plain[CORE]:.0f} choices; units without a core {written.bare:.1%} written, {standing.bare:.1%} standing, {bucket.bare:.1%} bucket")


@dataclass
class UnitBits:
    """
    One sample in one form: the number of units; unit, beginning, core and ending in bits, as counted and with
    the correction for the size of the sample; the numbers of different units, beginnings, cores and endings;
    the share of units without a core; the commonest cores with their shares; and how far the entropy of the
    unit as a word is from the entropy of its three parts taken together.
    """

    units: int
    plain: tuple[float, float, float, float]
    corrected: tuple[float, float, float, float]
    different: tuple[int, int, int, int]
    bare: float
    commonest: list[tuple[str, float]]
    apart: float


if __name__ == "__main__":
    main()
