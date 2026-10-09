"""
What are the words of the wheel of f57v made of that stand nowhere else, and are they farther from the
pattern of the word than the words the book writes once? (RemoteFox, 9 Oct 2026: "if the whole text is
enciphered, what is the cipher aid enciphered with? maybe the words on it are not enciphered? or enciphered
the same way as the labels?")

Question  If the words of the wheel were written in the open, and the pattern of the word (beginning, core,
          ending) is what the cipher makes, the words the wheel has for itself should be built otherwise than
          the rare words of the book. If they are made the way the book makes its words, they should be
          built like the words the book writes once.
Measures  For a unit (a word after the cut of the form), all learned on the book without f57v:
          fit     one word of the pattern (unglued.fits on the glyphs with the free variants merged);
          rung    A fits; B does not fit but is wholly a chain of words standing alone COMMON times and more
                  (the cut into standing words of corpus.py); C neither, but a chain of at most CHAIN units
                  the book writes KNOWN times and more (a single glyph only when it is one of the pieces
                  the bucket layer glues: d l o r s y); D nothing of that;
          bits    the surprise of a model of neighbouring glyphs (start and end of the unit count as glyphs,
                  ALPHA added to every count), in bits per step; a unit of the book is scored by the model
                  without itself, as a word of the wheel is;
          near    one glyph (changed, added or left out) from a unit the book writes KNOWN times and more.
Null      Units the book writes once, by the kind of their locus (P text of paragraphs, L labels, K circles
          and rays, P1 paragraphs of hand 1, the hand of the wheel), drawn in the number and with the lengths
          in glyphs of the units of the wheel, DRAWS times. A fresh set of such draws must be flagged in
          about one case in twenty (printed as "fresh").
Control   The same draws with a share of the units replaced by units without the build: the glyphs of the
          unit in random order (strong) or two neighbouring glyphs swapped (weak), shares SHARES. Printed:
          how often the draw is flagged at one case in twenty, on the side "farther from the pattern".
          This says what a sample of the size of the wheel can tell apart.
Forms     All six forms of the corpus, each as transcribed and with the free variants merged. In a cut form
          the wheel is its words cut by the same rules as a piece of writing each, and "only here" is a unit
          the cut book does not have.
Context   Glyphs of the row of seventeen in the words of the wheel and in the book; the share of the different
          units of the wheel that stand nowhere else, against stretches of the book of as many units of one
          kind of text (a stretch is looked for in the whole book outside itself).

Prediction (poznamky.txt, written before the first run): 6 of the 24 words that stand only on the wheel fit
the pattern, and that lies inside the range of the words the book writes once; the inscriptions of the centre
are chains of common pieces, the rare words of rings 1 and 3 short odd shapes; a sample of 24 sees a full and
a half admixture of words without build, a quarter only sometimes.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/structure.py > <this folder>/structure_run.txt
"""

from __future__ import annotations

import math
import bisect
import corpus
import random
import unglued
import material
import statistics
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

DRAWS = 4000
PLANTED_DRAWS = 400
SHARES = (0.25, 0.5, 1.0)
STRENGTHS = ("shuffled", "swapped")
FLAGGED = 0.05
KNOWN = 2
CHAIN = 3
ALPHA = 0.1
START, END = "^", "$"
POOLS = {"P": "paragraphs", "L": "labels", "K": "circles and rays", "P1": "paragraphs of hand 1"}
STATISTICS = {"fit": "lower", "fit or chain": "lower", "rung D": "higher", "bits": "higher", "near": "lower"}
SETS = ("all", "rings", "centre")
PLACES = {"1": "rings", "3": "rings", "4": "rings", material.CENTRE: "centre", material.OUTSIDE: "outside"}

Glyphs = tuple[str, ...]


def main() -> None:
    words = material.wheel_words()
    types = list(dict.fromkeys(word.text for word in words))
    place_of = {word.text: word.ring for word in reversed(words)}

    scale = Scale("written", False)
    merged_scale = Scale("written", True)
    table_of_words(types, place_of, scale, merged_scale)
    row_glyphs(types)
    seen = []
    for form in material.FORMS:
        for merged in (False, True):
            seen += compared(types, place_of, Scale(form, merged))
    summary(seen)
    own_words_of_pages(words)


def table_of_words(types: list[str], place_of: dict[str, str], scale: Scale, merged_scale: Scale) -> None:
    print("# 1. The words of the wheel one by one (the book as written, f57v left out)\n")
    print("count: how often the word stands in the book as transcribed / with the free variants merged")
    print("rung: A one word of the pattern; B a chain of words standing alone; C a chain of at most three units of the book; D none of that")
    print("near: units of the book (written twice and more) one glyph away, the commonest three\n")
    for label, wanted in (("only on the wheel", "only here"), ("elsewhere five times at most", "rare"), ("common", "common")):
        chosen = [text for text in types if material.rarity(scale.count(text)) == wanted]
        print(f"## {label}: {len(chosen)}\n")
        print(f"{'word':<12}{'place':<9}{'count':<10}{'rung':<6}{'bits':>5}  {'standing':<16}{'bucket':<14}{'chain of book units':<22}{'merged: rung, chain':<28}near")
        for text in chosen:
            found, other = scale.measured(text), merged_scale.measured(text)
            near = ", ".join(f"{''.join(unit)} {count}" for unit, count in scale.neighbours(scale.glyphs(text))[:3]) or "-"
            chain = " ".join("".join(part) for part in found.parts) if found.parts else "-"
            other_chain = other.rung + " " + (" ".join("".join(part) for part in other.parts) if other.parts else "-")
            print(f"{text:<12}{place_of[text]:<9}{f'{scale.count(text)} / {merged_scale.count(text)}':<10}{found.rung:<6}{found.bits:>5.2f}  {' '.join(material.cut_in('standing', text)):<16}{' '.join(material.cut_in('bucket', text)):<14}{chain:<22}{other_chain:<28}{near}")
        rungs = Counter(scale.measured(text).rung for text in chosen)
        merged_rungs = Counter(merged_scale.measured(text).rung for text in chosen)
        print(f"\nrungs: " + ", ".join(f"{rung} {rungs[rung]}" for rung in "ABCD") + "; merged: " + ", ".join(f"{rung} {merged_rungs[rung]}" for rung in "ABCD"))
        for group in ("rings", "centre", "outside"):
            mine = [text for text in chosen if PLACES[place_of[text]] == group]
            if mine:
                seen = Counter(scale.measured(text).rung for text in mine)
                print(f"  {group}: {len(mine)} words; " + ", ".join(f"{rung} {seen[rung]}" for rung in "ABCD") + f"; mean bits {statistics.fmean(scale.measured(text).bits for text in mine):.2f}; mean length {statistics.fmean(len(scale.glyphs(text)) for text in mine):.1f} glyphs")
        print()


def row_glyphs(types: list[str]) -> None:
    """
    Are the words of the wheel written with the signs of the row of seventeen, or with the script of the text?
    """
    row = set(material.row_of_seventeen()) | {"p"}
    print("# 2. Signs of the row of seventeen in the words\n")
    print(f"the row: {' '.join(material.row_of_seventeen())} (p counts with f; 169v, 170, 171, 172 have no letter)")
    groups = {"words of the wheel, all": types, "only on the wheel": [text for text in types if material.stands_elsewhere(text) == 0], "common on the wheel": [text for text in types if material.stands_elsewhere(text) > material.FEW]}
    for label, texts in groups.items():
        glyphs = [glyph for text in texts for glyph in corpus.glyphs_of(text, False)]
        outside = Counter(glyph for glyph in glyphs if glyph not in row)
        print(f"  {label:<28} {len(texts):>3} words, {len(glyphs):>4} glyphs, of the row {sum(glyph in row for glyph in glyphs) / len(glyphs):.1%}; not of the row: " + " ".join(f"{glyph} {count}" for glyph, count in outside.most_common()))
    for kind, label in (("P", "book, paragraphs"), ("L", "book, labels"), ("K", "book, circles and rays")):
        glyphs = [glyph for unit in material.book_units("written") if unit.kind == kind and unit.noise == "-" for glyph in corpus.glyphs_of(unit.text, False)]
        print(f"  {label:<28} {len(glyphs):>6} glyphs, of the row {sum(glyph in row for glyph in glyphs) / len(glyphs):.1%}")
    strange = [text for text in types if set(corpus.glyphs_of(text, False)) & {"v", "x", "c", "g", "b", "j", "z", "u", "h"}]
    print(f"  words of the wheel with a sign the book does not write (v x c ...): {len(strange)} {strange}")
    print()


def compared(types: list[str], place_of: dict[str, str], scale: Scale) -> list[Seen]:
    """
    The units of the wheel that the form of the book does not have, against the units the book writes once.
    """
    out: list[Seen] = []
    print(f"# 3. Form {scale.form}, free variants {'merged' if scale.merged else 'as they are'}\n")
    units = [(unit, place_of[text]) for text in types for unit in material.cut_in(scale.form, text)]
    seen: dict[str, str] = {}
    for unit, place in units:
        seen.setdefault(unit, place)
    only_here = [(unit, place) for unit, place in seen.items() if scale.count(unit) == 0]
    print(f"units of the wheel {len(units)}, different {len(seen)}; the book does not have {len(only_here)}, has five times at most {sum(0 < scale.count(unit) <= material.FEW for unit in seen)}, more often {sum(scale.count(unit) > material.FEW for unit in seen)}")
    print("  the book does not have: " + " ".join(unit for unit, _ in only_here))

    pools = scale.pools()
    print("  units the book writes once: " + ", ".join(f"{POOLS[name]} {len(pool)}" for name, pool in pools.items()))
    print(f"  {'':<22}" + "".join(f"{name:<14}" for name in STATISTICS) + "mean length")
    for name, pool in pools.items():
        print(f"  {POOLS[name]:<22}" + "".join(f"{statistics.fmean(value(member.plain, statistic) for member in pool):<14.3f}" for statistic in STATISTICS) + f"{statistics.fmean(member.plain.length for member in pool):.2f}")

    for group in SETS:
        chosen = [scale.measured(unit) for unit, place in only_here if group == "all" or PLACES[place] == group]
        if len(chosen) < 4:
            print(f"\n  set {group}: {len(chosen)} units, too few to draw against")
            continue

        print(f"\n  set {group}: {len(chosen)} units of the wheel the book does not have; " + ", ".join(f"{name} {told(chosen, name)}" for name in STATISTICS) + f"; mean length {statistics.fmean(unit.length for unit in chosen):.2f}; rungs " + ", ".join(f"{rung} {sum(unit.rung == rung for unit in chosen)}" for rung in "ABCD"))
        for name, pool in pools.items():
            out += [Seen(scale.form, scale.merged, group, len(chosen), name, *found) for found in against(chosen, POOLS[name], pool, random.Random(f"{scale.form}{scale.merged}{group}{name}"))]
    print()
    return out


def against(chosen: list[Measured], label: str, pool: list[Member], dealer: random.Random) -> list[tuple[str, float, float, float, dict[tuple[str, float], float]]]:
    """
    The set of the wheel against draws of units written once with the same lengths: where the wheel lies,
    how often a fresh draw is flagged, and how often a draw with units without build is flagged. Gives for
    every statistic its name, the value of the wheel, the share of the draws as far from the pattern as
    the wheel or farther, the share of fresh draws flagged and the share of planted draws flagged.
    """
    out = []
    by_length = defaultdict(list)
    for member in pool:
        by_length[member.plain.length].append(member)
    lengths = [nearest(unit.length, by_length) for unit in chosen]
    moved = sum(1 for unit, length in zip(chosen, lengths) if unit.length != length)

    pure = [drawn(by_length, lengths, dealer, 0.0, "shuffled") for _ in range(DRAWS)]
    fresh = [drawn(by_length, lengths, dealer, 0.0, "shuffled") for _ in range(DRAWS // 2)]
    planted = {(strength, share): [drawn(by_length, lengths, dealer, share, strength) for _ in range(PLANTED_DRAWS)] for strength in STRENGTHS for share in SHARES}
    print(f"    against {label} ({len(pool)} units{f', {moved} lengths not in the pool, nearest taken' if moved else ''})")
    for name, side in STATISTICS.items():
        null = sorted(total(draw, name) for draw in pure)
        wheel = total(chosen, name)
        low, high = bisect.bisect_right(null, wheel) / len(null), (len(null) - bisect.bisect_left(null, wheel)) / len(null)
        false = sum(flagged(total(draw, name), null, side) for draw in fresh) / len(fresh)
        power = {key: sum(flagged(total(draw, name), null, side) for draw in draws) / len(draws) for key, draws in planted.items()}
        cells = [f"{strength} {share:.0%}: {found:.0%}" for (strength, share), found in power.items()]
        print(f"      {name:<13} wheel {wheel:>6.3f}; draws {null[len(null) // 40]:.3f} / {statistics.median(null):.3f} / {null[-len(null) // 40]:.3f} (2.5 %, median, 97.5 %); draws as low or lower {low:.1%}, as high or higher {high:.1%}; fresh flagged {false:.1%}; planted flagged: " + ", ".join(cells))
        out.append((name, wheel, high if side == "higher" else low, false, power))
    return out


def summary(seen: list[Seen]) -> None:
    print("# 3b. Summary: the units of the wheel the book does not have against the units the book writes once\n")
    print("every cell: the share of the draws (same number, same lengths) that lie as far from the pattern as the wheel or farther;")
    print("far is a low share for fit, fit or chain and near, a high one for rung D and bits; pools: P paragraphs / L labels / K circles and rays / P1 paragraphs of hand 1\n")
    print(f"{'form':<10}{'variants':<10}{'set':<8}{'n':>3}  " + "".join(f"{name:<34}" for name in STATISTICS))
    groups = dict.fromkeys((one.form, one.merged, one.group, one.size) for one in seen)
    for form, merged, group, size in groups:
        cells = []
        for name in STATISTICS:
            mine = {one.pool: one for one in seen if (one.form, one.merged, one.group, one.statistic) == (form, merged, group, name)}
            wheel = next(iter(mine.values())).wheel
            cells.append(f"{wheel:>5.2f}: " + " / ".join(f"{mine[pool].far:>4.0%}" for pool in POOLS))
        print(f"{form:<10}{'merged' if merged else 'as is':<10}{group:<8}{size:>3}  " + "".join(f"{cell:<34}" for cell in cells))
    print()

    print("how often a draw is flagged (at one in twenty, on the far side) when a share of its units has no build; pools P / L / K / P1; set all\n")
    conditions = [("shuffled", 0.25), ("shuffled", 0.5), ("swapped", 0.25), ("swapped", 0.5), ("swapped", 1.0)]
    for name in STATISTICS:
        print(f"  {name}")
        print(f"  {'form':<10}{'variants':<10}{'n':>3}  {'fresh draws':<22}" + "".join(f"{strength + ' ' + format(share, '.0%'):<22}" for strength, share in conditions))
        for form, merged, group, size in groups:
            if group != "all":
                continue

            mine = {one.pool: one for one in seen if (one.form, one.merged, one.group, one.statistic) == (form, merged, group, name)}
            fresh = " / ".join(f"{mine[pool].fresh:>3.0%}" for pool in POOLS)
            print(f"  {form:<10}{'merged' if merged else 'as is':<10}{size:>3}  {fresh:<22}" + "".join(f"{' / '.join(format(mine[pool].power[condition], '>3.0%') for pool in POOLS):<22}" for condition in conditions))
        print()


def drawn(by_length: dict[int, list[Member]], lengths: list[int], dealer: random.Random, share: float, strength: str) -> list[Measured]:
    out = []
    for length in lengths:
        member = dealer.choice(by_length[length])
        spoiled = dealer.random() < share
        out.append((member.shuffled if strength == "shuffled" else member.swapped) if spoiled else member.plain)
    return out


def nearest(length: int, by_length: dict[int, list[Member]]) -> int:
    return min(by_length, key=lambda other: (abs(other - length), other))


def flagged(seen: float, null: list[float], side: str) -> bool:
    """
    Whether a value lies so far on the side "farther from the pattern" that at most FLAGGED of the null does.
    """
    as_far = len(null) - bisect.bisect_left(null, seen) if side == "higher" else bisect.bisect_right(null, seen)
    return as_far / len(null) <= FLAGGED


def total(units: list[Measured], name: str) -> float:
    return statistics.fmean(value(unit, name) for unit in units)


def told(units: list[Measured], name: str) -> str:
    return f"{total(units, name):.3f}" if name == "bits" else f"{sum(value(unit, name) for unit in units):.0f} of {len(units)}"


def value(unit: Measured, name: str) -> float:
    if name == "fit":
        return float(unit.fit)

    if name == "fit or chain":
        return float(unit.rung in "AB")

    if name == "rung D":
        return float(unit.rung == "D")

    if name == "near":
        return float(unit.near)

    return unit.bits


def own_words_of_pages(words: list[material.OnWheel]) -> None:
    """
    How many of the different units of a stretch of text stand on no other page: the wheel against stretches
    of WINDOW words of the pages of the book, by the kind of text.
    """
    print("# 4. Context: units that stand nowhere else in the book, the wheel against stretches of the book\n")
    print("a stretch is as many units of one kind of text, one after another in the order of the book, as the words of the wheel give in the form; its different units are looked for in the whole book outside the stretch (f57v left out)")
    parts = {"the whole wheel": set(PLACES.values()), "rings 1, 3 and 4": {"rings"}, "centre and the word outside": {"centre", "outside"}}
    for said, places in parts.items():
        print(f"\n  {said}")
        for form in material.FORMS:
            for merged in (False, True):
                on_wheel = [material.spelled(unit, merged) for word in words if PLACES[word.ring] in places for unit in material.cut_in(form, word.text)]
                wheel = set(on_wheel)
                everywhere = material.counts(form, merged)
                own = sum(everywhere[unit] == 0 for unit in wheel) / len(wheel)
                by_kind: dict[str, list[str]] = defaultdict(list)
                for unit in material.book_units(form):
                    by_kind[unit.kind].append(material.spelled(unit.text, merged))
                    if unit.kind == "P" and unit.hand == "1":
                        by_kind["P1"].append(material.spelled(unit.text, merged))

                cells = []
                for kind, label in POOLS.items():
                    found = []
                    for start in range(0, len(by_kind[kind]) - len(on_wheel) + 1, len(on_wheel)):
                        stretch = Counter(by_kind[kind][start : start + len(on_wheel)])
                        found.append(sum(everywhere[unit] == count for unit, count in stretch.items()) / len(stretch))
                    found.sort()
                    cells.append(f"{label} {len(found)} stretches, median {statistics.median(found):.1%}, 2.5 % to 97.5 % {found[len(found) // 40]:.1%} to {found[-max(len(found) // 40, 1)]:.1%}, as high as the wheel or higher {sum(share >= own for share in found) / len(found):.1%}")
                print(f"    {form:<9}{'merged' if merged else 'as it is':<9} wheel {len(on_wheel)} units, {sum(everywhere[unit] == 0 for unit in wheel)} of {len(wheel)} different stand nowhere else ({own:.1%}); " + "; ".join(cells))


class Scale:
    """
    One form of the book without f57v as a scale for a unit: how often the book writes it, what it is made of
    and how far it lies from the units of the book.
    """

    def __init__(self, form: str, merged: bool) -> None:
        self.form, self.merged = form, merged
        self.counts = material.counts(form, merged)
        self.rules = material.rules()
        self.singles = frozenset(piece for piece in self.rules.pieces if len(piece) == 1)
        self.known = {self.glyphs(text): count for text, count in self.counts.items() if count >= KNOWN}
        self.model = GlyphModel([self.glyphs(unit.text) for unit in material.book_units(form)])
        self.by_gap: dict[tuple[int, Glyphs], list[Glyphs]] = defaultdict(list)
        self.shorter: dict[Glyphs, list[Glyphs]] = defaultdict(list)
        for unit in self.known:
            for at in range(len(unit)):
                self.by_gap[at, unit[:at] + unit[at + 1 :]].append(unit)
                self.shorter[unit[:at] + unit[at + 1 :]].append(unit)
        self.cache: dict[tuple[Glyphs, Glyphs | None], Measured] = {}

    def glyphs(self, text: str) -> Glyphs:
        return corpus.glyphs_of(text, self.merged)

    def count(self, text: str) -> int:
        return self.counts[material.spelled(text, self.merged)]

    def measured(self, text: str) -> Measured:
        return self.measured_glyphs(corpus.glyphs_of(text, False), None)

    def measured_glyphs(self, raw: Glyphs, own: Glyphs | None) -> Measured:
        """
        The measures of a unit given as glyphs as transcribed; own is the unit of the book it was made of
        (itself for a unit written once), left out of the model of glyphs.
        """
        if (raw, own) not in self.cache:
            merged = tuple(corpus.VARIANTS.get(glyph, glyph) for glyph in raw)
            mine = merged if self.merged else raw
            fit = unglued.fits(merged)
            chain = not fit and len(self.rules.pattern.into_words(merged, self.rules.alone)) > 1
            parts = None if fit or chain else self.chain_of_known(mine)
            left_out = (tuple(corpus.VARIANTS.get(glyph, glyph) for glyph in own) if self.merged else own) if own else None
            self.cache[raw, own] = Measured(len(raw), fit, chain, parts, self.model.bits(mine, left_out), bool(self.neighbours(mine)))
        return self.cache[raw, own]

    def chain_of_known(self, unit: Glyphs) -> tuple[Glyphs, ...] | None:
        """
        The fewest units of the book (written KNOWN times and more, CHAIN at most) the unit is a chain of.
        """
        best: dict[int, tuple[Glyphs, ...]] = {0: ()}
        for end in range(1, len(unit) + 1):
            found = [best[start] + (unit[start:end],) for start in best if start < end and len(best[start]) < CHAIN and self.is_link(unit[start:end], unit)]
            if found:
                best[end] = min(found, key=len)
        return best.get(len(unit))

    def is_link(self, part: Glyphs, whole: Glyphs) -> bool:
        return part != whole and part in self.known and (len(part) > 1 or part in self.singles)

    def neighbours(self, unit: Glyphs) -> list[tuple[Glyphs, int]]:
        found = set(self.shorter.get(unit, []))
        for at in range(len(unit)):
            rest = unit[:at] + unit[at + 1 :]
            found.update(self.by_gap.get((at, rest), []))
            if rest in self.known:
                found.add(rest)
        found.discard(unit)
        return sorted(((other, self.known[other]) for other in found), key=lambda entry: -entry[1])

    def pools(self) -> dict[str, list[Member]]:
        """
        The units the form of the book writes once, by kind, each with its two twins without build.
        """
        dealer = random.Random(f"{self.form}{self.merged}")
        out: dict[str, list[Member]] = {name: [] for name in POOLS}
        for unit in material.book_units(self.form):
            if unit.noise != "-" or self.count(unit.text) != 1:
                continue

            raw = corpus.glyphs_of(unit.text, False)
            member = Member(self.measured_glyphs(raw, raw), self.measured_glyphs(shuffled(raw, dealer), raw), self.measured_glyphs(swapped(raw, dealer), raw))
            out[unit.kind].append(member)
            if unit.kind == "P" and unit.hand == "1":
                out["P1"].append(member)
        return out


class GlyphModel:
    """
    Which glyph follows which in the units of a text, with the start and the end of the unit as glyphs.
    """

    def __init__(self, units: list[Glyphs]) -> None:
        self.pairs: Counter = Counter()
        self.before: Counter = Counter()
        for unit in units:
            for pair in steps(unit):
                self.pairs[pair] += 1
                self.before[pair[0]] += 1
        self.size = len({second for _, second in self.pairs})

    def bits(self, unit: Glyphs, left_out: Glyphs | None) -> float:
        own = Counter(steps(left_out)) if left_out else Counter()
        own_before = Counter(first for first, _ in own.elements())
        surprise = 0.0
        for first, second in steps(unit):
            seen = self.pairs[first, second] - own[first, second]
            surprise -= math.log2((seen + ALPHA) / (self.before[first] - own_before[first] + ALPHA * self.size))
        return surprise / (len(unit) + 1)


def steps(unit: Glyphs) -> list[tuple[str, str]]:
    row = (START, *unit, END)
    return list(zip(row, row[1:]))


def shuffled(unit: Glyphs, dealer: random.Random) -> Glyphs:
    """
    The glyphs of the unit in a random order that is not its own, when there is one.
    """
    if len(set(unit)) < 2:
        return unit

    mixed = list(unit)
    while tuple(mixed) == unit:
        dealer.shuffle(mixed)
    return tuple(mixed)


def swapped(unit: Glyphs, dealer: random.Random) -> Glyphs:
    """
    The unit with two neighbouring glyphs that differ swapped, at a random place.
    """
    places = [at for at in range(len(unit) - 1) if unit[at] != unit[at + 1]]
    if not places:
        return unit

    at = dealer.choice(places)
    return unit[:at] + (unit[at + 1], unit[at]) + unit[at + 2 :]


@dataclass(frozen=True)
class Measured:
    length: int
    fit: bool
    chain: bool
    parts: tuple[Glyphs, ...] | None
    bits: float
    near: bool

    @property
    def rung(self) -> str:
        return "A" if self.fit else "B" if self.chain else "C" if self.parts else "D"


@dataclass(frozen=True)
class Member:
    plain: Measured
    shuffled: Measured
    swapped: Measured


@dataclass(frozen=True)
class Seen:
    form: str
    merged: bool
    group: str
    size: int
    pool: str
    statistic: str
    wheel: float
    far: float
    fresh: float
    power: dict[tuple[str, float], float]


if __name__ == "__main__":
    main()
