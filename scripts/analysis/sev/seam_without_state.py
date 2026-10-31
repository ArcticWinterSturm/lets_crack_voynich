"""
Is the manuscript's seam (the link of the last unit of a word to the first unit of the next word, I145 / D18) stronger
than what Latin carries through a cipher WITHOUT state? (RemoteFox, 26 Oct 2026: "the seam you get even if you do not
turn, don't you? you just go on by the same rules".) A stateless cipher (a fixed exchange letter -> unit or letter ->
item of the wheel, with or without homophones, a setting fixed per page) only passes on the link of Latin "last letter
of a word -> first letter of the next"; by the data processing inequality its seam is at most that link (the last unit
is a function of the last letter and of a draw independent of the text, the first unit likewise). A seam stronger
than that says the end of a word carries state ("you go on from where you stopped"); the same or weaker says the seam
may be Latin in disguise.

Measure  the edge of word_link_bound (I208), its code imported, so the same estimator: the plug-in mutual information
         (bits) of the last unit of a word and the first unit of the next word, pairs inside a line, on the lines
         WITHOUT their first and last word (the rule of measuring, I208: the line's edge words bias the word link),
         minus the mean of DRAWS in-line nulls (the bias correction); 10,000 tokens a row (the size of a hand). Nothing
         across a line break (E1).
Sides    (1) the manuscript, hands 1 / 2 / 3, box.control.hands (box.sources: his reading where he made it, ZL
             elsewhere; one MDL reading per word type); rs_hook beside.
         (2) every Latin text of data/period (box.sources.corpora) with at least 10,000 words, its first 10,000 words
             one Latin word = one cipher word, laid on the lines and pages of hand 2, enciphered by
             (a)  letter -> the item of its place on the row of seventeen (ring 2, places 0 to 16), no homophones;
                  the letters dealt to the 17 places at random per text (a bijection: the seam does not depend on
                  which); the row has r twice (places 3 and 11), so two letters write the same unit;
             (a page) the same, the setting shifted 1 to 3 places at every page (fixed inside a page);
             (b)  homophones on the wheel: the letter -> one of the places of its sign drawn uniformly, the four of
                  ring 2 and the marks of rings 1, 3, 4 that write the same sign (4 to 12 places a sign, the four
                  signs @169 to @172 only 4; f and p are one place, canon rule 5); the output is the unit at the place;
             (b') 5 private homophones a letter, distinct symbols drawn uniformly (not on the wheel: what homophones
                  with distinct glyphs do to the estimate);
             (c)  letter -> a whole item of the wheel with homophones: the items of rings 1, 3 and 4 that stand at
                  the angle of each of the four ring 2 places of its sign (12 a letter; an item wider than a place
                  can serve two neighbouring letters), drawn uniformly;
             (d0) the stepping row: the position on the row moves letter + 1 places, the output is the item there;
                  the position starts at place 0 in every word (no state across words);
             (d)  the same machine WITH state: the next word starts where the last one stopped (the position after
                  the last letter carries over; the control);
             and the Latin itself: latin 17 letters (= every injective exchange of the merged letters, the ceiling
             of (a)), latin raw (a to z unmerged), latin ends 2 and latin ends 3 (the first and last 2 or 3 merged
             letters as the symbols: the ceiling of a stateless cipher whose end and start units hang on 2 or 3
             letters; context, not in the checks). Words without a letter a to z (apothecary signs) left out, the
             rest of a word kept to its letters a to z.
         (3) the null: the words of every line permuted, measured by the same code: of every (d) text and of every
             hand.
Control  box.control: the rule registered in the header before any measurement. The ceiling of stateless is
         CEILING = 0.15 bit, fixed before this run from I208 (the highest Latin text there, raw letters, 0.145).
         holds = "ceiling z >= 3": the hand's edge over the ceiling by 3 sd of its in-line null. Checks: K d, the
         carrying machine (d) clearly over the ceiling (ceiling z >= 3 in at least 0.9 of the texts; otherwise the
         measure does not see state and the verdict is "under resolution"); K ceiling, every stateless machine and
         the Latin letters under the ceiling in every text (otherwise the registered ceiling is wrong); K null, the
         permuted (d) texts edge z >= 3 in at most 0.1. Power: 0.25 of the median excess of (d) over the ceiling.
Merges   Latin letters to 17: i/j/y, u/v/w, c/k/q, f/p, s/x/z; h kept (a b c d e f g h i l m n o r s t u). The
         wheel's units are the first reading of every unit of an item (box.sources.wheel), the manuscript's the MDL
         reading of its type. Words of one unit count (first = last unit) on every side alike.
Changes  30 Oct 2026 (battery, phase 3a): every row and the machines, the deal of the letters and the permuted
         nulls of a text from their own stream (box.control streams="row"; before, one stream through the texts and
         hands in their order).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/sev/seam_without_state.py > seam_without_state_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import statistics
import numpy
from box.language import link_bound
from dataclasses import dataclass

from box import result
from box import control
from box import sources
from box.control.plant import plain_words

COST = "light"
SEED = 2611
SIZE = 10_000
DRAWS = 20
CEILING = 0.15
PLACES = 17
H_PRIVATE = 5
SHAPE = "hand 2"
LETTERS = "abcdefghilmnorstu"
FOLD = {"j": "i", "y": "i", "v": "u", "w": "u", "k": "c", "q": "c", "p": "f", "x": "s", "z": "s"}
MACHINES = (
    ("(a) row", "a"),
    ("(a) row, page setting", "a page"),
    ("(b) places rings 1-4", "b"),
    ("(b') 5 private homophones", "b private"),
    ("(c) items rings 1,3,4", "c"),
    ("(d0) stepping row, reset", "d0"),
    ("(d) stepping row, carried", "d"),
)
CARRIED = "(d) stepping row, carried"
NULL_CARRIED = "null (d) words in line"
STATELESS = ("latin raw", "latin 17 letters", *(name for name, _ in MACHINES if name != CARRIED))
HOLDS = "ceiling z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("K d", CARRIED, HOLDS, "at least 0.9"),
        control.Check("K ceiling", STATELESS, f"edge <= {CEILING}", "every"),
        control.Check("K null", NULL_CARRIED, "edge z >= 3", "at most 0.1"),
    ),
    power=control.Power(effect="ceiling excess", sd="edge null sd", reference=CARRIED, share=0.25),
    show=("edge", "edge null sd", "edge z", "ceiling z", "plug-in", "lasts", "firsts"),
    prediction=(
        "Written after reading word_link_bound_run.txt (I208: edge of Latin words, raw letters, median 0.036, range\n"
        "0.007 to 0.145; hands 0.106 / 0.220 / 0.241) and before any measurement of this run:\n"
        "latin 17 letters median 0.02 to 0.05, every text under 0.15; latin raw a little above it; (a) as latin 17\n"
        "letters or a hair under (r twice on the row); (b) as (a) (the places of a sign write the same unit, only f/p\n"
        "differ); (b') and (c) under (a), about half; (a page) under (a); (d0) about 0; (d) 0.4 to 0.6 (log2 17\n"
        "minus the entropy of the first letter); the nulls about 0; latin ends 2 and 3 over latin 17 letters, 0.05 to\n"
        "0.2. Hands 2 and 3 hold (0.22 and 0.24, about 5 times the median stateless and over every text); hand 1\n"
        "(0.11) under the ceiling: weak or no. Answer: the seam of hands 2 and 3 is stronger than Latin passes\n"
        "without state; hand 1 is not decided by this ceiling."
    ),
    changes=__doc__.split("Changes  ")[1].split("\n\nRun from")[0],
)


@dataclass
class Sample:
    lines: list[list]
    pages: list[str]


class Machines:
    """The wheel's outputs the machines write: the row places, the places of each sign, the items at its angles."""

    def __init__(self) -> None:
        row = sources.wheel.row()
        self.row = [units(item) for item in row[:PLACES]]
        signs = [sign(units(item)) for item in row[:PLACES]]
        self.places: list[list[tuple]] = []
        self.items: list[list[tuple]] = []
        rings = {k: sources.wheel.items(k) for k in (1, 3, 4)}
        for p in range(PLACES):
            quarter = [row[p + q * PLACES] for q in range(4)]
            marks = [units(i) for k in rings for i in rings[k] if i.kind == "mark" and sign(units(i)) == signs[p]]
            self.places.append([units(i) for i in quarter] + marks)
            self.items.append([units(at_angle(rings[k], i.middle)) for i in quarter for k in rings])

    def describe(self) -> str:
        out = ["the wheel's outputs per row place (units of the first reading):"]
        for p in range(PLACES):
            out.append(f"  {p:2} {show(self.row[p]):8} (b) {len(self.places[p]):2} places: {' '.join(sorted({show(u) for u in self.places[p]}))};  (c) {' '.join(show(u) for u in self.items[p])}")
        return "\n".join(out)

    def encipher(self, words: list[tuple[int, ...]], layout: list, machine: str, rng: random.Random) -> list[list[tuple]]:
        """Every word letter by letter (letters as row places 0..16) on the lines of the layout."""
        lines, page, shift, position = [], None, 0, 0
        for slot in layout:
            if slot.page != page:
                if page is not None:
                    shift += rng.randint(1, 3)
                page = slot.page
            line = []
            for word in words[slot.at : slot.at + slot.length]:
                out: list[str] = []
                if machine == "d0":
                    position = 0
                for x in word:
                    if machine == "a":
                        out += self.row[x]
                    elif machine == "a page":
                        out += self.row[(x + shift) % PLACES]
                    elif machine == "b":
                        out += rng.choice(self.places[x])
                    elif machine == "b private":
                        out.append(f"h{x}.{rng.randrange(H_PRIVATE)}")
                    elif machine == "c":
                        out += rng.choice(self.items[x])
                    elif machine in ("d", "d0"):
                        position = (position + x + 1) % PLACES
                        out += self.row[position]
                    else:
                        raise ValueError(f"unknown machine {machine!r}")
                line.append(tuple(out))
            lines.append(line)
        return lines


def units(item) -> tuple[str, ...]:
    """The symbols of an item in the first reading of each of its units."""
    return tuple(symbol for unit in item.units for symbol in unit[0])


def sign(written: tuple[str, ...]) -> tuple[str, ...]:
    """f and p are one place of the row (canon rule 5)."""
    return tuple("f" if s == "p" else s for s in written)


def at_angle(items: list, angle: float):
    """The item whose span holds the angle; the nearest middle where none does."""
    for item in items:
        start, end = item.start, item.end if item.end >= item.start else item.end + 360
        if start <= angle <= end or start <= angle + 360 <= end:
            return item
    return min(items, key=lambda item: min(abs(item.middle - angle), 360 - abs(item.middle - angle)))


def show(symbols: tuple[str, ...]) -> str:
    return "".join(f"@{ord(s) - 0xE000};" if len(s) == 1 and ord(s) >= 0xE000 else s for s in symbols)


def fold(word: str) -> str:
    return "".join(c for c in (FOLD.get(c, c) for c in word) if c in LETTERS)


def measure(sample: Sample, rng: random.Random) -> dict[str, float]:
    """The edge of word_link_bound: last unit -> first unit of the next word, lines without their edge words, minus the in-line null."""
    np_rng = numpy.random.default_rng(rng.randrange(2**63))
    lines, pages = link_bound.trimmed(sample.lines, sample.pages)
    inner = link_bound.Coded(lines, pages, edges=True)
    maps = dict(left_map=inner.last, right_map=inner.first, size=inner.edge_size)
    excess, sd, z = inner.link(np_rng, DRAWS, **maps)
    return {
        "edge": excess,
        "edge null sd": sd,
        "edge z": z,
        "ceiling excess": excess - CEILING,
        "ceiling z": (excess - CEILING) / sd if sd else math.nan,
        "plug-in": inner.mi(**maps),
        "lasts": len(set(inner.last[inner.tokens].tolist())),
        "firsts": len(set(inner.first[inner.tokens].tolist())),
    }


def permuted(sample: Sample, rng: random.Random) -> Sample:
    return Sample([rng.sample(line, len(line)) for line in sample.lines], sample.pages)


def ends(word: str, k: int) -> tuple[str, str, str]:
    """A token whose first symbol is the word's first k letters and whose last is its last k."""
    return (word[:k], word, word[-k:])


def main() -> control.Control:
    return measure_all(sources.using())[0]


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the hands' edge and its z over the ceiling, the checks, as numbers."""
    control_run, banner = measure_all(setting)
    verdict = control_run.verdict()
    hands = [row for row in control_run.rows if row.kind == "manuscript"]
    numbers = []
    for row in hands:
        hand = row.name.split()[-1]
        numbers += [result.Number(f"edge {hand}", float(row.values["edge"]), "bitu", f"šev ruky {hand}"), result.Number(f"ceiling z {hand}", float(row.values["ceiling z"]), "", f"z nad stropem, ruka {hand}")]
    carried = result.row_value(control_run, CARRIED, "edge")
    latin = max(float(row.values["edge"]) for row in control_run.rows if row.name == "latin raw")
    numbers += [result.Number("carried edge", carried, "bitu", "stroj s polohou přes slovo"), result.Number("latin raw max", latin, "bitu", "latina syrová, nejvýš")]
    passed = result.control_passed(verdict)
    edges = " / ".join(result.czech(float(row.values["edge"])) for row in hands)
    zs = " / ".join(result.czech(float(row.values["ceiling z"])) for row in hands)
    return result.Result(
        name="seam_without_state",
        title="Šev bez stavu",
        question="Je šev rukopisu silnější, než co latina pronese šifrou bez stavu?",
        sentence=f"Šev rukou 1 / 2 / 3 je {edges} bitu, proti stropu šifer bez stavu {result.czech(CEILING)} bitu z {zs}; stroj s polohou přenesenou přes slovo dá {result.czech(carried)} bitu, nejsilnější latina syrová {result.czech(latin)}.",
        numbers=tuple(numbers),
        null=f"slova permutovaná v řádku, stejný kód ({DRAWS} losů nuly v řádku)",
        check=result.Check(passed, "stroj se stavem musí strop přeskočit, každý stroj bez stavu a latina pod ním, permutovaný text nad ním ne" + (": prošla." if passed else ": neprošla."), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I214",),
        reads="jedno čtení typu slova (MDL, box.control.hands), 10 000 tokenů na ruku; vedle háček r/s",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[control.Control, str]:
    hands = control.hands(SIZE, alphabet=setting.alphabet, reading=setting.transcription)
    hooked = control.hands(SIZE, alphabet=setting.hooked().alphabet, reading=setting.transcription)
    run = control.Control("seam_without_state", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*hands.values())
    print(run.header(banner))
    machines = Machines()
    print(f"letters: 17 {' '.join(LETTERS)}; " + ", ".join(f"{a}->{b}" for a, b in FOLD.items()) + "; other signs dropped")
    print(f"tokens per row {SIZE:,}; shape {SHAPE}; in-line null draws {DRAWS}; ceiling {CEILING} bit (registered)")
    print(machines.describe())

    shape = hands[SHAPE]
    layout = control.lay_out(SIZE, shape)
    pages = [s.page for s in layout]
    texts = sources.corpora.texts("latin")
    kept = 0
    for k, text in enumerate(texts, 1):
        raw = [w for w in ("".join(c for c in word if "a" <= c <= "z") for word in plain_words(text.name, "latin", 2 * SIZE)) if w][:SIZE]
        if len(raw) < SIZE:
            print(f"  {k}/{len(texts)} {text.name}: {len(raw)} words, left out", file=sys.stderr, flush=True)
            continue
        kept += 1
        folded = [fold(w) for w in raw]
        deal = list(range(PLACES))
        run.stream("deal", text.name).shuffle(deal)
        places = [tuple(deal[LETTERS.index(c)] for c in w) for w in folded]

        def lines_of(tokens: list) -> Sample:
            return Sample(link_bound.on_lines(tokens, layout), pages)

        run.candidate("latin raw", text.name, lines_of([tuple(w) for w in raw]))
        run.candidate("latin 17 letters", text.name, lines_of([tuple(w) for w in folded]))
        for name, machine in MACHINES:
            sample = Sample(machines.encipher(places, layout, machine, run.stream("machine", name, text.name)), pages)
            run.candidate(name, text.name, sample)
            if name == CARRIED:
                run.candidate(NULL_CARRIED, text.name, permuted(sample, run.stream("permuted", text.name)))
        for size in (2, 3):
            run.candidate(f"latin ends {size}", text.name, lines_of([ends(w, size) for w in folded]))
        print(f"  {k}/{len(texts)} {text.name}  [{time.time() - run.started:.0f} s]", file=sys.stderr, flush=True)
    print(f"Latin texts with at least {SIZE:,} words: {kept} of {len(texts)}")

    for name, hand in hands.items():
        run.manuscript(name, Sample(hand.lines, hand.pages))
    for name, hand in hands.items():
        run.manuscript(f"null {name} words in line", permuted(Sample(hand.lines, hand.pages), run.stream("permuted", name)), verdict=False)
    for name, hand in hooked.items():
        run.manuscript(f"{name} rs_hook", Sample(hand.lines, hand.pages), verdict=False)

    verdict = run.verdict()
    print(run.report(verdict))
    print(side_by_side(run))
    return run, banner


def side_by_side(run: control.Control) -> str:
    """Every hand's edge against each stateless row: how many texts it beats, and its ratio to their median and maximum."""
    stateless = [name for name in dict.fromkeys(r.name for r in run.rows if r.kind == "candidate") if name not in (CARRIED, NULL_CARRIED)]
    hands = [r for r in run.rows if r.kind in ("manuscript", "beside") and "null" not in r.name]
    out = ["", "THE HANDS AGAINST EACH ROW (edge bits; row as median [max] over texts; hand: texts under it, ratio to the median / to the max)"]
    out.append(f"  {'row':28}{'median':>8}{'max':>8}" + "".join(f"{h.name:>26}" for h in hands))
    for name in [*stateless, CARRIED]:
        xs = [float(r.values["edge"]) for r in run.rows if r.kind == "candidate" and r.name == name]
        m, top = statistics.median(xs), max(xs)
        cells = []
        for h in hands:
            e = float(h.values["edge"])
            cells.append(f"{sum(x < e for x in xs):2}/{len(xs)} {e / m if m > 0 else math.inf:5.1f}x {e / top if top > 0 else math.inf:5.2f}x")
        out.append(f"  {name:28}{m:8.3f}{top:8.3f}" + "".join(f"{c:>26}" for c in cells))
    return "\n".join(out)


if __name__ == "__main__":
    main()
