"""
What stands behind two hypotheses of RemoteFox about the signs of the text (remotefox_analyza_kola.md, the
section on the leaf f66r; 9. 10. 2026): the gallows written into a bench (cth, ckh, cph, cfh) is not on the
wheel of f57v, so it is a compound of other signs; and ain, air, aiin, aiir is one sign each, which is why aiin
stands on the wheel.

Wheel     For every ring of the wheel (our reading): the items with a gallows written into a bench, the items
          that write a gallows beside a bench, and the items that are a and a closing sign with or without
          strokes between them (ar, aiin). For ring 4 the run of items from its start that are single signs
          once such an item counts as one sign. The loci of f57v in the transliteration with such a gallows.
Leaf      The words of the lines of f66r with a gallows written into a bench, each taken apart in three ways
          (the gallows and then the bench, the bench and then the gallows, e and the gallows and e, which is
          how RemoteFox reads the sign on a print of the leaf), with the number of times the book writes the
          word and each of the forms. The words of the left column written with a and its closing sign as one
          sign.
Book      How often the book writes each such gallows; for every way of taking it apart the share of the
          words with one, counted by word and by kind of word, whose form taken apart is a word the book
          writes elsewhere. Beside the three ways stand others that nobody proposes (the gallows and sh, the
          gallows alone, o and the gallows and o); a way that names what the sign is made of should give
          more words of the book than those. How many words of the book start with e and how many with such
          a gallows. How often a with its closing sign stands as a word alone and inside words.
Alphabet  Every sign the book writes at least FLOOR times, with the rings of the wheel on which it stands as
          an item by itself; the share of the signs of the text that the wheel has as a single item.

The book is the transliteration ZL as it is written: all loci, no free forms merged, of an uncertain reading
the first, a word with a rare sign left out. Nothing is tested against chance beyond the comparison of the
ways of taking the sign apart among themselves.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_compound_signs.py > f66r_compound_signs_run.txt
"""

from __future__ import annotations

import re
import q_marker
import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
from lines import GLYPHS
from pathlib import Path
from collections import Counter

TRANSLITERATION = Path("ZL3b-n.txt")
WHEEL_LEAF = "f57v"
LEAF = "f66r"
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
INNER = "prstenec4"
BENCHED = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
BENCHES = ("ch", "sh")
RUN = re.compile(r"ai*[nr]")
NUMBER = re.compile(r"@\d+;v?")
WAYS = {
    "the gallows, then the bench": "{high}ch",
    "the bench, then the gallows": "ch{high}",
    "e, the gallows, e": "e{high}e",
    "the gallows, then sh": "{high}sh",
    "the gallows alone": "{high}",
    "o, the gallows, o": "o{high}o",
}
PROPOSED = 3
PAIRS = (("cthor", "tchor"), ("cthy", "tchy"), ("cthey", "tchey"), ("cthol", "tchol"), ("ckhy", "kchy"), ("ckhey", "kchey"), ("chckhy", "chkchy"), ("ocfhor", "ofchor"))
ALONE = ("aiin", "ar", "ain", "air", "aiir", "aiiin")
FLOOR = 100
GROUPS = (("a",), ("e",), ("n", "i", "ii", "iii", "iiii"), ("ch",), ("q",), tuple(BENCHED))


def main() -> None:
    book = list(q_marker.read_lines(TRANSLITERATION))
    counts = Counter(word for line in book for word in line.words)
    print(f"the book: {sum(counts.values())} words, {len(counts)} kinds of word\n")

    items = reading.joined(turntable.ring_items())
    on_wheel(items, book)
    on_leaf(book, counts)
    in_book(counts)
    runs(counts)
    alphabet(items, counts)


def on_wheel(items: dict[str, list[reading.Item]], book: list[q_marker.Line]) -> None:
    print("== the wheel of f57v ==")
    for name in RINGS:
        texts = [item[0].replace(" ", "") for item in items[name]]
        compound = [text for text in texts if benched(text)]
        beside = [f"{text} ({' '.join(pair)})" for text in texts for pair in zip(GLYPHS.findall(text), GLYPHS.findall(text)[1:]) if set(pair) & set(BENCHED.values()) and set(pair) & set(BENCHES)]
        alone = [text for text in texts if RUN.fullmatch(text)]
        print(f"  {name}: {len(texts)} items; a gallows written into a bench: {', '.join(compound) or 'none'}; a gallows beside a bench: {', '.join(beside) or 'none'}; a with its closing sign alone: {', '.join(alone) or 'none'}")
    print(f"  all four rings: {sum(len(items[name]) for name in RINGS)} items")

    texts = [item[0].replace(" ", "") for item in items[INNER]]
    single = [text for text in texts[: next(place for place, text in enumerate(texts) if not one_sign(text))]]
    print(f"  ring 4 from its start, as long as every item is one sign (a with its closing sign counted as one): {len(single)} items, {' '.join(single)}; then {texts[len(single)]}")
    print(f"  of them a with its closing sign: {', '.join(text for text in single if RUN.fullmatch(text))}")
    for line in book:
        if line.page == WHEEL_LEAF and any(benched(word) for word in line.words):
            print(f"  the transliteration of {WHEEL_LEAF}, locus {line.number} ({line.locus_type}): {' '.join(line.words)}")
    print()


def on_leaf(book: list[q_marker.Line], counts: Counter[str]) -> None:
    print("== the lines of f66r ==")
    found = [word for line in book if line.page == LEAF and line.locus_type == "P" for word in line.words if benched(word)]
    print(f"  words with a gallows written into a bench: {len(found)}, {len(set(found))} different")
    attested = Counter()
    for word in dict.fromkeys(found):
        forms = []
        for way in list(WAYS)[:PROPOSED]:
            form = taken_apart(word, WAYS[way])
            attested[way] += counts[form] > 0
            forms.append(f"{form} ({counts[form]})")
        print(f"  {word:<10} {counts[word]:>4} in the book   {'   '.join(forms)}")
    for way in list(WAYS)[:PROPOSED]:
        print(f"  {way}: the form is a word of the book for {attested[way]} of {len(set(found))} different words")

    column = [row.text for row in leaf.read_rows()["slovo"]]
    print(f"\n  the words of the left column with a and its closing sign as one sign (ar, al and aiin):")
    for word in column:
        print(f"  {word:<8} {' · '.join(re.findall(r'ai*[nrl]|ch|sh|.', word))}")
    signs = [row.text.replace("@", "").replace(";", "") for row in leaf.read_rows()["znak"]]
    print(f"\n  the column of signs: {len(signs)} signs, of them longer than one sign of the transliteration: {', '.join(f'{sign} (place {place + 1})' for place, sign in enumerate(signs) if not sign.isdigit() and len(GLYPHS.findall(sign)) > 1) or 'none'}")
    print()


def in_book(counts: Counter[str]) -> None:
    print("== the book ==")
    tokens = Counter()
    for word, count in counts.items():
        for glyph in GLYPHS.findall(word):
            if glyph in BENCHED:
                tokens[glyph] += count
    print(f"  a gallows written into a bench: {', '.join(f'{glyph} {tokens[glyph]}' for glyph in BENCHED)}; together {sum(tokens.values())}")

    with_one = {word: count for word, count in counts.items() if benched(word)}
    print(f"  words with one: {sum(with_one.values())}, {len(with_one)} kinds of word")
    print(f"  {'taken apart as':<30} {'words whose form the book writes':>34} {'kinds of word':>16}")
    for way, shape in WAYS.items():
        written = {word: count for word, count in with_one.items() if counts[taken_apart(word, shape)] > 0}
        print(f"  {way:<30} {sum(written.values()):>22} of {sum(with_one.values())}, {sum(written.values()) / sum(with_one.values()):>4.0%} {len(written):>8} of {len(with_one)}, {len(written) / len(with_one):>4.0%}")

    print("  the same word with the sign and taken apart:")
    for one, other in PAIRS:
        print(f"    {one} {counts[one]:>4}   {other} {counts[other]:>4}")
    starting = sum(count for word, count in counts.items() if GLYPHS.findall(word)[:1] and GLYPHS.findall(word)[0] in BENCHED)
    print(f"  words that start with e: {sum(count for word, count in counts.items() if word.startswith('e'))}; words that start with a gallows written into a bench: {starting}")
    print()


def runs(counts: Counter[str]) -> None:
    print("== a with its closing sign ==")
    inside = Counter()
    for word, count in counts.items():
        for run in RUN.findall(word):
            inside[run] += count
    for run in ALONE:
        print(f"  {run:<6} a word alone {counts[run]:>4}   anywhere in a word {inside[run]:>5}")
    print(f"  words of the book with at least one of ain, air, aiin, aiir: {sum(count for word, count in counts.items() if re.search(r'aii?[nr]', word))} of {sum(counts.values())}")


def alphabet(items: dict[str, list[reading.Item]], counts: Counter[str]) -> None:
    print("\n== the signs of the text and the single items of the wheel ==")
    single: dict[str, set[str]] = {}
    for name in RINGS:
        for item in items[name]:
            if len(GLYPHS.findall(item[0])) == 1 and not NUMBER.fullmatch(item[0]):
                single.setdefault(item[0], set()).add(name[-1])

    written = Counter()
    for word, count in counts.items():
        for glyph in GLYPHS.findall(word):
            written[glyph] += count
    total = sum(written.values())
    for glyph, count in written.most_common():
        if count >= FLOOR:
            print(f"  {glyph:<4} {count:>6} {count / total:>6.1%}   {'a single item of rings ' + ' '.join(sorted(single[glyph])) if glyph in single else 'not a single item of the wheel'}")
    standing = sum(count for glyph, count in written.items() if glyph in single)
    for group in GROUPS:
        print(f"  {' '.join(group)}: {sum(written[glyph] for glyph in group)} of {total}, {sum(written[glyph] for glyph in group) / total:.1%}")
    print(f"  single items of the wheel without a: {standing - written['a']} of {total}, {(standing - written['a']) / total:.1%}")
    print(f"  signs of the text that the wheel has as a single item: {standing} of {total}, {standing / total:.0%}")
    print(f"  single items of the wheel that the text writes under {FLOOR} times: {', '.join(sorted(glyph for glyph in single if written[glyph] < FLOOR))}")


def benched(word: str) -> bool:
    return any(glyph in BENCHED for glyph in GLYPHS.findall(word.replace(",", "")))


def one_sign(text: str) -> bool:
    return bool(NUMBER.fullmatch(text)) or len(GLYPHS.findall(text)) == 1 or bool(RUN.fullmatch(text))


def taken_apart(word: str, shape: str) -> str:
    return "".join(shape.format(high=BENCHED[glyph]) if glyph in BENCHED else glyph for glyph in GLYPHS.findall(word.replace(",", "")))


if __name__ == "__main__":
    main()
