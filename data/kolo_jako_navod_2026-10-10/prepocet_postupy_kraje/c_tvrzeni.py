"""
The other countable claims of procedures 1 and 2 of the report "postupy", counted a second time.

Seam      Neighbouring words inside a line of the text of paragraphs (corpus/tokens.tsv, kind P), as
          written, no word left out and nothing merged except where said. The beginning of a word is the
          first part of word_parts.split; the body is the rest. Printed for three sets of lines so that the
          set of the report can be found: all hands, hands 1 2 3, hands 2 3; and with t read as k, f as p.
Circles   The same on the texts written in circles (kind C).
Ends      Words in -als, -edar, -edam: how many stand last in their line.
Ladder    What the first word begins with: labels (kind L), circle texts (first word of every locus of kind
          C), lines that do not open a paragraph, lines that open one.
Row       Odd and even places of the row; the walk of the margin sign along the row on f66r and f49v.
Wheel     The entries of rings 1, 3 and 4 as "what stands before" and "the word": after a given end before a
          gallows; the words with no written mark before them.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import corpus
import word_parts
import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from collections import Counter, defaultdict

GALLOWS = ("k", "t", "p", "f")
BENCH = ("ch", "sh")
PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "169": 10, "t": 11, "192": 12, "170": 13, "171": 14, "y": 15, "c": 16, "172": 17, "195": 17}
UNWRITTEN = ("v", "x", "172", "vo", "169", "170", "171", "c")
LINE_SIGNS = ("d", "y", "s", "t", "p")


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def kind_of(glyph: str) -> str:
    return "gallows" if glyph in GALLOWS else "bench" if glyph in BENCH else glyph


def main() -> None:
    tokens = corpus.tokens()
    by_line: dict[tuple[str, str, str], list] = defaultdict(list)
    for token in tokens:
        by_line[(token.kind, token.page, token.locus)].append(token)
    for found in by_line.values():
        found.sort(key=lambda token: token.place)

    print("=== seam: the beginning of the word after a given end, before a given kind of first glyph of the body ===")
    for name, test in (("all hands", lambda t: True), ("hands 1 2 3", lambda t: t.hand in "123"), ("hands 2 3", lambda t: t.hand in "23"), ("hand 5", lambda t: t.hand == "5")):
        pairs = seam_pairs(by_line, "P", test)
        print(f"\n  text of paragraphs, {name}: {len(pairs)} pairs")
        for end, body in (("n", "gallows"), ("y", "gallows"), ("r", "bench"), ("r", "gallows"), ("l", "gallows"), ("s", "gallows"), ("y", "a"), ("o", "gallows"), ("d", "gallows")):
            said(pairs, end, body)
    pairs = seam_pairs(by_line, "C", lambda t: True)
    print(f"\n  texts in circles (kind C), all hands: {len(pairs)} pairs")
    for end, body in (("n", "gallows"), ("y", "gallows"), ("r", "gallows"), ("l", "gallows"), ("r", "bench")):
        said(pairs, end, body)
    pairs = seam_pairs(by_line, "CRL", lambda t: True)
    print(f"\n  circles, rays and labels (kinds C R L): {len(pairs)} pairs")
    for end, body in (("n", "gallows"), ("y", "gallows")):
        said(pairs, end, body)

    print("\n=== the first word of a line that does not open a paragraph, body beginning with a ===")
    for name, test in (("all hands", lambda t: True), ("hands 1 2 3", lambda t: t.hand in "123")):
        firsts = [found[0] for (kind, _, _), found in by_line.items() if kind == "P" and len(found) > 1 and not found[0].opens and test(found[0])]
        starts = Counter()
        for token in firsts:
            start, core, ending = word_parts.split(glyphs(token.written))
            body = core + ending
            if body and body[0] == "a":
                starts["".join(start) or "nothing"] += 1
        total = sum(starts.values())
        print(f"  {name}: {total} first words; " + ", ".join(f"{start} {n} ({100 * n / total:.0f} %)" for start, n in starts.most_common(6)))
        firsts = [found[0] for (kind, _, _), found in by_line.items() if kind == "P" and len(found) > 1 and test(found[0])]
        starts = Counter()
        for token in firsts:
            start, core, ending = word_parts.split(glyphs(token.written))
            body = core + ending
            if body and body[0] == "a":
                starts["".join(start) or "nothing"] += 1
        total = sum(starts.values())
        print(f"  {name}, every line: {total} first words; " + ", ".join(f"{start} {n} ({100 * n / total:.0f} %)" for start, n in starts.most_common(6)))

    print("\n=== words by their end: how many stand last in their line (lines of two words and more) ===")
    for name, test in (("all hands", lambda t: True), ("hands 1 2 3", lambda t: t.hand in "123")):
        for tail in ("als", "edar", "edam", "dar", "dam", "ls"):
            total = last = 0
            words = Counter()
            for (kind, _, _), found in by_line.items():
                if kind != "P" or len(found) < 2 or not test(found[0]):
                    continue
                for token in found:
                    if token.written.endswith(tail):
                        total += 1
                        last += token is found[-1]
                        if token is found[-1]:
                            words[token.written] += 1
            print(f"  {name:12} -{tail:5} last {last:3} of {total:4}" + (f"   last words: {dict(words.most_common(8))}" if tail in ("als", "edam") else ""))

    print("\n=== ladder: what the first word begins with ===")
    labels = [found[0].written for (kind, _, _), found in by_line.items() if kind == "L"]
    circles = [found[0].written for (kind, _, _), found in by_line.items() if kind == "C"]
    plain = [found[0].written for (kind, _, _), found in by_line.items() if kind == "P" and not found[0].opens]
    openers = [found[0].written for (kind, _, _), found in by_line.items() if kind == "P" and found[0].opens]
    for name, words in (("labels (first word of a locus L)", labels), ("circles (first word of a locus C)", circles), ("lines that do not open a paragraph", plain), ("lines that open a paragraph", openers)):
        first = Counter(glyphs(word)[0] for word in words if word)
        total = sum(first.values())
        shown = ", ".join(f"{glyph} {n} ({100 * n / total:.0f} %)" for glyph, n in first.most_common(9))
        print(f"  {name}: {total}: {shown}")
        print(f"      o {pct(first['o'], total)}; d+y {pct(first['d'] + first['y'], total)}; k+t {pct(first['k'] + first['t'], total)}; p+f {pct(first['p'] + first['f'], total)}; s {pct(first['s'], total)}")
    all_label_words = [token.written for token in tokens if token.kind == "L"]
    all_circle_words = [token.written for token in tokens if token.kind == "C"]
    for name, words in (("every word of a label", all_label_words), ("every word of a circle text", all_circle_words)):
        first = Counter(glyphs(word)[0] for word in words if word)
        print(f"  {name}: {sum(first.values())}: o {pct(first['o'], sum(first.values()))}")
    print("  the sign taken off the first word by the rule of the corpus:", dict(Counter(token.letter for token in tokens if token.letter != "-")))
    in_row = sum(n for letter, n in Counter(token.letter for token in tokens if token.letter != "-").items() if letter[2:] in PLACE)
    print("  of them in the row:", in_row, "; all on odd places:", all(PLACE[letter[2:]] % 2 == 1 for letter in {token.letter for token in tokens if token.letter != "-"} if letter[2:] in PLACE))

    print("\n=== the signs of the row the book writes: how many words begin and end with them (text of paragraphs) ===")
    begin = Counter(glyphs(token.written)[0] for token in tokens if token.kind == "P" and token.written)
    end = Counter(glyphs(token.written)[-1] for token in tokens if token.kind == "P" and token.written)
    inside = Counter(glyph for token in tokens if token.kind == "P" for glyph in glyphs(token.written))
    for sign in ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y"):
        print(f"  {sign} place {PLACE[sign]:2} ({'odd' if PLACE[sign] % 2 else 'even'}): begins {begin[sign]:5}, ends {end[sign]:5}, stands {inside[sign]:5}; of its places the last of a word {pct(end[sign], inside[sign])}; of the words with it, ends in it: see below")
    for hand in "123":
        with_y = [token.written for token in tokens if token.kind == "P" and token.hand == hand and "y" in token.written]
        print(f"  hand {hand}: words with y {len(with_y)}, ending in y {sum(word.endswith('y') for word in with_y)} ({pct(sum(word.endswith('y') for word in with_y), len(with_y))}); of all y the last glyph of a word: {pct(sum(token.written.endswith('y') for token in tokens if token.kind == 'P' and token.hand == hand), sum(token.written.count('y') for token in tokens if token.kind == 'P' and token.hand == hand))}")

    print("\n=== what opens paragraphs and lines ===")
    print("  paragraphs opened by d or y:", sum(word[0] in "dy" for word in openers), "of", len(openers), "; by p", sum(word[0] == "p" for word in openers), "f", sum(word[0] == "f" for word in openers), "t", sum(word[0] == "t" for word in openers), "k", sum(word[0] == "k" for word in openers))
    print("  other lines opened by p:", sum(word[0] == "p" for word in plain), "f", sum(word[0] == "f" for word in plain), "t", sum(word[0] == "t" for word in plain), "k", sum(word[0] == "k" for word in plain), "d", sum(word[0] == "d" for word in plain), "y", sum(word[0] == "y" for word in plain), "s (not sh)", sum(glyphs(word)[0] == "s" for word in plain), "of", len(plain))

    print("\n=== the walk of the margin sign along the row ===")
    rows = leaf.read_rows()
    column = [row.text.replace("@", "").replace(";", "") for row in rows["znak"]]
    walk("f66r, all 34 signs in their order (195 as 172)", column)
    walk("f66r, signs 1 to 16 (before line 65)", column[:16])
    walk("f66r, signs 17 to 34", column[16:])
    walk("f66r, without the two signs the project leaves alone (o under line 66, t under line 72)", [sign for at, sign in enumerate(column) if at not in (17, 24)])
    walk("f66r, 195 not in the row", ["-" if sign == "195" else sign for sign in column])
    f49v = []
    for raw in open("ZL3b-n.txt", encoding="latin-1"):
        found = re.match(r"<f49v\.\d+,[^>]*L0>\s+(\S+)", raw)
        if found:
            f49v.append(found[1].replace("@", "").replace(";", ""))
    walk("f49v as transcribed (e, 140, 164, s not in the row)", f49v)
    walk("f49v with e as c (16) and 140 as 172 (17)", [{"e": "c", "140": "172"}.get(sign, sign) for sign in f49v])

    print("\n=== the wheel: what stands before a word ===")
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    entries = []
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        items = [item.shown for item in wheel.standing(name)]
        print(f"  {name}: " + " ".join(items))
        for at, item in enumerate(items):
            if not is_word(item):
                continue
            before = items[at - 1] if at else "|"
            if name == "prstenec1" and at == 0:
                before = "|"
            entries.append((name, before, item))
    print(f"  words on rings 1, 3 and 4: {len(entries)}")
    no_mark = [(name, before, word) for name, before, word in entries if before == "|" or is_word(before) or before in UNWRITTEN]
    after_mark = [entry for entry in entries if entry not in no_mark]
    for label, group in (("no written mark before", no_mark), ("right after a written mark", after_mark)):
        hits = [word for _, _, word in group if glyphs(word)[0] in LINE_SIGNS]
        print(f"  {label}: {len(hits)} of {len(group)} begin with d y s t p: {hits}")
        print(f"      the others: {[word for _, _, word in group if glyphs(word)[0] not in LINE_SIGNS]}")
        for name in ("prstenec1", "prstenec3", "prstenec4"):
            part = [word for ring, _, word in group if ring == name]
            print(f"      {name}: {sum(glyphs(word)[0] in LINE_SIGNS for word in part)} of {len(part)}")
    special = [(before, word) for _, before, word in entries if before == "|" or before in UNWRITTEN]
    print(f"  after the start bar or a sign the book does not write: {special}")
    for end in ("y", "r", "l", "n", "s", "o", "d"):
        found = [(before, word) for _, before, word in entries if before != "|" and before not in UNWRITTEN and glyphs(before)[-1] == end and body_kind(word) == "gallows"]
        print(f"  after -{end} before a gallows: {len(found)} entries: " + ", ".join(f"{before} {word} ({''.join(word_parts.split(glyphs(word))[0]) or 'nothing'})" for before, word in found))
    found = [(before, word) for _, before, word in entries if before != "|" and before not in UNWRITTEN and body_kind(word) == "bench"]
    print(f"  before a bench: {len(found)} entries: " + ", ".join(f"{before} {word} ({''.join(word_parts.split(glyphs(word))[0]) or 'nothing'})" for before, word in found))
    found = [(before, word) for _, before, word in entries if before != "|" and before not in UNWRITTEN and body_kind(word) == "a"]
    print(f"  before a: {len(found)} entries: " + ", ".join(f"{before} {word} ({''.join(word_parts.split(glyphs(word))[0]) or 'nothing'})" for before, word in found))

    print("\n  l and the glyph right after it, on rings 1, 3, 4 (inside a word and across items):")
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        stream = []
        for item in wheel.standing(name):
            stream.extend(glyphs(item.shown) if not item.shown[0].isdigit() else (item.shown,))
        after_l = Counter(stream[at + 1] for at in range(len(stream) - 1) if stream[at] == "l")
        print(f"    {name}: {dict(after_l)}")


def is_word(item: str) -> bool:
    return not item[0].isdigit() and len(glyphs(item.replace("?", ""))) >= 3 or item in ("ar", "aiin")


def body_kind(word: str) -> str:
    start, core, ending = word_parts.split(glyphs(word))
    body = core + ending
    return kind_of(body[0]) if body else "-"


def seam_pairs(by_line: dict, kinds: str, test) -> list[tuple[str, str, str]]:
    pairs = []
    for (kind, _, _), found in by_line.items():
        if kind not in kinds or not test(found[0]):
            continue
        for before, word in zip(found, found[1:]):
            if not before.written or not word.written or "?" in before.written or "?" in word.written:
                continue
            start, core, ending = word_parts.split(glyphs(word.written))
            body = core + ending
            if not body:
                continue
            pairs.append((glyphs(before.written)[-1], "".join(start) or "nothing", kind_of(body[0])))
    return pairs


def said(pairs: list[tuple[str, str, str]], end: str, body: str) -> None:
    found = Counter(start for last, start, kind in pairs if last == end and kind == body)
    total = sum(found.values())
    if total:
        print(f"    after -{end} before {body:7}: {total:5} pairs: " + ", ".join(f"{start} {n} ({100 * n / total:.0f} %)" for start, n in found.most_common(5)))


def walk(name: str, column: list[str]) -> None:
    places = [PLACE.get(sign) for sign in column]
    steps = [((b - a) % 17, column[at], column[at + 1]) for at, (a, b) in enumerate(zip(places, places[1:])) if a is not None and b is not None]
    forward = [step for step in steps if 1 <= step[0] <= 8]
    print(f"  {name}: {len(steps)} pairs with both signs in the row; forward by 1 to 8 places {len(forward)}; steps: " + " ".join(f"{a}>{b}:{step}" for step, a, b in steps))
    odd = [sign for sign, place in zip(column, places) if place is not None and place % 2]
    print(f"      signs in the row {sum(place is not None for place in places)} of {len(column)}; on odd places {len(odd)}")


def pct(part: int, whole: int) -> str:
    return f"{100 * part / whole:.1f} %" if whole else "-"


if __name__ == "__main__":
    main()
