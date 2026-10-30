"""
What are the words written once? (RemoteFox, 5 Oct 2026)

The share of words written once is the main reason the project rejects machines with a finite stock of words:
53 to 65 % of the different words of the manuscript stand once, machines give 2 to 52 %. The question is what
these words are, and how many of them are left for a machine once everything explicable is taken away.

The text is the text of paragraphs of the whole manuscript, read once from corpus/tokens.tsv. The four corpora
are the stacks of scripts/corpus.py (as written: "unreadable"; clean: "noise", "letters"; careful and loose: the
cut on top), always with "merged" (t->k, f->p, sh->ch, cth->ckh, cfh->cph, ii->i). The words looked at are those
written once in the loose corpus (the hardest case for a machine) and, where the written word matters, the words
written once in the clean corpus.

cut to the end   A word outside the pattern of scripts/slot_rings.py is cut into the fewest words of the pattern
                 (ties: the commonest pieces). The loose cut of the corpus cuts in two only, so a word glued of
                 three stays whole there; this cut does not stop.

Sections of the output, each with its control:

counts    The words once in the four corpora and after the cut to the end; the same when the uncertain space of
          the transliteration (the comma, which every layer reads as a space) is read as no space.
kinds     What the words once of the loose corpus are: a chain of three and more words of the pattern, one word
          of the pattern, a leftover of the loose cut. The pieces of the chains.
chains    The quick count of the main session done again: a word as the fewest words standing COMMON times and
          more. Controls: the glyphs of the word in another order, the words of the pattern (which cannot be
          glued by the rule of the cut), the words written 2 to 4 times and the common words themselves. Length
          and last glyph of the words once against all words.
A         A missing space. The seam inside a chain (last glyph of a piece, first glyph of the next) scored by the
          table of seams between written words of the even pages; controls: written neighbours of the odd pages
          glued and cut by the same function (known answer), random words glued, the pieces of the chain in
          another order, and what an ordinary follower of the same last glyph would score. The pairs of pieces
          written apart. The number of words glued of three if every space were dropped on its own with the
          share of its front piece.
B         Names kept whole. The premise (word length in the manuscript, in the texts of data/period and in the
          same texts with spaces put every 4.7 letters at an allowed place; the length of neighbours). Payback
          (the word after a long word once; the other words of a line with a chain against the other lines of
          the hand), with a planted payback. Where the words stand (kind of locus, place, section, hand); a
          place is counted by the piece of writing, which is a line or the part of a line on one side of a
          drawing (FAKTA A35). A near
          copy on the same page against other pages of the hand, for chains and for ordinary runs of three
          written words. A piece written twice in a row.
C         Errors. A text of a finite stock (the words standing STOCK times and more, the rest replaced by them),
          glued with the shares of the manuscript, with errors planted at a rate found so that the words once
          after the cut to the end come out as many as in the manuscript; three tables of errors. Compared on
          what the rate was not fitted to: lengths, the words standing twice to four times, the words once in
          the other corpora.
D         Edges of writing. m read as r or l at the end of a piece of writing (a what-if: FAKTA A30 does not
          hold that m stands for r or l), a glyph taken off the first word of a line, of a paragraph and behind
          a drawing, each against the same rule where the habit is not. What the ends in s and d are.
E         Rare settings. A word of the pattern as front piece + count of e + back piece: are the pieces of the
          words once known, and how many words once does a text give that draws the three at random?
bottom    Words once per SIZE words of language B in each corpus, as it is and after the cut to the end.

Writes words_once.tsv: every word written once in the loose corpus with its place, its chain by the pattern, its
chain of common words and its class. The classes of the edges are readings that fit, not findings (section D).

The crops of the scans read for docs/pozorovani/slova_jednou.md were made apart, by hand, and are not part of
this script.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/words_once.py > words_once_run.txt
"""

from __future__ import annotations

import re
import math
import corpus
import random
import itertools
import statistics
import unicodedata
from pathlib import Path
from slot_rings import cut
from slot_rings import PATTERN
from collections import Counter
from dataclasses import dataclass

STACKS = {
    "as written": ("unreadable", "merged"),
    "clean": ("noise", "letters", "merged"),
    "careful": ("noise", "letters", "careful", "merged"),
    "loose": ("noise", "letters", "loose", "merged"),
}
DUMP = Path("words_once.tsv")
PERIOD = Path("period")
SIZE = 20000
COMMON = 10
KNOWN = 2
STOCK = 5
RATE_FLOOR = 20
LONG = 7
SHORT = 2
LEAST = 6
SHUFFLES = 200
RUNS = 20
PAYBACK = 0.3
MENTIONED = 0.1
SMOOTH = 0.5
TEXT_BYTES = 150_000
TEXT_WORDS = 5000
LATIN = 0.25
CHOP = (4, 5, 5)
VOWELS = set("aeiouy")
ERROR_RATES = (0.02, 0.05, 0.1, 0.2, 0.4)
SHOWN = 40
LINE_GLYPHS = "ydskp"
ENDS = "sdmlrny"
SHAPES = {"a": ("o",), "o": ("a", "y"), "y": ("o",), "r": ("s", "n", "l"), "s": ("r", "d"), "n": ("r",), "l": ("r",), "d": ("s",), "m": ("r", "l"), "k": ("p",), "p": ("k",), "ch": ("ee",), "e": ("ee", "")}

Word = tuple[str, ...]
GlueRates = dict[tuple[Word | None, bool], float]


def main() -> None:
    rng = random.Random(5)
    book = Manuscript()
    report_counts(book)
    once = report_kinds(book)
    report_common_chains(book, once, rng)
    report_missing_space(book, rng)
    report_names(book, once, rng)
    report_errors(book)
    report_line_edges(book, once)
    report_rare_settings(book, rng)
    report_bottom_line(book)
    write_dump(book, once)


def report_counts(book: Manuscript) -> None:
    print("COUNTS: text of paragraphs of the whole manuscript, free variants merged")
    print(f"  {'corpus':<12} {'words':>6} {'different':>9} {'once':>5} {'share':>6}   cut to the end: {'words':>6} {'different':>9} {'once':>5} {'share':>6}")
    for name, layers in STACKS.items():
        words = book.words_of_stack(layers)
        print(f"  {name:<12} {spectrum_row(words)}   {'':<15} {spectrum_row(book.cutter.text_to_the_end(words))}")
    beside = sum(tuple(book.cutter.in_two(w.whole)) != w.parts for line in book.lines for w in line)
    print(f"  the loose cut done here on merged words differs from the column of the table in {beside} of {sum(map(len, book.lines))} words")
    spaces = Counter(w.token.after for line in book.lines for w in line[:-1])
    joined = [w for line in book.lines for w in read_without(line, ",")]
    print(f"  spaces inside lines: certain {spaces['.']}, uncertain {spaces[',']}, a drawing {spaces[corpus.BREAK]}; every layer reads the uncertain space as a space")
    print(f"  what if the uncertain space is no space (clean): {spectrum_row(joined)}   {'':<15} {spectrum_row(book.cutter.text_to_the_end(joined))}")


def read_without(line: list[Written], space: str) -> list[Word]:
    out: list[Word] = []
    for k, written in enumerate(line):
        if k and line[k - 1].token.after == space:
            out[-1] = out[-1] + written.whole
        else:
            out.append(written.whole)
    return out


def spectrum_row(words: list[Word]) -> str:
    seen = Counter(words)
    once = sum(n == 1 for n in seen.values())
    return f"{len(words):>6} {len(seen):>9} {once:>5} {once / len(seen):>6.1%}"


def report_kinds(book: Manuscript) -> list[tuple[Word, Written, int]]:
    """
    The words written once in the loose corpus, each with the written word it comes from and the place of that
    word in its line.
    """
    once = [(part, written, k) for line in book.lines for k, written in enumerate(line) for part in written.parts if book.loose[part] == 1]
    kinds = Counter(kind_of(book, part, written) for part, written, _ in once)
    print(f"\nKINDS: the {len(once)} words written once in the loose corpus")
    for kind, n in kinds.most_common():
        mine = [part for part, written, _ in once if kind_of(book, part, written) == kind]
        lengths = Counter(len(w) for w in mine)
        print(f"  {kind:<28} {n:>5} ({n / len(once):>5.1%})  length {statistics.fmean(map(len, mine)):.2f}: " + " ".join(f"{k}:{lengths[k]}" for k in sorted(lengths)))
        print("      " + " ".join(spelled(w) for w in mine[:: max(len(mine) // SHOWN, 1)][:SHOWN]))

    chains = [book.cutter.to_the_end(part) for part, _, _ in once if not fits(part)]
    pieces = Counter(p for chain in chains for p in chain)
    total = sum(pieces.values())
    top = pieces.most_common(12)
    common = sum(all(book.loose[p] >= COMMON for p in chain) for chain in chains)
    print(f"  the chains: {len(chains)} words, {total} pieces, {len(pieces)} different; made only of words standing {COMMON} times and more: {common} ({common / len(chains):.0%})")
    print(f"    the twelve commonest pieces make {sum(n for _, n in top) / total:.0%} of the pieces: " + ", ".join(f"{spelled(p)} {n}" for p, n in top))
    every = Counter(book.words_of_stack(STACKS["loose"]))
    whole = sum(every.values())
    print("    the same pieces as words of the loose corpus: " + ", ".join(f"{spelled(p)} {every[p] / whole:.1%}" for p, _ in top) + f"; together {sum(every[p] for p, _ in top) / whole:.0%} of the words")
    print(f"    all words of the loose corpus: length {statistics.fmean(len(w) for w in every.elements()):.2f}; a piece of a chain: {statistics.fmean(len(p) for c in chains for p in c):.2f}")
    return once


def kind_of(book: Manuscript, part: Word, written: Written) -> str:
    if not fits(part):
        return f"chain of {len(book.cutter.to_the_end(part))} words"
    return "leftover of the loose cut" if len(written.parts) > 1 else "one word of the pattern"


def report_common_chains(book: Manuscript, once: list[tuple[Word, Written, int]], rng: random.Random) -> None:
    """
    The quick count of the main session done again: a word as the fewest words standing COMMON times and more.
    A chain says something only where a word that cannot be glued (the same glyphs in another order, a word of
    the pattern) is a chain less often.
    """
    seen = book.loose
    alone = {w for w, n in seen.items() if n >= COMMON}
    total = sum(seen.values())
    words = [part for part, _, _ in once]
    few = [w for w, n in seen.items() if 2 <= n <= 4]
    groups = (
        ("the words once", words),
        ("  outside the pattern", [w for w in words if not fits(w)]),
        ("  one word of the pattern", [w for w in words if fits(w)]),
        ("  their glyphs in another order", [tuple(rng.sample(w, len(w))) for w in words]),
        ("words written 2 to 4 times", few),
        ("  outside the pattern", [w for w in few if not fits(w)]),
        ("  one word of the pattern", [w for w in few if fits(w)]),
        (f"words written {COMMON} times and more", list(alone)),
    )
    print(f"\nCHAINS OF COMMON WORDS (loose corpus): {len(alone)} words stand {COMMON} times and more and make {sum(seen[w] for w in alone) / total:.0%} of the {total} words; {len(seen)} different, {len(words)} once")
    print("  the fewest common words a word is a chain of (the word itself does not count)")
    print(f"    {'':<34} {'words':>6} {'two':>6} {'three':>6} {'four':>6} {'more':>6} {'none':>6} {'two or three':>13}")
    for label, group in groups:
        sizes = Counter(min(len(book.cutter.fewest(w, alone - {w}) or ()), 5) for w in group)
        print(f"    {label:<34} {len(group):>6} " + " ".join(f"{sizes[k]:>6}" for k in (2, 3, 4, 5, 0)) + f" {(sizes[2] + sizes[3]) / len(group):>13.0%}")
    stay = [w for w in words if not book.cutter.fewest(w, alone)]
    print(f"    the {len(stay)} words once that are no chain: " + " ".join(spelled(w) for w in stay[:: max(len(stay) // SHOWN, 1)][:SHOWN]))

    lengths = {"words once": Counter(map(len, words)), "all words": Counter(len(w) for w in seen.elements()), "different words": Counter(map(len, seen))}
    print("  length in glyphs, share of the group:  " + " ".join(f"{n:>5}" for n in range(1, 13)) + "   mean")
    for label, found in lengths.items():
        whole = sum(found.values())
        print(f"    {label:<36} " + " ".join(f"{found[n] / whole:>5.1%}" for n in range(1, 13)) + f"   {sum(n * k for n, k in found.items()) / whole:.2f}")

    last, every = Counter(w[-1] for w in words), Counter(w[-1] for w in seen.elements())
    print("  last glyph, words once / all words: " + ", ".join(f"{g} {last[g] / len(words):.1%} / {every[g] / total:.1%}" for g in ENDS))


def report_missing_space(book: Manuscript, rng: random.Random) -> None:
    """
    Every measure runs on the manuscript and on a planted text where the answer is known: the pieces of the
    manuscript in their order, with the spaces dropped anew by the piece in front of the space only, whatever
    follows. Both texts are cut by the same function.
    """
    real = book.pieces_by_line()
    flat = [[p for parts in line for p in parts] for line in real]
    planted = [[book.cutter.to_the_end(sum(parts, ())) for parts in line] for line in glue(flat, glue_rates(real), rng)]
    even = [book.page_number[line[0].token.page] % 2 == 0 for line in book.lines]
    print("\nA. A MISSING SPACE")
    for label, text in (("the manuscript", real), ("planted: the same pieces, a space dropped by the piece in front of it only", planted)):
        report_seams(book, label, text, even, rng)
        report_pairs_apart(text)

    seams = Seams([line for line, flag in zip(real, even) if flag])
    labels = [book.cutter.to_the_end(row.whole) for row in book.other_rows if row.token.kind == "L"]
    labels = [parts for parts in labels if len(parts) >= 3]
    print(f"  labels glued of three and more ({len(labels)}), by the seams of the text: {seams.score(labels):+.3f}; if the next piece were an ordinary word {seams.ordinary(labels):+.3f}")
    report_independent_glue(book, rng)


def report_seams(book: Manuscript, label: str, text: list[list[tuple[Word, ...]]], even: list[bool], rng: random.Random) -> None:
    seen = Counter(sum(parts, ()) for line in text for parts in line)
    once = [parts for line in text for parts in line if seen[sum(parts, ())] == 1]
    seams = Seams([line for line, flag in zip(text, even) if flag])
    odd = [line for line, flag in zip(text, even) if not flag]
    words = [parts[0] for line in text for parts in line if len(parts) == 1]
    print(f"  {label}")
    print(f"    seam inside a glued word written once, scored by the seams between written words of the even pages ({seams.total} seams); bits, 0 = no tie")
    print(f"      {'':<18} {'words':>6} {'inside':>7} {'ordinary word':>14} {'control 1':>10} {'control 2':>10} {'another order':>14}")
    for name, size in (("three and more", 3), ("two", 2)):
        group = [parts for parts in once if (len(parts) >= 3 if size == 3 else len(parts) == 2)]
        neighbours = glued_runs(odd, book.cutter.to_the_end, size)
        drawn = [book.cutter.to_the_end(sum(rng.choices(words, k=size), ())) for _ in range(len(neighbours))]
        drawn = [parts for parts in drawn if len(parts) == size]
        mixed = [tuple(rng.sample(parts, len(parts))) for parts in group for _ in range(5)]
        print(f"      {name:<18} {len(group):>6} {seams.score(group):>+7.3f} {seams.ordinary(group):>+14.3f} {seams.score(neighbours):>+10.3f} {seams.score(drawn):>+10.3f} {seams.score(mixed):>+14.3f}")
        for last in ("l", "r", "y"):
            inside = firsts_after(group, last)
            control = list(firsts_after(neighbours, last).elements())
            apart = [mix_distance(Counter(rng.sample(control, min(sum(inside.values()), len(control)))), seams.after(last)) for _ in range(RUNS)]
            print(f"        after -{last}: inside " + told_shares(inside) + "   across a space " + told_shares(seams.after(last)) + f"   distance {mix_distance(inside, seams.after(last)):.2f}, control 1 {statistics.fmean(apart):.2f}")
    print("      ordinary word: what the seam would score if the next piece were an ordinary follower of the same last glyph; control 1: written neighbours of the odd pages glued and cut by the same function;")
    print("      control 2: random words glued; distance: half the sum of the differences of the shares (0 the same mix, 1 nothing shared), control 1 drawn as many times as the group has seams")


def glued_runs(lines: list[list[tuple[Word, ...]]], rule, size: int) -> list[tuple[Word, ...]]:
    """
    Runs of written neighbours that are each one word of the pattern, glued and cut by the rule; kept when the
    rule finds as many pieces as were glued (the pieces are those of the rule, not the truth).
    """
    out = []
    for line in lines:
        for k in range(len(line) - size + 1):
            run = line[k : k + size]
            if any(len(parts) > 1 for parts in run):
                continue

            parts = tuple(rule(sum((parts[0] for parts in run), ())))
            if len(parts) == size:
                out.append(parts)
    return out


def firsts_after(chains: list[tuple[Word, ...]], last: str) -> Counter:
    return Counter(b[0] for chain in chains for a, b in zip(chain, chain[1:]) if a[-1] == last)


def mix_distance(a: Counter, b: Counter) -> float:
    return sum(abs(a[g] / sum(a.values()) - b[g] / sum(b.values())) for g in set(a) | set(b)) / 2


def told_shares(seen: Counter, shown: int = 5) -> str:
    total = sum(seen.values())
    return f"({total:>5}) " + " ".join(f"{g} {n / total:.0%}" for g, n in seen.most_common(shown))


def report_pairs_apart(text: list[list[tuple[Word, ...]]]) -> None:
    written = [[sum(parts, ()) for parts in line] for line in text]
    seen = Counter(w for line in written for w in line)
    apart = Counter(pair for line in written for pair in zip(line, line[1:]))
    followers: dict[Word, Counter] = {}
    for (a, b), n in apart.items():
        followers.setdefault(a, Counter())[b] = n
    alone = {w for w, n in seen.items() if n >= COMMON}
    total = sum(seen[w] for w in alone)
    once = [parts for line in text for parts in line if seen[sum(parts, ())] == 1]
    print(f"    do the pieces stand on their own, as written words {COMMON} times and more, and is the pair of neighbouring pieces also written apart?")
    print(f"      {'':<18} {'all pieces alone':>17} {'pairs':>6} {'apart':>6} {'reversed':>9} {'ordinary follower':>18} {'its reverse':>12} {'random word':>12}")
    for name, group in (("three and more", [parts for parts in once if len(parts) >= 3]), ("two", [parts for parts in once if len(parts) == 2])):
        pairs = [(a, b) for chain in group for a, b in zip(chain, chain[1:])]
        usable = [(a, b) for a, b in pairs if a in alone and b in alone and any(w in alone for w in followers.get(a, ()))]
        common = {a: {b: n for b, n in followers[a].items() if b in alone} for a in {a for a, _ in usable}}
        hit = share(apart[a, b] >= 1 for a, b in usable)
        back = share(apart[b, a] >= 1 for a, b in usable)
        ordinary = statistics.fmean(sum(n for n in common[a].values() if n >= 2) / sum(common[a].values()) for a, _ in usable)
        ordinary_back = statistics.fmean(sum(n for b, n in common[a].items() if apart[b, a] >= 1) / sum(common[a].values()) for a, _ in usable)
        chance = statistics.fmean(sum(seen[b] for b in common[a]) / total for a, _ in usable)
        print(f"      {name:<18} {share(all(p in alone for p in chain) for chain in group):>17.0%} {len(usable):>6} {hit:>6.1%} {back:>9.1%} {ordinary:>18.1%} {ordinary_back:>12.1%} {chance:>12.1%}")
    print("      pairs: both pieces stand on their own; ordinary follower: a word standing on its own that follows the same front piece across a space, the pair counted without that place")


def report_independent_glue(book: Manuscript, rng: random.Random) -> None:
    text = book.pieces_by_line()
    rates = glue_rates(text, memory=False)
    seen = Counter(min(len(parts), 4) for line in text for parts in line)
    flat = [[p for parts in line for p in parts] for line in text]
    models = (
        ("every space dropped with one share", {key: rate for key, rate in rates.items() if key[0] is None}),
        ("the share of the piece in front of the space", rates),
        ("and whether that piece is itself glued", glue_rates(text)),
    )
    print("  how many written words are glued of 1, 2, 3, 4 and more words of the pattern (clean corpus)")
    print("    the manuscript                                   " + " ".join(f"{seen[k]:>6}" for k in (1, 2, 3, 4)))
    for label, model in models:
        runs = [Counter(min(len(parts), 4) for line in glue(flat, model, rng) for parts in line) for _ in range(RUNS)]
        print(f"    {label:<48} " + " ".join(f"{statistics.fmean(run[k] for run in runs):>6.0f}" for k in (1, 2, 3, 4)))
    top = sorted(((n, piece) for piece, n in Counter(p for line in flat for p in line[:-1]).items() if (piece, False) in rates), reverse=True)[:14]
    print(f"    share of spaces dropped {rates[None, False]:.1%}; by the piece in front: " + ", ".join(f"{spelled(piece)} {rates[piece, False]:.0%}" for _, piece in top))
    with_memory = glue_rates(text)
    print(f"    after a piece that stands free {with_memory[None, False]:.1%}, after a piece that is itself glued {with_memory[None, True]:.1%}")


def glue_rates(text: list[list[tuple[Word, ...]]], memory: bool = True) -> GlueRates:
    """
    For every piece, how often the space after it is not written: the piece is followed inside its written word
    against followed in the line at all. With memory the share is kept apart for a piece that is itself glued to
    the piece before it. Pieces met less than RATE_FLOOR times get the pooled share.
    """
    together, met = Counter(), Counter()
    for line in text:
        for k, parts in enumerate(line):
            for at, piece in enumerate(parts):
                last = at == len(parts) - 1
                if last and k == len(line) - 1:
                    continue

                joined = memory and at > 0
                met[piece, joined] += 1
                met[None, joined] += 1
                together[piece, joined] += not last
                together[None, joined] += not last
    return {key: together[key] / n for key, n in met.items() if n >= RATE_FLOOR or key[0] is None}


def glue(lines: list[list[Word]], rates: GlueRates, rng: random.Random) -> list[list[tuple[Word, ...]]]:
    memory = (None, True) in rates
    out = []
    for line in lines:
        written: list[tuple[Word, ...]] = []
        for k, piece in enumerate(line):
            joined = memory and k > 0 and len(written[-1]) > 1
            if k and rng.random() < rates.get((line[k - 1], joined), rates[None, joined]):
                written[-1] = written[-1] + (piece,)
            else:
                written.append((piece,))
        out.append(written)
    return out


def report_names(book: Manuscript, once: list[tuple[Word, Written, int]], rng: random.Random) -> None:
    print("\nB. NAMES KEPT WHOLE")
    report_word_lengths(book, rng)
    report_payback(book, rng)
    report_places(book)
    report_near_copies(book, rng)
    report_repeats(book, once, rng)


def report_word_lengths(book: Manuscript, rng: random.Random) -> None:
    print("  the premise: is the length of words narrow, and does a long word come with a short neighbour?")
    print(f"    {'':<44} {'length':>6} {'spread':>7} {'spread/length':>14} {'neighbours':>11}")
    for label, lines in (("manuscript, clean", [[w.whole for w in line] for line in book.lines]), ("manuscript, loose", [[p for w in line for p in w.parts] for line in book.lines]), ("manuscript, cut to the end", [[p for w in line for p in book.cutter.to_the_end(w.whole)] for line in book.lines])):
        inside = [[len(w) for w in line[1:-1]] for line in lines if len(line) >= LEAST]
        lengths = [n for line in inside for n in line]
        real = tie_of_neighbours(inside)
        mixed = [tie_of_neighbours([rng.sample(line, len(line)) for line in inside]) for _ in range(SHUFFLES // 4)]
        print(f"    {label:<44} {statistics.fmean(lengths):>6.2f} {statistics.pstdev(lengths):>7.2f} {statistics.pstdev(lengths) / statistics.fmean(lengths):>14.2f} {real:>+11.3f}   (words inside lines; shuffled inside the line {statistics.fmean(mixed):+.3f}, {distance(real, mixed):+.1f} deviations)")

    natural, chopped = [], []
    for path in sorted(PERIOD.glob("*.txt")):
        words = read_words(path)
        if len(words) < TEXT_WORDS or share(c in VOWELS for w in words for c in w) < LATIN:
            continue

        natural.append(length_row([len(w) for w in words]))
        chopped.append(length_row(chop(words[:TEXT_WORDS], rng)))
    for label, rows in ((f"{len(natural)} texts of data/period in Latin letters", natural), ("the same texts, a space every 4.7 letters", chopped)):
        print(f"    {label:<44} " + "   ".join(f"{statistics.median(r[k] for r in rows):.2f} ({percentile(rows, k, 0.05):.2f} to {percentile(rows, k, 0.95):.2f})" for k in range(4)))
    print("    columns of the texts: length, spread, spread/length, tie of the lengths of neighbours; median (5 % to 95 % of the texts)")
    print(f"    space every 4.7 letters: at the allowed place nearest to {statistics.fmean(CHOP):.2f} letters from the last space; allowed is the end of a word and the place between a vowel and a consonant")


def tie_of_neighbours(lines: list[list[int]]) -> float:
    pairs = [(a, b) for line in lines for a, b in zip(line, line[1:])]
    return correlation([a for a, _ in pairs], [b for _, b in pairs])


def correlation(xs: list[float], ys: list[float]) -> float:
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


def read_words(path: Path) -> list[str]:
    with path.open("rb") as file:
        text = file.read(TEXT_BYTES).decode("utf-8", errors="ignore").lower()
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", text)[:SIZE]


def length_row(lengths: list[int]) -> tuple[float, float, float, float]:
    mean, spread = statistics.fmean(lengths), statistics.pstdev(lengths)
    return mean, spread, spread / mean, correlation(lengths[:-1], lengths[1:])


def chop(words: list[str], rng: random.Random) -> list[int]:
    """
    The lengths of the words when the spaces are put anew: after every space the next one goes to the allowed
    place nearest to a target of 4 or 5 letters.
    """
    text = "".join(words)
    allowed, at = [], 0
    for word in words:
        allowed += [at + k for k in range(1, len(word)) if word[k - 1] in VOWELS and word[k] not in VOWELS]
        at += len(word)
        allowed.append(at)

    lengths, last, k = [], 0, 0
    while last < len(text):
        target = last + rng.choice(CHOP)
        while k < len(allowed) - 1 and (allowed[k] <= last or abs(allowed[k + 1] - target) <= abs(allowed[k] - target)):
            k += 1
        lengths.append(allowed[k] - last)
        last = allowed[k]
    return lengths


def percentile(rows: list[tuple[float, ...]], k: int, q: float) -> float:
    values = sorted(r[k] for r in rows)
    return values[min(int(q * len(values)), len(values) - 1)]


def report_payback(book: Manuscript, rng: random.Random) -> None:
    lines = [line for line in book.lines if len(line) >= LEAST]
    plain = [[(len(w.whole), book.clean[w.whole] == 1 and len(w.whole) >= LONG) for w in line] for line in lines]
    planted = [pay_back(line, rng) for line in plain]
    print(f"  payback: the word after and before a word once of {LONG} glyphs and more inside a line (clean corpus, lines of {LEAST} words and more, first and last word left out)")
    for label, text in (("the manuscript", plain), (f"planted: after {PAYBACK:.0%} of them the shortest word of the line", planted)):
        real = around_long(text)
        mixed = [around_long([line[:1] + rng.sample(line[1:-1], len(line) - 2) + line[-1:] for line in text]) for _ in range(SHUFFLES)]
        print(f"    {label:<58} after {real[0]:.2f} (shuffled {statistics.fmean(m[0] for m in mixed):.2f}, {distance(real[0], [m[0] for m in mixed]):+.1f})   before {real[1]:.2f} (shuffled {statistics.fmean(m[1] for m in mixed):.2f}, {distance(real[1], [m[1] for m in mixed]):+.1f})   {real[2]} places")

    for hand in "123":
        mine = [line for line in lines if line[0].token.hand == hand and not line[0].token.opens]
        chained = [line for line in mine if any(is_chain(book, w) for w in line)]
        others = [len(w.whole) for line in chained for w in line[1:-1] if not is_chain(book, w)]
        plain_lines = [len(w.whole) for line in mine if line not in chained for w in line[1:-1]]
        print(f"    hand {hand}: the other words inside the {len(chained)} lines with a word glued of three and more are {statistics.fmean(others):.2f} glyphs long, the words inside the other {len(mine) - len(chained)} lines {statistics.fmean(plain_lines):.2f}")


def is_chain(book: Manuscript, written: Written) -> bool:
    return len(book.cutter.to_the_end(written.whole)) >= 3


def pay_back(line: list[tuple[int, bool]], rng: random.Random) -> list[tuple[int, bool]]:
    out = list(line)
    for k in range(1, len(out) - 2):
        if out[k][1] and rng.random() < PAYBACK:
            shortest = min((j for j in range(1, len(out) - 1) if j != k), key=lambda j: out[j][0])
            out[k + 1], out[shortest] = out[shortest], out[k + 1]
    return out


def around_long(text: list[list[tuple[int, bool]]]) -> tuple[float, float, int]:
    after = [line[k + 1][0] for line in text for k in range(1, len(line) - 2) if line[k][1]]
    before = [line[k - 1][0] for line in text for k in range(2, len(line) - 1) if line[k][1]]
    return statistics.fmean(after), statistics.fmean(before), len(after)


def report_places(book: Manuscript) -> None:
    """
    Words once counted over the whole manuscript (all kinds of loci, loose corpus), so that a label and a word of
    the text are judged by the same count.
    """
    rows = book.text_rows + book.other_rows
    seen = Counter(part for row in rows for part in row.parts)
    groups = {
        "text, inside a piece of writing": lambda r: r.token.kind == "P" and not r.starts and not r.ends,
        "text, first word of a line": lambda r: r.token.kind == "P" and r.place == "first" and not r.token.opens,
        "text, first word of a paragraph": lambda r: r.token.kind == "P" and r.place == "first" and r.token.opens,
        "text, first word behind a drawing": lambda r: r.token.kind == "P" and r.place != "first" and r.token.before == corpus.BREAK,
        "text, last word of a line": lambda r: r.token.kind == "P" and r.place == "last",
        "text, last word before a drawing": lambda r: r.token.kind == "P" and r.place != "last" and r.token.after == corpus.BREAK,
        "text, at an uncertain space": lambda r: r.token.kind == "P" and "," in (r.token.before, r.token.after),
        "labels": lambda r: r.token.kind == "L",
        "circles": lambda r: r.token.kind == "C",
        "rays": lambda r: r.token.kind == "R",
    }
    for hand in "123":
        groups[f"text, hand {hand}"] = lambda r, hand=hand: r.token.kind == "P" and r.token.hand == hand
    for section in sorted({r.token.picture for r in rows if r.token.kind == "P"}):
        groups[f"text, section {section}"] = lambda r, section=section: r.token.kind == "P" and r.token.picture == section
    print("  where they stand: of the written words of a place, how many hold a word once (counted over all loci of the manuscript, loose corpus)")
    print(f"    {'':<34} {'words':>6} {'chain':>7} {'one word of the pattern':>24} {'length':>7}")
    for label, test in groups.items():
        mine = [r for r in rows if test(r)]
        chain = share(any(seen[p] == 1 and not fits(p) for p in r.parts) for r in mine)
        rare = share(any(seen[p] == 1 and fits(p) for p in r.parts) for r in mine)
        print(f"    {label:<34} {len(mine):>6} {chain:>7.1%} {rare:>24.1%} {statistics.fmean(len(r.whole) for r in mine):>7.2f}")
    report_short_chains(book)
    labels = [r for r in rows if r.token.kind == "L"]
    lengths = Counter(len(r.whole) for r in labels)
    inside = [r for r in rows if groups["text, inside a piece of writing"](r)]
    print("    a piece of writing: a line, or the part of a line on one side of a drawing")
    print("    by length of the written word, words holding a word once (chain or not): labels against words inside pieces of writing of the text")
    print("      " + "   ".join(f"{n}: {share(holds_once(r, seen) for r in labels if len(r.whole) == n):.0%} / {share(holds_once(r, seen) for r in inside if len(r.whole) == n):.0%}" for n in sorted(lengths) if lengths[n] >= 30))


def report_short_chains(book: Manuscript) -> None:
    """
    Seen when reading the words (araral, lolor, daldalol, rorarol): the chains made only of the shortest pieces
    stand last in the line. Counted against the other chains and against all written words of the text.
    """
    text = book.text_rows
    chains = [(r, book.cutter.to_the_end(r.whole)) for r in text if len(book.cutter.to_the_end(r.whole)) >= 3]
    groups = (
        (f"written words glued of three and more, every piece of {SHORT} glyphs at most", [r for r, parts in chains if max(map(len, parts)) <= SHORT]),
        ("  of them written once", [r for r, parts in chains if max(map(len, parts)) <= SHORT and book.clean[r.whole] == 1]),
        ("the other written words glued of three and more", [r for r, parts in chains if max(map(len, parts)) > SHORT]),
        ("all written words of the text", text),
    )
    print("    the chains of the shortest pieces (ar ar al, l ol or): where they stand")
    print(f"      {'':<72} {'words':>6} {'last of a line':>15} {'before a drawing':>17} {'first of a line':>16} {'length':>7}")
    for label, group in groups:
        last = share(r.place == "last" for r in group)
        before = share(r.place != "last" and r.token.after == corpus.BREAK for r in group)
        print(f"      {label:<72} {len(group):>6} {last:>15.1%} {before:>17.1%} {share(r.place == 'first' for r in group):>16.1%} {statistics.fmean(len(r.whole) for r in group):>7.2f}")
    lasts = [r for r in text if r.place == "last"]
    same = Counter(len(r.whole) for r, parts in chains if max(map(len, parts)) <= SHORT)
    by_length = {n: share(r.place == "last" for r in text if len(r.whole) == n) for n in same}
    print(f"      written words of the same lengths as the first group stand last of a line in {sum(by_length[n] * k for n, k in same.items()) / sum(same.values()):.1%}; all written words in {len(lasts) / len(text):.1%}")


def holds_once(row: Written, seen: Counter) -> bool:
    return any(seen[p] == 1 for p in row.parts)


def report_near_copies(book: Manuscript, rng: random.Random) -> None:
    """
    A near copy of a run of pieces: the same number of pieces one after the other in a line, with or without
    spaces, of which at most one differs. Counted on the page of the run and, as the chance of at least one, on
    the other pages of the same hand.
    """
    pages: dict[str, list[list[tuple[Word, int]]]] = {}
    hands: dict[str, str] = {}
    for number, line in enumerate(book.lines):
        token = line[0].token
        hands[token.page] = token.hand
        pages.setdefault(token.page, []).append([(piece, number * 1000 + k) for k, w in enumerate(line) for piece in book.cutter.to_the_end(w.whole)])

    print("  a near copy (the same run of pieces, at most one different, glued or apart) on the same page, against the chance from the other pages of the hand")
    print(f"    {'':<44} {'runs':>5} {'own page':>9} {'by chance':>10} {'times':>6}")
    for size in (3,):
        index = WindowIndex(pages, size)
        chains, ordinary = [], []
        for page, lines in pages.items():
            for line in lines:
                for k in range(len(line) - size + 1):
                    window = line[k : k + size]
                    owners = {owner for _, owner in window}
                    run = tuple(piece for piece, _ in window)
                    pieces_of_owners = sum(owner in owners for _, owner in line)
                    if len(owners) == 1 and pieces_of_owners == size and book.loose[sum(run, ())] == 1:
                        chains.append((page, run, owners))
                    elif len(owners) == size and pieces_of_owners == size:
                        ordinary.append((page, run, owners))
        mentioned = WindowIndex(mention_again(pages, chains, size, rng), size)
        for label, group, where in ((f"chains of {size} written once", chains, index), (f"ordinary runs of {size} written words", ordinary[::5], index), (f"planted: {MENTIONED:.0%} of the chains written again", chains, mentioned)):
            own = [where.on_page(page, run, owners) > 0 for page, run, owners in group]
            chance = [where.chance_elsewhere(page, run, hands) for page, run, _ in group]
            print(f"    {label:<44} {len(group):>5} {share(own):>9.1%} {statistics.fmean(chance):>10.1%} {share(own) / statistics.fmean(chance):>6.2f}")


def mention_again(pages: dict[str, list[list[tuple[Word, int]]]], chains: list[tuple[str, tuple[Word, ...], set[int]]], size: int, rng: random.Random) -> dict[str, list[list[tuple[Word, int]]]]:
    """
    The pages with a share of the chains written once more on their page, over a run of pieces of another line.
    """
    out = {page: [list(line) for line in lines] for page, lines in pages.items()}
    for number, (page, run, owners) in enumerate(chains):
        free = [line for line in out[page] if len(line) >= size and owners.isdisjoint(owner for _, owner in line)]
        if rng.random() >= MENTIONED or not free:
            continue

        line = rng.choice(free)
        k = rng.randrange(len(line) - size + 1)
        line[k : k + size] = [(piece, -number - 1) for piece in run]
    return out


def report_repeats(book: Manuscript, once: list[tuple[Word, Written, int]], rng: random.Random) -> None:
    chains = [book.cutter.to_the_end(part) for part, _, _ in once if not fits(part)]
    apart = Counter((a.whole, b.whole) for line in book.lines for a, b in zip(line, line[1:]))
    before = Counter(a.whole for line in book.lines for a in line[:-1])
    pairs = [(a, b) for chain in chains for a, b in zip(chain, chain[1:])]
    usable = [(a, b) for a, b in pairs if before[a]]
    orders = [pair for chain in chains for _ in range(RUNS) for pair in neighbours_of(rng.sample(chain, len(chain)))]
    print("  a piece written twice in a row inside a chain (dal dal ol)")
    print(f"    of the {len(pairs)} seams inside chains: {share(a == b for a, b in pairs):.1%}; the same pieces in another order {share(a == b for a, b in orders):.1%}; the same front piece before a written space is followed by itself in {statistics.fmean(apart[a, a] / before[a] for a, _ in usable):.1%}")
    words = [part for part, _, _ in once]
    types = list(book.loose)
    by_length = {n: share(doubled(w) for w in types if len(w) == n and book.loose[w] > 1) for n in {len(w) for w in words}}
    print(f"  two glyphs written twice in a row (xyxy): {sum(map(doubled, words))} of the {len(words)} words once; words of the same lengths written more than once would give {sum(by_length[len(w)] for w in words):.1f}; {sum(map(doubled, types))} of all {len(types)} different words")
    other_orders = [sum(doubled(sum(rng.sample(chain, len(chain)), ())) for chain in chains) for _ in range(RUNS)]
    print(f"    in the chains {sum(doubled(sum(chain, ())) for chain in chains)}; the same pieces in another order {statistics.fmean(other_orders):.1f} ({distance(sum(doubled(sum(chain, ())) for chain in chains), other_orders):+.1f} deviations)")


def neighbours_of(chain: list[Word]) -> list[tuple[Word, Word]]:
    return list(zip(chain, chain[1:]))


def doubled(word: Word) -> bool:
    return any(word[k : k + 2] == word[k + 2 : k + 4] for k in range(len(word) - 3))


def report_errors(book: Manuscript) -> None:
    cutter = book.cutter
    text = book.pieces_by_line()
    rates = glue_rates(text)
    flat = [[p for parts in line for p in parts] for line in text]
    seen = Counter(p for line in flat for p in line)
    stock = {w: n for w, n in seen.items() if n >= STOCK}
    glyphs = Counter(g for w, n in seen.items() for g in w for _ in range(n))
    tables = {
        "shapes (a/o, o/y, r/s, r/n, l/r, s/d, m/r, m/l, k/p, ch/ee, e more or less)": SHAPES,
        "strokes (any glyph doubled or left out)": {g: (g + g, "") for g in glyphs},
        "any glyph changed, added or left out": None,
    }
    print(f"\nC. ERRORS: a text of the {len(stock)} words standing {STOCK} times and more after the cut to the end ({sum(n for n in seen.values() if n < STOCK)} rarer words replaced by them), glued with the shares of the manuscript, with planted errors")
    print(MEASURED_HEAD)
    print(told_measured("the manuscript", None, measured(cutter, [[w.whole for w in line] for line in book.lines], stock)))
    print(told_measured("finite stock, glued, no errors", 0.0, measured(cutter, with_errors(finite_stock(flat, stock, random.Random(1)), rates, None, 0.0, glyphs, random.Random(1)), stock)))
    for label, table in tables.items():
        print(f"  errors: {label}")
        for rate in ERROR_RATES:
            rng = random.Random(1)
            print(told_measured("", rate, measured(cutter, with_errors(finite_stock(flat, stock, rng), rates, table, rate, glyphs, rng), stock)))
    print("  rate: the share of written words with one error")
    print("  clean, loose: different words and words once; length: of the words once of the loose corpus")
    print("  near: of the words once after the cut to the end, how many are one glyph (changed, added, left out) from a word of the stock; outside loose: words once of the loose corpus outside the pattern")


def finite_stock(lines: list[list[Word]], stock: dict[Word, int], rng: random.Random) -> list[list[Word]]:
    """
    The text with every word outside the stock replaced by a word of the stock drawn by its count.
    """
    names, weights = list(stock), list(stock.values())
    return [[w if w in stock else rng.choices(names, weights)[0] for w in line] for line in lines]


def with_errors(lines: list[list[Word]], rates: GlueRates, table: dict[str, tuple[str, ...]] | None, rate: float, glyphs: Counter, rng: random.Random) -> list[list[Word]]:
    written = [[sum(parts, ()) for parts in line] for line in glue(lines, rates, rng)]
    return [[slip(w, table, glyphs, rng) if rng.random() < rate else w for w in line] for line in written]


def slip(word: Word, table: dict[str, tuple[str, ...]] | None, glyphs: Counter, rng: random.Random) -> Word:
    """
    One error in a word: by the table (a glyph of the word that the table knows is replaced), or without a table
    any glyph changed, added or left out.
    """
    if table is None:
        k = rng.randrange(len(word))
        glyph = rng.choices(list(glyphs), list(glyphs.values()))[0]
        way = rng.choice(("changed", "added") if len(word) == 1 else ("changed", "added", "left out"))
        new = glyph if way == "changed" else glyph + word[k] if way == "added" else ""
    else:
        places = [k for k in range(len(word)) if word[k] in table]
        if not places:
            return word

        k = rng.choice(places)
        new = rng.choice(table[word[k]])
    spelling = "".join(word[:k]) + new + "".join(word[k + 1 :])
    return tuple(corpus.GLYPHS.findall(spelling)) or word


def measured(cutter: PatternCut, lines: list[list[Word]], stock: dict[Word, int]) -> dict[str, tuple]:
    words = [w for line in lines for w in line]
    loose = [p for w in words for p in cutter.in_two(w)]
    end = cutter.text_to_the_end(words)
    seen = Counter(end)
    once = [w for w, n in seen.items() if n == 1]
    near = Near(stock)
    return {
        "clean": numbers(words)[:2],
        "loose": numbers(loose)[:2] + (statistics.fmean(len(w) for w, n in Counter(loose).items() if n == 1),),
        "end": numbers(end) + (statistics.fmean(map(len, once)), share(near.has(w) for w in once), sum(1 for w, n in Counter(loose).items() if n == 1 and not fits(w))),
    }


def numbers(words: list[Word]) -> tuple[int, int, int, int]:
    seen = Counter(seen for seen in Counter(words).values())
    return sum(seen.values()), seen[1], seen[2], seen[3] + seen[4]


MEASURED_HEAD = f"  {'':<34} {'rate':>6} | {'clean':>12} | {'loose':>12} {'length':>6} | cut to the end: {'different':>9} {'once':>5} {'twice':>6} {'3-4':>5} {'length of once':>15} {'near':>5} {'outside loose':>14}"


def told_measured(label: str, rate: float | None, row: dict[str, tuple]) -> str:
    end = row["end"]
    return (
        f"  {label:<34} {'' if rate is None else format(rate, '.1%'):>6} | {row['clean'][0]:>5} {row['clean'][1]:>6} | {row['loose'][0]:>5} {row['loose'][1]:>6} {row['loose'][2]:>6.2f} |"
        f" {'':<15} {end[0]:>9} {end[1]:>5} {end[2]:>6} {end[3]:>5} {end[4]:>15.2f} {end[5]:>5.0%} {end[6]:>14}"
    )


def report_line_edges(book: Manuscript, once: list[tuple[Word, Written, int]]) -> None:
    known = book.loose
    plain = [(part, written) for part, written, _ in once if fits(part)]
    print(f"\nD. EDGES OF WRITING: the {len(plain)} words once of the loose corpus that are one word of the pattern (chains left out)")
    print(f"  known = written {KNOWN} times and more in the loose corpus")

    def swapped(word: Word, glyphs: str) -> bool:
        return any(known[word[:-1] + (g,)] >= KNOWN for g in glyphs)

    last_m = [part for part, written in plain if part[-1] == "m" and written.ends and part == written.parts[-1]]
    other_m = [part for part, written in plain if part[-1] == "m" and not (written.ends and part == written.parts[-1])]
    print(f"  ends in m, last word of a piece of writing: {len(last_m)}; with r or l known {sum(swapped(w, 'rl') for w in last_m)} ({share(swapped(w, 'rl') for w in last_m):.0%}); with n or s (control) {sum(swapped(w, 'ns') for w in last_m)}")
    print(f"  ends in m, elsewhere (control): {len(other_m)}; with r or l known {sum(swapped(w, 'rl') for w in other_m)} ({share(swapped(w, 'rl') for w in other_m):.0%})")
    with_ends = [w for line in book.words_by_line(STACKS["loose"][:2] + ("ends",) + STACKS["loose"][2:]) for w in line]
    print(f"  the loose corpus with the layer ends (m read as r or l where the family decides): {spectrum_row(with_ends)}")

    places = (
        ("first word of a line", lambda w: w.place == "first" and not w.token.opens),
        ("first word of a paragraph", lambda w: w.place == "first" and w.token.opens),
        ("first word behind a drawing", lambda w: w.place != "first" and w.token.before == corpus.BREAK),
        ("not first (control)", lambda w: not w.starts),
    )
    for label, test in places:
        mine = [part for part, written in plain if test(written) and part == written.parts[0] and len(part) > 1]
        marked = [w for w in mine if w[0] in LINE_GLYPHS]
        hits = [w for w in marked if known[w[1:]] >= KNOWN]
        print(f"  {label:<28} {len(mine):>4} words once; begin with one of {LINE_GLYPHS}: {len(marked)} ({share(w[0] in LINE_GLYPHS for w in mine):.0%}); the rest known: {len(hits)} ({len(hits) / max(len(marked), 1):.0%} of them)  " + " ".join(spelled(w) for w in hits[:8]))

    print("  the last glyph of the words once that are one word of the pattern: taken off, or read as another closing glyph, is the word known?")
    print(f"    {'':<6} {'words':>6} {'of once':>8} {'of all words':>13} {'taken off':>10} {'another':>8} {'ends a piece':>15}   the three best others")
    every = Counter(w[-1] for w, n in known.items() for _ in range(n))
    whole = sum(every.values())
    for glyph in ENDS:
        mine = [(part, written) for part, written in plain if part[-1] == glyph and len(part) > 1]
        others = [g for g in ENDS if g != glyph]
        best = sorted(others, key=lambda g: -sum(known[part[:-1] + (g,)] >= KNOWN for part, _ in mine))[:3]
        print(
            f"    -{glyph:<5} {len(mine):>6} {len(mine) / len(plain):>8.1%} {every[glyph] / whole:>13.1%} {share(known[part[:-1]] >= KNOWN for part, _ in mine):>10.0%} {share(any(known[part[:-1] + (g,)] >= KNOWN for g in others) for part, _ in mine):>8.0%}"
            f" {share(written.ends for _, written in mine):>15.0%}   " + " ".join(f"{g} {share(known[part[:-1] + (g,)] >= KNOWN for part, _ in mine):.0%}" for g in best)
        )

    clean_lines = book.lines
    cases = [(line, k) for line in clean_lines for k, written in enumerate(line[:-1]) if written.parts[-1][-1] == "s" and len(written.parts[-1]) > 1 and known[written.parts[-1]] == 1 and fits(written.parts[-1])]
    belongs = sum(known[line[k].parts[-1][:-1]] >= KNOWN and known[("s",) + line[k + 1].parts[0]] >= KNOWN for line, k in cases)
    control = sum(known[line[k].parts[-1][:-1]] >= KNOWN and known[("s",) + line[k - 1].parts[0]] >= KNOWN for line, k in cases if k)
    print(f"  is the s the first glyph of the next word? {len(cases)} words once in -s before another word: the rest and s + the next word both known {belongs}; with the word before instead of the next (control) {control}")


def report_rare_settings(book: Manuscript, rng: random.Random) -> None:
    text = book.pieces_by_line()
    flat = [[p for parts in line for p in parts] for line in text]
    words = [p for line in flat for p in line]
    seen = Counter(words)
    settings = [three_parts(w) for w in words]
    fronts, counts, backs = (Counter(s[k] for s in settings) for k in range(3))
    once = [w for w, n in seen.items() if n == 1]
    stock = {w: n for w, n in seen.items() if n >= STOCK}
    near = Near(stock)
    print(f"\nE. RARE SETTINGS: the text cut to the end, {len(words)} words, {len(seen)} different, {len(once)} once; a word = front piece + count of e + back piece")
    print(f"  different front pieces {len(fronts)}, counts of e {len(counts)}, back pieces {len(backs)}; front pieces standing once {sum(n == 1 for n in fronts.values())}, back pieces standing once {sum(n == 1 for n in backs.values())}")
    for floor in (STOCK, COMMON, 50):
        both = share(fronts[three_parts(w)[0]] >= floor and backs[three_parts(w)[2]] >= floor for w in once)
        print(f"  words once whose front piece and back piece both stand {floor} times and more: {both:.0%}")
    print(f"  places of the pattern filled: words once {statistics.fmean(map(places_filled, once)):.2f}, all words {statistics.fmean(map(places_filled, words)):.2f}, different words written more than once {statistics.fmean(places_filled(w) for w, n in seen.items() if n > 1):.2f}")
    rare_backs = Counter(three_parts(w)[2] for w in once)
    print("  the back pieces of the words once, with their share among all words: " + ", ".join(f"-{back or '0'} {n} ({backs[back] / len(words):.1%})" for back, n in rare_backs.most_common(16)))
    rare_fronts = Counter(three_parts(w)[0] for w in once)
    print("  the front pieces of the words once, with their share among all words: " + ", ".join(f"{front or '0'}- {n} ({fronts[front] / len(words):.1%})" for front, n in rare_fronts.most_common(16)))

    draws = {
        "front, count of e and back each on its own": lambda: [a + e + b for a, e, b in zip(rng.sample([s[0] for s in settings], len(settings)), rng.sample([s[1] for s in settings], len(settings)), rng.sample([s[2] for s in settings], len(settings))) if a + e + b],
        "front on its own, count of e with its back": lambda: [a + s[1] + s[2] for a, s in zip(rng.sample([s[0] for s in settings], len(settings)), rng.sample(settings, len(settings))) if a + s[1] + s[2]],
    }
    print(f"  a text of as many words that draws the pieces at random with the shares of the manuscript ({RUNS} runs): different words, once, share, of the words once one glyph from a word standing {STOCK} times and more")
    print(f"    the manuscript                                  {len(seen):>6} {len(once):>6} {len(once) / len(seen):>6.1%} {share(near.has(w) for w in once):>6.0%}")
    for label, draw in draws.items():
        runs = [Counter(draw()) for _ in range(RUNS)]
        different = statistics.fmean(len(run) for run in runs)
        single = statistics.fmean(sum(n == 1 for n in run.values()) for run in runs)
        close = share(near.has(tuple(corpus.GLYPHS.findall(w))) for w, n in runs[0].items() if n == 1)
        print(f"    {label:<47} {different:>6.0f} {single:>6.0f} {single / different:>6.1%} {close:>6.0%}")

    rates = glue_rates(text)
    print("  texts without names and without errors, glued with the shares of the manuscript and read as the manuscript is")
    print(MEASURED_HEAD)
    print(told_measured("the manuscript", None, measured(book.cutter, [[w.whole for w in line] for line in book.lines], stock)))
    texts = {
        "its words, its order, glued anew": lambda: flat,
        "its words in a random order": lambda: in_lines_of(flat, rng.sample(words, len(words))),
        f"only the {len(stock)} words standing {STOCK}+": lambda: finite_stock(flat, stock, rng),
        "the same, drawn at random": lambda: [rng.choices(list(stock), list(stock.values()), k=len(line)) for line in flat],
        "words of three pieces drawn at random": lambda: in_lines_of(flat, [tuple(corpus.GLYPHS.findall(w)) for w in draws["front on its own, count of e with its back"]()]),
    }
    for label, source in texts.items():
        for _ in range(2):
            written = [[sum(parts, ()) for parts in line] for line in glue(source(), rates, rng)]
            print(told_measured(label, None, measured(book.cutter, written, stock)))


def places_filled(word: Word) -> int:
    return sum(g is not None for g in PATTERN.match("".join(word)).groups())


def in_lines_of(lines: list[list[Word]], words: list[Word]) -> list[list[Word]]:
    drawn = itertools.cycle(words)
    return [[next(drawn) for _ in line] for line in lines]


def three_parts(word: Word) -> tuple[str, str, str]:
    groups = [g or "" for g in PATTERN.match("".join(word)).groups()]
    return "".join(groups[:4]), groups[4], "".join(groups[5:])


def report_bottom_line(book: Manuscript) -> None:
    alone = {w for w, n in book.clean.items() if n >= COMMON}
    print(f"\nBOTTOM LINE: the first {SIZE} words of the text of paragraphs of language B; different words, written once, share of the different, share of the words")
    print(f"  cut into words standing alone: a word outside the pattern is cut only when it is a chain of written words standing {COMMON} times and more ({len(alone)} words); otherwise it stays whole")
    print(f"  {'corpus':<12} {'as it is':^32}   {'cut into words standing alone':^32}   {'cut to the end':^32}")
    for name, layers in STACKS.items():
        plain = book.words_of_stack(layers, language="B")
        careful = [p for w in plain for p in book.cutter.into_words(w, alone)]
        print(f"  {name:<12} {bottom_row(plain)}   {bottom_row(careful)}   {bottom_row(book.cutter.text_to_the_end(plain))}")
    for hand in "123":
        plain = book.words_of_stack(STACKS["clean"], hand=hand)
        careful = [p for w in plain for p in book.cutter.into_words(w, alone)]
        print(f"  hand {hand}, clean, first {SIZE // 2} words: {bottom_row(plain, SIZE // 2)}   {bottom_row(careful, SIZE // 2)}   {bottom_row(book.cutter.text_to_the_end(plain), SIZE // 2)}")
    whole = book.words_of_stack(STACKS["clean"], language="B")
    left = Counter(p for w in whole for p in book.cutter.into_words(w, alone))
    stay = [w for w, n in left.items() if n == 1 and not fits(w)]
    print(f"  language B, clean, cut into words standing alone, the whole text: {sum(n == 1 for n in left.values())} words once, of them outside the pattern and not a chain of such words {len(stay)}: " + " ".join(spelled(w) for w in stay[:: max(len(stay) // SHOWN, 1)][:SHOWN]))


def bottom_row(words: list[Word], size: int = SIZE) -> str:
    seen = Counter(words[:size])
    once = sum(n == 1 for n in seen.values())
    return f"{len(seen):>8} {once:>6} {once / len(seen):>7.1%} {once / min(size, len(words)):>7.2%}"


def write_dump(book: Manuscript, once: list[tuple[Word, Written, int]]) -> None:
    settings = [three_parts(w) for w in book.cutter.text_to_the_end([w.whole for line in book.lines for w in line])]
    fronts, backs = Counter(s[0] for s in settings), Counter(s[2] for s in settings)
    alone = {w for w, n in book.loose.items() if n >= COMMON}
    rows = ["word\tpage\tlocus\thand\tlanguage\tsection\tplace\topens paragraph\twritten word\tspace before\tspace after\tchain\tcommon words\tclass"]
    for part, written, _ in once:
        token = written.token
        chain = " ".join(spelled(p) for p in book.cutter.to_the_end(part))
        common = " ".join(spelled(p) for p in book.cutter.fewest(part, alone) or ()) or "-"
        rows.append("\t".join([spelled(part), token.page, token.locus, token.hand, token.language, token.picture, told_place(written), str(token.opens), token.written, token.before, token.after, chain, common, class_of(book, part, written, fronts, backs)]))
    DUMP.write_text("\n".join(rows) + "\n")
    seen = Counter(row.rsplit("\t", 1)[1] for row in rows[1:])
    print(f"\n{len(rows) - 1} words written to {DUMP}: " + ", ".join(f"{kind} {n}" for kind, n in seen.most_common()))


def told_place(written: Written) -> str:
    if written.place != "inside":
        return written.place
    if written.token.before == corpus.BREAK:
        return "behind a drawing"
    return "before a drawing" if written.token.after == corpus.BREAK else "inside"


def class_of(book: Manuscript, part: Word, written: Written, fronts: Counter, backs: Counter) -> str:
    """
    The two classes of the edges say what the word could be, not what it is: section D shows that the same
    reading fits as often where no edge is.
    """
    known = book.loose
    if not fits(part):
        return "chain"

    if written.ends and part == written.parts[-1] and part[-1] == "m" and any(known[part[:-1] + (g,)] >= KNOWN for g in "rl"):
        return "end of writing: m, the form in r or l is known"

    if written.starts and part == written.parts[0] and len(part) > 1 and part[0] in LINE_GLYPHS and known[part[1:]] >= KNOWN:
        return "start of writing: a glyph before a known word"

    if len(written.parts) > 1:
        return "leftover of the loose cut"

    front, _, back = three_parts(part)
    return "rare setting, known pieces" if fronts[front] >= STOCK and backs[back] >= STOCK else "rare setting, a rare piece"


def fits(word: Word) -> bool:
    return bool(word) and cut(word) is not None


def spelled(word: Word) -> str:
    return "".join(word)


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


def distance(value: float, mixed: list[float]) -> float:
    return (value - statistics.fmean(mixed)) / (statistics.pstdev(mixed) or 1e-9)


class Manuscript:
    """
    The table of the corpus read once: the text of paragraphs by lines, the other loci, and the counts of words.
    """

    def __init__(self) -> None:
        self.tokens = corpus.tokens()
        self.text_rows = [row for row in map(self.written, self.tokens) if row and row.token.kind == "P"]
        self.other_rows = [row for row in map(self.written, self.tokens) if row and row.token.kind != "P"]
        self.lines = self.in_lines(self.text_rows)
        self.in_lines(self.other_rows)
        self.page_number = {page: k for k, page in enumerate(dict.fromkeys(row.token.page for row in self.text_rows))}
        self.clean = Counter(row.whole for row in self.text_rows)
        self.loose = Counter(part for row in self.text_rows for part in row.parts)
        self.cutter = PatternCut(self.loose)

    def written(self, token: corpus.Token) -> Written | None:
        whole = corpus.words_of(token, STACKS["clean"])
        return Written(token, whole[0], tuple(corpus.words_of(token, STACKS["loose"]))) if whole else None

    def in_lines(self, rows: list[Written]) -> list[list[Written]]:
        found: dict[tuple[str, str], list[Written]] = {}
        for row in rows:
            found.setdefault((row.token.page, row.token.locus), []).append(row)
        for line in found.values():
            for k, row in enumerate(line):
                row.place = "only" if len(line) == 1 else "first" if k == 0 else "last" if k == len(line) - 1 else "inside"
        return list(found.values())

    def pieces_by_line(self) -> list[list[tuple[Word, ...]]]:
        """
        The clean corpus by lines, every written word as the pieces the cut to the end gives.
        """
        return [[self.cutter.to_the_end(w.whole) for w in line] for line in self.lines]

    def words_of_stack(self, layers: tuple[str, ...], language: str | None = None, hand: str | None = None) -> list[Word]:
        return [w for line in self.words_by_line(layers, language, hand) for w in line]

    def words_by_line(self, layers: tuple[str, ...], language: str | None = None, hand: str | None = None) -> list[list[Word]]:
        found: dict[tuple[str, str], list[Word]] = {}
        for token in self.tokens:
            if token.kind == "P" and language in (None, token.language) and hand in (None, token.hand):
                found.setdefault((token.page, token.locus), []).extend(corpus.words_of(token, layers))
        return [line for line in found.values() if line]


class PatternCut:
    """
    The cuts of a word into words of the pattern: in two as the loose cut of the corpus does, and to the end.
    """

    def __init__(self, counts: Counter) -> None:
        self.counts = counts
        self.cache: dict[Word, tuple[Word, ...]] = {}

    def in_two(self, word: Word) -> tuple[Word, ...]:
        if fits(word):
            return (word,)

        found = [k for k in range(1, len(word)) if fits(word[:k]) and fits(word[k:])]
        if not found:
            return (word,)

        k = min(found, key=lambda k: min(k, len(word) - k))
        return word[:k], word[k:]

    def to_the_end(self, word: Word) -> tuple[Word, ...]:
        """
        A glyph that the pattern does not know (the rare glyphs of the corpus as written) stays a piece of its own.
        """
        if word in self.cache:
            return self.cache[word]

        if fits(word) or len(word) == 1:
            self.cache[word] = (word,)
        else:
            places = [k for k in range(1, len(word)) if fits(word[:k])] or [1]
            self.cache[word] = min((self.to_the_end(word[:k]) + self.to_the_end(word[k:]) for k in places), key=self.cost)
        return self.cache[word]

    def into_words(self, word: Word, alone: set[Word]) -> tuple[Word, ...]:
        """
        The fewest words of the set that the word is a chain of; a word of the pattern, and a word that is no
        such chain, stays whole.
        """
        return (word,) if fits(word) else self.fewest(word, alone) or (word,)

    def fewest(self, word: Word, alone: set[Word]) -> tuple[Word, ...] | None:
        best: dict[int, tuple[Word, ...]] = {0: ()}
        for end in range(1, len(word) + 1):
            found = [best[start] + (word[start:end],) for start in best if start < end and word[start:end] in alone]
            if found:
                best[end] = min(found, key=self.cost)
        return best.get(len(word))

    def cost(self, parts: tuple[Word, ...]) -> tuple[int, float]:
        return len(parts), -sum(math.log(self.counts[p] + 0.5) for p in parts)

    def text_to_the_end(self, words: list[Word]) -> list[Word]:
        return [p for w in words for p in self.to_the_end(w)]


class Seams:
    """
    The table of seams between written words (last glyph, first glyph of the next word) and the score of a seam
    by it: the bits the pair stands above the two glyphs taken on their own.
    """

    def __init__(self, lines: list[list[tuple[Word, ...]]]) -> None:
        self.pairs = Counter((a[-1][-1], b[0][0]) for line in lines for a, b in zip(line, line[1:]))
        self.total = sum(self.pairs.values())
        self.lasts = Counter()
        self.firsts = Counter()
        for (last, first), n in self.pairs.items():
            self.lasts[last] += n
            self.firsts[first] += n

    def bits(self, last: str, first: str) -> float:
        cells = len(self.lasts) * len(self.firsts)
        joint = (self.pairs[last, first] + SMOOTH) / (self.total + SMOOTH * cells)
        left = (self.lasts[last] + SMOOTH * len(self.firsts)) / (self.total + SMOOTH * cells)
        right = (self.firsts[first] + SMOOTH * len(self.lasts)) / (self.total + SMOOTH * cells)
        return math.log2(joint / (left * right))

    def score(self, chains: list[tuple[Word, ...]]) -> float:
        return statistics.fmean(self.bits(a[-1], b[0]) for chain in chains for a, b in zip(chain, chain[1:]))

    def ordinary(self, chains: list[tuple[Word, ...]]) -> float:
        lasts = [a[-1] for chain in chains for a in chain[:-1]]
        return statistics.fmean(sum(n / self.lasts[last] * self.bits(last, first) for (x, first), n in self.pairs.items() if x == last) for last in lasts if self.lasts[last])

    def after(self, last: str) -> Counter:
        return Counter({first: n for (x, first), n in self.pairs.items() if x == last})


class WindowIndex:
    """
    Every run of a given number of pieces one after the other in a line, by page, findable by all but one piece.
    """

    def __init__(self, pages: dict[str, list[list[tuple[Word, int]]]], size: int) -> None:
        self.size = size
        self.pages = pages
        self.partial: dict[tuple, Counter] = {}
        self.full: dict[tuple, Counter] = {}
        self.windows = Counter()
        for page, lines in pages.items():
            for line in lines:
                for k in range(len(line) - size + 1):
                    run = tuple(piece for piece, _ in line[k : k + size])
                    self.windows[page] += 1
                    self.full.setdefault(run, Counter())[page] += 1
                    for key in self.keys(run):
                        self.partial.setdefault(key, Counter())[page] += 1

    def keys(self, run: tuple[Word, ...]) -> list[tuple]:
        return [(left_out, run[:left_out] + run[left_out + 1 :]) for left_out in range(self.size)]

    def near(self, a: tuple[Word, ...], b: tuple[Word, ...]) -> bool:
        return sum(x != y for x, y in zip(a, b)) <= 1

    def on_page(self, page: str, run: tuple[Word, ...], owners: set[int]) -> int:
        found = 0
        for line in self.pages[page]:
            for k in range(len(line) - self.size + 1):
                window = line[k : k + self.size]
                if owners.isdisjoint(owner for _, owner in window) and self.near(run, tuple(piece for piece, _ in window)):
                    found += 1
        return found

    def chance_elsewhere(self, page: str, run: tuple[Word, ...], hands: dict[str, str]) -> float:
        """
        The chance of at least one near copy among as many runs as the page holds, at the rate of the other
        pages of the same hand.
        """
        others = [p for p in self.pages if p != page and hands[p] == hands[page]]
        exact = self.full.get(run, Counter())
        found = sum(sum(self.partial.get(key, Counter())[p] for key in self.keys(run)) - (self.size - 1) * exact[p] for p in others)
        rate = found / max(sum(self.windows[p] for p in others), 1)
        return 1 - (1 - rate) ** self.windows[page]


class Near:
    """
    Is a word one glyph (changed, added, left out) from a word of the stock?
    """

    def __init__(self, stock: dict[Word, int]) -> None:
        self.stock = set(stock)
        self.shorter = {w[:k] + w[k + 1 :] for w in stock for k in range(len(w))}
        self.changed = {(k, w[:k] + w[k + 1 :]) for w in stock for k in range(len(w))}

    def has(self, word: Word) -> bool:
        cuts = [(k, word[:k] + word[k + 1 :]) for k in range(len(word))]
        return word in self.shorter or any(rest in self.stock or (k, rest) in self.changed for k, rest in cuts)


@dataclass
class Written:
    token: corpus.Token
    whole: Word
    parts: tuple[Word, ...]
    place: str = ""

    @property
    def starts(self) -> bool:
        """
        The first word of a piece of writing: of a line, or behind a drawing that breaks the line.
        """
        return self.place in ("first", "only") or self.token.before == corpus.BREAK

    @property
    def ends(self) -> bool:
        return self.place in ("last", "only") or self.token.after == corpus.BREAK


if __name__ == "__main__":
    main()
