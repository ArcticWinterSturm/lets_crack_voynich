"""
The reading 'znacky' applied mechanically: its table and its three steps on the part it was built on, on the
unseen parts it names and on parts of my own choice.

A. Built on: the groups of two or three marks of rings 3 and 1, taken from the pack, not typed in.
   Steps 1 and 2: r and s written as one hook, groups sorted by o and hook. Null: the same marks dealt anew
   among the same places (all places, the single marks too).
   Step 3: an o-group is read as a piece from the front of a word, a hook-group as a piece from its end. The
   piece (the group joined as written; v is left out, the book has no v) is looked up in the paragraph text of
   the book: words it opens, words it closes. Beside it the same for every pair of text signs that holds o or
   the hook, to see what the step says of any pair.
B. Unseen parts named by the reading: the order of ring 4 (first standings of its single signs against the
   places of the row; null: the ring's signs shuffled with their repeats), the sign groups of the leaf column,
   the letters the leaf adds to the words of ring 3 in lines f66r.50 and f66r.63.
C. Parts of my own choice: the word that follows every group on its ring (the body of the rule, if the group is
   its head; null: the same words dealt anew among the groups), the sign columns of f49v and f76r against the
   order of the row, and the runs of marks of ring 4 where it has words.

The book is raw EVA through label_pages (nothing merged), f57v left out; glyphs as lines.GLYPHS cuts them.
Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import numpy
import random
import difflib
import label_pages
import wheel_marks
from pathlib import Path
from collections import Counter
from wheel_marks import PACK
from wheel_marks import HOOK
from wheel_marks import PLACE
from wheel_marks import Places
from wheel_marks import show
from wheel_marks import share

DEALS = 20000
SEED = 20261010
TRANSCRIPTION = Path("ZL3b-n.txt")
TEXT_SIGNS = ["o", "d", "l", "y", "f", "p", "s", "k", "t", "r", "m", "sh", "a"]
EDGE_MINIMUM = 20
COPIED = {
    "f66r.50": [("daiin", "pdaiin"), ("otey", "oteedy"), ("ofchey", "opchedy"), ("shes", "ypches"), ("okeeod", "okedals")],
    "f66r.63": [("daiin", "sholfordaiin"), ("otal", "otalor"), ("daro", "dar"), ("daiin", "odair")],
}
RARE_SIGNS = {"@192;": "r?", "@140;": "140", "@164;": "164"}
GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")


def main() -> None:
    rng = numpy.random.default_rng(SEED)
    book = paragraph_words()
    built_on(rng, book)
    unseen_ring4(rng)
    unseen_column(rng)
    unseen_additions()
    own_following_words()
    own_columns()
    own_ring4_runs()


def paragraph_words() -> Counter[tuple[str, ...]]:
    words: Counter[tuple[str, ...]] = Counter()
    for name, page in label_pages.read().items():
        if name == "f57v":
            continue

        for line in page.lines:
            if line.kind.startswith("P"):
                words.update(tuple(word) for word in line.words)

    return words


def built_on(rng: numpy.random.Generator, book: Counter[tuple[str, ...]]) -> None:
    print("== A. the part it was built on: groups of marks of rings 3 and 1 ==")
    groups = wheel_marks.loop_groups()
    hooked = wheel_marks.renamed(groups, HOOK)
    print(f"ring 3: {show(wheel_marks.mark_groups('ring3'))}")
    print(f"ring 1: {show(wheel_marks.mark_groups('ring1'))}")
    print(f"step 1, r and s as one hook R: {show(hooked)}")
    sorts = wheel_marks.sorted_by_hubs(hooked, "o", "R")
    print(f"step 2: hold o {len(sorts['first'])} ({show(sorts['first'])}); hold the hook {len(sorts['second'])} ({show(sorts['second'])}); both {len(sorts['both'])}; neither {len(sorts['neither'])} ({show(sorts['neither'])})")
    print(f"   commonest signs with the hook: {wheel_marks.commonest(hooked)}; as transcribed: {wheel_marks.commonest(groups)}")
    for name, version, first, second in (("r and s one hook, signs o and R", hooked, "o", "R"), ("r and s apart, the two commonest o and v", groups, "o", "v")):
        places = Places(version)
        rows = places.dealt(DEALS, rng)
        carried, apart = places.carried(rows, first, second)
        seen, seen_apart = places.carried(places.as_written(), first, second)
        print(f"   {name}: carried {seen[0]} of {places.many.sum()}, never together {bool(seen_apart[0])}; dealt anew: mean {carried.mean():.2f}, at least {seen[0]} in {share(carried >= seen[0]):.4f}, and never together in {share((carried >= seen[0]) & apart):.4f}")

    print()
    print("step 3 against the book: the piece (group joined as written, v left out) opens and closes how many words")
    print(f"   {'group':10s} {'step 3':6s} {'piece':6s} {'opens':>6s} {'closes':>7s} {'a word':>7s} {'book says':10s} | {'turned':6s} {'opens':>6s} {'closes':>7s} {'a word':>7s} {'book says':10s}")
    agree = Counter()
    for group in groups:
        if len(group) < 2:
            continue

        label = step_three(group)
        piece = tuple(sign for sign in group if sign != "v")
        as_written = edges(book, piece)
        turned = edges(book, piece[::-1])
        agree[(label, side(as_written))] += 1
        print(f"   {' '.join(group):10s} {label:6s} {''.join(piece):6s} {as_written[0]:6d} {as_written[1]:7d} {as_written[2]:7d} {side(as_written):10s} | {''.join(piece[::-1]):6s} {turned[0]:6d} {turned[1]:7d} {turned[2]:7d} {side(turned):10s}")

    print(f"   step 3 against what the book says of the piece as written: {dict(agree)}")
    any_pair(book)


def step_three(group: list[str]) -> str:
    hooked = [HOOK.get(sign, sign) for sign in group]
    if "o" in hooked and "R" in hooked:
        return "both"

    if "o" in hooked:
        return "front"

    return "end" if "R" in hooked else "-"


def edges(book: Counter[tuple[str, ...]], piece: tuple[str, ...]) -> tuple[int, int, int]:
    """
    How many words of the book the piece opens, how many it closes (longer words only), how often it is a word.
    """
    size = len(piece)
    opens = sum(count for word, count in book.items() if len(word) > size and word[:size] == piece)
    closes = sum(count for word, count in book.items() if len(word) > size and word[-size:] == piece)

    return opens, closes, book[piece]


def side(found: tuple[int, int, int]) -> str:
    opens, closes, _ = found
    if opens + closes < 5:
        return "-"

    return "front" if opens > closes else "end"


def any_pair(book: Counter[tuple[str, ...]]) -> None:
    """
    What step 3 says of any pair of text signs: the share of pairs with o that the book has at the front of words
    and the share of pairs with the hook that it has at their end.
    """
    counts = Counter()
    for first in TEXT_SIGNS:
        for second in TEXT_SIGNS:
            if first == second:
                continue

            found = edges(book, (first, second))
            label = step_three([first, second])
            if found[0] + found[1] < EDGE_MINIMUM or label in ("both", "-"):
                continue

            counts[(label, side(found))] += 1

    with_o = counts[("front", "front")] + counts[("front", "end")]
    with_hook = counts[("end", "front")] + counts[("end", "end")]
    print(f"   any two text signs ({' '.join(TEXT_SIGNS)}), pairs standing at word edges at least {EDGE_MINIMUM} times:")
    print(f"      pairs with o and no hook: {with_o}, at the front of words {counts[('front', 'front')]}; pairs with the hook and no o: {with_hook}, at the end of words {counts[('end', 'end')]}")


def unseen_ring4(rng: numpy.random.Generator) -> None:
    print()
    print("== B1. unseen: the order of ring 4 against the row ==")
    ring4 = [item["text"] for item in PACK["ring4"] if item["kind"] == "mark" or item["text"] == "aiin"]
    rings = {"ring 4 singles": ring4, "ring 3 marks": flat(wheel_marks.mark_groups("ring3", spread_ar=False)), "ring 1 marks": flat(wheel_marks.mark_groups("ring1", spread_ar=False))}
    hook_place = PLACE | {"s": PLACE["r"]}
    for name, place in (("places of the row as the reading's table has them (s outside the row)", PLACE), ("step 1 kept: s is the hook of row place 4", hook_place)):
        print(f"-- {name} --")
        total, dealt_total = 0.0, numpy.zeros(DEALS // 4)
        for ring, sequence in rings.items():
            standings = first_standings(sequence, place)
            observed = spearman(standings)
            dealt = shuffled_order(sequence, place, DEALS // 4, rng)
            total += observed
            dealt_total += dealt
            print(f"   {ring:15s} {' '.join(sequence)}")
            print(f"   {'':15s} first standings {' '.join(map(str, standings))}: rank correlation {observed:+.2f}; shuffled with its repeats: mean {dealt.mean():+.2f}, at least as high in {share(dealt >= observed - 1e-9):.4f}")

        print(f"   the three rings together: sum {total:+.2f}; shuffled: mean {dealt_total.mean():+.2f}, at least as high in {share(dealt_total >= total - 1e-9):.4f}")

    print("-- ring 4 from every other start and the other way round --")
    turns = [spearman(first_standings(ring4[start:] + ring4[:start], PLACE)) for start in range(len(ring4))]
    order = sorted(range(len(turns)), key=lambda start: -turns[start])
    print(f"   from the start bar {turns[0]:+.2f}; starts that give at least as much: {sum(turn >= turns[0] - 1e-9 for turn in turns)} of {len(turns)}; best starts: " + ", ".join(f"{ring4[start]}({start}) {turns[start]:+.2f}" for start in order[:5]))
    backwards = ring4[:1] + ring4[:0:-1]
    print(f"   anticlockwise from the same sign: {spearman(first_standings(backwards, PLACE)):+.2f}; anticlockwise from the bar (last sign first): {spearman(first_standings(ring4[::-1], PLACE)):+.2f}")
    before_words = [item["text"] for item in PACK["ring4"][:27] if item["kind"] == "mark" or item["text"] == "aiin"]
    print(f"   only the run of singles before the first word of ring 4 ({len(before_words)} signs): {spearman(first_standings(before_words, PLACE)):+.2f}")


def flat(groups: list[list[str]]) -> list[str]:
    return [sign for group in groups for sign in group]


def first_standings(sequence: list[str], place: dict[str, int]) -> list[int]:
    seen: list[int] = []
    for sign in sequence:
        at = place.get(sign)
        if at and at not in seen:
            seen.append(at)

    return seen


def spearman(places: list[int]) -> float:
    if len(places) < 3:
        return float("nan")

    ranks = numpy.argsort(numpy.argsort(places))

    return float(numpy.corrcoef(ranks, numpy.arange(len(places)))[0, 1])


def shuffled_order(sequence: list[str], place: dict[str, int], deals: int, rng: numpy.random.Generator) -> numpy.ndarray:
    shuffler = random.Random(int(rng.integers(1 << 30)))
    found = []
    for _ in range(deals):
        mixed = sequence[:]
        shuffler.shuffle(mixed)
        found.append(spearman(first_standings(mixed, place)))

    return numpy.array(found)


def unseen_column(rng: numpy.random.Generator) -> None:
    print()
    print("== B2. unseen: the sign groups of the leaf column ==")
    blocks = wheel_marks.column_groups()
    print("   " + " | ".join(f"{word}: {' '.join(signs)}" for word, signs in blocks))
    as_read = [["f" if sign == "p" else sign for sign in signs] for _, signs in blocks]
    versions = {
        "o and the hook (r, s)": (wheel_marks.renamed(as_read, HOOK), "o", "R"),
        "o and the hook, air holding the hook too": (wheel_marks.renamed(as_read, HOOK | {"air": "R"}), "o", "R"),
        "the reading's own count: the two commonest, o and f": (as_read, "o", "f"),
    }
    for name, (groups, first, second) in versions.items():
        places = Places(groups)
        rows = places.dealt(DEALS, rng)
        carried, _ = places.carried(rows, first, second)
        seen, seen_apart = places.carried(places.as_written(), first, second)
        sorts = wheel_marks.sorted_by_hubs(groups, first, second)
        print(f"   {name}: {first} in {len(sorts['first']) + len(sorts['both'])}, {second} in {len(sorts['second']) + len(sorts['both'])}, both in {len(sorts['both'])}, neither in {len(sorts['neither'])}; carried {seen[0]} of {places.many.sum()}; dealt anew: mean {carried.mean():.2f}, at least {seen[0]} in {share(carried >= seen[0]):.4f}")

    column = [sign for _, signs in blocks for sign in signs]
    for name, place in (("as the table", PLACE), ("s as the hook of place 4", PLACE | {"s": PLACE["r"]})):
        standings = first_standings(column, place)
        dealt = shuffled_order(column, place, DEALS // 4, rng)
        print(f"   order of the column against the row ({name}): first standings {' '.join(map(str, standings))}: {spearman(standings):+.2f}; shuffled: mean {dealt.mean():+.2f}, at least as high in {share(dealt >= spearman(standings) - 1e-9):.4f}")


def unseen_additions() -> None:
    print()
    print("== B3. unseen: what the leaf adds to the words of ring 3 (lines f66r.50 and f66r.63) ==")
    where = Counter()
    for locus, pairs in COPIED.items():
        for ring_word, leaf_word in pairs:
            changes = changes_between(GLYPH.findall(ring_word), GLYPH.findall(leaf_word))
            print(f"   {locus} {ring_word:7s} > {leaf_word:13s} " + "; ".join(f"{kind} {text} ({place})" for kind, text, place in changes))
            for kind, text, place in changes:
                if kind != "adds":
                    continue

                label = step_three(GLYPH.findall(text))
                where[(label, place)] += 1

    print("   additions by what they hold (step 3: with o > front of the word, with the hook > its end):")
    for label in ("front", "end", "both", "-"):
        named = {"front": "holds o", "end": "holds the hook", "both": "holds both", "-": "holds neither"}[label]
        print(f"      {named:15s} added in front {where[(label, 'front')]}, inside {where[(label, 'inside')]}, behind {where[(label, 'behind')]}")


def changes_between(ring_word: list[str], leaf_word: list[str]) -> list[tuple[str, str, str]]:
    """
    What the leaf does to a word of the ring: glyphs it adds, drops, or writes as other glyphs, and where.

    Where the leaf writes more glyphs than the ring had in that spot, the surplus on the outer side counts as
    added (shes > ypches: sh written as ch, yp added in front).
    """
    changes = []
    matcher = difflib.SequenceMatcher(a=ring_word, b=leaf_word, autojunk=False)
    for kind, ring_from, ring_to, leaf_from, leaf_to in matcher.get_opcodes():
        if kind == "equal":
            continue

        place = "front" if ring_from == 0 else "behind" if ring_to == len(ring_word) else "inside"
        old, new = ring_word[ring_from:ring_to], leaf_word[leaf_from:leaf_to]
        if kind == "delete":
            changes.append(("drops", "".join(old), place))
            continue

        surplus = len(new) - len(old)
        added, kept = (new[:surplus], new[surplus:]) if place == "front" else (new[len(old) :], new[: len(old)])
        if old:
            changes.append(("writes", "".join(old) + " as " + "".join(kept), place))

        if surplus > 0:
            changes.append(("adds", "".join(added), place))

    return changes


def own_following_words() -> None:
    print()
    print("== C1. own part: the word after every group (the body of the rule, if the group is its head) ==")
    cases = []
    for ring in wheel_marks.RINGS_OF_MARKS:
        items = PACK[ring]
        at = 0
        while at < len(items):
            if items[at]["kind"] != "mark":
                at += 1
                continue

            end = at
            while end < len(items) and items[end]["kind"] == "mark":
                end += 1

            group = [sign for item in items[at:end] for sign in wheel_marks.signs_of(item["text"])]
            before = items[at - 1]["text"] if at > 0 else ""
            after = items[end]["text"] if end < len(items) else ""
            if len(group) >= 2:
                cases.append((group, before, after))

            at = end

    print(f"   {'group':10s} {'step 3':6s} {'word after':10s} {'fits':5s} | {'word before':11s}")
    for group, before, after in cases:
        print(f"   {' '.join(group):10s} {step_three(group):6s} {after:10s} {str(fits(group, after)):5s} | {before:11s}")

    observed = sum(fits(group, after) for group, _, after in cases)
    labelled = [case for case in cases if step_three(case[0]) in ("front", "end")]
    shuffler = random.Random(SEED)
    dealt = []
    for _ in range(DEALS):
        words = [after for _, _, after in cases]
        shuffler.shuffle(words)
        dealt.append(sum(fits(group, word) for (group, _, _), word in zip(cases, words)))

    dealt = numpy.array(dealt)
    print(f"   an o-group fits when the word after it begins with one of its signs, a hook-group when the word ends with one of its signs (r and s one hook)")
    print(f"   fit {observed} of {len(labelled)} groups that step 3 labels; the same words dealt anew among the groups: mean {dealt.mean():.2f}, at least {observed} in {share(dealt >= observed):.4f}")


def fits(group: list[str], word: str) -> bool:
    glyphs = [HOOK.get(glyph, glyph) for glyph in GLYPH.findall(word)]
    signs = [HOOK.get(sign, sign) for sign in group]
    label = step_three(group)
    if not glyphs or label in ("both", "-"):
        return False

    return glyphs[0] in signs if label == "front" else glyphs[-1] in signs


def own_columns() -> None:
    print()
    print("== C2. own part: two other columns of single signs against the order of the row ==")
    shuffler = numpy.random.default_rng(SEED + 1)
    for page in ("f49v", "f76r"):
        column = column_of(page)
        for name, place in (("as the table", PLACE), ("s as the hook of place 4", PLACE | {"s": PLACE["r"]})):
            standings = first_standings(column, place)
            dealt = shuffled_order(column, place, DEALS // 4, shuffler)
            print(f"   {page} ({name}): {' '.join(column)}")
            print(f"      first standings {' '.join(map(str, standings))}: {spearman(standings):+.2f}; shuffled: mean {numpy.nanmean(dealt):+.2f}, at least as high in {share(dealt >= spearman(standings) - 1e-9):.4f}")


def column_of(page: str) -> list[str]:
    """
    The single signs written before the lines of a page, from the transcription file itself, because the reader
    of the project drops the numbered signs.
    """
    column = []
    locus = re.compile(rf"^<{page}\.\d+,[*@]L0>\s+(\S+)\s*$")
    for line in TRANSCRIPTION.read_text(encoding="latin-1").splitlines():
        found = locus.match(line)
        if found:
            column.append(RARE_SIGNS.get(found.group(1), found.group(1)))

    return column


def own_ring4_runs() -> None:
    print()
    print("== C3. own part: the runs of marks of ring 4 ==")
    runs = wheel_marks.mark_groups("ring4")
    for run in runs:
        print(f"   {len(run):2d} signs: {' '.join(run)}   step 3: {step_three(run)}")

    print("   ring 4 has no group of two or three marks; its run from the start bar to the first word holds o and the hook together")


if __name__ == "__main__":
    main()
