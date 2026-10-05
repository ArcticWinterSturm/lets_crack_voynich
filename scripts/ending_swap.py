"""
Do similar endings swap between the sides of the sheet fashion by a small key, by a fashion of pieces, or by the line end? (RemoteFox, 5 Oct 2026)

After the glued words are cut apart, the matching of group_keys.py pairs two to five similar endings (al, am, ar,
ol, or, aiin) with one another between the pages on the two sides of the sheet fashion (recheck_exclusions.py,
data/recheck/group_keys_*.txt). Three readings:

key        On some sheets two similar endings are renamed. The renamed ending then takes over the company of the
           other: its place in the line, the words before and after it, the stems it stands on.
fashion    Sheets differ in how often a piece or a word is written (bare al, okal, qokal). Every ending keeps its
           own company and only the counts move.
line end   Words in am stand mostly at the end of a line and words in ol and or avoid it (line_end_m.py), so a
           sheet with more line ends per word has more am, and the swap is a by-product of the length of the
           lines. That am there is a rewritten al or ar is not established and nothing here leans on it.

Parts (any of them as arguments, default all):

pieces    What the cut makes of the endings: how many are a whole word (bare), a beginning with the ending (dal),
          or an ending of a longer word, how many stand last in the line or before a break by a drawing; and the
          cosine of the profiles over cores of two different endings next to the cosine of an ending with itself
          between two random halves of the lines. By sheet: the counts of KEY_PAIR, bare and last in the line.
old       The matching of group_keys.py on the fashion sides again, on the four corpora, on all words, without
          the last word of every line and on the last words alone. Nulls: lines dealt anew to the two sides (the
          old null), and whole pages dealt to the two sides. Planted fashion of pieces: lines dealt among the
          pages so that every page keeps how many of its lines hold each kind of the moved endings (bare,
          attached), nothing renamed. Planted small key: lines dealt freely among the pages, then KEY_PAIR
          swapped on every page of the second side.
company   The measure that tells the two apart. For a pair of endings X, Y and two sets of lines, every word in
          X or Y is asked whose company it keeps in the other set: log2 P(company | other ending) minus
          log2 P(company | own ending), the probabilities from the other set (ALPHA added to every count), mean
          over the words, in bits a word. Below zero: every ending keeps its own company. Above zero: it has
          taken over the other's. Swapping the two endings in one of the sets turns the sign exactly. Company:
          place (first, inside, before a break by a drawing, last in the line), last glyph of the word before,
          first glyph of the word after, and the stem (beginning + core; the STEMS commonest, the rest
          together). "outside" is the first three together: the company that does not come from the word.
          Sets: the two fashion sides (pages cut at the median of the main axis of their shares of endings, as
          group_keys.fashion_side), and every sheet against the other sheets of the hand.
          Planted fashion: as in "old", the kinds are bare and attached X and Y; DEALS deals; the print says
          how many of the words of the pair a deal puts on another page. The distance of the manuscript from
          them is told in deviations and as the share of pages that would have to be swapped to make it ("as
          if swapped"). A difference between the sides in the company of one ending alone (am less bound to
          the line end on one side) also moves the manuscript above the planted fashion; the stems of the
          words say which of the two it is.
          Planted key: on top of a planted fashion X and Y are swapped on a share of the pages of the second
          side (SHARES, at least one page; KEY_DEALS deals each); seen = at least 3 deviations above the
          planted fashions in SEEN of the deals. One sheet swapped whole is the planted fashion of the sheet
          with the sign turned.
          bound: the largest share of the text of the subset on which X and Y could be swapped whatever the
          unit of the key, if the true X never stood last in a line and the true Y always did; from the share
          of last words among X and among Y alone.
lineend   Does am follow the line ends? By sheet and by page: the share of am among al + ar + am against the
          share of last words among all words, and against what the place alone gives (the rate of am among the
          family at the end of a line and inside it, taken from the whole hand, times how many words of the
          family the unit has at each place). Dispersion: chi-square of the counts of am over the units divided
          by the number of units less one; 1 is what drawing lots gives. Also the same inside the lines alone.
          The same for al + ar + am among them and ol + or: words in ol and or avoid the end of the line and
          words in al, ar, am gather there (line_end_m.py), so the length of the lines could move the two
          groups against each other between sheets.
          For the fashion sides and for the sheets with LEAST_INSIDE words in am inside lines: how many lines
          end in am and which words in am (and in ain) stand elsewhere.
          Last, the families of line_end_shift.py (stem + r, l, m; its text and lines) split by the last glyph
          of the stem: does the family of a stem keep its weight at the end of the line?

Text: paragraph lines of at least three words, hands 1, 2 and 3; the four corpora of metrics.STACKS (as written,
clean, cut carefully, cut loosely). Merged: t>k, f>p, sh>ch, cth>ckh, cfh>cph, as group_keys.py; ii is NOT merged
with i, so ain and aiin stay apart. A bare ol or or is read by word_parts as the beginning o with the ending l or
r, so the endings ol and or here are those of longer words only.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_swap.py [pieces] [old] [company] [lineend] > ending_swap_run.txt
"""

from __future__ import annotations

import numpy
import corpus
import random
import argparse
import functools
import group_keys
import statistics
import line_end_shift
from typing import Iterator
from label_pages import read
from word_parts import parts
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

STACKS = {
    "written": ("unreadable",),
    "clean": ("noise", "letters"),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
}
SUBSETS = (
    ("hand 1", "1", ""),
    ("hand 1, herbal", "1", "H"),
    ("hand 1, pharma", "1", "P"),
    ("hand 2", "2", ""),
    ("hand 2, baths", "2", "B"),
    ("hand 2, herbal", "2", "H"),
    ("hand 3", "3", ""),
    ("hand 3, no drawings", "3", "S"),
)
ENDINGS = ("al", "am", "ar", "ol", "or", "aiin", "ain", "l", "r")
PAIRS = (("al", "am"), ("ar", "am"), ("al", "ar"), ("ol", "or"), ("aiin", "al"), ("aiin", "am"), ("aiin", "ain"), ("ain", "am"))
FAMILY = ("al", "ar", "am")
AVOIDING = ("ol", "or")
KEY_PAIR = ("al", "am")
POSITIONS = ("all words", "without the last word", "last words only")
OUTSIDE = ("place", "before", "after")
COMPANY = (*OUTSIDE, "stem")
SHARES = (0.05, 0.1, 0.2, 0.3, 0.5, 1.0)
LEAST_LINE = 3
LEAST_SUBSET = 1500
LEAST_PAIR = 20
LEAST_UNIT = 20
LEAST_FAMILY = 15
STEMS = 30
CAP = 2
ALPHA = 0.5
DEALS = 200
KEY_DEALS = 40
OLD_DEALS = 40
HALVES = 20
SEEN = 0.9
SHOWN = 8
LEAST_INSIDE = 10
BREAK = "/"
STEM_KINDS = ("all", "in a", "in o", "other")

Word = tuple[str, ...]
Parts = tuple[str, str, str]


def main() -> None:
    known = {"pieces": pieces, "old": old, "company": company, "lineend": lineend}
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("parts", nargs="*", help=f"which parts to run, of {' '.join(known)} (default all)")
    for name in parser.parse_args().parts or list(known):
        print(f"\n\n{name.upper()}", flush=True)
        known[name]()


def pieces() -> None:
    print("what the endings are: per 1000 words; bare = the whole word; begun = a beginning and the ending (dal); last = last word of the line; drawing = before a break by a drawing")
    for stack in STACKS:
        for name, lines in subsets(stack):
            if "," in name:
                continue

            words = sum(len(line.words) for line in lines)
            print(f"\n  {stack}, {name}: {len(lines)} lines, {words} words, {words / len(lines):.2f} words a line")
            for ending in ENDINGS:
                found = [(line, k) for line in lines for k, word in enumerate(line.words) if word[2] == ending]
                if not found:
                    continue

                n = len(found)
                bare = sum(line.words[k][:2] == ("-", "-") for line, k in found)
                begun = sum(line.words[k][1] == "-" and line.words[k][0] != "-" for line, k in found)
                last = sum(k == len(line.words) - 1 for line, k in found)
                drawing = sum(line.breaks[k] for line, k in found)
                print(f"    {ending:<5}{n:>5} {1000 * n / words:>6.1f}   bare {bare / n:>4.0%}   begun {begun / n:>4.0%}   in a longer word {(n - bare - begun) / n:>4.0%}   last {last / n:>4.0%}   drawing {drawing / n:>4.0%}")
            told_likeness(lines)
            told_sheets(lines)


def told_sheets(lines: list[Line]) -> None:
    sheets: dict[str, list[Line]] = defaultdict(list)
    for line in lines:
        sheets[line.sheet].append(line)
    print(f"    by sheet: pages, words, and for {' and '.join(KEY_PAIR)} all / bare / last in the line")
    for sheet, mine in sorted(sheets.items()):
        cells = []
        for ending in KEY_PAIR:
            found = [(line, k) for line in mine for k, word in enumerate(line.words) if word[2] == ending]
            bare = sum(line.words[k][:2] == ("-", "-") for line, k in found)
            last = sum(k == len(line.words) - 1 for line, k in found)
            cells.append(f"{ending} {len(found):>3} / {bare:>3} / {last:>3}")
        print(f"      {sheet:<4}{' '.join(sorted({line.page for line in mine})):<44}{sum(len(line.words) for line in mine):>6}   " + "   ".join(cells), flush=True)


def told_likeness(lines: list[Line]) -> None:
    """
    How alike the profiles over cores of two endings are, next to an ending with itself in two random halves.
    """
    rng = random.Random(11)
    words = [line.words for line in lines]
    apart, own = defaultdict(list), defaultdict(list)
    for _ in range(HALVES):
        rng.shuffle(words)
        cosine, symbols = profile_cosines(words[: len(words) // 2], words[len(words) // 2 :])
        for a, b in PAIRS:
            if a in symbols and b in symbols:
                i, j = symbols.index(a), symbols.index(b)
                apart[a, b].append((cosine[i, j] + cosine[j, i]) / 2)
                own[a, b].append((cosine[i, i] + cosine[j, j]) / 2)
    print("    profiles over cores, two random halves of the lines: cosine of the two endings with themselves / with each other")
    print("      " + "   ".join(f"{a}-{b} {statistics.fmean(own[a, b]):.3f} / {statistics.fmean(apart[a, b]):.3f}" for a, b in PAIRS if apart[a, b]), flush=True)


def profile_cosines(first: list[list[Parts]], second: list[list[Parts]]) -> tuple[numpy.ndarray, list[str]]:
    """
    The cosines group_keys.matching works with: endings of the two sets by their profile over the commonest cores.
    """
    seen = [Counter((w[2], w[1]) for line in lines for w in line) for lines in (first, second)]
    totals = [Counter(w[2] for line in lines for w in line) for lines in (first, second)]
    symbols = sorted(s for s in totals[0] if totals[0][s] >= group_keys.LEAST_SYMBOL and totals[1][s] >= group_keys.LEAST_SYMBOL)
    cores = [c for c, _ in Counter(w[1] for lines in (first, second) for line in lines for w in line).most_common(group_keys.PROFILE)]
    profiles = []
    for pairs in seen:
        table = numpy.array([[pairs[s, c] for c in cores] for s in symbols], dtype=float)
        profiles.append(table / numpy.maximum(numpy.linalg.norm(table, axis=1, keepdims=True), 1e-9))
    return profiles[0] @ profiles[1].T, symbols


def old() -> None:
    print("the matching of group_keys.py between the pages on the two sides of the fashion (endings by their profile over cores)")
    print(f"  null lines = lines of both sides dealt anew; null pages = whole pages dealt to the sides; {OLD_DEALS} deals each")
    for stack in STACKS:
        for name, lines in subsets(stack):
            side = fashion_sides(lines)
            print(f"\n  {stack}, {name}: " + "; ".join(told_side(lines, side, s) for s in (0, 1)))
            rng = random.Random(3)
            for position in POSITIONS:
                told_matching(lines, side, position, rng)


def told_side(lines: list[Line], side: dict[str, int], which: int) -> str:
    mine = [line for line in lines if side.get(line.page) == which]
    words = sum(len(line.words) for line in mine)
    sheets = Counter(line.sheet for line in mine)
    return f"side {which} {len({line.page for line in mine})} pages, {words} words, {words / max(len(mine), 1):.2f} a line, sheets {' '.join(sorted(sheets))}"


def told_matching(lines: list[Line], side: dict[str, int], position: str, rng: random.Random) -> None:
    sets = [[at_position(line.words, position) for line in lines if side.get(line.page) == s] for s in (0, 1)]
    gain, moved, shown = group_keys.matching(sets[0], sets[1], 2)
    both = sets[0] + sets[1]
    dealt_lines = []
    for _ in range(OLD_DEALS):
        rng.shuffle(both)
        dealt_lines.append(group_keys.matching(both[: len(sets[0])], both[len(sets[0]) :], 2)[0])
    print(f"    {position:<22} moved {len(moved)}, gain {gain:.3f}; null lines {told_null(gain, dealt_lines)}" + (f"; moved: {'; '.join(shown)}" if moved else ""), flush=True)
    if position != POSITIONS[0]:
        return

    names = sorted(side)
    dealt_pages = []
    for _ in range(OLD_DEALS):
        mixed = dict(zip(names, rng.sample([side[p] for p in names], len(names))))
        dealt_pages.append(group_keys.matching(*sides_of(lines, mixed), 2)[0])
    print(f"    {'':<22} null pages {told_null(gain, dealt_pages)}")
    for ending in moved:
        told_pieces_by_side(lines, side, ending)

    kinds = [(ending, bare) for ending in (moved or KEY_PAIR) for bare in (True, False)]
    strata = strata_of(lines, kinds)
    deal = numpy.random.default_rng(3)
    pages = numpy.array([line.page for line in lines])
    held = numpy.array([sum(word[2] in (moved or KEY_PAIR) for word in line.words) for line in lines])
    fashion, moved_too, elsewhere = [], Counter(), 0
    for _ in range(OLD_DEALS):
        placed = dealt(pages, strata, deal)
        elsewhere += int((held * (placed != pages)).sum())
        gained, shifted, _ = group_keys.matching(*sides_of(lines, side, placed), 2)
        fashion.append(gained)
        moved_too[" ".join(shifted) or "none"] += 1
    print(f"    {'':<22} planted fashion of pieces ({' '.join(moved or KEY_PAIR)}; nothing renamed; {elsewhere / (OLD_DEALS * held.sum()):.0%} of their words dealt to another page): gain {statistics.fmean(fashion):.3f} ± {statistics.stdev(fashion):.3f}, highest {max(fashion):.3f}; the manuscript z {(gain - statistics.fmean(fashion)) / max(statistics.stdev(fashion), 0.002):+.1f}; moved: " + ", ".join(f"{k} {n}x" for k, n in moved_too.most_common(4)))

    key, moved_key = [], Counter()
    free = numpy.zeros(len(lines), dtype=int)
    for _ in range(OLD_DEALS):
        placed = dealt(pages, free, deal)
        first, second = sides_of(lines, side, placed)
        gained, shifted, _ = group_keys.matching(first, [[swapped(w, KEY_PAIR) for w in line] for line in second], 2)
        key.append(gained)
        moved_key[" ".join(shifted) or "none"] += 1
    print(f"    {'':<22} planted small key ({KEY_PAIR[0]} and {KEY_PAIR[1]} swapped on side 1, no fashion): gain {statistics.fmean(key):.3f} ± {statistics.stdev(key):.3f}; moved: " + ", ".join(f"{k} {n}x" for k, n in moved_key.most_common(4)), flush=True)


def at_position(words: list[Parts], position: str) -> list[Parts]:
    if position == "without the last word":
        return words[:-1]
    if position == "last words only":
        return words[-1:]
    return words


def told_null(value: float, null: list[float]) -> str:
    spread = max(statistics.stdev(null), 0.002)
    return f"{statistics.fmean(null):.3f} ± {spread:.3f}, z {(value - statistics.fmean(null)) / spread:+.1f}"


def sides_of(lines: list[Line], side: dict[str, int], placed: numpy.ndarray | None = None) -> tuple[list[list[Parts]], list[list[Parts]]]:
    """
    The words of the lines on the two sides; with `placed` every line stands on the page it was dealt to.
    """
    sets: tuple[list[list[Parts]], list[list[Parts]]] = ([], [])
    for k, line in enumerate(lines):
        where = side.get(line.page if placed is None else placed[k])
        if where is not None:
            sets[where].append(line.words)
    return sets


def told_pieces_by_side(lines: list[Line], side: dict[str, int], ending: str) -> None:
    cells = []
    for which in (0, 1):
        mine = [line for line in lines if side.get(line.page) == which]
        words = sum(len(line.words) for line in mine)
        found = [(line, k) for line in mine for k, word in enumerate(line.words) if word[2] == ending]
        bare = sum(line.words[k][:2] == ("-", "-") for line, k in found)
        last = sum(k == len(line.words) - 1 for line, k in found)
        cells.append(f"side {which}: bare {1000 * bare / words:.1f}, in a word {1000 * (len(found) - bare) / words:.1f} per 1000, last in the line {last / max(len(found), 1):.0%}")
    print(f"    {'':<22}   {ending:<5}" + "   ".join(cells))


def swapped(word: Parts, pair: tuple[str, str]) -> Parts:
    if word[2] == pair[0]:
        return word[0], word[1], pair[1]
    if word[2] == pair[1]:
        return word[0], word[1], pair[0]
    return word


def company() -> None:
    print("whose company an ending keeps in the other set: bits a word, below zero its own, above zero the other ending's")
    print(f"  planted fashion {DEALS} deals; planted key {KEY_DEALS} deals for every share of pages; seen = z at least 3 in {SEEN:.0%} of the deals")
    for stack in STACKS:
        for name, lines in subsets(stack):
            side = fashion_sides(lines)
            print(f"\n  {stack}, {name}")
            for pair in PAIRS:
                told_company(lines, side, pair)


def told_company(lines: list[Line], side: dict[str, int], pair: tuple[str, str]) -> None:
    tokens = pair_tokens(lines, pair)
    pages = numpy.array([line.page for line in lines])
    sheets = {line.page: line.sheet for line in lines}
    names = sorted(set(sheets.values()))
    counts = numpy.bincount(tokens.label, minlength=2)
    head = f"    {pair[0]}/{pair[1]:<5}{counts[0]:>5}/{counts[1]:<5}"
    group = numpy.array([side.get(p, -1) for p in pages[tokens.line]])
    if min(numpy.bincount(2 * group[group >= 0] + tokens.label[group >= 0], minlength=4)) < LEAST_PAIR:
        print(f"{head}too few on one of the sides")
        return

    real = takeover(tokens, tokens.label, group)
    unit = numpy.array([names.index(sheets[p]) for p in pages[tokens.line]])
    real_units = takeover_of_units(tokens, tokens.label, unit, len(names))

    rng = numpy.random.default_rng(5)
    strata = strata_of(lines, [(ending, bare) for ending in pair for bare in (True, False)])
    fashion, fashion_units, keys, elsewhere = [], [], defaultdict(list), 0.0
    second = sorted(p for p, s in side.items() if s == 1)
    for deal in range(DEALS):
        placed = dealt(pages, strata, rng)[tokens.line]
        elsewhere += float((placed != pages[tokens.line]).mean())
        group = numpy.array([side.get(p, -1) for p in placed])
        fashion.append(outside(takeover(tokens, tokens.label, group)))
        unit = numpy.array([names.index(sheets[p]) for p in placed])
        fashion_units.append(takeover_of_units(tokens, tokens.label, unit, len(names)))
        if deal >= KEY_DEALS:
            continue

        for share in SHARES:
            chosen = set(rng.choice(second, size=max(1, round(share * len(second))), replace=False).tolist())
            label = numpy.where(numpy.isin(placed, list(chosen)), 1 - tokens.label, tokens.label)
            keys[share].append(outside(takeover(tokens, label, group)))

    mean, spread = statistics.fmean(fashion), statistics.stdev(fashion)
    seen = [share for share in SHARES if sum((v - mean) / spread >= 3 for v in keys[share]) >= SEEN * KEY_DEALS]
    print(
        f"{head}sides: "
        + " ".join(f"{name} {real[name]:+.2f}" for name in COMPANY)
        + f" | outside {outside(real):+.2f}; planted fashion ({elsewhere / DEALS:.0%} of the words on another page) {mean:+.2f} ± {spread:.2f}, z {(outside(real) - mean) / spread:+.1f}, as if swapped {(outside(real) - mean) / (-2 * mean):+.1%} ± {spread / (2 * abs(mean)):.1%}"
        + f" | key: {' '.join(f'{share:.0%} z{(statistics.fmean(keys[share]) - mean) / spread:+.0f}' for share in SHARES)}; seen from {f'{seen[0]:.0%}' if seen else 'never'}"
        + f" | bound {told_bound(tokens)}"
    )
    told_units(names, real_units, numpy.array(fashion_units))


def told_units(names: list[str], real: numpy.ndarray, fashion: numpy.ndarray) -> None:
    """
    Every sheet against the other sheets: its distance from its own planted fashions, and how far above them
    the same sheet would stand with the two endings swapped (the planted fashion with the sign turned).
    """
    rows = []
    for k, name in enumerate(names):
        null = fashion[:, k]
        null = null[~numpy.isnan(null)]
        if numpy.isnan(real[k]) or len(null) < DEALS // 2:
            continue

        spread = max(float(null.std(ddof=1)), 1e-9)
        rows.append((name, real[k], (real[k] - null.mean()) / spread, -2 * null.mean() / spread))
    if not rows:
        print(f"{'':<21}sheets: none with {LEAST_UNIT} words of the pair")
        return

    highest = max(rows, key=lambda row: row[2])
    above = [f"{name} ({value:+.2f}, z {z:+.1f})" for name, value, z, _ in rows if z >= 3]
    takes_over = [f"{name} ({value:+.2f})" for name, value, _, _ in rows if value > 0]
    planted = sorted(row[3] for row in rows)
    print(f"{'':<21}sheets: {len(rows)} tested, highest z {highest[2]:+.1f} ({highest[0]}), z of 3 and more: {', '.join(above) or 'none'}; above zero: {', '.join(takes_over) or 'none'}; one sheet swapped: z lowest {planted[0]:+.1f}, median {planted[len(planted) // 2]:+.1f}", flush=True)


def told_bound(tokens: PairTokens) -> str:
    """
    The largest share of the text on which the pair can be swapped, from the share of last words alone: the
    ending that stands last less often is taken as never last when true, the other as always last.
    """
    last = tokens.features["place"] == 2
    rare, often = sorted((0, 1), key=lambda e: last[tokens.label == e].mean())
    seen_often = int((tokens.label == often).sum())
    inside = int((~last[tokens.label == often]).sum())
    total = len(tokens.label)
    low, high = 0.0, 0.5
    for _ in range(40):
        q = (low + high) / 2
        true_rare = (total - seen_often - q * total) / (1 - 2 * q)
        if q * true_rare > inside:
            high = q
        else:
            low = q
    return f"{low:.1%}"


def pair_tokens(lines: list[Line], pair: tuple[str, str]) -> PairTokens:
    """
    The words in one of the two endings with their company as codes; -1 where the company has no value (no
    word before the first word, none after the last).
    """
    found = [(n, k) for n, line in enumerate(lines) for k, word in enumerate(line.words) if word[2] in pair]
    stems = Counter(lines[n].words[k][0] + "." + lines[n].words[k][1] for n, k in found)
    kept = {stem: code for code, (stem, _) in enumerate(stems.most_common(STEMS))}
    glyphs: dict[str, int] = {}
    place, before, after, stem = [], [], [], []
    for n, k in found:
        line = lines[n]
        place.append(0 if k == 0 else 2 if k == len(line.words) - 1 else 3 if line.breaks[k] else 1)
        before.append(glyphs.setdefault(line.glyphs[k - 1][-1], len(glyphs)) if k else -1)
        after.append(glyphs.setdefault(line.glyphs[k + 1][0], len(glyphs)) if k < len(line.words) - 1 else -1)
        stem.append(kept.get(line.words[k][0] + "." + line.words[k][1], len(kept)))
    features = {"place": numpy.array(place), "before": numpy.array(before), "after": numpy.array(after), "stem": numpy.array(stem)}
    sizes = {"place": 4, "before": len(glyphs), "after": len(glyphs), "stem": len(kept) + 1}
    return PairTokens(numpy.array([n for n, _ in found]), numpy.array([pair.index(lines[n].words[k][2]) for n, k in found]), features, sizes)


def takeover(tokens: PairTokens, label: numpy.ndarray, group: numpy.ndarray) -> dict[str, float]:
    """
    For two groups of words (0 and 1; -1 is left out): the mean over the words of log2 P(company | other
    ending) - log2 P(company | own ending), the probabilities taken from the other group; one value a company.
    """
    out = {}
    words = int((group >= 0).sum())
    for name, codes in tokens.features.items():
        kept = (group >= 0) & (codes >= 0)
        table = numpy.zeros((2, 2, tokens.sizes[name]))
        numpy.add.at(table, (group[kept], label[kept], codes[kept]), 1)
        logs = numpy.log2((table + ALPHA) / (table.sum(axis=2, keepdims=True) + ALPHA * tokens.sizes[name]))
        out[name] = float(sum((table[g] * (logs[1 - g][::-1] - logs[1 - g])).sum() for g in (0, 1))) / words
    return out


def outside(values: dict[str, float]) -> float:
    return sum(values[name] for name in OUTSIDE)


def takeover_of_units(tokens: PairTokens, label: numpy.ndarray, unit: numpy.ndarray, units: int) -> numpy.ndarray:
    """
    The same for every unit against all the other units together, company outside the word only; nan for a
    unit with fewer than LEAST_UNIT words of the pair.
    """
    bits = numpy.zeros(units)
    for name in OUTSIDE:
        codes = tokens.features[name]
        kept = codes >= 0
        table = numpy.zeros((units, 2, tokens.sizes[name]))
        numpy.add.at(table, (unit[kept], label[kept], codes[kept]), 1)
        rest = table.sum(axis=0) - table
        logs = numpy.log2((rest + ALPHA) / (rest.sum(axis=2, keepdims=True) + ALPHA * tokens.sizes[name]))
        bits += (table * (logs[:, ::-1] - logs)).sum(axis=(1, 2))
    words = numpy.bincount(unit, minlength=units)
    return numpy.where(words >= LEAST_UNIT, bits / numpy.maximum(words, 1), numpy.nan)


def strata_of(lines: list[Line], kinds: list[tuple[str, bool]]) -> numpy.ndarray:
    """
    A code for every line by how many words of every kind (ending, bare or not) it holds, at most CAP of each.
    """
    codes: dict[tuple[int, ...], int] = {}
    out = []
    for line in lines:
        held = Counter((word[2], word[:2] == ("-", "-")) for word in line.words)
        out.append(codes.setdefault(tuple(min(held[kind], CAP) for kind in kinds), len(codes)))
    return numpy.array(out)


def dealt(pages: numpy.ndarray, strata: numpy.ndarray, rng: numpy.random.Generator) -> numpy.ndarray:
    """
    The page of every line after the lines of every stratum were dealt anew among the places of that stratum.
    """
    out = pages.copy()
    for stratum in numpy.unique(strata):
        where = numpy.flatnonzero(strata == stratum)
        out[where] = pages[rng.permutation(where)]
    return out


def lineend() -> None:
    print("does am follow the line ends? units with at least " + f"{LEAST_FAMILY} words in {', '.join(FAMILY)}")
    print("  r = correlation over the units weighted by the words of the family; dispersion 1 = drawing lots")
    for stack in STACKS:
        for name, lines in subsets(stack):
            if "," in name:
                continue

            print(f"\n  {stack}, {name}")
            told_places(lines)
            for unit, label in ((lambda line: line.sheet, "sheets"), (lambda line: line.page, "pages")):
                told_line_ends(lines, unit, label, ("am",), FAMILY)
            for unit, label in ((lambda line: line.sheet, "sheets"), (lambda line: line.page, "pages")):
                told_line_ends(lines, unit, label, FAMILY, FAMILY + AVOIDING)
            told_sides_by_place(lines)
    told_families_by_stem()


def told_places(lines: list[Line]) -> None:
    seen = Counter()
    for line in lines:
        for k, word in enumerate(line.words):
            place = "last" if k == len(line.words) - 1 else "before a drawing" if line.breaks[k] else "inside"
            seen[place, "words"] += 1
            if word[2] in FAMILY:
                seen[place, "family"] += 1
                seen[place, "am"] += word[2] == "am"
    print("    am among the family by place: " + "   ".join(f"{place} {seen[place, 'am']}/{seen[place, 'family']} = {seen[place, 'am'] / max(seen[place, 'family'], 1):.1%} (family {1000 * seen[place, 'family'] / max(seen[place, 'words'], 1):.0f} per 1000)" for place in ("last", "before a drawing", "inside")))


def told_line_ends(lines: list[Line], unit_of, label: str, changed: tuple[str, ...], family: tuple[str, ...]) -> None:
    """
    Does the share of the changed endings among the family follow the share of last words over the units?
    """
    counts: dict[str, Counter] = defaultdict(Counter)
    for line in lines:
        seen = counts[unit_of(line)]
        seen["words"] += len(line.words)
        seen["lines"] += 1
        for k, word in enumerate(line.words):
            if word[2] in family:
                place = "last" if k == len(line.words) - 1 else "inside"
                seen[f"family {place}"] += 1
                seen[f"changed {place}"] += word[2] in changed
    units = [seen for seen in counts.values() if seen["family last"] + seen["family inside"] >= LEAST_FAMILY]
    whole = Counter()
    for seen in units:
        whole.update(seen)
    rate = {place: whole[f"changed {place}"] / max(whole[f"family {place}"], 1) for place in ("last", "inside")}
    family = numpy.array([seen["family last"] + seen["family inside"] for seen in units], dtype=float)
    am = numpy.array([seen["changed last"] + seen["changed inside"] for seen in units], dtype=float)
    ends = numpy.array([seen["lines"] / seen["words"] for seen in units])
    by_place = numpy.array([seen["family last"] * rate["last"] + seen["family inside"] * rate["inside"] for seen in units])
    flat = family * am.sum() / family.sum()
    inside_family = numpy.array([seen["family inside"] for seen in units], dtype=float)
    inside_am = numpy.array([seen["changed inside"] for seen in units], dtype=float)
    last_family = numpy.array([seen["family last"] for seen in units], dtype=float)
    last_am = numpy.array([seen["changed last"] for seen in units], dtype=float)
    print(
        f"    {label:<7}{len(units):>3}: share of {'+'.join(changed)} {am.sum() / family.sum():.3f}, lowest {min(am / family):.3f}, highest {max(am / family):.3f}; share of last words {min(ends):.3f} to {max(ends):.3f}"
        + f" | r with the share of last words {weighted_r(am / family, ends, family):+.2f}, with what the place gives {weighted_r(am / family, by_place / family, family):+.2f}"
        + f" | dispersion: all sheets alike {dispersion(am, flat, family):.2f}, by place {dispersion(am, by_place, family):.2f}; inside the lines only {dispersion(inside_am, inside_family * rate['inside'], inside_family):.2f}, last words only {dispersion(last_am, last_family * rate['last'], last_family):.2f}",
        flush=True,
    )


def told_families_by_stem() -> None:
    """
    The families of line_end_shift.py (a stem with its forms in r, l and m) again, split by the last glyph of
    the stem; its text, its lines and its floor. If m stands for r or l, the family of every stem keeps its
    weight at the end of the line.
    """
    print("\n  families of line_end_shift.py by the last glyph of the stem, per 1000 words: last word of the line / inside")
    for hands in line_end_shift.HANDS:
        lines = line_end_shift.text_lines(hands)
        inside = Counter(word for line in lines for word in line[:-1])
        stems = {word[:-1] for word, n in inside.items() if n >= line_end_shift.FLOOR and word[-1] in ("r", "l") and len(word) > 1}
        print(f"    hands {hands}")
        for kind in STEM_KINDS:
            mine = [stem for stem in stems if kind in ("all", stem_kind(stem))]
            changed = {stem + ("m",): (stem + ("r",), stem + ("l",)) for stem in mine}
            seen = line_end_shift.counted(lines, changed, {word for forms in changed.values() for word in forms})
            print(f"      stems {kind:<6}{len(mine):>3} families   " + "   ".join(f"{label} {seen[name]['last']:.0f} / {seen[name]['inside']:.0f}" for label, name in (("in m", "changed per 1000 words"), ("in r or l", "plain per 1000 words"), ("family", "family per 1000 words"))), flush=True)


def stem_kind(stem: Word) -> str:
    return f"in {stem[-1]}" if stem[-1] in ("a", "o") else "other"


def weighted_r(x: numpy.ndarray, y: numpy.ndarray, weight: numpy.ndarray) -> float:
    x = x - numpy.average(x, weights=weight)
    y = y - numpy.average(y, weights=weight)
    return float((weight * x * y).sum() / max(numpy.sqrt((weight * x * x).sum() * (weight * y * y).sum()), 1e-12))


def dispersion(seen: numpy.ndarray, expected: numpy.ndarray, trials: numpy.ndarray) -> float:
    """
    Chi-square of the counts over the units against the expected counts, divided by the number of units less one.
    """
    kept = (trials > 0) & (expected > 0) & (expected < trials)
    share = expected[kept] / trials[kept]
    return float(((seen[kept] - expected[kept]) ** 2 / (expected[kept] * (1 - share))).sum() / max(kept.sum() - 1, 1))


def told_sides_by_place(lines: list[Line]) -> None:
    side = fashion_sides(lines)
    cells = []
    for which in (0, 1):
        mine = [line for line in lines if side.get(line.page) == which]
        words = sum(len(line.words) for line in mine)
        seen = Counter()
        for line in mine:
            for k, word in enumerate(line.words):
                if word[2] in FAMILY:
                    seen[word[2], k == len(line.words) - 1] += 1
        cells.append(f"side {which}: {words / max(len(mine), 1):.2f} words a line; per 1000 words, inside / last: " + ", ".join(f"{e} {1000 * seen[e, False] / words:.1f} / {1000 * seen[e, True] / words:.1f}" for e in FAMILY))
    print("    fashion sides   " + "\n                    ".join(cells), flush=True)
    for which in (0, 1):
        mine = [line for line in lines if side.get(line.page) == which]
        ends = sum(line.words[-1][2] == "am" for line in mine)
        print(f"                    side {which}: {ends} of {len(mine)} lines end in am; am not last: {told_words(mine, 'am')}; ain not last: {told_words(mine, 'ain')}")
    sheets: dict[str, list[Line]] = defaultdict(list)
    for line in lines:
        sheets[line.sheet].append(line)
    for sheet, mine in sorted(sheets.items()):
        inside = sum(word[2] == "am" for line in mine for word in line.words[:-1])
        if inside >= LEAST_INSIDE:
            print(f"                    sheet {sheet}: {sum(line.words[-1][2] == 'am' for line in mine)} lines end in am; am not last: {told_words(mine, 'am')}", flush=True)


def told_words(lines: list[Line], ending: str) -> str:
    """
    The words in the ending that do not stand last in their line: how many, and the commonest with counts.
    """
    seen = Counter("".join(line.glyphs[k]) for line in lines for k, word in enumerate(line.words[:-1]) if word[2] == ending)
    return f"{sum(seen.values())} (" + ", ".join(f"{word} {n}" for word, n in seen.most_common(SHOWN)) + ")"


def subsets(stack: str) -> Iterator[tuple[str, list[Line]]]:
    for name, hand, sections in SUBSETS:
        lines = [line for line in text_lines(stack) if line.hand == hand and (not sections or line.section in sections)]
        if sum(len(line.words) for line in lines) >= LEAST_SUBSET:
            yield name, lines


@functools.lru_cache
def text_lines(stack: str) -> tuple[Line, ...]:
    sheets = {page.name: page.sheet for page in read().values()}
    found: dict[tuple[str, str], Line] = {}
    for token in corpus.tokens():
        if token.kind != "P" or token.hand not in ("1", "2", "3"):
            continue

        line = found.setdefault((token.page, token.locus), Line(token.hand, token.page, sheets[token.page], token.picture, [], [], []))
        words = [tuple(group_keys.MERGE.get(g, g) for g in word) for word in corpus.words_of(token, STACKS[stack])]
        line.glyphs += words
        line.words += [parts(word) for word in words]
        line.breaks += [False] * (len(words) - 1) + [token.after == BREAK] * bool(words)
    return tuple(line for line in found.values() if len(line.words) >= LEAST_LINE)


def fashion_sides(lines: list[Line]) -> dict[str, int]:
    return group_keys.fashion_side([group_keys.TextLine(line.hand, line.page, line.sheet, line.words[0][0], line.words) for line in lines])


@dataclass
class Line:
    hand: str
    page: str
    sheet: str
    section: str
    glyphs: list[Word]
    words: list[Parts]
    breaks: list[bool]


@dataclass
class PairTokens:
    line: numpy.ndarray
    label: numpy.ndarray
    features: dict[str, numpy.ndarray]
    sizes: dict[str, int]


if __name__ == "__main__":
    main()
