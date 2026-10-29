"""
The words of the wheel of f57v in the rest of the manuscript, for remotefox_analyza_kola.md: which stand only
on the wheel, which stand elsewhere and where, how often those stand first or last in a line, where the word
outside the wheel (dairal) stands, and on which pages the rare words of the wheel gather.

Words     The wheel as RemoteFox reads it (f57v_reading.py): the items of rings 1, 3 and 4 that are not
          marks, the words of the eight inscriptions of the centre and the word outside the circle.
Text      data/ZL3b-n.txt, every locus but those of f57v. A certain and an uncertain space both end a word,
          of an uncertain reading the first is taken, comments are left out. Nothing is merged: words are
          compared as the transliteration writes them. First and last in a line is counted in the lines of
          paragraphs only.
Pages     A word of the wheel is rare when it stands elsewhere RARE times at most. For every page the number
          of such words on it is set against the number its length would give (the share of the rare words
          in the whole text times the words of the page), with the chance of that many or more from a
          Poisson count. A word repeated on a page counts each time, so one word can carry a page.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_words.py > f57v_words_run.txt
"""

from __future__ import annotations

import re
import math
import f57v_drawing
import f57v_turntable as wheel
from pathlib import Path
from f57v_reading import RED
from f57v_reading import CENTRE
from f57v_reading import joined
from collections import Counter
from dataclasses import dataclass
from theory_page_figures import code
from theory_page_figures import single

TRANSLITERATION = Path("ZL3b-n.txt")
WHEEL = "f57v"
OUTSIDE_WORD = wheel.OUTSIDE[0]
FEW = 5
RARE = 20
LIKELY = 0.02
RELATIVES = ("air", "dair", "sair", "airal", OUTSIDE_WORD)
PLACES = {"prstenec1": "prstenec 1", "prstenec3": "prstenec 3", "prstenec4": "prstenec 4"}
KINDS = {"P": "běžný text", "L": "popisek", "C": "text v kruhu", "R": "text po paprsku"}
SECTIONS = {"H": "herbář", "B": "lázně", "S": "recepty", "P": "farmacie", "Z": "zodiak", "C": "kosmologie", "A": "astronomie", "T": "text"}


def main() -> None:
    places = words_of_wheel()
    lines, sections = lines_elsewhere()
    elsewhere = Counter(word for line in lines for word in line.words)
    loci = {word: [line.locus for line in lines if word in line.words] for word in places}
    paragraphs = [line for line in lines if line.kind == "P"]
    in_paragraphs = Counter(word for line in paragraphs for word in line.words)
    first = Counter(line.words[0] for line in paragraphs)
    last = Counter(line.words[-1] for line in paragraphs)

    print(f"Různých slov na kole: {len(places)}; jen na kole {sum(1 for word in places if not elsewhere[word])}, jinde nejvýš {FEW}× {sum(1 for word in places if 0 < elsewhere[word] <= FEW)}, častěji {sum(1 for word in places if elsewhere[word] > FEW)}.\n")

    print("### Slova jen na kole\n")
    print("| kde na kole | slova |")
    print("|---|---|")
    for place in dict.fromkeys(place for found in places.values() for place in found):
        only_here = [code(word) for word, found in places.items() if not elsewhere[word] and place in found]
        if only_here:
            print(f"| {place} | {', '.join(only_here)} |")
    print()

    print(f"### Slova kola, která jinde stojí nejvýš {FEW}×\n")
    print("| slovo | kde na kole | kolikrát jinde | kde |")
    print("|---|---|---|---|")
    for word, found in places.items():
        if 0 < elsewhere[word] <= FEW:
            print(f"| {code(word)} | {', '.join(dict.fromkeys(found))} | {elsewhere[word]} | {', '.join(loci[word])} |")
    print()

    print("### Běžná slova kola\n")
    print("| slovo | kde na kole | kolikrát jinde | z toho v běžném textu | první v řádku | poslední v řádku |")
    print("|---|---|---|---|---|---|")
    for word, found in sorted(places.items(), key=lambda entry: -elsewhere[entry[0]]):
        if elsewhere[word] > FEW:
            print(f"| {code(word)} | {', '.join(dict.fromkeys(found))} | {elsewhere[word]} | {in_paragraphs[word]} | {share(first[word], in_paragraphs[word])} | {share(last[word], in_paragraphs[word])} |")
    print(f"\nPrvní v řádku je v běžném textu {len(paragraphs) / sum(in_paragraphs.values()) * 100:.0f} % slov a poslední stejně tolik.\n")

    print(f"### Kde stojí {OUTSIDE_WORD}\n")
    print("| kde | druh textu | poloha v řádku | začíná tím řádkem odstavec? |")
    print("|---|---|---|---|")
    print(f"| {WHEEL} | slovo vně kola | samo | – |")
    for line in lines:
        for position, word in enumerate(line.words):
            if word == OUTSIDE_WORD:
                print(f"| {line.locus} | {KINDS[line.kind]} | {position + 1}. slovo z {len(line.words)} | {'ano' if line.opens else 'ne'} |")
    print()

    print("### Začátek řádku u příbuzných slov\n")
    print("| slovo | v běžném textu | první v řádku |")
    print("|---|---|---|")
    for word in RELATIVES:
        print(f"| {code(word)} | {in_paragraphs[word]} | {share(first[word], in_paragraphs[word])} |")
    print()

    rare = {word for word in places if 0 < elsewhere[word] <= RARE}
    rate = sum(elsewhere[word] for word in rare) / sum(elsewhere.values())
    with_outside = {line.page for line in lines if OUTSIDE_WORD in line.words}
    print(f"### Stránky se vzácnými slovy kola\n")
    print(f"Vzácné slovo kola stojí jinde nejvýš {RARE}×; je jich {len(rare)} a dělají {czech(rate * 100, 2)} % slov textu.\n")
    print("| stránka | oddíl | vzácná slova kola na ní | kolikrát | čekalo by se | tolik nebo víc náhodou |")
    print("|---|---|---|---|---|---|")
    scored = []
    for page in dict.fromkeys(line.page for line in lines):
        words = [word for line in lines if line.page == page for word in line.words]
        seen = [word for word in words if word in rare]
        expected = rate * len(words)
        scored.append((poisson_tail(len(seen), expected), page, seen, expected))
    for chance, page, seen, expected in sorted(scored):
        if chance <= LIKELY or page in with_outside:
            print(f"| {page} | {SECTIONS[sections[page]]} | {', '.join(code(word) + (f' {count}×' if count > 1 else '') for word, count in Counter(seen).items())} | {len(seen)} | {czech(expected, 1)} | {czech(chance * 100, 1)} % |")


def words_of_wheel() -> dict[str, list[str]]:
    """
    Every word of the wheel with the places it stands at (a ring, the centre, outside the circle), in the
    order of the wheel.
    """
    items = joined(wheel.ring_items())
    places: dict[str, list[str]] = {}
    for name, place in PLACES.items():
        for text, _, _ in items[name]:
            if not single(text) and (name, text) not in RED:
                places.setdefault(text, []).append(place)

    for text, *_ in f57v_drawing.ALONG + f57v_drawing.RAYS:
        for word in CENTRE.get(text, text).split():
            places.setdefault(word, []).append("střed")

    places.setdefault(OUTSIDE_WORD, []).append("vně kruhu")
    return places


def lines_elsewhere() -> tuple[list[TextLine], dict[str, str]]:
    """
    Every locus of the transliteration outside f57v as a line of words, and the section of every page.
    """
    lines, sections = [], {}
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        page = re.match(r"<(f\w+)>\s+<!(.*)>", raw)
        if page:
            sections[page[1]] = dict(re.findall(r"\$(\w)=(\w+)", page[2]))["I"]
            continue

        locus = re.match(r"<(f\w+)\.(\d+),[^A-Za-z]*([A-Za-z])[^>]*>\s+(.*)", raw)
        if not locus or locus[1] == WHEEL:
            continue

        text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", re.sub(r"<[^>]*>", " ", locus[4]))
        words = [word for word in re.split(r"[.,\s]+", text) if word]
        if words:
            lines.append(TextLine(locus[1], f"{locus[1]}.{locus[2]}", locus[3], "<%>" in locus[4], words))

    return lines, sections


def share(count: int, of: int) -> str:
    return f"{count} ({count / of * 100:.0f} %)" if of else "–"


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


def poisson_tail(seen: int, expected: float) -> float:
    return 1 - sum(math.exp(-expected) * expected**count / math.factorial(count) for count in range(seen))


@dataclass
class TextLine:
    page: str
    locus: str
    kind: str
    opens: bool
    words: list[str]


if __name__ == "__main__":
    main()
