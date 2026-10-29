"""
Second count, key vysoky_znak: counts where my first definitions and the report's numbers went apart, tried in
further readings of the same sentence, and the ledgers extended (the first agent's scripts still not opened).

  1  the two-legged sign next to a p, with open signs only and with cph counted as p
  2  a line that starts with t, with k: first lines kept or not, the letter of the line by the corpus
  3  words that start with s or sh and their two-legged sign
  4  circle texts of the book as rings, open signs only (the rule of the report), and all tall signs
  5  which signs of the row give as many hits as c (over ring 3) and y (over a t of ring 4), over all turns
  6  words of the leaf f66r that are a copy of an item of the wheel by a fixed rule, and their tall sign
  7  the tall signs of f66r before and after the lone t, with the words of the two columns
  8  the words behind the one-word differences of table 2

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import corpus
import label_pages
from pathlib import Path
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
HANDS = ("1", "2", "3")
PLAIN = ("k", "t", "p", "f")
BENCHED = ("ckh", "cth", "cph", "cfh")
Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    tokens = {hand: corpus.paragraph_tokens(hands=hand) for hand in HANDS}
    written = {hand: [[[None if "?" in token.written else tuple(GLYPHS.findall(token.written)) for token in line] for line in paragraph] for paragraph in tokens[hand]] for hand in HANDS}

    print("# 1  the two-legged sign next to a one-legged sign, open signs only")
    later = [line for hand in HANDS for paragraph in written[hand] for line in paragraph[1:]]
    circles = [line.words for page in pages.values() if page.name != "f57v" for line in page.lines if line.kind.startswith("C")]
    for name, lines in (("paragraph lines not first, hands 1 2 3", later), ("circles outside f57v", circles)):
        for legs in (("p",), ("p", "cph"), ("f",), ("f", "cfh")):
            for only_open in (True, False):
                beside(name, lines, legs, only_open)

    print("\n# 2  a line that starts with t, with k")
    for first in ("t", "k"):
        for with_first_lines in (False, True):
            for letter_only in (False, True):
                line_start(tokens, first, with_first_lines, letter_only)

    print("\n# 3  words that start with s or sh: t among their two-legged signs (lines not first)")
    for skip in (True, False):
        for starts in (("s",), ("s", "sh"), ("sh",)):
            seen, whole = Counter(), Counter()
            for hand in HANDS:
                for paragraph in written[hand]:
                    for line in paragraph[1:]:
                        for word in line[1 if skip else 0 :]:
                            if word is None:
                                continue
                            for glyph in word:
                                if glyph in ("k", "t"):
                                    whole[(hand, glyph)] += 1
                                    seen[(hand, glyph)] += word[0] in starts
            got = sum(seen[(hand, "t")] for hand in HANDS)
            total = sum(seen.values())
            expected = sum((seen[(hand, "t")] + seen[(hand, "k")]) * whole[(hand, "t")] / (whole[(hand, "t")] + whole[(hand, "k")]) for hand in HANDS)
            print(f"  start {'/'.join(starts):<5} first word of the line {'left out' if skip else 'kept'}: t {got} of {total}; expected from the share of the hand {expected:.0f}")

    print("\n# 4  circle texts of the book as rings")
    rings(pages)

    print("\n# 5  which sign of the row gives as many hits, the inner ring turned round by half a degree")
    row_signs()

    print("\n# 6  words of f66r that are a copy of an item of the wheel by a fixed rule")
    copies(pages)

    print("\n# 7  the tall signs of f66r before and after the lone t")
    leaf = {line.locus: line.words for line in pages["f66r"].lines}
    for name, loci in (("lines 50 to 72", [f"f66r.{n}" for n in range(50, 73)]), ("lines 50 to 72 and the signs of the column before the lone t (loci 16 to 39)", [f"f66r.{n}" for n in list(range(50, 73)) + list(range(16, 40))]), ("lines 50 to 72 and the column words 1 to 11", [f"f66r.{n}" for n in list(range(50, 73)) + list(range(1, 12))]), ("lines 50 to 72, column signs before the t and column words 1 to 11", [f"f66r.{n}" for n in list(range(50, 73)) + list(range(16, 40)) + list(range(1, 12))]), ("lines 73 to 81", [f"f66r.{n}" for n in range(73, 82)])):
        seen = Counter(glyph for locus in loci for word in leaf.get(locus, []) for glyph in word if glyph in PLAIN + BENCHED)
        looped = seen["t"] + seen["p"] + seen["cth"] + seen["cph"]
        print(f"  {name}: tall {sum(seen.values())}, looped {looped}  ({dict(seen)})")
    raw = [raw for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines() if raw.startswith("<f66r.") and int(raw.split(".")[1].split(",")[0]) in range(50, 73)]
    joined = Counter()
    for line in raw:
        text = line.split(">", 1)[1]
        for glyph in GLYPHS.findall(text.replace(",", "").replace(".", " ")):
            if glyph in PLAIN + BENCHED:
                joined[glyph] += 1
    print(f"  lines 50 to 72 read from the raw line with the uncertain spaces closed: tall {sum(joined.values())}, looped {joined['t'] + joined['p'] + joined['cth'] + joined['cph']}  ({dict(joined)})")

    print("\n# 8  the words behind the one-word differences of table 2 (lines not first, first word left out)")
    for hand in HANDS:
        after_l, after_qo, first_r, after_o = Counter(), Counter(), [], Counter()
        for paragraph, rows in zip(written[hand], tokens[hand]):
            for line, row in zip(paragraph[1:], rows[1:]):
                for number, (word, token) in enumerate(zip(line, row)):
                    if word is None or number == 0:
                        continue
                    odd = token.noise != "-" or "'" in token.written or any(len(glyph) == 1 and glyph not in "acdefhiklmnopqrsty" for glyph in word)
                    for index, glyph in enumerate(word):
                        if glyph not in ("k", "t"):
                            continue
                        if index and word[index - 1] == "l":
                            after_l[(glyph, odd)] += 1
                            if odd:
                                print(f"    hand {hand} after l, odd word: {token.page}.{token.locus} {token.written} noise {token.noise}")
                        if word[:2] == ("q", "o") and index == 2:
                            after_qo[(glyph, odd)] += 1
                            if odd:
                                print(f"    hand {hand} after qo, odd word: {token.page}.{token.locus} {token.written} noise {token.noise}")
                        if index and word[index - 1] == "o" and not (word[:2] == ("q", "o") and index == 2):
                            after_o[(glyph, odd)] += 1
                            if odd:
                                print(f"    hand {hand} after o (not the start qo), odd word: {token.page}.{token.locus} {token.written} noise {token.noise}")
                        if not index and line[number - 1] is not None and line[number - 1][-1] == "r":
                            first_r.append(f"{token.page}.{token.locus} {''.join(line[number - 1])} {token.written}")
        print(f"  hand {hand}: after l {dict(after_l)}; after qo {dict(after_qo)}; after o not qo {dict(after_o)}; first after -r {len(first_r)}")

    print("\n# olk and olt in further sets of lines (hands 2 and 3)")
    for name, pick, skip in (("all lines, first word kept", lambda p: p, 0), ("all lines, first word left out", lambda p: p, 1), ("lines not first, first word kept", lambda p: p[1:], 0)):
        seen = Counter()
        for hand in ("2", "3"):
            for paragraph in written[hand]:
                for line in pick(paragraph):
                    for word in line[skip:]:
                        if word is None:
                            continue
                        seen["olk start"] += word[:3] == ("o", "l", "k")
                        seen["olt start"] += word[:3] == ("o", "l", "t")
                        for i in range(2, len(word)):
                            if word[i] in ("k", "t") and word[i - 2 : i] == ("o", "l"):
                                seen[f"ol{word[i]} anywhere"] += 1
        print(f"  {name}: {dict(seen)}")
    bucket = Counter()
    for hand in ("2", "3"):
        for paragraph in corpus.paragraphs(("noise", "letters", "bucket"), hands=hand):
            for line in paragraph[1:]:
                for word in line:
                    bucket["olk start"] += word[:3] == ("o", "l", "k")
                    bucket["olt start"] += word[:3] == ("o", "l", "t")
                    for i in range(2, len(word)):
                        if word[i] in ("k", "t") and word[i - 2 : i] == ("o", "l"):
                            bucket[f"ol{word[i]} anywhere"] += 1
    print(f"  bucket form, lines not first: {dict(bucket)}")


def is_open(word: Word, index: int, previous: Word | None) -> bool:
    inside = word[index - 1] if index else None
    if inside in ("l", "r", "d", "s", "sh"):
        return False
    if word[:2] == ("q", "o") and index == 2:
        return False
    return not (index == 0 and previous is not None and previous[-1] == "l")


def tall_row(line: list, only_open: bool, legs: tuple[str, ...]) -> list[str]:
    """
    The tall signs of a line in order: the one-legged signs asked for as they are, the two-legged plain signs
    (open ones only when asked).
    """
    row = []
    for number, word in enumerate(line):
        if word is None:
            continue
        previous = line[number - 1] if number else None
        for index, glyph in enumerate(word):
            if glyph in legs:
                row.append("P")
            elif glyph in ("k", "t") and (not only_open or is_open(word, index, previous)):
                row.append(glyph)
    return row


def beside(name: str, lines: list, legs: tuple[str, ...], only_open: bool) -> None:
    near, base = Counter(), Counter()
    for line in lines:
        row = tall_row(line, only_open, legs)
        base.update(glyph for glyph in row if glyph != "P")
        for place, glyph in enumerate(row):
            if glyph != "P":
                continue
            for other in (place - 1, place + 1):
                if 0 <= other < len(row) and row[other] != "P":
                    near[row[other]] += 1
    total = near["k"] + near["t"]
    print(f"  {name}, next to {'/'.join(legs):<6} {'open signs only' if only_open else 'every k and t':<16}: t {near['t']} of {total} ({100 * near['t'] / max(1, total):.0f} %); base {base['t']} of {base['k'] + base['t']} ({100 * base['t'] / max(1, base['k'] + base['t']):.0f} %)")


def line_start(tokens: dict, first: str, with_first_lines: bool, letter_only: bool) -> None:
    got, expected, lines_with = Counter(), 0.0, 0
    for hand in HANDS:
        by_page: dict[str, list] = defaultdict(list)
        for paragraph in tokens[hand]:
            by_page[paragraph[0][0].page] += paragraph if with_first_lines else paragraph[1:]
        for lines in by_page.values():
            whole = Counter(glyph for line in lines for token in line if "?" not in token.written for glyph in GLYPHS.findall(token.written) if glyph in ("k", "t"))
            for line in lines:
                head = line[0]
                if "?" in head.written or GLYPHS.findall(head.written)[0] != first:
                    continue
                if letter_only and head.letter == "-":
                    continue
                rest = Counter(glyph for token in line[1:] if "?" not in token.written for glyph in GLYPHS.findall(token.written) if glyph in ("k", "t"))
                lines_with += 1
                got.update(rest)
                if whole["k"] + whole["t"]:
                    expected += (rest["k"] + rest["t"]) * whole["t"] / (whole["k"] + whole["t"])
    total = got["k"] + got["t"]
    print(f"  first word on {first}-, {'all lines' if with_first_lines else 'lines not first'}, {'only where the corpus marks a letter of the line' if letter_only else 'any such word'}: lines {lines_with}, rest of the line t {got['t']} of {total} ({100 * got['t'] / max(1, total):.0f} %); from its page {100 * expected / max(1, total):.0f} %")


def outside(row: list[bool]) -> int:
    size = len(row)
    if size < 2:
        return 0
    best = size
    for start in range(size):
        for length in range(size + 1):
            wrong = sum(not row[(start + i) % size] for i in range(length)) + sum(row[(start + i) % size] for i in range(length, size))
            best = min(best, wrong)
    return best


def rings(pages: dict) -> None:
    found = []
    for page in pages.values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if not line.kind.startswith("C"):
                continue
            every, open_only = [], []
            for number, word in enumerate(line.words):
                previous = line.words[number - 1] if number else None
                for index, glyph in enumerate(word):
                    if glyph in PLAIN:
                        every.append(glyph)
                        if glyph in ("p", "f") or is_open(word, index, previous):
                            open_only.append(glyph)
            found.append((line.locus, every, open_only))
    print(f"  circle texts outside f57v: {len(found)}")
    for name, pick, floor in (("open signs", 2, 10), ("open signs", 2, 12), ("open signs", 2, 15), ("every tall sign", 1, 15), ("every tall sign", 1, 11)):
        chosen = [(locus, row[pick]) for row in found for locus in (row[0],) if len(row[pick]) >= floor]
        mixed = [(locus, signs) for locus, signs in chosen if 3 <= sum(glyph in ("t", "p") for glyph in signs) <= len(signs) - 3]
        scored = sorted((outside([glyph in ("t", "p") for glyph in signs]), locus, "".join(signs)) for locus, signs in mixed)
        print(f"  {name}, texts with {floor} or more: {len(chosen)}; with 3 or more of each kind: {len(mixed)}; outside two arcs 0: {sum(score == 0 for score, _, _ in scored)}, 1 or fewer: {sum(score <= 1 for score, _, _ in scored)}, 2 or fewer: {sum(score <= 2 for score, _, _ in scored)}")
        for score, locus, text in scored[:8]:
            print(f"      {locus:<10} outside {score}  {text}")
    for wanted in ("f72v2.1", "f71r.1", "f68v1.2"):
        for locus, every, open_only in found:
            if locus == wanted:
                print(f"  {wanted}: open signs {''.join(open_only)} (outside two arcs {outside([g in ('t', 'p') for g in open_only])} of {len(open_only)}); every tall sign {''.join(every)} (outside {outside([g in ('t', 'p') for g in every])} of {len(every)})")


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def row_signs() -> None:
    signs = json.loads((HERE / "wheel_inventory.json").read_text())
    import wheel_chance

    for sign in signs:
        sign["angle"] = wheel_chance.LEGS.get((sign["band"], sign["item"]), sign["angle"])
    pack = json.loads(PACK.read_text())
    places: dict[str, list[float]] = defaultdict(list)
    for item in pack["row"]:
        places["f/p" if item["sign"] in ("f", "p") else item["sign"]].append(item["middle"])
    third = [sign["angle"] for sign in signs if sign["band"] == "prstenec3"]
    fourth_t = [sign["angle"] for sign in signs if sign["band"] == "prstenec4" and sign["sign"] == "t"]
    for name, under, reach, wanted in (("a tall sign of ring 3 within 2.0", third, 2.0, 3), ("a t of ring 4 within 1.0", fourth_t, 1.0, 2), ("a t of ring 4 within 2.0", fourth_t, 2.0, 2)):
        best_any = 0
        for step in range(720):
            most = max(sum(any(apart(angle + step * 0.5, place) <= reach for angle in under) for place in spots) for spots in places.values())
            best_any += most >= wanted
        drawn = {sign: sum(any(apart(angle, place) <= reach for angle in under) for place in spots) for sign, spots in places.items()}
        print(f"  {name}: as drawn " + ", ".join(f"{sign} {count}" for sign, count in drawn.items() if count) + f"; some sign of the row (any of 17) has {wanted} or more quarters in {best_any} of 720 turns")


def frame(word: Word) -> tuple[str, ...]:
    """
    The word with the start q dropped, every run of e as one e, d before the last y dropped after e, k and t as K,
    f and p as P.
    """
    glyphs = list(word)
    if glyphs[:1] == ["q"]:
        glyphs = glyphs[1:]
    out: list[str] = []
    for glyph in glyphs:
        glyph = {"k": "K", "t": "K", "f": "P", "p": "P"}.get(glyph, glyph)
        if glyph == "e" and out and out[-1] == "e":
            continue
        out.append(glyph)
    if out[-3:] == ["e", "d", "y"]:
        out = out[:-3] + ["e", "y"]
    return tuple(out)


def copies(pages: dict) -> None:
    wheel = json.loads((HERE / "wheel_inventory.json").read_text())
    items: dict[tuple[str, ...], set[str]] = defaultdict(set)
    legs: dict[tuple[str, ...], set[str]] = defaultdict(set)
    names: dict[tuple[str, ...], set[str]] = defaultdict(set)
    for sign in wheel:
        if sign["band"] == "prstenec2" or sign["glyphs"] == 1 or sign["item"] in ("yf",):
            continue
        for item in sign["item"].split():
            word = tuple(GLYPHS.findall(item))
            if not any(glyph in PLAIN for glyph in word):
                continue
            key = frame(word)
            names[key].add(item)
            for glyph in word:
                if glyph in ("k", "t"):
                    items[key].add(glyph)
                if glyph in ("p", "f"):
                    legs[key].add(glyph)
    print("  frames of the wheel with a two-legged sign of one kind only: " + ", ".join(f"{'/'.join(sorted(names[key]))}={''.join(sorted(kinds))}" for key, kinds in items.items() if len(kinds) == 1))
    print("  frames the wheel writes with both: " + ", ".join(f"{'/'.join(sorted(names[key]))}" for key, kinds in items.items() if len(kinds) == 2))
    for name, loci in (("f66r lines 50 to 81 and the column of words", [f"f66r.{n}" for n in list(range(1, 16)) + list(range(50, 82))]), ("f86v5.7", ["f86v5.7"])):
        kept, changed, one_kept, one_changed = [], [], [], []
        for locus in loci:
            page = pages[locus.split(".")[0]]
            for line in page.lines:
                if line.locus != locus:
                    continue
                for word in line.words:
                    key = frame(word)
                    if key in items and len(items[key]) == 1:
                        sign = next(glyph for glyph in word if glyph in ("k", "t"))
                        (kept if sign in items[key] else changed).append(f"{''.join(word)}({locus.split('.')[1]})~{'/'.join(sorted(names[key]))}")
                    if key in legs and len(legs[key]) == 1:
                        sign = next(glyph for glyph in word if glyph in ("p", "f"))
                        (one_kept if sign in legs[key] else one_changed).append(f"{''.join(word)}({locus.split('.')[1]})~{'/'.join(sorted(names[key]))}")
        print(f"  {name}: two-legged sign as on the wheel {len(kept)} of {len(kept) + len(changed)}")
        print(f"      kept: {' '.join(kept)}")
        print(f"      changed: {' '.join(changed)}")
        print(f"      one-legged sign as on the wheel {len(one_kept)} of {len(one_kept) + len(one_changed)}; kept: {' '.join(one_kept)}; changed: {' '.join(one_changed)}")


if __name__ == "__main__":
    main()
