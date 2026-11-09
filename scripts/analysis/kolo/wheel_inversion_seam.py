"""
Two questions of RemoteFox on the wheel of f57v that never went through whole (TODO, 11 Oct and 8/9 Oct 2026;
26 Oct 2026: "inverze substitucí je další kandidát", "kolo jako tabulka švu ... tohle mělo dávno projít").

Q1  Inversion of substitutions (RemoteFox, 11 Oct 2026: "what was substituted is no longer in the text, and they
    are pairs"). What stands on the wheel and the book does not write (the signs v, x, 169 to 172, the pair-items
    vs and vo, the words of rings 1, 3 and 4 the book has nowhere, d or r right before a gallows): for every such
    place, the book words that differ from the wheel's form in exactly that glyph (same neighbours, another
    glyph, or nothing there) and how many tokens they have. A form of a sign is the sign in its context on the
    ring: the item itself when it has two glyphs or more (vs, vo), its run of marks joined (v r -> vr), the sign
    with the word after it when it is the last mark of its run (v saly -> vsaly), the word before with it when
    it is the first. Is the replacement steady (the same Y for the same X in every context)? Does it match the
    row of seventeen (X and Y neighbours in the row) or a pair of marks of the wheel (X and Y side by side in a
    run of marks)?
    Null: the same search for the ordinary glyphs of the wheel words the book does write (every glyph of every
    such word): how steady is the top replacement of an ordinary glyph, and how often is it a row neighbour or a
    mark partner. Steadiness counts "nothing" as one more replacement (the book writes nothing in that place;
    review voynich-24, 26 Oct 2026); for the signs the null is the ordinary marks of the wheel (those the book
    writes) in the same contexts: is "nothing" the commonest outcome more often at v, x, 169 to 172 than at an
    ordinary mark?
Q2  The wheel as a seam table, whole. Every place on rings 1 and 3 where an end stands before a start: two
    neighbouring items of the ring (mark > mark inside a run, last mark > word after, word > first mark,
    word > word), read with the clock (end of item i, start of item i+1) and against it (end of item i+1, start
    of item i). The seam table (I145, seam_table_canon.Text, not recomputed differently: last unit of a word ->
    first unit of the next word inside a line, lift and z against the words dealt anew in the line, 100 deals):
    a cell is a seam of the table at lift >= STRONG_LIFT, z >= STRONG_Z, >= STRONG_MIN observed and a row of
    >= seam_table_canon.FLOOR pairs; avoided at lift <= AVOID_LIFT, z <= -STRONG_Z and expected >= MIN_EXPECTED;
    never at < 1 observed with expected >= MIN_EXPECTED. Which seams of the table the wheel carries and where,
    which not, which pairs the wheel carries though the text avoids or never writes them. I90 (the last mark of a
    run as the end of the word before, the word after it gets the commonest start the text gives there,
    seam_table_canon.groups_i90 / fit) again, with what I90 lacked: a null and a planted control. The pairs of
    marks with the clock as seams also at lift >= STRICT_LIFT (review voynich-24), against N1 and N2.
    Null: the wheel dealt anew, ring by ring, DEALS_ASKED (20, as asked) and DEALS_FINE draws of each of
    N1 every item among all places of its ring (the runs of marks re-form);
    N2 the marks among the places of marks and the words among the places of words (the runs keep their size);
    N3 only the words among the places of words (the marks stay; the cleanest null of I90: is the word after a
       run chosen by the seam, or do the common starts fit anywhere).
    Control: a planted wheel, for every run the word after it swapped for a word of the same ring that fits
    (greedy, each word used once); it must come out above N3.
Reading  the manuscript through corpus.use_reading("remotefox") (the pages RemoteFox read from the scan replace
         ZL, page_readings.READ_BY_REMOTEFOX; elsewhere ZL), bucket stack, through canon_alphabet.unit_readings
         (the a family one unit, ch = e e, a bench gallows e + X + e in the three orders, sh the nine benches, k
         and t apart, f and p apart); a word's readings share its one count (seam_table_canon.Reader). Q1
         compares unit by unit on those readings (an a-family unit stays one sign, as the canon has it: v r can
         become o r, never the unit ar; a wheel word the book does not write in its commonest reading); the book of Q1 is every locus of every page but f57v. Q2 is paragraphs, hands 1 to 3
         (and hand 1 for I90). Both with and without rs_hook (a bare r or s read as either).
The wheel  f57v_reading.joined over data/f57v_prstence.tsv (RemoteFox's reading of the rings: saly, dydas,
         saiin joined, ch' = sh, eeety = chety); a mark is an item of one glyph or one of f57v_reading.RED, as in
         seam_table_canon. vo of ring 3 is also read v + 169 (remotefox_analyza_kola.md, row 6 of the table of
         readings) in Q1. The rings are circles (ring 1 starts with v, ring 3 ends with v).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_inversion_seam.py > wheel_inversion_seam_run.txt
(writes wheel_inversion_seam.md beside it)
"""

from __future__ import annotations

import math
import random
import itertools
import corpus
import metrics
import page_readings
import numpy as np
from scipy.stats import fisher_exact
import canon_alphabet as canon
import f57v_reading as reading
from box.language import seam_table
from box.sources.alphabet import Alphabet
from box.sources.alphabet import SH_BEFORE_26OCT
from pathlib import Path
from collections import Counter
from collections import defaultdict

MD = Path("wheel_inversion_seam.md")
RINGS_Q1 = ("prstenec1", "prstenec3", "prstenec4")
RINGS_Q2 = ("prstenec1", "prstenec3")
NUMBERED = {chr(canon.PRIVATE_USE + n) for n in (169, 170, 171, 172)}
SIGNS = {"v", "x"} | NUMBERED
GALLOWS = set("ktpf")
MOST = 4096
DEALS_TABLE = 100
DEALS_ASKED = 20
DEALS_FINE = 1000
STRONG_LIFT, STRONG_Z, STRONG_MIN = 1.5, 3.0, 20.0
AVOID_LIFT = 0.5
MIN_EXPECTED = 5.0
SHOWN_Y = 3
LONG_RUN = 3
KINDS = ("mark>mark", "mark>word", "word>mark", "word>word")
EXAMPLES = 3
SEED = 1
STRICT_LIFT = 2.0
A_FAMILY_BASE = 0xF000
CODES: dict[str, str] = {}
NAMES: dict[str, str] = {}

Strings = Counter


def main() -> None:
    corpus.use_reading("remotefox")
    source = f"ZL3b-n with RemoteFox's readings of {', '.join(page_readings.READ_BY_REMOTEFOX)} (corpus.use_reading('remotefox')), stack bucket"
    print(f"text: {source}")
    rings = reading.joined(seam_table.ring_items())
    md = ["# Kolo f57v: inverze substitucí a kolo jako tabulka švu", "", f"Výstup `scripts/analysis/kolo/wheel_inversion_seam.py` (výpis `data/wheel_inversion_seam_run.txt`). Text: {source}. Kolo: `f57v_reading.joined` (naše čtení prstenců). Zápis v abecedě kola: lavice `ee`, vysoký znak v lavici a `sh` jako `e`+znak+`e` (u příkladů z knihy `{{e[s|r|d]e}}` = devět čtení `sh`), rodina `a` jako jedna jednotka, číslované znaky ‹169› až ‹172›.", ""]
    for hook in (False, True):
        print(f"\n\n################################ rs_hook {hook} ################################")
        book = Book(hook)
        print(f"Q1 book: {book.tokens:.0f} tokens, {len(book.weight)} glyph strings (all loci but f57v)")
        q1 = inversion(rings, book, hook)
        q2 = seam_cover(rings, hook)
        if not hook:
            md += q1 + q2
        else:
            null_part = next(k for k, line in enumerate(q2) if line.startswith("### 2c"))
            summaries = [line for line in q1 + q2[:null_part] if line.startswith("**") or line.startswith("- ")]
            md += ["## S háčkem `r`/`s` (rs_hook)", ""] + [x for line in summaries for x in (line, "")] + q2[null_part:]
    MD.write_text("\n".join(md) + "\n")


class Book:
    """Every word of the book but f57v as glyph strings of the canon's readings, weighted, with the written words behind each string."""

    def __init__(self, hook: bool) -> None:
        self.hook = hook
        written = Counter()
        for token in corpus.tokens():
            if token.page == "f57v":
                continue
            for word in corpus.words_of(token, metrics.LAYERS["bucket"]):
                written["".join(word)] += 1
        self.weight: dict[str, float] = defaultdict(float)
        self.behind: dict[str, Counter] = defaultdict(Counter)
        for word, times in written.items():
            for string, share in strings(word, hook).items():
                self.weight[string] += times * share
                self.behind[string][word] += times * share
        self.tokens = sum(written.values())
        self.alphabet = sorted({glyph for string in self.weight for glyph in string})

    def has(self, found: Strings) -> float:
        return sum(self.weight.get(string, 0.0) * share for string, share in found.items())

    def examples(self, found: Counter, scale: float) -> str:
        """The commonest book words behind the strings found (string -> share of the form, times scale), merged by how they look in the wheel's alphabet."""
        shown = Counter()
        for string, share in found.items():
            for word, times in self.behind[string].items():
                shown[render(word, self.hook)] += times * share * scale
        return ", ".join(f"`{word}` {times:.0f}" for word, times in shown.most_common(EXAMPLES) if times >= 1)


def strings(written: str, hook: bool) -> Strings:
    """The sign strings of a written word (every combination of its unit readings; an a-family unit is one character, see code), weights summing to 1."""
    units = canon.unit_readings(written, rs_hook=hook)
    combos = list(itertools.islice(itertools.product(*units), MOST))
    out = Counter()
    for combo in combos:
        out["".join(code(symbol) for unit in combo for symbol in unit)] += 1 / len(combos)
    return out


def code(symbol: str) -> str:
    """A symbol as one character: an a-family unit (aiin, ar ...) gets a character of its own above A_FAMILY_BASE."""
    if len(symbol) == 1:
        return symbol
    if symbol not in CODES:
        CODES[symbol] = chr(A_FAMILY_BASE + len(CODES))
        NAMES[CODES[symbol]] = symbol
    return CODES[symbol]


def render(written: str, hook: bool) -> str:
    """A written word in the wheel's alphabet, alternatives in braces (sh as {e[s|r|d]e}, the notation of remotefox/cteni before 8 Nov 2026)."""
    nine = set(r for x in canon.SH_LETTERS for r in canon.bench_with(x))
    out = []
    for slot in canon.unit_readings(written, rs_hook=hook):
        if len(slot) == 1:
            out.append(show("".join(slot[0])))
        elif set(slot) == nine:
            out.append("{e[s|r|d]e}")
        else:
            out.append("{" + "|".join(show("".join(r)) for r in slot) + "}")
    return "".join(out)


def show(text: str) -> str:
    return "".join(NAMES.get(ch) or seam_table.show(ch) for ch in text)


def item_strings(ring: str, item: str, hook: bool, q1: bool) -> Strings:
    found = strings(item, hook)
    if q1 and ring == "prstenec3" and item == "vo":
        found = Counter({"vo": 0.5, "v" + chr(canon.PRIVATE_USE + 169): 0.5})
    return found


def marked(ring: str, item: str) -> bool:
    return len(canon.GLYPHS.findall(item)) == 1 or (ring, item) in reading.RED


class Query:
    """One place of one form: the book words that differ from the form only at position p of its glyph string."""

    def __init__(self, book: Book, found: Strings, places: dict[str, list[int]]) -> None:
        self.subst: Counter = Counter()
        self.nothing = 0.0
        self.example: dict[str, Counter] = defaultdict(Counter)
        self.weight = 0.0
        for string, share in found.items():
            for p in places.get(string, []):
                self.weight += share
                x = string[p]
                for y in book.alphabet:
                    if y == x:
                        continue
                    other = string[:p] + y + string[p + 1 :]
                    times = book.weight.get(other, 0.0)
                    if times:
                        self.subst[y] += times * share
                        self.example[y][other] += share
                gone = string[:p] + string[p + 1 :]
                if len(gone) >= 2 and book.weight.get(gone, 0.0):
                    self.nothing += book.weight[gone] * share
                    self.example[""][gone] += share
        if self.weight:
            self.subst = Counter({y: w / self.weight for y, w in self.subst.items()})
            self.nothing /= self.weight

    def top(self) -> str | None:
        return self.subst.most_common(1)[0][0] if self.subst and self.subst.most_common(1)[0][1] >= 0.5 else None

    def winner(self) -> str | None:
        """The commonest outcome with "nothing" ("") as one more candidate, None when the book writes nothing alike."""
        candidates = Counter(self.subst)
        candidates[""] = self.nothing
        best, weight = candidates.most_common(1)[0]
        return best if weight >= 0.5 else None

    def told(self, book: Book) -> str:
        kept = [(y, w) for y, w in self.subst.most_common(SHOWN_Y) if w >= 0.5]
        return "; ".join(f"`{show(y)}` {w:.0f}×" + paren(book.examples(self.example[y], 1 / self.weight)) for y, w in kept) or "-"

    def told_nothing(self, book: Book) -> str:
        return f"{self.nothing:.0f}×" + paren(book.examples(self.example[""], 1 / self.weight)) if self.nothing >= 0.5 else "-"


def paren(text: str) -> str:
    return f" ({text})" if text else ""


def runs(ring: str, items: list[tuple[str, float, float]]) -> list[list[int]]:
    """Runs of marks as lists of item places (the ring a circle)."""
    flags = [marked(ring, item[0]) for item in items]
    begin = flags.index(False)
    order = [(begin + k) % len(items) for k in range(len(items))]
    out, run = [], []
    for place in order:
        if flags[place]:
            run.append(place)
        elif run:
            out.append(run)
            run = []
    if run:
        out.append(run)
    return out


def contexts(ring: str, items: list, place: int, run: list[int] | None) -> list[tuple[str, list[int]]]:
    out = []
    if len(canon.GLYPHS.findall(items[place][0])) >= 2:
        out.append(("položka", [place]))
    if run and 2 <= len(run) <= LONG_RUN:
        out.append(("skupina", list(run)))
    elif run and len(run) > LONG_RUN:
        k = run.index(place)
        if k > 0:
            out.append(("značka před +", run[k - 1 : k + 1]))
        if k + 1 < len(run):
            out.append(("+ značka za", run[k : k + 2]))
    after, before = (place + 1) % len(items), (place - 1) % len(items)
    if (run is None or run[-1] == place) and not marked(ring, items[after][0]):
        out.append(("+ slovo za", [place, after]))
    if (run is None or run[0] == place) and not marked(ring, items[before][0]):
        out.append(("slovo před +", [before, place]))
    return out


def joined_strings(ring: str, items: list, places: list[int], target: int, hook: bool, wanted) -> tuple[Strings, dict[str, list[int]]]:
    """The glyph strings of the items at places joined, and for each string the positions inside the target item that wanted() accepts."""
    found, positions = Counter(), {}
    parts = [item_strings(ring, items[p][0], hook, True) for p in places]
    for combo in itertools.product(*(part.items() for part in parts)):
        string = "".join(s for s, _ in combo)
        share = math.prod(w for _, w in combo)
        offset = sum(len(s) for s, _ in combo[: places.index(target)])
        inner = combo[places.index(target)][0]
        found[string] += share
        positions[string] = [offset + k for k, g in enumerate(inner) if wanted(inner, k)]
    return found, positions


def where(ring: str, item: tuple[str, float, float]) -> str:
    return f"{ring[-1]}, {czech(item[1], 1)}°"


def inversion(rings: dict, book: Book, hook: bool) -> list[str]:
    row = [g for item in rings["prstenec2"] for g in max(strings(item[0], hook).items(), key=lambda kv: kv[1])[0]]
    row_pairs = {frozenset((row[k], row[(k + 1) % len(row)])) for k in range(len(row))}
    mark_pairs = set()
    for ring in RINGS_Q1:
        items = rings[ring]
        for run in runs(ring, items):
            glyphs = "".join(max(item_strings(ring, items[p][0], hook, True).items(), key=lambda kv: kv[1])[0] for p in run)
            mark_pairs |= {frozenset(glyphs[k : k + 2]) for k in range(len(glyphs) - 1)}
    print("\n=== Q1: inversion of substitutions")
    print(f"  row of seventeen as glyphs: {' '.join(show(g) for g in row[:18])} ...; neighbour pairs {len(row_pairs)}; pairs inside runs of marks {len(mark_pairs)}")
    md = ["## 1. Inverze substitucí: co kolo píše a co kniha píše na tom místě", ""]
    md += ["Pro každé místo na kole, kde stojí tvar, který kniha nepíše: slova knihy (všechny lokusy kromě f57v), která se od tvaru liší přesně v jednom znaku (stejné okolí, jiný znak), a slova, kde na tom místě nestojí nic. „Kolikrát“ = výskyty v knize (čtení se dělí váhou). Tvar značky = značka v okolí na prstenci: položka sama (`vs`, `vo`), skupina značek spojená (`v r` → `vr`), značka + slovo za ní, slovo před + značka.", ""]

    steady = defaultdict(list)
    sign_win = []
    by_sign = defaultdict(list)
    print("\n  -- signs the book does not write (v, x, 169 to 172), in their contexts on the ring")
    md += ["### 1a. Značky `v`, `x`, ‹169› až ‹172›", "", "| tvar na kole | kde (prstenec, úhel) | kontext | kniha píše místo toho (jiný znak) | kniha tam nepíše nic |", "|---|---|---|---|---|"]
    for ring in RINGS_Q1:
        items = rings[ring]
        run_of = {p: run for run in runs(ring, items) for p in run}
        for place, item in enumerate(items):
            found = item_strings(ring, item[0], hook, True)
            if not any(g in SIGNS for s in found for g in s):
                continue
            signs = sorted({g for string in found for g in string if g in SIGNS}, key=show)
            for label, places in contexts(ring, items, place, run_of.get(place)):
                form = " ".join(render(items[p][0], hook) for p in places)
                for x in signs:
                    context, positions = joined_strings(ring, items, places, place, hook, lambda inner, k, x=x: inner[k] == x)
                    query = Query(book, context, positions)
                    if query.top():
                        steady[x].append((query.top(), f"{form} ({label})"))
                    if query.winner() is not None:
                        sign_win.append(query.winner())
                        by_sign[x].append(query.winner())
                    sign = "" if len(signs) == 1 else f" ({show(x)})"
                    print(f"     ring {ring[-1]} {item[1]:6.1f}  {render(item[0], hook):6}{sign} {label:13} [{form}]: other glyph {query.told(book)} | nothing {query.told_nothing(book)}")
                    md.append(f"| `{render(item[0], hook)}`{sign} v `{form}` | {where(ring, item)} | {label} | {query.told(book)} | {query.told_nothing(book)} |")
    md.append("")

    print("\n  -- steadiness of the signs: the top other glyph in each context (with >= 0.5 tokens)")
    md += ["**Stálost u značek** (nejčastější jiný znak v každém kontextu, kde kniha něco píše):", ""]
    for x in sorted(steady, key=show):
        tops = Counter(y for y, _ in steady[x])
        y, n = tops.most_common(1)[0]
        nb = sum(frozenset((x, t)) in row_pairs for t, _ in steady[x])
        mp = sum(frozenset((x, t)) in mark_pairs for t, _ in steady[x])
        line = f"`{show(x)}`: {len(steady[x])} kontextů, nejčastěji `{show(y)}` {n}× ({', '.join(f'`{show(t)}` {c}' for t, c in tops.most_common())}); soused v řadě {nb}×, dvojice značek {mp}×"
        print(f"     {show(x)}: {len(steady[x])} contexts, modal {show(y)} {n}; all {dict((show(t), c) for t, c in tops.items())}; row neighbour {nb}, mark partner {mp}")
        md.append(f"- {line}")
    md.append("")

    mark_win = []
    for ring in RINGS_Q1:
        items = rings[ring]
        run_of = {p: run for run in runs(ring, items) for p in run}
        for place, item in enumerate(items):
            found = item_strings(ring, item[0], hook, True)
            if not marked(ring, item[0]) or any(g in SIGNS for s in found for g in s):
                continue
            for label, places in contexts(ring, items, place, run_of.get(place)):
                for x in sorted({g for string in found for g in string}):
                    context, positions = joined_strings(ring, items, places, place, hook, lambda inner, k, x=x: inner[k] == x)
                    query = Query(book, context, positions)
                    if query.winner() is not None:
                        mark_win.append(query.winner())
    nic_sign, nic_mark = sign_win.count(""), mark_win.count("")
    odds, p_nic = fisher_exact(((nic_sign, len(sign_win) - nic_sign), (nic_mark, len(mark_win) - nic_mark)))
    print(f"\n  -- 'nothing' as the commonest outcome: signs (v, x, 169 to 172) {nic_sign} of {len(sign_win)} contexts; ordinary marks of the wheel in the same contexts {nic_mark} of {len(mark_win)}; Fisher p = {p_nic:.3f}")
    print(f"     signs' outcomes {dict(Counter(show(y) or 'nic' for y in sign_win))}; ordinary marks' {dict(Counter(show(y) or 'nic' for y in mark_win).most_common(8))}")
    per_sign = "; ".join(f"`{show(x)}` {ys.count('')} z {len(ys)}" for x, ys in sorted(by_sign.items(), key=lambda kv: show(kv[0])))
    print(f"     'nothing' by sign: {per_sign}")
    md += [f"„Nic“ po značkách: {per_sign} (`x` kniha píše, jen zřídka: {book.has(Counter({'x': 1.0})):.0f}× samo, ve slovech víc).", ""]
    md += [f"**„Nic“ jako nejčastější výsledek:** u značek `v`, `x`, ‹169› až ‹172› kniha na jejich místě nejčastěji nepíše nic v {nic_sign} kontextech z {len(sign_win)} ({pct(nic_sign, len(sign_win))}); u obyčejných značek kola (těch, které kniha píše) ve stejných kontextech v {nic_mark} z {len(mark_win)} ({pct(nic_mark, len(mark_win))}); Fisher p = {czech(p_nic, 3)}. Výsledky u značek: " + ", ".join(f"`{show(y) or 'nic'}` {c}" for y, c in Counter(sign_win).most_common()) + "; u obyčejných značek: " + ", ".join(f"`{show(y) or 'nic'}` {c}" for y, c in Counter(mark_win).most_common(8)) + ".", ""]

    print("\n  -- words of rings 1, 3, 4 the book does not write; every glyph")
    words_md = ["### 1b. Slova kola, která kniha nepíše (každý znak), a `d`/`r` před vysokým znakem", "", "| tvar na kole | kde | u skupiny značek | znak (místo) | kniha píše místo toho (jiný znak) | nic |", "|---|---|---|---|---|---|"]
    book_tops, wheel_tops = [], []
    book_win, wheel_win = [], []
    for ring in RINGS_Q1:
        items = rings[ring]
        for place, item in enumerate(items):
            if marked(ring, item[0]):
                continue
            found = item_strings(ring, item[0], hook, True)
            first = max(found.items(), key=lambda kv: kv[1])[0]
            if len(first) < 2:
                continue
            written = book.has(found)
            at_marks = marked(ring, items[(place + 1) % len(items)][0]) or marked(ring, items[place - 1][0])
            dr = [k for k in range(len(first) - 1) if first[k] in "dr" and first[k + 1] in GALLOWS]
            if written >= 0.5 and not dr:
                for k in range(len(first)):
                    query = Query(book, Counter({first: 1.0}), {first: [k]})
                    if query.top():
                        book_tops.append((first[k], query.top()))
                    if query.winner() is not None:
                        book_win.append((first[k], query.winner()))
                continue
            for k in range(len(first)):
                if written >= 0.5 and k not in dr:
                    continue
                query = Query(book, Counter({first: 1.0}), {first: [k]})
                if query.top() and written < 0.5:
                    wheel_tops.append((first[k], query.top()))
                if query.winner() is not None and written < 0.5:
                    wheel_win.append((first[k], query.winner()))
                tag = " (d/r před vysokým)" if k in dr else ""
                print(f"     ring {ring[-1]} {item[1]:6.1f}  {render(item[0], hook):10} in book {written:5.0f}  glyph {k + 1} {show(first[k])}{tag}: other {query.told(book)} | nothing {query.told_nothing(book)}")
                if query.subst or query.nothing >= 0.5 or k in dr:
                    shown = show(first[:k]) + "[" + show(first[k]) + "]" + show(first[k + 1 :])
                    note = f"`{render(item[0], hook)}`" + ("" if written < 0.5 else f" (kniha ho píše {written:.0f}×)")
                    words_md.append(f"| {note} | {where(ring, item)} | {'ano' if at_marks else 'ne'} | `{shown}`{tag} | {query.told(book)} | {query.told_nothing(book)} |")
    words_md.append("")
    md += words_md

    def summary(tops: list[tuple[str, str]], name: str) -> list[str]:
        by_x = defaultdict(list)
        for x, y in tops:
            by_x[x].append(y)
        multi = {x: ys for x, ys in by_x.items() if len(ys) >= 2}
        modal = sum(Counter(ys).most_common(1)[0][1] for ys in multi.values())
        count = sum(len(ys) for ys in multi.values())
        nb = sum(frozenset((x, y)) in row_pairs for x, y in tops)
        mp = sum(frozenset((x, y)) in mark_pairs for x, y in tops)
        print(f"     {name}: {len(tops)} places with a replacement; steadiness (glyphs with >= 2 places) {modal} of {count} take their glyph's modal replacement; row neighbour {nb} of {len(tops)} ({nb / max(len(tops), 1):.0%}), mark partner {mp} ({mp / max(len(tops), 1):.0%})")
        print("        " + "  ".join(f"{show(x)}>{','.join(show(y) for y in ys)}" for x, ys in sorted(by_x.items())))
        counts[name] = (modal, count, nb, mp, len(tops))
        return [f"- {name}: {len(tops)} míst se záměnou; stálost {modal} z {count} (znaky s aspoň dvěma místy berou nejčastější záměnu svého znaku); soused v řadě {nb} z {len(tops)} ({pct(nb, len(tops))}), dvojice značek {mp} ({pct(mp, len(tops))}). " + "; ".join(f"`{show(x)}` → " + ", ".join(f"`{show(y)}`" for y in ys) for x, ys in sorted(by_x.items(), key=lambda kv: show(kv[0])))]

    print("\n  -- steadiness and the row: words the book does not write against the null (ordinary glyphs of the wheel words the book writes)")
    md += ["**Stálost a řada: slova, která kniha nepíše, proti nule (obyčejné znaky slov kola, která kniha píše):**", ""]
    counts: dict[str, tuple] = {}
    md += summary(wheel_tops, "slova, která kniha nepíše")
    md += summary(book_tops, "nula: slova kola, která kniha píše")
    (m1, c1, n1, p1, t1), (m0, c0, n0, p0, t0) = counts.values()
    tests = {"stálost": ((m1, c1 - m1), (m0, c0 - m0)), "soused v řadě": ((n1, t1 - n1), (n0, t0 - n0)), "dvojice značek": ((p1, t1 - p1), (p0, t0 - p0))}
    told = []
    for name, table in tests.items():
        odds, p = fisher_exact(table)
        told.append(f"{name} p = {czech(p, 3)}")
        print(f"     Fisher, words the book does not write against the null, {name}: {table}, p = {p:.3f}")
    md += [f"- Fisherův test (slova, která kniha nepíše, proti nule, oboustranně): " + "; ".join(told), ""]

    def steadiness(wins: list[tuple[str, str]]) -> tuple[int, int, int, int]:
        by_x = defaultdict(list)
        for x, y in wins:
            by_x[x].append(y)
        multi = [ys for ys in by_x.values() if len(ys) >= 2]
        return sum(Counter(ys).most_common(1)[0][1] for ys in multi), sum(len(ys) for ys in multi), sum(y == "" for _, y in wins), len(wins)
    m1, c1, z1, t1 = steadiness(wheel_win)
    m0, c0, z0, t0 = steadiness(book_win)
    p_steady = fisher_exact(((m1, c1 - m1), (m0, c0 - m0)))[1]
    p_nothing = fisher_exact(((z1, t1 - z1), (z0, t0 - z0)))[1]
    print(f"     with 'nothing' as a replacement: words the book does not write steadiness {m1} of {c1}, 'nothing' wins {z1} of {t1}; null {m0} of {c0}, 'nothing' {z0} of {t0}; Fisher steadiness p = {p_steady:.3f}, 'nothing' p = {p_nothing:.3f}")
    md += [f"- **S „nic“ jako jednou z náhrad:** slova, která kniha nepíše: stálost {m1} z {c1}, „nic“ vyhrává {z1} z {t1} ({pct(z1, t1)}); nula: stálost {m0} z {c0}, „nic“ {z0} z {t0} ({pct(z0, t0)}); Fisher stálost p = {czech(p_steady, 3)}, „nic“ p = {czech(p_nothing, 3)}.", ""]
    return md


def pct(a: float, b: float) -> str:
    return f"{100 * a / b:.0f} %" if b else "-"


def czech(value: float, places: int) -> str:
    return f"{value:.{places}f}".replace(".", ",")




class SeamTable:
    """The seam table of I145 (first unit of the next word), cells classed."""

    def __init__(self, text: seam_table.Text) -> None:
        table = text.table("first", DEALS_TABLE, random.Random(SEED))
        self.table = table
        rows, cols = table.observed.sum(axis=1), table.observed.sum(axis=0)
        self.expected = np.outer(rows, cols) / table.observed.sum()
        self.row_sum = rows
        self.r = {v: i for i, v in enumerate(table.rows)}
        self.c = {v: i for i, v in enumerate(table.columns)}
        self.strong = {(table.rows[r], table.columns[c]) for r in range(len(table.rows)) for c in range(len(table.columns)) if self.kind_at(r, c) == "seam"}

    def kind_at(self, r: int, c: int) -> str:
        t = self.table
        lift, z, n, e = t.lift[r, c], t.z[r, c], t.observed[r, c], self.expected[r, c]
        if lift >= STRONG_LIFT and n >= STRONG_MIN and self.row_sum[r] >= seam_table.FLOOR and z >= STRONG_Z:
            return "seam"
        if e >= MIN_EXPECTED and n < 1:
            return "never"
        if e >= MIN_EXPECTED and lift <= AVOID_LIFT and z <= -STRONG_Z:
            return "avoided"
        if e >= MIN_EXPECTED:
            return "ordinary"
        return "unknown"

    def kind(self, pair: tuple[str, str]) -> str:
        if pair[0] not in self.r or pair[1] not in self.c:
            return "unknown"
        return self.kind_at(self.r[pair[0]], self.c[pair[1]])

    def cell(self, pair: tuple[str, str]) -> str:
        if pair[0] not in self.r or pair[1] not in self.c:
            return "-"
        r, c = self.r[pair[0]], self.c[pair[1]]
        t = self.table
        return f"{t.lift[r, c]:.2f}× (z {t.z[r, c]:.1f}, {t.observed[r, c]:.0f} of exp. {self.expected[r, c]:.0f})"


def places(rings: dict[str, list[str]], reader: seam_table.Reader) -> list[dict]:
    """Every neighbouring pair of items on rings 1 and 3, both directions, with the weighted (end, start) pairs it carries."""
    out = []
    for ring in RINGS_Q2:
        items = rings[ring]
        for i, end_item in enumerate(items):
            start_item = items[(i + 1) % len(items)]
            for direction, (a, b) in (("cw", (end_item, start_item)), ("ccw", (start_item, end_item))):
                pairs = Counter()
                for end, we in reader.features(a)["last"].items():
                    for start, ws in reader.features(b)["first"].items():
                        pairs[end, start] += we * ws
                kind = ("mark" if marked(ring, a) else "word") + ">" + ("mark" if marked(ring, b) else "word")
                out.append({"ring": ring, "place": i, "dir": direction, "kind": kind, "a": a, "b": b, "pairs": pairs})
    return out


def cover(rings: dict[str, list[str]], reader: seam_table.Reader, seams: SeamTable, starts: dict) -> dict:
    found = places(rings, reader)
    carried = Counter()
    carried_cw = Counter()
    weight = Counter()
    for place in found:
        for pair, w in place["pairs"].items():
            carried[pair] += w
            if place["dir"] == "cw":
                carried_cw[pair] += w
            weight[seams.kind(pair)] += w
    known = sum(w for k, w in weight.items() if k != "unknown")
    by_kind = defaultdict(Counter)
    for place in found:
        if place["dir"] == "cw":
            for pair, w in place["pairs"].items():
                by_kind[place["kind"]][seams.kind(pair)] += w
    shares = {}
    for kind in KINDS:
        c = by_kind[kind]
        total = sum(v for k, v in c.items() if k != "unknown")
        shares[kind] = c["seam"] / total if total else 0.0
    fits = judged = 0
    for ring in RINGS_Q2:
        for marks, before, after in seam_table.groups(ring, rings[ring]):
            score, _ = seam_table.fit(starts, reader, marks[-1], after)
            if score is not None:
                judged += 1
                fits += score >= 0.5
    return {
        "seams": sum(1 for p in seams.strong if carried[p] >= 0.5),
        "seams_cw": sum(1 for p in seams.strong if carried_cw[p] >= 0.5),
        "share": weight["seam"] / known if known else 0.0,
        "bad": sum(1 for p, w in carried.items() if w >= 0.5 and seams.kind(p) in ("avoided", "never")),
        "fits": fits,
        "judged": judged,
        "rate": fits / judged if judged else 0.0,
        **shares,
        "places": found,
        "carried": carried,
    }


def dealt(rings: dict[str, list[str]], how: str, rng: random.Random) -> dict[str, list[str]]:
    out = {}
    for ring in RINGS_Q2:
        items = list(rings[ring])
        if how == "N1":
            rng.shuffle(items)
        else:
            marks = [k for k, item in enumerate(items) if marked(ring, item)]
            words = [k for k, item in enumerate(items) if not marked(ring, item)]
            moved = [words] if how == "N3" else [words, marks]
            for slots in moved:
                values = [items[k] for k in slots]
                rng.shuffle(values)
                for k, v in zip(slots, values):
                    items[k] = v
        out[ring] = items
    return out


def planted(rings: dict[str, list[str]], reader: seam_table.Reader, starts: dict) -> dict[str, list[str]]:
    """For every run of marks, the word after it swapped for a word of the same ring that fits there (greedy, each word placed once)."""
    out = {}
    for ring in RINGS_Q2:
        items = list(rings[ring])
        used = set()
        flags = [marked(ring, item) for item in items]
        for k in range(len(items)):
            after = (k + 1) % len(items)
            if not flags[k] or flags[after]:
                continue
            score, _ = seam_table.fit(starts, reader, items[k], items[after])
            if score is not None and score >= 0.5:
                used.add(after)
                continue
            for j in range(len(items)):
                if flags[j] or j in used or j == after:
                    continue
                new = seam_table.fit(starts, reader, items[k], items[j])[0]
                if new is not None and new >= 0.5:
                    items[after], items[j] = items[j], items[after]
                    used.add(after)
                    break
        out[ring] = items
    return out


def seam_cover(rings_full: dict, hook: bool) -> list[str]:
    rings = {ring: [item[0] for item in rings_full[ring]] for ring in RINGS_Q2}
    angle = {(ring, k): item[1] for ring in RINGS_Q2 for k, item in enumerate(rings_full[ring])}
    reader = seam_table.Reader(Alphabet(rs_hook=hook, sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split"))
    text = seam_table.Text(seam_table.corpus_lines(corpus.paragraphs(metrics.LAYERS["bucket"], hands="123")), reader)
    seams = SeamTable(text)
    starts = text.starts()
    real = cover(rings, reader, seams, starts)
    print(f"\n=== Q2: the wheel as a seam table (paragraphs, bucket, hands 1 to 3, {text.pairs:.0f} pairs)")
    print(f"  seams of the table (lift >= {STRONG_LIFT}, z >= {STRONG_Z}, >= {STRONG_MIN:.0f} observed, row >= {seam_table.FLOOR}): {len(seams.strong)}")
    md = ["## 2. Kolo jako tabulka švu (prstence 1 a 3, obě strany, oba směry)", ""]
    md += [f"Tabulka švu = I145 (`seam_table_canon.Text`, poslední jednotka slova → první jednotka slova za ním v řádku, odstavce rukou 1 až 3, {text.pairs:.0f} dvojic, z proti slovům rozdaným v řádku znovu, {DEALS_TABLE} rozdání). Šev tabulky = políčko s liftem ≥ {czech(STRONG_LIFT, 1)}, z ≥ {czech(STRONG_Z, 0)}, ≥ {STRONG_MIN:.0f} výskyty a řádkem ≥ {seam_table.FLOOR} dvojic: **{len(seams.strong)} švů**. Text se dvojici vyhýbá: lift ≤ {czech(AVOID_LIFT, 1)} a z ≤ −{czech(STRONG_Z, 0)}; nepíše ji: 0 výskytů při čekaných ≥ {MIN_EXPECTED:.0f}. Místa na kole: každé dvě sousední položky prstence (značka > značka ve skupině, poslední značka > slovo, slovo > první značka, slovo > slovo), po směru (konec položky, začátek další) i proti směru. Dvojici kolo nese, když na ní stojí váha čtení ≥ 0,5.", ""]

    by_pair = defaultdict(list)
    for place in real["places"]:
        for pair, w in place["pairs"].items():
            if w >= 0.1:
                by_pair[pair].append((place, w))

    def at(pair) -> str:
        shown = []
        for place, w in by_pair.get(pair, []):
            arrow = "→" if place["dir"] == "cw" else "←"
            a, b = (place["a"], place["b"]) if place["dir"] == "cw" else (place["b"], place["a"])
            share = "" if w > 0.99 else f" ({czech(w, 2)})"
            shown.append(f"{place['ring'][-1]}: `{render(a, hook)}` {arrow} `{render(b, hook)}` {czech(angle[place['ring'], place['place']], 0)}°{share}")
        return "; ".join(shown) or "není"

    print("\n  -- every seam of the table and where the wheel carries it (-> with the clock, <- against: a <- b is b's end before a's start)")
    md += ["### 2a. Švy tabulky a kde je kolo nese", "", "`a → b`: konec `a`, začátek `b` po směru hodin; `a ← b`: proti směru (konec `b`, začátek `a`). Číslo v závorce je váha čtení, když dvojici nese jen některé čtení položky.", "", "| šev (konec → začátek) | v textu | kolo nese | kde na kole |", "|---|---|---|---|"]
    for pair in sorted(seams.strong, key=lambda p: -seams.table.lift[seams.r[p[0]], seams.c[p[1]]]):
        w = real["carried"][pair]
        print(f"     -{show(pair[0]):6} > {show(pair[1]):6} {seams.cell(pair):42} wheel {w:5.2f}  {at(pair)}")
        md.append(f"| `-{show(pair[0])}` → `{show(pair[1])}` | {seams.cell(pair).replace('of exp.', 'z čekaných').replace('.', ',')} | {'ano' if w >= 0.5 else 'jen čtením ' + czech(w, 2) if w > 0 else 'ne'} | {at(pair) if w > 0 else '–'} |")
    md.append("")

    bad = sorted((p for p, w in real["carried"].items() if w >= 0.5 and seams.kind(p) in ("avoided", "never")), key=lambda p: (seams.kind(p), show(p[0])))
    print("\n  -- pairs the wheel carries though the text avoids or never writes them")
    md += ["### 2b. Dvojice, které kolo nese, ačkoli je text nepíše nebo se jim vyhýbá", "", "| dvojice | v textu | třída | kde na kole |", "|---|---|---|---|"]
    for pair in bad:
        print(f"     -{show(pair[0]):6} > {show(pair[1]):6} {seams.kind(pair):8} {seams.cell(pair)}  {at(pair)}")
        md.append(f"| `-{show(pair[0])}` → `{show(pair[1])}` | {seams.cell(pair).replace('of exp.', 'z čekaných').replace('.', ',')} | {'nepíše' if seams.kind(pair) == 'never' else 'vyhýbá se'} | {at(pair)} |")
    md.append("")
    kinds = Counter()
    for p, w in real["carried"].items():
        if w >= 0.5:
            kinds[seams.kind(p)] += 1
    print(f"  pairs the wheel carries (weight >= 0.5): {sum(kinds.values())}; by class {dict(kinds)}")

    by_kind = defaultdict(Counter)
    for place in real["places"]:
        for pair, w in place["pairs"].items():
            by_kind[place["dir"], place["kind"]][seams.kind(pair)] += w
    print("  weight of the wheel's places by kind of place and class of the pair in the table")
    md += ["**Místa kola podle druhu a třídy dvojice v tabulce** (váha čtení; podíl švů ze známých):", ""]
    for key in sorted(by_kind):
        c = by_kind[key]
        known = sum(v for k, v in c.items() if k != "unknown")
        print(f"     {key[0]:3} {key[1]:10}: " + ", ".join(f"{k} {v:.1f}" for k, v in sorted(c.items())) + f"; seam share {c['seam'] / known if known else 0:.2f}")
        md.append(f"- {'po směru' if key[0] == 'cw' else 'proti směru'}, {key[1].replace('mark', 'značka').replace('word', 'slovo')}: " + ", ".join(f"{ {'seam': 'šev', 'ordinary': 'běžná', 'avoided': 'vyhýbá se', 'never': 'nepíše', 'unknown': 'neznámá'}[k]} {czech(v, 1)}" for k, v in sorted(c.items())) + f"; podíl švů {czech(c['seam'] / known if known else 0, 2)}")
    md.append("")

    print("\n  -- the real wheel against the wheel dealt anew (N1 all items, N2 marks/words among their places, N3 words only)")
    rng = random.Random(SEED)
    stats = ("seams", "seams_cw", "share", *KINDS, "bad", "fits", "judged", "rate")
    names = {"seams": "švů tabulky nese (oba směry)", "seams_cw": "švů tabulky nese (po směru)", "share": "podíl švů mezi dvojicemi míst", **{kind: f"podíl švů po směru, {kind.replace('mark', 'značka').replace('word', 'slovo')}" for kind in KINDS}, "bad": "dvojic, které text nepíše / se jim vyhýbá", "fits": "I90: skupin sedí", "judged": "I90: skupin posouzeno", "rate": "I90: podíl sedících"}
    md += ["### 2c. Skutečné kolo proti kolu rozdanému znovu (nula, kterou I90 neměl)", "", f"N1 = všechny položky prstence rozdané znovu mezi všechna místa (skupiny se skládají znovu); N2 = značky mezi místa značek, slova mezi místa slov; N3 = jen slova mezi místa slov (značky stojí). {DEALS_ASKED} losů (zadání) a {DEALS_FINE} losů; „≥ kolo“ = podíl losů se stejnou nebo vyšší hodnotou (u řádku s dvojicemi, které text nepíše, „≤ kolo“).", ""]
    header = "| míra | kolo | " + " | ".join(f"{n} {DEALS_ASKED} losů: průměr (rozsah), ≥ kolo | {n} {DEALS_FINE} losů: ≥ kolo" for n in ("N1", "N2", "N3")) + " |"
    md += [header, "|---|---|" + "---|---|" * 3]
    nulls = {}
    for how in ("N1", "N2", "N3"):
        nulls[how] = [cover(dealt(rings, how, rng), reader, seams, starts) for _ in range(DEALS_FINE)]
    for stat in stats:
        cells = []
        line = f"     {stat:9} real {real[stat]:7.3f}"
        for how in ("N1", "N2", "N3"):
            values = np.array([n[stat] for n in nulls[how]], dtype=float)
            first = values[:DEALS_ASKED]
            if stat == "bad":
                tail20, tail = float(np.mean(first <= real[stat])), float(np.mean(values <= real[stat]))
            else:
                tail20, tail = float(np.mean(first >= real[stat])), float(np.mean(values >= real[stat]))
            line += f" | {how} 20: mean {first.mean():6.3f} ({first.min():.3f} to {first.max():.3f}) tail {tail20:.2f}; {DEALS_FINE}: mean {values.mean():6.3f} tail {tail:.3f}"
            cells.append(f"{num(first.mean(), stat)} ({num(first.min(), stat)} až {num(first.max(), stat)}), {czech(tail20, 2)} | {czech(tail, 3)}")
        print(line)
        md.append(f"| {names[stat]} | {num(real[stat], stat)} | " + " | ".join(cells) + " |")
    md.append("")

    plant = cover(planted(rings, reader, starts), reader, seams, starts)
    n3 = np.array([n["fits"] for n in nulls["N3"]], dtype=float)
    n3_rate = np.array([n["rate"] for n in nulls["N3"]], dtype=float)
    print(f"  control (planted: each run's word after it swapped for a fitting word of the ring): I90 fits {plant['fits']} of {plant['judged']} (rate {plant['rate']:.2f}); N3 rate >= planted in {np.mean(n3_rate >= plant['rate']):.3f}")
    print(f"  real wheel I90: {real['fits']} of {real['judged']} (rate {real['rate']:.2f}); N3 fits >= real in {np.mean(n3 >= real['fits']):.3f}, rate >= real in {np.mean(n3_rate >= real['rate']):.3f}")
    md += [f"**Kontrola (zasazené kolo: za každou skupinu značek slovo téhož prstence, které tam podle tabulky sedí):** I90 sedí {plant['fits']} z {plant['judged']} (podíl {czech(plant['rate'], 2)}); N3 dá stejný nebo vyšší podíl v {czech(float(np.mean(n3_rate >= plant['rate'])), 3)} losů.", ""]
    md += [f"**I90 na skutečném kole:** {real['fits']} z {real['judged']} (podíl {czech(real['rate'], 2)}); N3 dá stejně nebo víc sedících skupin v {czech(float(np.mean(n3 >= real['fits'])), 3)} losů, stejný nebo vyšší podíl v {czech(float(np.mean(n3_rate >= real['rate'])), 3)}; průměr N3 {czech(float(n3.mean()), 1)} sedících, podíl {czech(float(n3_rate.mean()), 2)}.", ""]

    print(f"\n  -- pairs of marks with the clock (mark > mark inside a run) as seams at lift >= {STRONG_LIFT} and >= {STRICT_LIFT}")
    md += [f"**Dvojice značek po směru jako švy, při liftu ≥ {czech(STRONG_LIFT, 1)} a ≥ {czech(STRICT_LIFT, 1)}** (míst značka > značka po směru; z ≥ {czech(STRONG_Z, 0)}, ≥ {STRONG_MIN:.0f} výskytů):", ""]
    for place in real["places"]:
        if place["dir"] != "cw" or place["kind"] != "mark>mark":
            continue
        told = "; ".join(f"`-{show(pair[0])}` → `{show(pair[1])}` {seams.cell(pair).replace('of exp.', 'z čekaných').replace('.', ',')} [{seams.kind(pair)}]" + ("" if w > 0.99 else f" (váha {czech(w, 2)})") for pair, w in place["pairs"].most_common())
        print(f"     ring {place['ring'][-1]} {angle[place['ring'], place['place']]:6.1f}  {render(place['a'], hook)} {render(place['b'], hook)}: " + "; ".join(f"-{show(pair[0])}>{show(pair[1])} {seams.cell(pair)} {seams.kind(pair)} w {w:.2f}" for pair, w in place["pairs"].most_common()))
        md.append(f"- {place['ring'][-1]}, {czech(angle[place['ring'], place['place']], 0)}°: `{render(place['a'], hook)}` `{render(place['b'], hook)}` — {told}")
    md.append("")
    for lift_min in (STRONG_LIFT, STRICT_LIFT):
        share, hit, total = mark_seams(rings, reader, seams, lift_min)
        rng2 = random.Random(SEED + 2)
        nulls2 = {how: np.array([mark_seams(dealt(rings, how, rng2), reader, seams, lift_min)[0] for _ in range(DEALS_FINE)]) for how in ("N1", "N2")}
        tails = {how: float(np.mean(v >= share)) for how, v in nulls2.items()}
        print(f"     lift >= {lift_min}: {hit:.1f} of {total:.1f} (share {share:.2f}); N1 mean {nulls2['N1'].mean():.2f} tail {tails['N1']:.3f}; N2 mean {nulls2['N2'].mean():.2f} tail {tails['N2']:.3f}")
        md.append(f"- lift ≥ {czech(lift_min, 1)}: {czech(hit, 1)} z {czech(total, 1)} (podíl {czech(share, 2)}); N1 průměr {czech(float(nulls2['N1'].mean()), 2)}, ≥ kolo v {czech(tails['N1'], 3)}; N2 průměr {czech(float(nulls2['N2'].mean()), 2)}, ≥ kolo v {czech(tails['N2'], 3)} ({DEALS_FINE} losů)")
    md += ["", "Citlivost na čtení `saiin`: kolo čtu jako RemoteFox (`saiin` jedno slovo, 8. 10.); ZL tam má nejistou mezeru `s,aiin`, a s ní by kolo neslo navíc nejsilnější šev tabulky `-s` → `aiin` (7,5×) po směru jako značka > slovo, tedy 11 švů z 34 místo 10.", ""]

    text1 = seam_table.Text(seam_table.corpus_lines(corpus.paragraphs(metrics.LAYERS["bucket"], hands="1")), reader)
    starts1 = text1.starts()
    fits1 = judged1 = 0
    for ring in RINGS_Q2:
        for marks, before, after in seam_table.groups(ring, rings[ring]):
            score, _ = seam_table.fit(starts1, reader, marks[-1], after)
            if score is not None:
                judged1 += 1
                fits1 += score >= 0.5
    null1 = []
    rng1 = random.Random(SEED + 1)
    for _ in range(DEALS_FINE):
        shuffled = dealt(rings, "N3", rng1)
        f = j = 0
        for ring in RINGS_Q2:
            for marks, before, after in seam_table.groups(ring, shuffled[ring]):
                score, _ = seam_table.fit(starts1, reader, marks[-1], after)
                if score is not None:
                    j += 1
                    f += score >= 0.5
        null1.append(f / j if j else 0.0)
    null1 = np.array(null1)
    print(f"  hand 1: I90 {fits1} of {judged1} (rate {fits1 / judged1:.2f}); N3 rate mean {null1.mean():.2f}, >= real in {np.mean(null1 >= fits1 / judged1):.3f}")
    md += [f"**Ruka 1 (napsala kolo):** I90 {fits1} z {judged1}; N3 průměrný podíl {czech(float(null1.mean()), 2)}, stejný nebo vyšší v {czech(float(np.mean(null1 >= fits1 / judged1)), 3)} losů.", ""]
    return md


def mark_seams(rings: dict[str, list[str]], reader: seam_table.Reader, seams: SeamTable, lift_min: float) -> tuple[float, float, float]:
    """The weight of the pairs of marks with the clock that are seams of the table at lift >= lift_min, of the weight of those the table knows."""
    hit = total = 0.0
    for place in places(rings, reader):
        if place["dir"] != "cw" or place["kind"] != "mark>mark":
            continue
        for pair, w in place["pairs"].items():
            kind = seams.kind(pair)
            if kind == "unknown":
                continue
            total += w
            if kind == "seam" and seams.table.lift[seams.r[pair[0]], seams.c[pair[1]]] >= lift_min:
                hit += w
    return (hit / total if total else 0.0), hit, total


def num(value: float, stat: str) -> str:
    return czech(value, 2) if stat in ("share", "rate", *KINDS) else czech(value, 1) if not float(value).is_integer() else f"{value:.0f}"


if __name__ == "__main__":
    main()
