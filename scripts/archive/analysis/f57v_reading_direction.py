"""
Is the text of rings 1 and 3 of the wheel of f57v read from right to left? (RemoteFox, hypothesis 3 of
remotefox_analyza_kola.md)

"From right to left" can mean two things, and they are measured apart:

Letters   The glyphs inside a word run backwards (okeeod is to be read doeeko). Every word of the two rings is
          taken as written and with its glyphs in the opposite order, and judged against the text of
          paragraphs: it stands there as a word; it has an ending of word_parts.ENDINGS; it has a valid
          shape, which is an ending and, between the beginning and the ending, a core that the text has
          CORE_FLOOR times and more (word_parts.split alone cuts anything, so the core has to be known); it
          is one word of the pattern (unglued.fits, which needs no text); and the log2 of how likely the
          model of neighbouring glyphs learned on the words of the text makes it (the start and the end of
          a word are signs of the model, SMOOTHING added to every count), forward minus backward.
          Shuffled text: a word with its glyphs in a random order and its mirror image are the same thing,
          so every measure is even there by symmetry and nothing is run for it.
          Control with a known answer: for every word of the wheel a word of the same length in glyphs
          drawn from the texts in circles and along rays (loci C and R) or from the labels (L) of the other
          pages, read forward (has to come out valid) and backward (has to come out not valid), SAMPLES
          times. Matched twice: by length only, and by length and by whether the word stands in the text of
          paragraphs (half of the words of the wheel stand nowhere else, the words of other circles mostly
          do, so the second is the harder and the fairer one). The control says in how many samples of that
          many words a measure names the true direction, and where the wheel falls among the samples read
          forward and among the same samples written backward.
Items     The items follow one another backwards (anticlockwise) and the glyphs inside words stay. Measured
          on the seam of the text (f57v_marks_seam.Seam: log2 of how much more often than usual a word
          starts with a glyph behind a word ending in a glyph, inside lines): the mean over the pairs of
          neighbouring words of a ring, the last glyph of the earlier word against the first glyph of the
          later one, clockwise and anticlockwise, and the difference of the two. Three countings: only
          words that stand next to each other, only words parted by marks, and both together (every two
          words that follow one another with the marks between them left out). The pairs of a mark and a
          word are not counted: the last mark and the word behind it are FAKTA I38, and the marks against
          the edges of words in both directions belong to another script (f57v_rewrite_rule.py).
          Null: the words of a ring dealt anew among its places DEALS times, only among places with the
          same kind of neighbours (a word or no word before, a word or no word behind), because a word
          behind a mark starts otherwise than a word behind a word (I38) and a null over all places would
          count that as order. And whether a few seams carry it: at how many seams clockwise is the higher
          of the two, and the lowest and the highest difference with any one seam left out.
          Control with a known answer and of the same strength: as many pairs, in runs as long as those of
          the wheel (words parted by marks as pairs of neighbours, the run over the marks cut into windows
          of LONGEST words), taken from the circles of the other pages (loci C) and from the lines of
          paragraphs, read forward and backward, SAMPLES times: in how many samples the difference names
          the true direction. The first and the last word of every line and circle are left out and so is
          the first line of every paragraph: they differ from the rest and would give the direction away,
          where the wheel has one "line" a ring. For the lines of paragraphs the seam is learned on every
          other page and the windows come from the pages between. The same control on the same lines with
          the words of every line shuffled has to name a direction in about half of the samples.
Edges     As an observation, not as evidence: how often the first EDGE and the last EDGE words of each ring
          stand first and last in the lines of paragraphs, and how often a word starting (ending) with
          their first (last) glyph does.

The wheel is read as RemoteFox reads it (f57v_reading.py); a mark is an item of one glyph or an item of
f57v_reading.RED. The words of the wheel and of the controls are taken as written; the text they are judged
against is the text of paragraphs in every form of the corpus (metrics.STACKS). f57v has no text of
paragraphs, and the page is left out by name all the same. The free variants are merged everywhere (t->k,
f->p, sh->ch, cth->ckh, cfh->cph, ii/iii->i): in the text, in the words of the wheel and in the controls.
The seam is counted behind words of any length (in f57v_marks_seam.py the count behind words of three glyphs
and more came out the same).

Prediction (written 8 Oct 2026, before the first run):
Letters   The glyphs do not run backwards. Forward, the words of the wheel have an ending and a valid shape
          about as often as the control matched by length and by standing in the text; backward they lose
          both (under a fifth of them has an ending), in every form of the corpus, and the model of
          neighbouring glyphs prefers forward for more than nine words in ten. The control names the
          direction in 99 % of samples and more, so this reading can be struck out.
Items     Undecided. The seam is shallow and the wheel has under thirty pairs of words standing next to
          each other: I expect the control to name the direction in 60 to 80 % of samples only, and the
          difference on the wheel to lie inside the words dealt anew in both countings and in every form.
Edges     No prediction; saiin at the clockwise end of ring 1 is known to be a word of the start of a line.

After the first run (8 Oct 2026) the seams of words standing next to each other and of words parted by marks
were set apart (the first run had the first and both together), and the control on shuffled lines and the
table of what carries the difference were added, because the control came out stronger than predicted.
Nothing else was changed, and the prediction stands as it was written.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_reading_direction.py > f57v_reading_direction_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import metrics
import functools
import itertools
import statistics
import f57v_turntable as wheel
from unglued import fits
from typing import Callable
from word_parts import core
from word_parts import parts
from word_parts import split
from collections import Counter
from f57v_reading import joined
from f57v_marks_seam import Seam
from dataclasses import dataclass
from f57v_ring_order import is_word
from theory_page_figures import code

WHEEL = "f57v"
RINGS = {"prstenec1": "1", "prstenec3": "3"}
BOTH = "1 a 3"
SMALLER = "3"
SHOWN_FORM = "written"
AS_WRITTEN = ("noise", "merged")
CORE_FLOOR = 5
SMOOTHING = 0.5
SAMPLES = 2000
DEALS = 5000
LONGEST = 6
LEAST = 1
EDGE = 2
START = "^"
END = "$"
COUNTED = ("stojí v textu odstavců", "má koncovku", "platný tvar", "slovo vzorce")
BITS = len(COUNTED)
CIRCLES = "kruhy a paprsky"
BY_STANDING = "délky a toho, jestli stojí v textu"
POOLS = {CIRCLES: "CR", "popisky": "L"}
MATCHED = {"délky": False, BY_STANDING: True}
BESIDE = "slova vedle sebe"
PARTED = "slova oddělená značkami"
EVERY = "obojí dohromady"
COUNTINGS = (BESIDE, PARTED, EVERY)
LOW, HIGH = 0.05, 0.95

Word = tuple[str, ...]
Text = list[list[list[Word]]]
Verdicts = tuple[float, ...]
Lift = Callable[[str, str], "float | None"]


def main() -> None:
    rings = rings_as_read()
    texts = {stack: paragraphs_of(stack, pages_of_paragraphs()) for stack in metrics.STACKS}
    letters_backwards(rings, texts)
    items_backwards(rings, texts)
    edges_of_rings(rings, texts)


def rings_as_read() -> dict[str, list[Item]]:
    """
    Rings 1 and 3 clockwise from their start, as RemoteFox reads them.
    """
    items = joined(wheel.ring_items())
    return {RINGS[name]: [Item(text, corpus.glyphs_of(text, True) if is_word(name, (text, start, end)) else None) for text, start, end in items[name]] for name in RINGS}


def pages_of_paragraphs() -> list[str]:
    return list(dict.fromkeys(token.page for token in corpus.tokens() if token.kind == "P" and token.page != WHEEL))


def paragraphs_of(stack: str, pages: list[str]) -> Text:
    return corpus.paragraphs(metrics.STACKS[stack] + ("merged",), pages=frozenset(pages))


def letters_backwards(rings: dict[str, list[Item]], texts: dict[str, Text]) -> None:
    words = {ring: [item.word for item in items if item.word] for ring, items in rings.items()}
    words[BOTH] = [word for found in list(words.values()) for word in found]
    books = {stack: Book(text) for stack, text in texts.items()}

    print("## Čtení 1: písmena uvnitř slov jdou pozpátku\n")
    print("Každé slovo prstenců 1 a 3 popředu a s glyfy v obráceném pořadí, proti textu odstavců v každé podobě korpusu. Buňky jsou „popředu / pozpátku“.\n")
    wheel_both_ways(words, books)
    word_by_word(rings, books)

    print("### Kontrola se známou odpovědí: stejně dlouhá slova z jiných stránek\n")
    print(f"Za každé slovo kola jedno slovo stejné délky z jiných stránek, {SAMPLES} vzorků. U počtů je medián „popředu / pozpátku“ a v závorce, v kolika procentech vzorků je popředu víc než pozpátku (míra pozná směr). Poslední dva sloupce říkají, kde leží kolo: mezi vzorky čtenými popředu a mezi týmiž vzorky, kdyby byly psané pozpátku.\n")
    control_of_letters(f"Oba prstence, {len(words[BOTH])} slov", words[BOTH], books, POOLS, MATCHED)
    control_of_letters(f"Jen prstenec {SMALLER}, {len(words[SMALLER])} slov (nejmenší vzorek)", words[SMALLER], books, {CIRCLES: POOLS[CIRCLES]}, {BY_STANDING: True})


def wheel_both_ways(words: dict[str, list[Word]], books: dict[str, Book]) -> None:
    print("| podoba textu | prstenec | slov | " + " | ".join(COUNTED) + " | podle sousedních glyfů pravděpodobnější popředu | bitů na slovo, popředu − pozpátku |")
    print("|---|---|---|" + "---|" * (len(COUNTED) + 2))
    for stack, book in books.items():
        for ring, found in words.items():
            forward = [book.judged(word) for word in found]
            backward = [book.judged(word[::-1]) for word in found]
            likelier = sum(1 for one, other in zip(forward, backward) if one[BITS] > other[BITS])
            cells = [f"{one:.0f} / {other:.0f}" for one, other in zip(summed(forward)[:BITS], summed(backward)[:BITS])]
            print(f"| {form(stack)} | {ring} | {len(found)} | " + " | ".join(cells) + f" | {likelier} z {len(found)} | {signed(bits_a_word(forward, backward), 2)} |")
    print()


def word_by_word(rings: dict[str, list[Item]], books: dict[str, Book]) -> None:
    shown = books[SHOWN_FORM]
    print("### Slovo po slovu\n")
    print(f"Počty a rozklad v podobě „{form(SHOWN_FORM).lower()}“ (varianty sloučené, proto `sh` jako `ch`, `t` jako `k`, `ii` jako `i`); rozklad je začátek, jádro, koncovka podle `word_parts`. Bity jsou rozsah přes všechny podoby korpusu.\n")
    print("| prstenec | slovo | pozpátku | kolikrát v textu odstavců | rozklad popředu | rozklad pozpátku | slovo vzorce | bitů popředu − pozpátku |")
    print("|---|---|---|---|---|---|---|---|")
    for ring, items in rings.items():
        for item in dict.fromkeys(item for item in items if item.word):
            back = item.word[::-1]
            gains = [book.judged(item.word)[BITS] - book.judged(back)[BITS] for book in books.values()]
            print(f"| {ring} | {code(item.text)} | {code(''.join(back))} | {shown.words[item.word]} / {shown.words[back]} | {' '.join(parts(item.word))} | {' '.join(parts(back))} | {yes(fits(item.word))} / {yes(fits(back))} | {signed(min(gains), 1)} až {signed(max(gains), 1)} |")
    print()


def control_of_letters(title: str, found: list[Word], books: dict[str, Book], pools: dict[str, str], matched: dict[str, bool]) -> None:
    dealer = random.Random(0)
    print(f"**{title}**\n")
    print("| podoba textu | odkud | párováno podle | " + " | ".join(COUNTED) + " | bitů na slovo: medián (5 až 95 %) | bity poznají směr | vzorků čtených popředu s tolika bity co kolo nebo méně | vzorků psaných pozpátku s tolika bity co kolo nebo víc |")
    print("|---|---|---|" + "---|" * (len(COUNTED) + 4))
    widened = {}
    for stack, book in books.items():
        seen = bits_a_word([book.judged(word) for word in found], [book.judged(word[::-1]) for word in found])
        for place, kinds in pools.items():
            pool = words_elsewhere(kinds)
            for label, by_standing in matched.items():
                samples, without = control_samples(found, pool, book, by_standing, dealer)
                widened[(place, label)] = max(without, widened.get((place, label), 0))
                cells = []
                for measure in range(BITS):
                    names = sum(1 for forward, backward in samples if forward[measure] > backward[measure])
                    cells.append(f"{statistics.median(forward[measure] for forward, _ in samples):.0f} / {statistics.median(backward[measure] for _, backward in samples):.0f} ({percent(names, SAMPLES)})")
                gains = sorted((forward[BITS] - backward[BITS]) / len(found) for forward, backward in samples)
                print(f"| {form(stack)} | {place} | {label} | " + " | ".join(cells) + f" | {signed(statistics.median(gains), 2)} ({signed(quantile(gains, LOW), 2)} až {signed(quantile(gains, HIGH), 2)}) | {percent(sum(1 for gain in gains if gain > 0), SAMPLES)} | {percent(sum(1 for gain in gains if gain <= seen), SAMPLES)} | {percent(sum(1 for gain in gains if -gain >= seen), SAMPLES)} |")
    print()
    print("Slov kola, pro která v zásobě nebylo slovo jejich délky a vzalo se nejbližší délkou (nejvíc přes podoby): " + "; ".join(f"{place}, podle {label}: {without}" for (place, label), without in widened.items()) + ".\n")


@functools.lru_cache
def words_elsewhere(kinds: str) -> tuple[Word, ...]:
    """
    The words of the loci of the given kinds on the other pages, as written, without the words with a rare glyph.
    """
    return tuple(word for token in corpus.tokens() if token.kind in kinds and token.page != WHEEL for word in corpus.words_of(token, AS_WRITTEN))


def control_samples(found: list[Word], pool: tuple[Word, ...], book: Book, by_standing: bool, dealer: random.Random) -> tuple[list[tuple[Verdicts, Verdicts]], int]:
    """
    SAMPLES samples of the pool, a word for every word of the wheel, each sample as the sums of its verdicts
    forward and backward; and for how many words of the wheel the pool had no word of their length, so that
    the nearest length was taken.
    """
    alike: dict[tuple, list[tuple[Verdicts, Verdicts]]] = {}
    for word in pool:
        alike.setdefault(kind_of(word, book, by_standing), []).append((book.judged(word), book.judged(word[::-1])))

    drawn_from, without = [], 0
    for word in found:
        kind = kind_of(word, book, by_standing)
        away, nearest = min((abs(other[0] - kind[0]), other) for other in alike if other[1:] == kind[1:])
        without += away > 0
        drawn_from.append(alike[nearest])

    samples = []
    for _ in range(SAMPLES):
        drawn = [dealer.choice(candidates) for candidates in drawn_from]
        samples.append((summed([forward for forward, _ in drawn]), summed([backward for _, backward in drawn])))

    return samples, without


def kind_of(word: Word, book: Book, by_standing: bool) -> tuple:
    return (len(word), book.words[word] > 0) if by_standing else (len(word),)


def bits_a_word(forward: list[Verdicts], backward: list[Verdicts]) -> float:
    return (summed(forward)[BITS] - summed(backward)[BITS]) / len(forward)


def summed(rows: list[Verdicts]) -> Verdicts:
    return tuple(sum(column) for column in zip(*rows))


def items_backwards(rings: dict[str, list[Item]], texts: dict[str, Text]) -> None:
    runs = {ring: runs_of_words(items) for ring, items in rings.items()}
    pages = pages_of_paragraphs()
    learned, held = pages[0::2], pages[1::2]
    controls = {
        "kruhy jiných stránek": without_edges(circles_elsewhere()),
        "řádky odstavců": without_edges([line for paragraph in corpus.paragraphs(AS_WRITTEN, pages=frozenset(held)) for line in paragraph[1:]]),
    }

    print("## Čtení 2: položky jdou za sebou pozpátku, písmena ve slovech zůstávají\n")
    print("Šev mezi sousedními slovy prstence: poslední glyf dřívějšího slova a první glyf pozdějšího, po směru hodinových ručiček a proti směru. Číslo je průměr log2 toho, kolikrát častěji než obvykle text odstavců po takovém konci slova takový začátek má; nad nulou znamená „jako šev textu“.\n")
    pair_by_pair(runs, cached(Seam(texts[SHOWN_FORM], LEAST).lift))

    dealer = random.Random(1)
    shuffled = {place: [dealer.sample(line, len(line)) for line in lines] for place, lines in controls.items()}
    on_wheel, carried, in_controls, in_shuffled = [], [], [], []
    for stack, text in texts.items():
        whole = cached(Seam(text, LEAST).lift)
        half = cached(Seam(paragraphs_of(stack, learned), LEAST).lift)
        for counting in COUNTINGS:
            rows, seen = wheel_against_dealt(runs, counting, whole, dealer)
            on_wheel += [f"| {form(stack)} | {counting} | {row}" for row in rows]
            carried.append(f"| {form(stack)} | {counting} | " + carried_by([pair for found in runs.values() for pair in pairs_of(found, counting)], whole))
            windows = windows_like(runs, counting)
            for place, lift in zip(controls, (whole, half)):
                in_controls.append(f"| {form(stack)} | {counting} | {place} | " + control_of_items(controls[place], windows, lift, seen, dealer))
                in_shuffled.append(f"| {form(stack)} | {counting} | {place} | " + control_of_items(shuffled[place], windows, lift, seen, dealer))

    print("### Kolo proti slovům rozdaným znovu\n")
    print(f"Slova prstence rozdaná znovu mezi místa se stejným druhem sousedů, {DEALS}krát. Švy, kde text konec nebo začátek skoro nemá, se nepočítají (proto se počet po směru a proti směru liší).\n")
    print("| podoba textu | co se počítá | prstenec | švů po směru / proti | po směru | po směru při novém rozdání: průměr (tolik nebo víc) | proti směru | proti směru při novém rozdání: průměr (tolik nebo víc) | po směru − proti směru | rozdíl aspoň tak velký při novém rozdání |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(on_wheel) + "\n")

    print("### Nese rozdíl pár švů?\n")
    print("Oba prstence dohromady, jen švy, které jdou spočítat v obou směrech.\n")
    print("| podoba textu | co se počítá | švů | po směru víc | proti směru víc | stejně | rozdíl bez kteréhokoli jednoho švu |")
    print("|---|---|---|---|---|---|---|")
    print("\n".join(carried) + "\n")

    print("### Kontrola se známou odpovědí a ve stejné síle\n")
    print(f"Stejný počet švů ve stejně dlouhých úsecích jiného textu (oba prstence dohromady), čtených popředu a pozpátku, {SAMPLES} vzorků. Švy řádků odstavců se učí na každé druhé stránce a úseky jsou ze stránek mezi nimi.\n")
    header = "| podoba textu | co se počítá | odkud | švů | popředu (medián) | pozpátku (medián) | popředu − pozpátku: medián (5 až 95 %) | rozdíl pozná směr | vzorků čtených popředu s rozdílem jako kolo nebo menším | vzorků čtených pozpátku s rozdílem jako kolo nebo větším |"
    print(header)
    print("|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(in_controls) + "\n")

    print("### Táž kontrola na zamíchaném textu: nesmí poznat nic\n")
    print("Slova každého kruhu a řádku zamíchaná; „pozná směr“ má vyjít kolem 50 %.\n")
    print(header)
    print("|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(in_shuffled) + "\n")


def runs_of_words(items: list[Item]) -> list[list[Word]]:
    """
    The words of a ring in runs of neighbours: a mark ends a run, and so does the join of the ring.
    """
    runs: list[list[Word]] = [[]]
    for item in items:
        if item.word:
            runs[-1].append(item.word)
        elif runs[-1]:
            runs.append([])

    return [run for run in runs if run]


def circles_elsewhere() -> list[list[Word]]:
    lines: dict[tuple[str, str], list[Word]] = {}
    for token in corpus.tokens():
        if token.kind == "C" and token.page != WHEEL:
            lines.setdefault((token.page, token.locus), []).extend(corpus.words_of(token, AS_WRITTEN))

    return list(lines.values())


def without_edges(lines: list[list[Word]]) -> list[list[Word]]:
    return [line[1:-1] for line in lines if len(line) >= 4]


def cached(lift: Lift) -> Lift:
    return functools.lru_cache(maxsize=None)(lift)


def pair_by_pair(runs: dict[str, list[list[Word]]], lift: Lift) -> None:
    print(f"### Šev po švu, podoba „{form(SHOWN_FORM).lower()}“\n")
    print("Pomlčka: text takový konec nebo začátek skoro nemá a šev se nepočítá.\n")
    print("| prstenec | dřívější slovo | pozdější slovo | stojí vedle sebe | po směru: konec → začátek | bitů | proti směru: konec → začátek | bitů |")
    print("|---|---|---|---|---|---|---|---|")
    for ring, found in runs.items():
        ends_of_runs = set(itertools.accumulate(len(run) for run in found))
        for number, (earlier, later) in enumerate(pairs_of(found, EVERY), start=1):
            along, against = lift(earlier[-1], later[0]), lift(later[-1], earlier[0])
            print(f"| {ring} | {code(''.join(earlier))} | {code(''.join(later))} | {yes(number not in ends_of_runs)} | {code(earlier[-1])} → {code(later[0])} | {bits(along)} | {code(later[-1])} → {code(earlier[0])} | {bits(against)} |")
    print()


def pairs_of(runs: list[list[Word]], counting: str) -> list[tuple[Word, Word]]:
    """
    The pairs of words that follow one another in a ring, the earlier first: those of one run, those parted by
    marks (the last word of a run and the first of the next), or all of them in the order of the ring.
    """
    if counting == PARTED:
        return [(earlier[-1], later[0]) for earlier, later in zip(runs, runs[1:])]

    if counting == EVERY:
        runs = [[word for run in runs for word in run]]

    return [pair for run in runs for pair in zip(run, run[1:])]


def wheel_against_dealt(runs: dict[str, list[list[Word]]], counting: str, lift: Lift, dealer: random.Random) -> tuple[list[str], Directions]:
    """
    The rows of the table for ring 1, ring 3 and both, and the seam of both rings together.
    """
    seen = seams_of_rings(runs, counting, lift)
    deals = [seams_of_rings({ring: dealt(found, dealer) for ring, found in runs.items()}, counting, lift) for _ in range(DEALS)]
    rows = []
    for ring, real in seen.items():
        anew = [deal[ring] for deal in deals]
        wider = sum(1 for deal in anew if abs(deal.difference) >= abs(real.difference))
        rows.append(f"{ring} | {real.counted[0]} / {real.counted[1]} | {signed(real.forward, 2)} | {against_deals(real.forward, [deal.forward for deal in anew])} | {signed(real.backward, 2)} | {against_deals(real.backward, [deal.backward for deal in anew])} | {signed(real.difference, 2)} | {percent(wider, DEALS)} |")

    return rows, seen[BOTH]


def seams_of_rings(runs: dict[str, list[list[Word]]], counting: str, lift: Lift) -> dict[str, Directions]:
    pairs = {ring: pairs_of(found, counting) for ring, found in runs.items()}
    pairs[BOTH] = [pair for found in list(pairs.values()) for pair in found]
    return {ring: seam_both_ways(found, lift) for ring, found in pairs.items()}


def seam_both_ways(pairs: list[tuple[Word, Word]], lift: Lift) -> Directions:
    forward = [lift(earlier[-1], later[0]) for earlier, later in pairs]
    backward = [lift(later[-1], earlier[0]) for earlier, later in pairs]
    return directions_of(forward, backward)


def directions_of(forward: list[float | None], backward: list[float | None]) -> Directions:
    forward = [found for found in forward if found is not None]
    backward = [found for found in backward if found is not None]
    return Directions(statistics.fmean(forward), statistics.fmean(backward), (len(forward), len(backward)))


def dealt(runs: list[list[Word]], dealer: random.Random) -> list[list[Word]]:
    """
    The words of a ring dealt anew among the places with the same kind of neighbours: a word or no word
    before, a word or no word behind.
    """
    alike: dict[tuple[bool, bool], list[tuple[int, int]]] = {}
    for number, run in enumerate(runs):
        for place in range(len(run)):
            alike.setdefault((place > 0, place < len(run) - 1), []).append((number, place))

    anew = [list(run) for run in runs]
    for places in alike.values():
        words = [runs[number][place] for number, place in places]
        dealer.shuffle(words)
        for (number, place), word in zip(places, words):
            anew[number][place] = word

    return anew


def carried_by(pairs: list[tuple[Word, Word]], lift: Lift) -> str:
    """
    The cells of a row: at how many seams which direction is the higher, and the difference of the directions
    with any one seam left out.
    """
    both = [(lift(earlier[-1], later[0]), lift(later[-1], earlier[0])) for earlier, later in pairs]
    both = [(along, against) for along, against in both if along is not None and against is not None]
    gaps = [along - against for along, against in both]
    without_one = [(sum(gaps) - gap) / (len(gaps) - 1) for gap in gaps]
    return f"{len(gaps)} | {sum(1 for gap in gaps if gap > 0)} | {sum(1 for gap in gaps if gap < 0)} | {sum(1 for gap in gaps if gap == 0)} | {signed(min(without_one), 2)} až {signed(max(without_one), 2)} |"


def against_deals(real: float, anew: list[float]) -> str:
    return f"{signed(statistics.fmean(anew), 2)} ({percent(sum(1 for deal in anew if deal >= real), len(anew))})"


def windows_like(runs: dict[str, list[list[Word]]], counting: str) -> list[int]:
    """
    How many words in a row the control takes: the runs of the wheel that hold a seam; a pair of neighbours
    for every two words parted by marks; or, for both together, windows of LONGEST words that give each ring
    as many seams as it has.
    """
    if counting == BESIDE:
        return [len(run) for found in runs.values() for run in found if len(run) > 1]

    if counting == PARTED:
        return [2 for found in runs.values() for _ in found[1:]]

    windows = []
    for found in runs.values():
        seams = sum(len(run) for run in found) - 1
        while seams > 0:
            taken = min(LONGEST - 1, seams)
            windows.append(taken + 1)
            seams -= taken

    return windows


def control_of_items(lines: list[list[Word]], windows: list[int], lift: Lift, seen: Directions, dealer: random.Random) -> str:
    """
    The cells of a row of the control: SAMPLES times the windows drawn from the lines and read both ways.
    """
    forward = [[lift(earlier[-1], later[0]) for earlier, later in zip(line, line[1:])] for line in lines]
    backward = [[lift(later[-1], earlier[0]) for earlier, later in zip(line, line[1:])] for line in lines]
    starts = {length: [(number, start) for number, line in enumerate(lines) for start in range(len(line) - length + 1)] for length in set(windows)}
    samples = []
    for _ in range(SAMPLES):
        along, against = [], []
        for length in windows:
            number, start = dealer.choice(starts[length])
            along += forward[number][start : start + length - 1]
            against += backward[number][start : start + length - 1]
        samples.append(directions_of(along, against))

    gaps = sorted(sample.difference for sample in samples)
    counted = statistics.median(sample.counted[0] for sample in samples)
    return f"{counted:.0f} | {signed(statistics.median(sample.forward for sample in samples), 2)} | {signed(statistics.median(sample.backward for sample in samples), 2)} | {signed(statistics.median(gaps), 2)} ({signed(quantile(gaps, LOW), 2)} až {signed(quantile(gaps, HIGH), 2)}) | {percent(sum(1 for gap in gaps if gap > 0), SAMPLES)} | {percent(sum(1 for gap in gaps if gap <= seen.difference), SAMPLES)} | {percent(sum(1 for gap in gaps if -gap >= seen.difference), SAMPLES)} |"


def edges_of_rings(rings: dict[str, list[Item]], texts: dict[str, Text]) -> None:
    edges = {stack: EdgesOfLines(text) for stack, text in texts.items()}
    places = {f"{number + 1}. od začátku": number for number in range(EDGE)} | {f"{EDGE - number}. od konce": number - EDGE for number in range(EDGE)}

    print("## Pozorování: podoby slov z okraje řádku na začátku a na konci prstence\n")
    print("Začátek a konec jsou po směru hodinových ručiček; při čtení proti směru se prohodí. Není to důkaz, jen popis.\n")
    print("### Slovo samo: jak často stojí v řádcích odstavců první / poslední (kolikrát v textu)\n")
    print("| prstenec | místo | slovo | " + " | ".join(form(stack) for stack in texts) + " |")
    print("|---|---|---|" + "---|" * len(texts))
    for ring, items in rings.items():
        words = [item for item in items if item.word]
        for place, number in places.items():
            item = words[number]
            print(f"| {ring} | {place} | {code(item.text)} | " + " | ".join(found.of_word(item.word) for found in edges.values()) + " |")
    print("| | | každé slovo textu | " + " | ".join(found.usual() for found in edges.values()) + " |\n")

    print("### Okrajové glyfy slova: jak často stojí první v řádku slovo s tímhle prvním glyfem a poslední slovo s tímhle posledním (rozsah přes podoby)\n")
    print("| prstenec | místo | slovo | první glyf | slovo s ním stojí první v řádku | poslední glyf | slovo s ním stojí poslední v řádku |")
    print("|---|---|---|---|---|---|---|")
    for ring, items in rings.items():
        words = [item for item in items if item.word]
        for place, number in places.items():
            item = words[number]
            first = [found.first_by_start(item.word[0]) for found in edges.values()]
            last = [found.last_by_end(item.word[-1]) for found in edges.values()]
            print(f"| {ring} | {place} | {code(item.text)} | {code(item.word[0])} | {spread(first)} | {code(item.word[-1])} | {spread(last)} |")
    print()


def spread(shares: list[float]) -> str:
    return f"{min(shares) * 100:.0f} až {max(shares) * 100:.0f} %"


def quantile(ordered: list[float], share: float) -> float:
    return ordered[min(len(ordered) - 1, int(share * len(ordered)))]


def form(stack: str) -> str:
    return metrics.CZECH_STACKS[stack]


def bits(lift: float | None) -> str:
    return "–" if lift is None else signed(lift, 2)


def percent(count: int, of: int) -> str:
    return f"{czech(count / of * 100, 1)} %"


def yes(holds: bool) -> str:
    return "ano" if holds else "ne"


def signed(number: float, places: int) -> str:
    return f"{number:+.{places}f}".replace(".", ",").replace("-", "−")


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


class Book:
    """
    What the text of paragraphs of one form of the corpus says of a word: whether it stands there, whether its
    core does, and how likely its neighbouring glyphs are.
    """

    def __init__(self, text: Text) -> None:
        words = [word for paragraph in text for line in paragraph for word in line]
        self.words = Counter(words)
        self.cores = Counter(core(word) for word in words)
        self.pairs: Counter = Counter()
        self.before: Counter = Counter()
        for word, times in self.words.items():
            signs = (START, *word, END)
            for one, other in zip(signs, signs[1:]):
                self.pairs[(one, other)] += times
                self.before[one] += times
        self.signs = len({other for _, other in self.pairs})
        self.judged = functools.lru_cache(maxsize=None)(self.judge)

    def judge(self, word: Word) -> Verdicts:
        """
        The verdicts in the order of COUNTED, and after them the log2 of the likelihood of the word.
        """
        has_ending = bool(split(word)[2])
        signs = (START, *word, END)
        likelihood = sum(math.log2((self.pairs[pair] + SMOOTHING) / (self.before[pair[0]] + SMOOTHING * (self.signs + 1))) for pair in zip(signs, signs[1:]))
        return (float(self.words[word] > 0), float(has_ending), float(has_ending and self.cores[core(word)] >= CORE_FLOOR), float(fits(word)), likelihood)


class EdgesOfLines:
    """
    How often a word, and a word with a given first or last glyph, stands first and last in the lines of a text.
    """

    def __init__(self, text: Text) -> None:
        lines = [line for paragraph in text for line in paragraph]
        self.lines = len(lines)
        self.words = Counter(word for line in lines for word in line)
        self.first = Counter(line[0] for line in lines)
        self.last = Counter(line[-1] for line in lines)
        self.starts = Counter(word[0] for line in lines for word in line)
        self.ends = Counter(word[-1] for line in lines for word in line)
        self.first_starts = Counter(line[0][0] for line in lines)
        self.last_ends = Counter(line[-1][-1] for line in lines)

    def of_word(self, word: Word) -> str:
        times = self.words[word]
        if not times:
            return "nestojí"

        return f"{self.first[word] / times * 100:.0f} % / {self.last[word] / times * 100:.0f} % ({times})"

    def usual(self) -> str:
        share = self.lines / sum(self.words.values()) * 100
        return f"{share:.0f} % / {share:.0f} %"

    def first_by_start(self, glyph: str) -> float:
        return self.first_starts[glyph] / self.starts[glyph]

    def last_by_end(self, glyph: str) -> float:
        return self.last_ends[glyph] / self.ends[glyph]


@dataclass(frozen=True)
class Item:
    """
    An item of a ring: its reading, and the glyphs of a word (free variants merged) or None for a mark.
    """

    text: str
    word: Word | None


@dataclass(frozen=True)
class Directions:
    """
    The mean seam of a text read forward (on the wheel clockwise) and backward, and how many seams were
    counted each way.
    """

    forward: float
    backward: float
    counted: tuple[int, int]

    @property
    def difference(self) -> float:
        return self.forward - self.backward


if __name__ == "__main__":
    main()
