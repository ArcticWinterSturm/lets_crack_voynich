"""
Machines derived from the labels, the sheet and the grammar of the word (RemoteFox, 2 Oct 2026)

Step 1, what the text does (run without arguments, or with labels / sheets / grammar / echo):
- labels: the first glyph, the front piece, the count of e and the back piece of a label against the words of
  the text (first word of a line, inside, last word, after a given closing glyph); which row of the seam table the
  beginning of a label fits; what the first glyph of a label says about the kind of thing, the place in the
  drawing, the neighbouring label, the rest of the label and the page, above the same labels shuffled inside the
  page and inside the section, with a planted signal next to every measure,
- sheets: how the favour of a piece splits among the line, the paragraph, the page, the sheet and the quire (bits
  above shuffling inside the next larger unit), for the beginning, the front piece, the count of e and the back
  piece; whether the favour of a sheet is the same row of back pieces turned or another choice,
- grammar: the table front piece x count of e x back piece: how full it is, which cells are missing against the
  margins and whether the missing cells lie on diagonals (two discs coupled) or follow classes (stops),
- echo: how long a front piece, a count of e and a back piece run in a line, against the line shuffled.

Step 3 (machines): ten encoders P1 to P10 written over the two discs of seventeen pieces and the counter of e
(scripts/slot_rings.py), measured like the family of ciphers (scripts/cipher_family.py) on one text of every
language group written in Latin letters, each with the measure of the property it is built on. The rows are
kept in machines_labels_rows.json as they come, so a broken run goes on where it stopped.

Step 3 (figures): one svg per machine in ../images/stroje/, built from scripts/figure_parts.py.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_labels.py
"""

from __future__ import annotations

import re
import sys
import json
import math
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from lm_gain import read_text
from collections import Counter
from facts import Context
from core_gain import gain
from core_gain import cores
from functools import lru_cache
from cipher_family import GAIN
from q_marker import PAGE_HEADER
from cipher_family import onset
from multiprocessing import Pool
from cipher_family import traces
from dataclasses import dataclass
from cipher_family import variety
from cipher_family import ranking
from syllable_id import syllabify
from collections import defaultdict
from lines import voynich_paragraphs
from figure_parts import INK
from figure_parts import svg
from figure_parts import SOFT
from figure_parts import PALE
from figure_parts import MARK
from figure_parts import BLUE
from figure_parts import RUST
from figure_parts import WOOD
from figure_parts import text
from figure_parts import GREEN
from figure_parts import wheel
from figure_parts import prism
from figure_parts import table
from figure_parts import arrow
from figure_parts import polar
from figure_parts import turning
from figure_parts import polygon
from mechanism_figures import aligned
from mechanism_figures import disc_tables

FRONT = re.compile(r"^(qo|o|q|d|y|s(?!h))?(ch|sh)?(ckh|cth|cph|cfh|k|t|p|f)?(ch|sh)?")
BACK = re.compile(r"(o|a)?(i{1,3})?(d)?(n|r|l|m|s)?(y)?$")
CLOCK = re.compile(r"<!(\d+):(\d+)>")
FIRST = re.compile(r"c[ktpf]h|ch|sh|i+|.")
KINDS = {"Ln": "figure", "Lt": "tube or water", "Lz": "zodiac figure", "Ls": "star", "La": "diagram", "L0": "plain", "Lc": "vessel", "Lf": "plant part", "Lp": "plant", "Lx": "other"}
PARTS = ("first glyph", "beginning", "front piece", "count of e", "back piece", "last glyph")
LEVELS = ("quire", "sheet", "page", "paragraph", "line")
SHUFFLES = 300
DRAWS = 40
PLANT = 0.3
DISC = 17
OUTPUT = 20000
SHEET = 300
PAGE = 150
LINE = 10
PARAGRAPH = 8
LABELS = 6
LISTED = 40
PAUSE = 0.3
VOWELS = "aeiouy"
TALL = ("k", "t", "p", "f")
PAUSED = ("ar", "al", "ol", "or")
ROWS = Path("machines_labels_rows.jsonl")
GRILLE = [[random.Random(7 * x + 1000 * y).random() < 2 / 3 for y in range(3 * DISC)] for x in range(DISC)]
MESSAGE = "aqua"
PHRASE = "aqua vite bis in die"
SOURCE = "latin_herbarium_egerton747"
FILES = {
    "P1": "popisky_01_popisek_nastavuje",
    "P2": "popisky_02_klidova_poloha",
    "P3": "popisky_03_vymeneny_kotouc",
    "P4": "popisky_04_pootoceny_kotouc",
    "P5": "popisky_05_setrvacnost",
    "P6": "popisky_06_zarazky",
    "P7": "popisky_07_mrizka",
    "P8": "popisky_08_prenos_e",
    "P9": "popisky_09_seznam_archu",
    "P10": "popisky_10_dve_sady",
}
TITLES = {
    "P1": "popisek říká, jak je kotouč natočený",
    "P2": "popisek je slovo psané z klidové polohy",
    "P3": "kotouč zadních kusů vyměněný na každém archu",
    "P4": "kotouč zadních kusů pootočený na každém archu",
    "P5": "přední kotouč se nevrací, točí se dál odtud, kde stojí",
    "P6": "tři kroužky na tyčce a zarážky mezi nimi",
    "P7": "mřížka s okénky položená na tabulce",
    "P8": "počet e jako přenos ze zadního kotouče",
    "P9": "seznam archu a kolo na ostatní slova",
    "P10": "dvě sady kotoučů, pro každou ruku jedna",
}
MATERIAL = {
    "P1": "Z čeho: deska z pergamenu nebo tenkého dřeva s popsanými kruhy a na ní menší kotouč na kolíku. Pohyblivá část: 1 (zelený kotouč).",
    "P2": "Z čeho: deska s popsanými kruhy, uprostřed přilepený kotouč, a tabulka švu na kousku pergamenu. Pohyblivá část: žádná.",
    "P3": "Z čeho: deska s kruhy a několik výměnných kotoučů z pergamenu, na každém zadní kusy v jiném pořadí. Pohyblivá část: 1 (kotouč, který se vymění).",
    "P4": "Z čeho: deska s popsanými kruhy a jeden kotouč na kolíku. Pohyblivá část: 1 (zelený kotouč).",
    "P5": "Z čeho: tři kotouče z pergamenu na jednom kolíku; horní nese zbytky slabik i zadní kusy. Pohyblivá část: 1 (modrý kotouč).",
    "P6": "Z čeho: dřevěná tyčka, tři navlečené kroužky s popsanými stranami a kolíčky mezi nimi. Pohyblivé části: 3 kroužky.",
    "P7": "Z čeho: tabulka na jednom listu a druhý list stejné velikosti s vyřezanými okénky. Pohyblivá část: 1 (mřížka).",
    "P8": "Z čeho: deska s kruhy, kotouč se značkou na kolíku a dva kamínky na počítání e. Pohyblivá část: 1 kotouč.",
    "P9": "Z čeho: seznam čtyřiceti slov, psaný pro každý arch znovu, a jedno kolo bez pohyblivých částí. Pohyblivá část: žádná.",
    "P10": "Z čeho: dvě kola stejné stavby, každé s jinými kusy; každý písař má své. Pohyblivá část: žádná.",
}
SETTING = {
    "P1": ({"key": 10}, {"key": 12}),
    "P2": ({}, {"before": "chedy", "inside": True}),
    "P3": ({"order": random.Random(3).sample(range(DISC), DISC)}, {"order": random.Random(8).sample(range(DISC), DISC)}),
    "P4": ({"key": 5}, {"key": 12}),
    "P5": ({}, {"last": 7, "inside": True}),
    "P6": ({}, {}),
    "P7": ({"shift": (0, 0)}, {"shift": (3, 11)}),
    "P8": ({"key": 5}, {"key": 12}),
    "P9": ({}, {}),
    "P10": ({}, {}),
}
NAMES = {
    "P1": ("popisek ot…", "popisek ok…"),
    "P2": ("v řádku", "jako popisky"),
    "P3": ("první arch", "další arch"),
    "P4": ("první arch", "další arch"),
    "P5": ("začátek řádku", "uvnitř řádku"),
    "P6": ("se zarážkami", "bez zarážek"),
    "P7": ("první arch", "další arch"),
    "P8": ("první arch", "další arch"),
    "P9": ("první arch", "další arch"),
    "P10": ("kolo ruky 1", "kolo ruky 2"),
}
NOTES = {
    "P1": [
        "Čtení zpět: popisek kresby řekne, kam kotouč natočit. Pak u každého slova: přední kus najdi v modrém kruhu, nad ním je začátek slabiky;",
        "zadní kus najdi na zeleném kotouči a jdi od něj ven do kruhu podle počtu e: tam je zbytek slabiky.",
        "!U jiné kresby začíná popisek jiným kusem, kotouč stojí jinde a tatáž slabika dostane jiný zadní kus.",
    ],
    "P2": [
        "Čtení zpět: začátek o-, qo-, y- před vysokým znakem zahoď, na konci řádku zahoď y přidané za -ar, -al, -ol, -or; zbytek se čte z kola.",
        "!Popisek a slovo v řádku se liší jen začátkem: popisek má vždycky o-, slovo v řádku to, co dá slovo před ním.",
        "Zápis slova AQUA žádný vysoký znak nemá, proto je pod ním ještě slovo ROSA: jako popisek, na začátku řádku a po slově na -y.",
    ],
    "P3": [
        "Čtení zpět: jako u P4, jen je třeba vědět, který kotouč byl na kterém archu nasazený.",
        "!Na dalším archu stojí tytéž zadní kusy v jiném pořadí: přední kus a počet e zůstanou, zadní kus se změní bez jakéhokoli řádu.",
    ],
    "P4": [
        "Čtení zpět: přední kus najdi v modrém kruhu, nad ním je začátek slabiky; zadní kus najdi na zeleném kotouči a jdi ven do kruhu podle počtu e.",
        "!Na dalším archu je kotouč pootočený: přední kus a počet e zůstanou, všechny zadní kusy se posunou o stejný počet míst.",
    ],
    "P5": [
        "Čtení zpět: u každého slova spočítej, o kolik míst je jeho přední kus od předního kusu slova před ním; tolikátý je začátek slabiky.",
        "!Tatáž slabika má uvnitř řádku jiný přední kus než na jeho začátku. Slabiky od samohlásky opakují přední kus slova před sebou.",
    ],
    "P6": [
        "Čtení zpět: přední kus dá začátek slabiky; pak spočítej, kolikátá otevřená poloha je nastavená, a tolikátý je zbytek slabiky.",
        "!Zarážky nic nenastavují, jen zavírají polohy. Bez nich padne slabika „qua“ na t + e + r, což rukopis nepíše (po e nestojí holé r).",
        "U předního kusu bez lavice a bez vysokého znaku je otevřených poloh jen 16, takže vzácnější zbytky slabik se v nich počítají dokola.",
    ],
    "P7": [
        "Čtení zpět: přilož mřížku stejně jako písař, najdi slovo v řádku jeho předního kusu a spočítej, kolikáté viditelné políčko to je.",
        "!Na dalším archu leží mřížka jinak: přední kus zůstane, ale tatáž slabika padne na jiné políčko, tedy na jiný počet e a jiný zadní kus.",
    ],
    "P8": [
        "Čtení zpět: jako u P4; leží-li zadní kus za značkou kotouče, jedno e se odečte.",
        "!Na dalším archu je kotouč pootočený a značka přenosu s ním: mění se zadní kus i počet e.",
    ],
    "P9": [
        "Čtení zpět: slovo se dvěma e se hledá v seznamu archu, ostatní se čtou z kola po slabikách.",
        "!Na dalším archu je jiný seznam: častá slova vyjdou jinak, slova psaná kolem stejně.",
    ],
    "P10": [
        "Čtení zpět: každé kolo čte, co jím bylo napsáno; je třeba vědět jen to, která ruka psala.",
        "!Tatáž slabika má u druhé ruky jiný přední i jiný zadní kus; počet e a pořadí, v jakém se slabikám kusy přidělují, zůstávají.",
    ],
}
MACHINES = {
    "P1": "the label sets the disc",
    "P2": "the label is a word from the rest position",
    "P3": "back disc exchanged every sheet",
    "P4": "back disc turned every sheet",
    "P5": "front disc turned on from where it stands",
    "P6": "stops between the rings",
    "P7": "grille laid over the table",
    "P8": "count of e as the carry of the back disc",
    "P9": "list of the sheet and a wheel",
    "P10": "two sets of discs, one for each hand",
}


@dataclass
class Row:
    page: str
    section: str
    hand: str
    quire: str
    sheet: str
    paragraph: int
    number: int
    kind: str
    mark: str
    clock: str
    words: list[str]


def main() -> None:
    rows = read_rows()
    wanted = sys.argv[1:] or ["labels", "sheets", "grammar", "echo"]
    rng = random.Random(1)
    if "labels" in wanted:
        labels(rows, rng)
    if "sheets" in wanted:
        sheets(rows, rng)
    if "grammar" in wanted:
        grammar(rows, rng)
    if "echo" in wanted:
        echo(rows, rng)
    if "machines" in wanted:
        machines([name for name in wanted if name in MACHINES])
    if "summary" in wanted or not sys.argv[1:]:
        summary(rows, rng)
    if "figures" in wanted:
        figures([name for name in wanted if name in MACHINES])
    if "samples" in wanted:
        samples()


def read_rows() -> list[Row]:
    """
    Every locus of the transliteration with its page, hand, sheet, paragraph, kind, the mark that opens the
    locus (@ a new unit, & the next label of a ring, + the next line) and the clock position, if it has one.
    """
    rows, page, paragraph, closed = [], None, 0, True
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = (header.group(1), dict(PAGE_VAR.findall(header.group(2))))
            closed = True
            continue
        locus = LOCUS.match(raw)
        if not locus or page is None:
            continue
        body = locus.group(6)
        words = [w for w in tokenize(re.sub(r"<![^>]*>", "", body)) if w and "?" not in w]
        kind = locus.group(4) + locus.group(5)
        if kind.startswith("P") and ("<%>" in body or locus.group(3) in "@*" or closed):
            paragraph += 1
            closed = False
        if kind.startswith("P") and "<$>" in body:
            closed = True
        clock = CLOCK.search(body)
        name, variables = page
        rows.append(Row(name, variables.get("I", "?"), variables.get("H", "?"), variables.get("Q", "?"), variables.get("Q", "?") + variables.get("B", "?"), paragraph, int(locus.group(2)), kind, locus.group(3), clock.group(1) if clock else "", words))
    return rows


def pieces(word: str) -> tuple[str, str, str, str, str, str]:
    """
    The first glyph, the beginning, the front piece, the count of e, the back piece and the last glyph of a
    word. The front piece is what the pattern of scripts/slot_rings.py takes from the start, the back piece what
    it takes from the end, and the count of e stands right before the back piece; a word that fits the pattern
    is cut exactly as there, a longer word keeps what lies between.
    """
    head = FRONT.match(word)
    rest = word[head.end() :]
    back = BACK.search(rest).group(0)
    middle = rest[: len(rest) - len(back)]
    glyphs = FIRST.findall(word)
    return glyphs[0], head.group(1) or "-", head.group(0) or "-", "e" * min(len(middle) - len(middle.rstrip("e")), 3) or "-", back or "-", glyphs[-1]


def exact(word: str) -> tuple[str, str, str] | None:
    head = FRONT.match(word)
    rest = word[head.end() :]
    back = BACK.search(rest).group(0)
    middle = rest[: len(rest) - len(back)]
    return (head.group(0), middle, back) if middle in ("", "e", "ee", "eee") else None


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(n / total * math.log2(n / total) for n in seen.values() if n)


def mutual(pairs: list) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    total = len(pairs)
    return sum(n / total * math.log2(n * total / (left[a] * right[b])) for (a, b), n in joint.items()) if total else 0.0


def divergence(a: Counter, b: Counter) -> float:
    """
    Jensen-Shannon divergence of two counted samples, in bits.
    """
    na, nb = sum(a.values()), sum(b.values())
    out = 0.0
    for key in set(a) | set(b):
        p, q = a[key] / na, b[key] / nb
        m = (p + q) / 2
        out += (p * math.log2(p / m) if p else 0) / 2 + (q * math.log2(q / m) if q else 0) / 2
    return out


def distance(mine: list, other: list, rng: random.Random) -> tuple[float, float]:
    """
    The divergence of two samples drawn to the same size, and the divergence two such samples of the second
    list have from each other (the floor that the size alone gives).
    """
    size = min(len(mine), len(other))
    between, floor = [], []
    for _ in range(DRAWS):
        between.append(divergence(Counter(rng.choices(mine, k=size)), Counter(rng.choices(other, k=size))))
        floor.append(divergence(Counter(rng.choices(other, k=size)), Counter(rng.choices(other, k=size))))
    return statistics.mean(between), statistics.mean(floor)


def above(groups: list[list[tuple]], rng: random.Random, shuffles: int = SHUFFLES) -> tuple[float, float, float, float]:
    """
    The bits the two sides of the pairs share, above the second side shuffled inside every group: the bits,
    the mean of the shuffles, standard deviations above them and the share of the shuffles at least as high.
    """
    real = mutual([pair for group in groups for pair in group])
    mixed = []
    for _ in range(shuffles):
        dealt = []
        for group in groups:
            seconds = [b for _, b in group]
            rng.shuffle(seconds)
            dealt += [(a, s) for (a, _), s in zip(group, seconds)]
        mixed.append(mutual(dealt))
    mean, spread = statistics.mean(mixed), statistics.pstdev(mixed) or 1e-9
    return real, mean, (real - mean) / spread, sum(m >= real for m in mixed) / shuffles


def show(name: str, result: tuple[float, float, float, float], note: str = "") -> None:
    real, mean, sd, p = result
    print(f"     {name:<58} {real:6.3f} bits, shuffled {mean:6.3f}, above {real - mean:+6.3f} ({sd:+5.1f} sd, p {p:.3f}){note}", flush=True)


def labels(rows: list[Row], rng: random.Random) -> None:
    found = [row for row in rows if row.kind.startswith("L") and row.words and len(FIRST.findall(row.words[0])) >= 2]
    print(f"\n== LABELS: {len(found)} labels of two glyphs or more (the first word of each); {sum(1 for row in found if exact(row.words[0]))} fit front + e + back exactly")
    print("   labels by section, hand and kind: " + ", ".join(f"{s}/{h}/{KINDS.get(k, k)} {n}" for (s, h, k), n in sorted(Counter((row.section, row.hand, row.kind) for row in found).items())))
    seen = Counter(pieces(row.words[0])[0] for row in found)
    print("   first glyph of a label: " + "  ".join(f"{g} {n / len(found):.1%}" for g, n in seen.most_common(12)))
    for hand, kinds in (("1", "P"), ("2", "P"), ("4", "PCR")):
        mine = [pieces(row.words[0]) for row in found if row.hand == hand]
        text = [row for row in rows if row.hand == hand and row.kind[0] in kinds and len(row.words) >= 3]
        classes = {
            "first word of a line": [pieces(row.words[0]) for row in text],
            "inside a line": [pieces(w) for row in text for w in row.words[1:-1]],
            "last word of a line": [pieces(row.words[-1]) for row in text],
        }
        for glyph in "ynlr":
            classes[f"after -{glyph}"] = [pieces(b) for row in text for a, b in zip(row.words, row.words[1:]) if a.endswith(glyph)]
        classes["after another glyph"] = [pieces(b) for row in text for a, b in zip(row.words, row.words[1:]) if a[-1] not in "ynlr"]
        print(f"\n   hand {hand}: {len(mine)} labels against {sum(len(row.words) for row in text)} words of text in {len(text)} lines ({'paragraphs' if kinds == 'P' else 'paragraphs, circles and rays'})")
        print(f"     divergence of the label from each place in the text, bits (in brackets what two samples of that place differ by); * marks the nearest")
        print(f"     {'':<24}" + "".join(f"{part:>22}" for part in PARTS))
        table = {name: [distance([m[k] for m in mine], [w[k] for w in words], rng) for k in range(len(PARTS))] for name, words in classes.items() if len(words) >= 60}
        for name, cells in table.items():
            marks = ["*" if all(cells[k][0] - cells[k][1] <= other[k][0] - other[k][1] for other in table.values()) else " " for k in range(len(PARTS))]
            print(f"     {name:<24}" + "".join(f"{f'{d:.3f} ({f:.3f}){m}':>22}" for (d, f), m in zip(cells, marks)))
        for k in (1, 3, 4):
            shares = Counter(m[k] for m in mine)
            print(f"     {PARTS[k]} of the labels: " + "  ".join(f"{v} {n / len(mine):.0%}" for v, n in shares.most_common(8)))
            for name in ("first word of a line", "inside a line", "last word of a line"):
                there = Counter(w[k] for w in classes[name])
                print(f"        {name:<22} " + "  ".join(f"{v} {there[v] / len(classes[name]):.0%}" for v, _ in shares.most_common(8)))
        seam(mine, text, rng)
    relations(found, rows, rng)


def seam(mine: list[tuple], text: list[Row], rng: random.Random) -> None:
    """
    Which row of the seam table the beginning of a label fits: the beginnings of the words whose front piece has
    a tall glyph and no bench before it, after every closing glyph and at the start of a line.
    """
    tall = lambda word: bool(re.match(r"^(qo|o|q|d|y|s(?!h))?(k|t|p|f)", word))
    rows = defaultdict(list)
    for row in text:
        if tall(row.words[0]):
            rows["start of a line"].append(pieces(row.words[0])[1])
        for a, b in zip(row.words, row.words[1:]):
            if tall(b):
                rows[f"after -{a[-1]}"].append(pieces(b)[1])
    own = [m[1] for m in mine if re.match(r"^(qo|o|q|d|y|s(?!h))?(k|t|p|f)", m[2].replace("-", ""))]
    if len(own) < 30:
        return
    shares = Counter(own)
    order = [v for v, _ in Counter(b for values in rows.values() for b in values).most_common(6)]
    print(f"     the seam: beginnings before a tall glyph ({len(own)} labels); a row of the table per closing glyph of the word before")
    print(f"        {'':<20}" + "".join(f"{v:>6}" for v in order) + "      n   divergence from the labels (floor)")
    print(f"        {'labels':<20}" + "".join(f"{shares[v] / len(own):>6.0%}" for v in order) + f"{len(own):>7}")
    scored = []
    for name, values in sorted(rows.items(), key=lambda item: -len(item[1])):
        if len(values) < 40:
            continue
        d, floor = distance(own, values, rng)
        scored.append((d - floor, name))
        there = Counter(values)
        print(f"        {name:<20}" + "".join(f"{there[v] / len(values):>6.0%}" for v in order) + f"{len(values):>7}   {d:.3f} ({floor:.3f})")
    print("        nearest rows: " + ", ".join(f"{name} ({value:+.3f})" for value, name in sorted(scored)[:3]))


def relations(found: list[Row], rows: list[Row], rng: random.Random) -> None:
    """
    What the first glyph of a label says about the kind of thing, the place in the drawing, the label next to
    it, the rest of the same label and the page. Every measure three times: on the manuscript, with the first
    glyphs shuffled (the zero) and with a planted signal (PLANT of the labels take a first glyph set by the
    other side).
    """
    common = {g for g, n in Counter(pieces(row.words[0])[0] for row in found).items() if n >= 15}
    first = lambda row: pieces(row.words[0])[0] if pieces(row.words[0])[0] in common else "other"
    by_page = defaultdict(list)
    for row in found:
        by_page[row.page].append(row)
    by_section = defaultdict(list)
    for row in found:
        by_section[(row.section, row.hand)].append(row)
    order = {id(row): n for group in by_page.values() for n, row in enumerate(group)}
    third = lambda row: min(2, 3 * order[id(row)] // len(by_page[row.page]))
    quarter = lambda row: (int(row.clock) % 12) // 3 if row.clock else None
    text_back = {}
    for page in {row.page for row in found}:
        words = [pieces(w)[4] for row in rows if row.page == page and row.kind[0] in "PCR" for w in row.words]
        if len(words) >= 40:
            text_back[page] = Counter(words).most_common(1)[0][0]
    print(f"\n   what the first glyph of a label says, bits above the first glyphs shuffled (labels with a rare first glyph count as 'other'; {SHUFFLES} shuffles)")
    print(f"     the first glyph of a label carries {entropy(Counter(first(row) for row in found)):.2f} bits; the first glyph of a word inside a line of the text {entropy(Counter(pieces(w)[0] if pieces(w)[0] in common else 'other' for row in rows if row.kind.startswith('P') for w in row.words[1:-1])):.2f} bits")
    tests = [
        ("the kind of thing", lambda row: row.kind, None),
        ("the third of the page it stands in (order of the transliteration)", third, None),
        ("the quarter of the ring (clock position)", quarter, None),
        ("opens a ring or goes on in it (zodiac)", lambda row: row.mark if row.kind == "Lz" else None, None),
        ("the commonest back piece of the text of its page", lambda row: text_back.get(row.page), None),
        ("its own tall glyph", lambda row: FRONT.match(row.words[0]).group(3) or "-", None),
        ("its own count of e", lambda row: pieces(row.words[0])[3], None),
        ("its own back piece", lambda row: pieces(row.words[0])[4], None),
        ("its own last glyph", lambda row: pieces(row.words[0])[5], None),
    ]
    for scope, groups in (("page", by_page), ("section and hand", by_section)):
        print(f"     shuffled inside the {scope}:")
        for name, side, _ in tests:
            pairs = [[(side(row), first(row)) for row in group if side(row) is not None] for group in groups.values()]
            pairs = [group for group in pairs if len(group) > 1]
            if sum(len(group) for group in pairs) < 60 or all(len({a for a, _ in group}) == 1 for group in pairs):
                continue
            show(f"{name} ({sum(len(g) for g in pairs)} labels)", above(pairs, rng))
            show("   planted", above(planted(pairs, rng), rng, 60))
    for hand in "12":
        text = [row for row in rows if row.hand == hand and row.kind.startswith("P") and len(row.words) >= 3]
        for name, side in (("tall glyph", lambda w: FRONT.match(w).group(3) or "-"), ("count of e", lambda w: pieces(w)[3]), ("back piece", lambda w: pieces(w)[4])):
            pages = defaultdict(list)
            for row in text:
                pages[row.page] += [(side(w), pieces(w)[0] if pieces(w)[0] in common else "other") for w in row.words[1:-1]]
            show(f"for comparison, words inside the lines of hand {hand}: own {name}", above(list(pages.values()), rng, 20))
    print("     the label before it (pairs of labels that follow each other on a page with no text between):")
    chains = defaultdict(list)
    for a, b in zip(found, found[1:]):
        if a.page == b.page and b.number - a.number == 1:
            chains[a.page].append((a, b))
    for name, side in (("last glyph of the label before -> first glyph", lambda row: pieces(row.words[0])[5]), ("first glyph of the label before -> first glyph", first), ("back piece of the label before -> first glyph", lambda row: pieces(row.words[0])[4])):
        pairs = [[(side(a), first(b)) for a, b in group] for group in chains.values() if len(group) > 1]
        show(f"{name} ({sum(len(g) for g in pairs)} pairs)", above(pairs, rng))
        show("   planted", above(planted(pairs, rng), rng, 60))
    for hand in "12":
        text = [row for row in rows if row.hand == hand and row.kind.startswith("P") and len(row.words) >= 3]
        pages = defaultdict(list)
        for row in text:
            pages[row.page] += [(pieces(a)[5], pieces(b)[0]) for a, b in zip(row.words, row.words[1:])]
        show(f"for comparison, the text of hand {hand}: last glyph -> first glyph of the next word", above(list(pages.values()), rng, 20))
    print("     the page as a setting: do the labels of one page share the first glyph?")
    for part, k in (("first glyph", 0), ("beginning", 1), ("back piece", 4), ("count of e", 3)):
        value = (lambda row, k=k: first(row)) if k == 0 else (lambda row, k=k: pieces(row.words[0])[k])
        groups = [[(row.page, value(row)) for row in group] for group in by_section.values() if len({row.page for row in group}) > 1]
        show(f"page -> {part} of its labels, shuffled inside the section", above(groups, rng))
        if k == 0:
            show("   planted", above(planted(groups, rng), rng, 60))
        sheets_of = [[(row.sheet, value(row)) for row in group] for group in by_section.values() if len({row.sheet for row in group}) > 1]
        show(f"sheet -> {part} of its labels, shuffled inside the section", above(sheets_of, rng))
    same = [sum(first(a) == first(b) for i, a in enumerate(group) for b in group[i + 1 :]) / max(1, len(group) * (len(group) - 1) // 2) for group in by_page.values() if len(group) >= 5]
    print(f"     pairs of labels of one page with the same first glyph: {statistics.mean(same):.1%} over {len(same)} pages with five labels or more")
    mixed = []
    for _ in range(SHUFFLES):
        rates = []
        for group in by_section.values():
            glyphs = [first(row) for row in group]
            rng.shuffle(glyphs)
            at = 0
            sizes = Counter(row.page for row in group)
            for page, size in sizes.items():
                part = glyphs[at : at + size]
                at += size
                if size >= 5:
                    rates.append(sum(a == b for i, a in enumerate(part) for b in part[i + 1 :]) / (size * (size - 1) // 2))
        mixed.append(statistics.mean(rates))
    print(f"        the same labels dealt to the pages of their section at random: {statistics.mean(mixed):.1%} (sd {statistics.pstdev(mixed):.1%}), as high in {sum(m >= statistics.mean(same) for m in mixed)} of {SHUFFLES}")
    for hand in "12":
        text = [[(row.page, pieces(w)[0] if pieces(w)[0] in common else "other") for row in rows if row.hand == hand and row.section == section and row.kind.startswith("P") for w in row.words] for section in "HBPST"]
        show(f"for comparison, page -> first glyph of the words of the text, hand {hand}", above([g for g in text if g], rng, 20))


def planted(groups: list[list[tuple]], rng: random.Random) -> list[list[tuple]]:
    """
    The same pairs with a signal put in: PLANT of the second sides are replaced by a glyph the first side sets.
    """
    values = sorted({str(a) for group in groups for a, _ in group})
    glyphs = ["o", "d", "y", "s", "ch"]
    code = {value: glyphs[n % len(glyphs)] for n, value in enumerate(values)}
    return [[(a, code[str(a)] if rng.random() < PLANT else b) for a, b in group] for group in groups]


def nested(words: list[tuple], rng: random.Random, shuffles: int = 12) -> list[tuple[float, float]]:
    """
    How many bits each level knows about a value beyond the level above it: the bits the unit shares with the
    value minus the same with the values shuffled inside the next larger unit. The words are tuples (value,
    hand, quire, sheet, page, paragraph, line). Returns the bits and the spread of the shuffles per level.
    """
    out = []
    for level in range(len(LEVELS)):
        unit, parent = level + 2, level + 1
        real = mutual([(w[unit], w[0]) for w in words])
        groups = defaultdict(list)
        for w in words:
            groups[w[parent]].append(w)
        mixed = []
        for _ in range(shuffles):
            dealt = []
            for group in groups.values():
                values = [w[0] for w in group]
                rng.shuffle(values)
                dealt += [(w[unit], v) for w, v in zip(group, values)]
            mixed.append(mutual(dealt))
        out.append((real - statistics.mean(mixed), statistics.pstdev(mixed)))
    return out


def tagged(rows: list[Row], hands: str, part: int) -> list[tuple]:
    out = []
    for n, row in enumerate(rows):
        if row.hand in hands and row.kind.startswith("P"):
            for word in row.words:
                value = word if part < 0 else pieces(word)[part]
                out.append((value, row.hand, row.hand + row.quire, row.hand + row.sheet, row.page, row.paragraph, n))
    return out


def sheets(rows: list[Row], rng: random.Random) -> None:
    print("\n== SHEETS: how often each part of the word turns")
    print("   bits a unit knows about the part beyond the unit above it (above the part shuffled inside that larger unit); in brackets the spread of the shuffles")
    names = (("beginning", 1), ("front piece", 2), ("count of e", 3), ("back piece", 4), ("whole word", -1))
    for hands in ("1", "2", "3", "123"):
        sample = tagged(rows, hands, 4)
        units = [len({w[k] for w in sample}) for k in range(2, 7)]
        print(f"\n   hand {hands}: {len(sample)} words in {units[0]} quires, {units[1]} sheets, {units[2]} pages, {units[3]} paragraphs, {units[4]} lines")
        print(f"     {'':<14}{'bits of the part':>18}" + "".join(f"{level:>18}" for level in LEVELS) + f"{'all levels':>14}")
        for name, part in names:
            words = tagged(rows, hands, part)
            levels = nested(words, rng)
            print(f"     {name:<14}{entropy(Counter(w[0] for w in words)):>18.2f}" + "".join(f"{f'{value:+.3f} ({spread:.3f})':>18}" for value, spread in levels) + f"{sum(value for value, _ in levels):>14.3f}")
    words = tagged(rows, "123", 4)
    mixed = list(words)
    values = [w[0] for w in mixed]
    by_hand = defaultdict(list)
    for n, w in enumerate(words):
        by_hand[w[1]].append(n)
    for group in by_hand.values():
        dealt = [values[n] for n in group]
        rng.shuffle(dealt)
        for n, v in zip(group, dealt):
            values[n] = v
    zero = [(v, *w[1:]) for v, w in zip(values, words)]
    print("\n   controls on the back piece, hands 1 to 3")
    print(f"     {'shuffled inside the hand':<44}" + "".join(f"{value:>+9.3f}" for value, _ in nested(zero, rng)) + "   (quire, sheet, page, paragraph, line)")
    for level, name in ((3, "sheet"), (5, "paragraph")):
        favourite = {}
        dealt = []
        for w in zero:
            favourite.setdefault(w[level], rng.choice(["y", "dy", "aiin", "ol", "ar"]))
            dealt.append((favourite[w[level]] if rng.random() < 0.2 else w[0], *w[1:]))
        print(f"     {f'planted: a fifth of the words take the favourite of the {name}':<44}"[:44].ljust(44) + "".join(f"{value:>+9.3f}" for value, _ in nested(dealt, rng)) + f"   ({name} planted)")
    turn_or_exchange(rows, rng)
    two_sets(rows, rng)
    blocks(rng)


def shares_of(units: list[list[str]], pieces_wanted: list[str]) -> list[list[float]]:
    out = []
    for unit in units:
        seen = Counter(unit)
        out.append([seen[p] / len(unit) for p in pieces_wanted])
    return out


def rank_correlation(a: list[float], b: list[float]) -> float:
    ra = {i: r for r, i in enumerate(sorted(range(len(a)), key=lambda i: a[i]))}
    rb = {i: r for r, i in enumerate(sorted(range(len(b)), key=lambda i: b[i]))}
    n = len(a)
    return 1 - 6 * sum((ra[i] - rb[i]) ** 2 for i in range(n)) / (n * (n * n - 1))


def turn_profile(units: list[list[str]]) -> dict[str, float]:
    """
    Is the favour of a unit the same row of pieces turned, another disc, or the same disc with other weights?
    Units are lists of back pieces. Returns: the mean rank correlation of the shares of two units; the share of
    pairs of units with the same commonest piece; how far two units are apart with the pieces in place and with
    the shares of each sorted by size (a turned or exchanged disc keeps the sorted shares and moves the pieces);
    the bits the unit knows about the piece.
    """
    stock = [p for p, _ in Counter(p for unit in units for p in unit).most_common(DISC)]
    shares = shares_of(units, stock)
    pairs = [(a, b) for i, a in enumerate(shares) for b in shares[i + 1 :]]
    placed = statistics.mean(sum(abs(x - y) for x, y in zip(a, b)) / 2 for a, b in pairs)
    sorted_ = statistics.mean(sum(abs(x - y) for x, y in zip(sorted(a), sorted(b))) / 2 for a, b in pairs)
    top = statistics.mean(max(range(len(a)), key=a.__getitem__) == max(range(len(b)), key=b.__getitem__) for a, b in pairs)
    best = {"rank": statistics.mean(rank_correlation(a, b) for a, b in pairs), "top": top, "placed": placed, "sorted": sorted_}
    best["bits"] = mutual([(n, p) for n, unit in enumerate(units) for p in unit])
    return best


def turned(units: list[list[str]], mode: str, rng: random.Random) -> list[list[str]]:
    """
    The same units written anew from the common shares of the pieces, with a disc of the DISC commonest pieces
    that is turned to a random place for every unit (turn), exchanged for another order (exchange), or kept
    in place while every piece gets its own favour in the unit (weights, as strong as in the units given).
    """
    stock = [p for p, _ in Counter(p for unit in units for p in unit).most_common(DISC)]
    everything = [p for unit in units for p in unit if p in stock]
    weights = Counter(everything)
    out = []
    for unit in units:
        size = len(unit)
        if mode == "weights":
            here = Counter(p for p in unit if p in stock)
            out.append(rng.choices(stock, [here[p] + 0.5 for p in stock], k=size))
            continue
        order = list(range(len(stock)))
        if mode == "turn":
            key = rng.randrange(len(stock))
            order = [(i + key) % len(stock) for i in order]
        elif mode == "small turn":
            key = rng.choice((-1, 0, 1))
            order = [(i + key) % len(stock) for i in order]
        elif mode == "exchange":
            rng.shuffle(order)
        elif mode == "insert":
            moved = rng.sample(range(len(stock)), 4)
            dealt = moved[:]
            rng.shuffle(dealt)
            for a, b in zip(moved, dealt):
                order[a] = b
        drawn = rng.choices(range(len(stock)), [weights[p] for p in stock], k=size)
        out.append([stock[order[i]] for i in drawn])
    return out


def turn_or_exchange(rows: list[Row], rng: random.Random) -> None:
    print("\n   is the favour of a sheet the same row of back pieces turned, another disc, or other weights on the same disc?")
    print("     rank: mean rank correlation of the shares of two sheets; top: pairs of sheets with the same commonest piece;")
    print("     placed / sorted: half the summed difference of the shares of two sheets with the pieces in place / with the shares sorted by size; bits: sheet -> piece")
    print(f"     {'':<52}{'rank':>8}{'top':>8}{'placed':>9}{'sorted':>9}{'bits':>8}")
    for hand in "123":
        for part, name in ((4, "back piece"), (2, "front piece"), (3, "count of e")):
            by_sheet = defaultdict(list)
            for row in rows:
                if row.hand == hand and row.kind.startswith("P"):
                    by_sheet[row.sheet] += [pieces(w)[part] for w in row.words]
            units = [unit for unit in by_sheet.values() if len(unit) >= 300]
            real = turn_profile(units)
            print(f"     {f'hand {hand}, {name}, {len(units)} sheets of 300 words or more':<52}{real['rank']:>8.2f}{real['top']:>8.0%}{real['placed']:>9.3f}{real['sorted']:>9.3f}{real['bits']:>8.3f}")
            if part != 4:
                continue
            pool = [p for unit in units for p in unit]
            dealt, at = [], 0
            rng.shuffle(pool)
            for unit in units:
                dealt.append(pool[at : at + len(unit)])
                at += len(unit)
            for label, made in (("the pieces dealt to the sheets at random", dealt), ("planted: disc turned to a random place per sheet", turned(units, "turn", rng)), ("planted: disc turned by one place or none", turned(units, "small turn", rng)), ("planted: another disc per sheet (pieces exchanged)", turned(units, "exchange", rng)), ("planted: four pieces of the disc exchanged", turned(units, "insert", rng)), ("planted: same disc, own weights per sheet", turned(units, "weights", rng))):
                made = turn_profile(made)
                print(f"     {'   ' + label:<52}{made['rank']:>8.2f}{made['top']:>8.0%}{made['placed']:>9.3f}{made['sorted']:>9.3f}{made['bits']:>8.3f}")


def sorted_apart(a: list[str], b: list[str], rng: random.Random) -> tuple[float, float]:
    """
    How far two samples are apart with the pieces in place and with the shares of each sorted by size, both
    drawn to the same number of words. Two sets of discs fed alike keep the sorted shares and move the pieces.
    """
    size = min(len(a), len(b))
    placed, by_size = [], []
    for _ in range(10):
        x, y = Counter(rng.sample(a, size)), Counter(rng.sample(b, size))
        placed.append(sum(abs(x[k] - y[k]) for k in set(x) | set(y)) / (2 * size))
        left, right = sorted(x.values(), reverse=True), sorted(y.values(), reverse=True)
        longer = max(len(left), len(right))
        left, right = left + [0] * (longer - len(left)), right + [0] * (longer - len(right))
        by_size.append(sum(abs(m - n) for m, n in zip(left, right)) / (2 * size))
    return statistics.mean(placed), statistics.mean(by_size)


def two_sets(rows: list[Row], rng: random.Random) -> None:
    print("\n   are the hands the same machine with another set of discs? half the summed difference of the shares, pieces in place / shares sorted by size")
    print(f"     {'':<40}{'front piece':>20}{'count of e':>20}{'back piece':>20}")
    words = {hand: [pieces(w) for row in rows if row.hand == hand and row.kind.startswith("P") for w in row.words] for hand in "123"}
    pairs = [("hand 1 against hand 2", words["1"], words["2"]), ("hand 1 against hand 3", words["1"], words["3"]), ("hand 2 against hand 3", words["2"], words["3"])]
    for hand in "123":
        pages = sorted({row.page for row in rows if row.hand == hand and row.kind.startswith("P")})
        halves = [[pieces(w) for row in rows if row.hand == hand and row.kind.startswith("P") and pages.index(row.page) % 2 == k for w in row.words] for k in (0, 1)]
        pairs.append((f"hand {hand}, odd pages against even pages", halves[0], halves[1]))
    for name, a, b in pairs:
        cells = [sorted_apart([w[k] for w in a], [w[k] for w in b], rng) for k in (2, 3, 4)]
        print(f"     {name:<40}" + "".join(f"{f'{placed:.3f} / {by_size:.3f}':>20}" for placed, by_size in cells))


def blocks(rng: random.Random) -> None:
    """
    The same split on real texts: the last two letters of a word as its back piece, blocks of 1100 words as
    sheets, of 275 as pages, of 10 as lines. One text of every language group.
    """
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    found = []
    for name in sorted(groups.values()):
        plain = [w for w in read_text(name) if w][:22000]
        if len(plain) < 22000:
            continue
        words = [(w[-2:], 0, i // 4400, i // 1100, i // 275, i // 70, i // 10) for i, w in enumerate(plain)]
        found.append([value for value, _ in nested(words, rng, 4)])
    print(f"\n   the same split on {len(found)} real texts (one per language group): the last two letters of the word; blocks of 4400, 1100, 275, 70 and 10 words stand for the quire, sheet, page, paragraph and line")
    for k, level in enumerate(LEVELS):
        column = sorted(row[k] for row in found)
        print(f"     {level:<10} median {statistics.median(column):+.3f}, 5 % {column[len(column) // 20]:+.3f}, 95 % {column[-1 - len(column) // 20]:+.3f}")


def grammar(rows: list[Row], rng: random.Random) -> None:
    print("\n== GRAMMAR: the table front piece x count of e x back piece")
    for hands in ("1", "2", "3", "123"):
        words = [exact(w) for row in rows if row.hand in hands and row.kind.startswith("P") for w in row.words]
        fit = [w for w in words if w and len(w[1]) < 3]
        front = [p for p, _ in Counter(w[0] for w in fit).most_common(DISC)]
        back = [p for p, _ in Counter(w[2] for w in fit).most_common(DISC)]
        inside = [w for w in fit if w[0] in front and w[2] in back]
        cells = Counter(inside)
        total = len(inside)
        f, e, b = Counter(w[0] for w in inside), Counter(w[1] for w in inside), Counter(w[2] for w in inside)
        expected = {(x, y, z): f[x] * e[y] * b[z] / total**2 for x in front for y in ("", "e", "ee") for z in back}
        likely = [cell for cell, value in expected.items() if value >= 5]
        missing = [cell for cell in likely if cells[cell] == 0]
        rare = [cell for cell in likely if 0 < cells[cell] <= expected[cell] / 5]
        print(f"\n   hand {hands}: {len(words)} words, {len(fit)} fit exactly, {total} of them inside the {DISC} commonest front and back pieces")
        print(f"     front disc: {' '.join(p or '-' for p in front)}")
        print(f"     back disc:  {' '.join(p or '-' for p in back)}")
        print(f"     cells of the table {DISC} x 3 x {DISC} = {len(expected)}: used {len(cells)} ({len(cells) / len(expected):.0%}); used at least five times {sum(n >= 5 for n in cells.values())}")
        print(f"     cells where the margins promise five words or more: {len(likely)}; of them empty {len(missing)}, at most a fifth of the promise {len(rare)}, so closed or nearly closed {(len(missing) + len(rare)) / len(likely):.0%}")
        plane = Counter((w[0], w[2]) for w in inside)
        promised = {(x, z): f[x] * b[z] / total for x in front for z in back}
        closed = {cell for cell, value in promised.items() if value >= 5 and plane[cell] <= value / 5}
        open_ = {cell for cell, value in promised.items() if value >= 5 and plane[cell] > value / 5}
        print(f"     plane front x back ({DISC * DISC} cells): used {len(plane)}; promised five or more {len(closed) + len(open_)}, of them closed (at most a fifth) {len(closed)} = {len(closed) / (len(closed) + len(open_)):.0%}")
        for name, a, c, first, second in (("count of e x back piece", 1, 2, ("", "e", "ee"), back), ("front piece x count of e", 0, 1, front, ("", "e", "ee"))):
            pair = Counter((w[a], w[c]) for w in inside)
            left, right = Counter(w[a] for w in inside), Counter(w[c] for w in inside)
            print(f"     {name}, times what the margins promise (. = promise under five):")
            print(f"        {'':<6}" + "".join(f"{p or '-':>6}" for p in second))
            for x in first:
                line = []
                for z in second:
                    promise = left[x] * right[z] / total
                    line.append(f"{pair[(x, z)] / promise:>6.1f}" if promise >= 5 else f"{'.':>6}")
                print(f"        {x or '-':<6}" + "".join(line))
        if hands != "123":
            continue
        print("     plane front x back, times what the margins promise (. = promise under five; 0.0 to 0.2 is closed):")
        print(f"        {'':<6}" + "".join(f"{p or '-':>6}" for p in back))
        for x in front:
            print(f"        {x or '-':<6}" + "".join(f"{plane[(x, z)] / promised[(x, z)]:>6.1f}" if promised[(x, z)] >= 5 else f"{'.':>6}" for z in back))
        print("     closed cells by front piece: " + "; ".join(f"{x or '-'}: {' '.join(z or '-' for z in back if (x, z) in closed) or 'none'}" for x in front))
        structure(front, back, closed, open_, rng)
        shut = {cell for cell in likely if cells[cell] <= expected[cell] / 5}
        by_rule = Counter(ruled(*cell) for cell in likely)
        hit = Counter(ruled(*cell) for cell in shut)
        print(f"     three stops against the {len(likely)} cells the margins promise five words or more ({len(shut)} of them closed):")
        for rule, name in (("1", "a count of e needs a tall glyph or a bench before it"), ("2", "after e the back piece starts with o or d, or is y or s"), ("3", "a bare closing glyph or nothing needs a bare front piece")):
            words_in = sum(cells[cell] for cell in likely if ruled(*cell) == rule)
            promise = sum(expected[cell] for cell in likely if ruled(*cell) == rule)
            print(f"        stop {rule}, {name}: covers {by_rule[rule]} cells, {hit[rule]} of them closed; {words_in} words stand there against {promise:.0f} promised ({words_in / promise:.2f})")
        covered = sum(hit[r] for r in "123")
        print(f"        the three stops cover {covered} of the {len(shut)} closed cells ({covered / len(shut):.0%}); of the {sum(by_rule[r] for r in '123')} cells they close, {covered} are closed in the manuscript ({covered / sum(by_rule[r] for r in '123'):.0%})")
        left = sorted((cell for cell in shut if not ruled(*cell)), key=lambda cell: -expected[cell])[:14]
        print("        the largest closed cells no stop covers (front, e, back: words against the promise): " + "; ".join(f"{x or '-'}+{y or '-'}+{z or '-'} {cells[(x, y, z)]}/{expected[(x, y, z)]:.0f}" for x, y, z in left))
        whole = len(expected)
        print(f"        over the whole table of {whole} cells the stops close {sum(bool(ruled(*cell)) for cell in expected)} ({sum(bool(ruled(*cell)) for cell in expected) / whole:.0%}); the manuscript uses {len(cells)} cells, {sum(1 for cell in cells if not ruled(*cell))} of them open by the stops; words in cells closed by the stops: {sum(n for cell, n in cells.items() if ruled(*cell)) / total:.1%}")


def structure(front: list[str], back: list[str], closed: set, open_: set, rng: random.Random) -> None:
    """
    Do the closed cells lie on diagonals (two discs coupled: every front piece has the same number of closed
    back pieces and its neighbour has them moved by one place), in blocks (classes of front pieces closed for
    the same back pieces, the work of stops), or scattered (words taken from one list)? Two numbers tell them
    apart: the spread of the count of closed cells per front piece, and how much two front pieces share their
    closed back pieces. Next to the manuscript the same count of closed cells laid as a band, as classes and at
    random.
    """
    known = sorted(closed | open_)
    counts = [sum((x, z) in closed for z in back) for x in front]
    print(f"     closed cells per front piece: {' '.join(str(n) for n in counts)}")
    print(f"     {'':<52}{'spread of the count per front piece':>38}{'two front pieces share their closed pieces':>46}")
    print(f"     {'manuscript':<52}{statistics.pstdev(counts):>38.1f}{overlap(front, back, closed):>46.2f}")
    width = max(1, round(len(closed) / len(front)))
    band = {(x, back[(i + k) % len(back)]) for i, x in enumerate(front) for k in range(width)}
    made = {"planted: band (two discs coupled)": [band], "planted: two classes of front pieces, stops": [], "the same number of closed cells laid at random": []}
    for _ in range(20):
        pool = back[:]
        rng.shuffle(pool)
        order = front[:]
        rng.shuffle(order)
        few, many = order[: len(front) // 3], order[len(front) // 3 :]
        wide = min(len(back) - 3, max(4, (len(closed) - 3 * len(many)) // len(few)))
        made["planted: two classes of front pieces, stops"].append({(x, z) for x in many for z in pool[:3]} | {(x, z) for x in few for z in pool[3 : 3 + wide]})
        made["the same number of closed cells laid at random"].append(set(rng.sample(known, len(closed))))
    for name, tables in made.items():
        spreads = [statistics.pstdev([sum((x, z) in cells for z in back) for x in front]) for cells in tables]
        print(f"     {name:<52}{statistics.mean(spreads):>38.1f}{statistics.mean(overlap(front, back, cells) for cells in tables):>46.2f}")


def overlap(front: list[str], back: list[str], closed: set) -> float:
    sets = [{z for z in back if (x, z) in closed} for x in front]
    sets = [s for s in sets if s]
    return statistics.mean(len(a & b) / min(len(a), len(b)) for i, a in enumerate(sets) for b in sets[i + 1 :])


def ruled(front: str, count: str, back: str) -> str:
    """
    Which of the three stops closes a cell: (1) a count of e needs a tall glyph or a bench before it, (2) after
    e the back piece starts with o or d or is y or s, (3) a bare closing glyph or nothing at all needs a bare
    front piece. Returns "" for an open cell.
    """
    bare_front = not re.search(r"[ktpfh]$", front)
    if count and bare_front:
        return "1"
    if count and not re.match(r"^(o|d|y$|s$)", back):
        return "2"
    if not count and not bare_front and re.match(r"^[lrnm]?$", back):
        return "3"
    return ""


def run_lengths(lines: list[list[str]]) -> tuple[float, float, list[float]]:
    """
    The mean length of a run of the same value in a line, the share of neighbours with the same value, and the
    share of the same value at distances two to five.
    """
    runs = []
    for line in lines:
        length = 1
        for a, b in zip(line, line[1:]):
            if a == b:
                length += 1
            else:
                runs.append(length)
                length = 1
        runs.append(length)
    lags = []
    for lag in range(1, 6):
        pairs = [(a, b) for line in lines for a, b in zip(line, line[lag:])]
        lags.append(sum(a == b for a, b in pairs) / max(1, len(pairs)))
    return statistics.mean(runs), lags[0], lags[1:]


def echo_of(lines: list[list[str]], rng: random.Random, shuffles: int = 20) -> dict:
    real = run_lengths(lines)
    mixed = []
    for _ in range(shuffles):
        dealt = [rng.sample(line, len(line)) for line in lines]
        mixed.append(run_lengths(dealt))
    keep = [statistics.mean(m[1] for m in mixed)]
    out = {"run": real[0], "run mixed": statistics.mean(m[0] for m in mixed), "same": real[1], "same mixed": keep[0], "sd": (real[1] - keep[0]) / (statistics.pstdev([m[1] for m in mixed]) or 1e-9)}
    out["lags"] = [real[2][k] - statistics.mean(m[2][k] for m in mixed) for k in range(4)]
    runs = Counter()
    for line in lines:
        length = 1
        for a, b in zip(line, line[1:]):
            if a == b:
                length += 1
            else:
                runs[min(length, 4)] += 1
                length = 1
    out["goes on"] = [sum(runs[m] for m in range(n + 1, 5)) / max(1, sum(runs[m] for m in range(n, 5))) for n in (1, 2, 3)]
    return out


def goes_on(lines: list[list[str]]) -> list[float]:
    runs = Counter()
    for line in lines:
        length = 1
        for a, b in zip(line, line[1:]):
            if a == b:
                length += 1
            else:
                runs[min(length, 4)] += 1
                length = 1
    return [sum(runs[m] for m in range(n + 1, 5)) / max(1, sum(runs[m] for m in range(n, 5))) for n in (1, 2, 3)]


def echo(rows: list[Row], rng: random.Random) -> None:
    print("\n== ECHO: how long a setting holds inside a line")
    print("   run: mean length of a run of the same value; same: neighbours with the same value; both against the words of the line shuffled")
    print("   lag 2..5: the same value two to five words apart, above the line shuffled (the line shuffled keeps what the whole line shares)")
    print("   goes on: the share of runs of length 1, 2, 3 that go on by one more word (a setting that holds until something moves it keeps this level)")
    names = (("beginning", lambda w: pieces(w)[1]), ("bench", lambda w: FRONT.match(w).group(2) or FRONT.match(w).group(4) or "-"), ("tall glyph", lambda w: FRONT.match(w).group(3) or "-"), ("front piece", lambda w: pieces(w)[2]), ("count of e", lambda w: pieces(w)[3]), ("back piece", lambda w: pieces(w)[4]), ("front without beginning", lambda w: (FRONT.match(w).group(0) or "-")[len(FRONT.match(w).group(1) or "") :] or "-"), ("whole word", lambda w: w))
    for hand in "123":
        text = [row.words for row in rows if row.hand == hand and row.kind.startswith("P") and len(row.words) >= 4]
        print(f"\n   hand {hand}: {len(text)} lines of four words or more")
        print(f"     {'':<26}{'run':>7}{'mixed':>7}{'same':>8}{'mixed':>8}{'sd':>7}{'lag 2':>8}{'lag 3':>8}{'lag 4':>8}{'lag 5':>8}   goes on after 1, 2, 3")
        for name, value in names:
            lines = [[value(w) for w in line] for line in text]
            got = echo_of(lines, rng)
            mixed = [goes_on([rng.sample(line, len(line)) for line in lines]) for _ in range(10)]
            print(f"     {name:<26}{got['run']:>7.3f}{got['run mixed']:>7.3f}{got['same']:>8.1%}{got['same mixed']:>8.1%}{got['sd']:>+7.1f}" + "".join(f"{v:>+8.3f}" for v in got["lags"]) + "   " + " ".join(f"{v:.0%}" for v in got["goes on"]) + "   (line shuffled: " + " ".join(f"{statistics.mean(m[k] for m in mixed):.0%}" for k in range(3)) + ")")
        by_page = defaultdict(list)
        for row in rows:
            if row.hand == hand and row.kind.startswith("P") and len(row.words) >= 4:
                by_page[row.page].append(row.words)
        for name, value in (("front piece", lambda w: pieces(w)[2]), ("back piece", lambda w: pieces(w)[4]), ("count of e", lambda w: pieces(w)[3])):
            real = [run_lengths([[value(w) for w in line] for line in page]) for page in by_page.values()]
            sizes = [sum(len(line) for line in page) for page in by_page.values()]
            same = [sum(r[1] * n for r, n in zip(real, sizes)) / sum(sizes)] + [sum(r[2][k] * n for r, n in zip(real, sizes)) / sum(sizes) for k in range(4)]
            mixed = []
            for _ in range(10):
                dealt = []
                for page in by_page.values():
                    pool = [value(w) for line in page for w in line]
                    rng.shuffle(pool)
                    at, made = 0, []
                    for line in page:
                        made.append(pool[at : at + len(line)])
                        at += len(line)
                    dealt.append(run_lengths(made))
                mixed.append([sum(r[1] * n for r, n in zip(dealt, sizes)) / sum(sizes)] + [sum(r[2][k] * n for r, n in zip(dealt, sizes)) / sum(sizes) for k in range(4)])
            print(f"     {name + ', against the page shuffled':<40} the same value 1 to 5 words apart, above the page shuffled: " + " ".join(f"{same[k] - statistics.mean(m[k] for m in mixed):+.3f}" for k in range(5)))
        lines = [[pieces(w)[2] for w in line] for line in text]
        dealt = [rng.sample(line, len(line)) for line in lines]
        got = echo_of(dealt, rng)
        print(f"     {'zero: front piece, mixed':<26}{got['run']:>7.3f}{got['run mixed']:>7.3f}{got['same']:>8.1%}{got['same mixed']:>8.1%}{got['sd']:>+7.1f}" + "".join(f"{v:>+8.3f}" for v in got["lags"]))
        held = []
        for line in dealt:
            out = [line[0]]
            for value in line[1:]:
                out.append(out[-1] if rng.random() < 0.15 else value)
            held.append(out)
        got = echo_of(held, rng)
        print(f"     {'planted: held in 15 %':<26}{got['run']:>7.3f}{got['run mixed']:>7.3f}{got['same']:>8.1%}{got['same mixed']:>8.1%}{got['sd']:>+7.1f}" + "".join(f"{v:>+8.3f}" for v in got["lags"]) + "   " + " ".join(f"{v:.0%}" for v in got["goes on"]))
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    found = []
    for name in sorted(groups.values()):
        plain = [w for w in read_text(name) if w][:20000]
        lines = [plain[i : i + 10] for i in range(0, len(plain), 10)]
        first = echo_of([[w[:2] for w in line] for line in lines], rng, 4)
        last = echo_of([[w[-2:] for w in line] for line in lines], rng, 4)
        found.append((first["same"] - first["same mixed"], last["same"] - last["same mixed"], first["lags"][0], last["lags"][0]))
    print(f"\n   the same on {len(found)} real texts in lines of ten words: the first two letters stand for the front piece, the last two for the back piece")
    for k, name in enumerate(("first two letters, neighbours above the line shuffled", "last two letters, neighbours above the line shuffled", "first two letters, two apart", "last two letters, two apart")):
        column = sorted(row[k] for row in found)
        print(f"     {name:<56} median {statistics.median(column):+.3f}, 5 % {column[len(column) // 20]:+.3f}, 95 % {column[-1 - len(column) // 20]:+.3f}")


@lru_cache(maxsize=None)
def discs(hands: str = "123") -> tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...]]:
    """
    The DISC commonest front pieces, back pieces and front pieces without their beginning among the paragraph
    words of the given hands that are cut exactly; for hands 1 to 3 together the first two are the discs of
    scripts/slot_rings.py.
    """
    fit = [exact(w) for row in read_rows() if row.hand in hands and row.kind.startswith("P") for w in row.words]
    fit = [w for w in fit if w]
    bare = Counter(w[0][len(FRONT.match(w[0]).group(1) or "") :] for w in fit)
    return tuple(tuple(v for v, _ in Counter(w[k] for w in fit).most_common(DISC)) for k in (0, 2)) + (tuple(v for v, _ in bare.most_common(DISC)),)


@lru_cache(maxsize=None)
def seam_table() -> dict[str, tuple[tuple[str, ...], tuple[int, ...]]]:
    """
    The beginnings written before a bare tall glyph in the text of hands 2 and 3, by the last glyph of the word
    before ("^" at the start of a line): the table a scribe would keep next to the wheel.
    """
    seen = defaultdict(Counter)
    for row in read_rows():
        if row.hand in "23" and row.kind.startswith("P") and row.words:
            for before, word in zip(["^"] + row.words, row.words):
                head = FRONT.match(word)
                if not head.group(2) and head.group(3) in TALL:
                    seen[before[-1]][head.group(1) or ""] += 1
                    seen["other"][head.group(1) or ""] += 1
    return {key: (tuple(found), tuple(found.values())) for key, found in seen.items() if sum(found.values()) >= 40}


def state_of(machine: str, hands: str = "123") -> dict:
    front, back, mids = discs("2" if machine == "P10" and hands == "123" else hands)
    return {"front": front, "back": back, "mids": mids, "key": 0, "order": list(range(DISC)), "shift": (0, 0), "last": 0, "start": True}


def opened(state: dict, a: int) -> list[tuple[int, int]]:
    """
    P6: the cells of a row of the table that the three stops leave open, in the order of the table.
    """
    front, back = state["front"], state["back"]
    if ("open", a) not in state:
        state[("open", a)] = [(count, b) for count in range(3) for b in range(DISC) if not ruled(front[a], "e" * count, back[b]) and front[a] + "e" * count + back[b]]
    return state[("open", a)]


def visible(state: dict, a: int) -> list[int]:
    """
    P7: the columns of a row of the table that show through the windows of the grille as it lies now.
    """
    down, right = state["shift"]
    if (down, right, a) not in state:
        state[(down, right, a)] = [c for c in range(3 * DISC) if GRILLE[(a + down) % DISC][(c + right) % (3 * DISC)] and state["front"][a] + "e" * (c // DISC) + state["back"][c % DISC]]
    return state[(down, right, a)]


def place(machine: str, state: dict, a: int, r: int) -> tuple[str, int, str]:
    """
    One step of a machine: the front piece, the count of e and the back piece written for a syllable whose
    beginning has rank a and whose rest has rank r, with the device in the given state.
    """
    front, back = state["front"], state["back"]
    a = a % DISC
    count, b = divmod(r % (3 * DISC), DISC)
    if machine in ("P1", "P4"):
        b = (b + state["key"]) % DISC
    elif machine == "P3":
        b = state["order"][b]
    elif machine == "P5" and not state["start"]:
        a = (state["last"] + a) % DISC
    elif machine == "P6":
        cells = opened(state, a)
        count, b = cells[r % len(cells)]
    elif machine == "P7":
        cells = visible(state, a)
        count, b = divmod(cells[r % len(cells)], DISC)
    elif machine == "P8":
        count, b = divmod(r % (3 * DISC) + state["key"], DISC)
        count %= 3
    elif machine == "P9":
        count, b = divmod(r % (2 * DISC), DISC)
    piece = state["mids"][a] if machine == "P2" else front[a]
    if not piece + "e" * count + back[b]:
        b = (b + 1) % DISC
    return piece, count, back[b]


def read_back(machine: str, state: dict, word: str) -> list[tuple[int, int]]:
    """
    All the syllables (rank of the beginning, rank of the rest) that the machine writes as this word in this
    state; a machine reads back when there is one.
    """
    return [(a, r) for a in range(DISC) for r in range(3 * DISC) if "".join(str(x) if isinstance(x, str) else "e" * x for x in place(machine, state, a, r)) == word]


def begin_of(piece: str, before: str, start: bool, rng: random.Random) -> str:
    """
    P2: the beginning before a bare tall glyph, drawn from the row of the seam table that the last glyph of the
    word before picks; the start of a line has its own row and a word with nothing before it (a label) takes o.
    """
    if piece[:1] not in TALL or piece[:2] in ("ck", "ct", "cp", "cf"):
        return ""
    if not before and not start:
        return "o"
    table = seam_table()
    begins, weights = table.get("^" if start else before[-1], table["other"])
    return rng.choices(begins, weights)[0]


def turn(machine: str, state: dict, rng: random.Random) -> None:
    """
    What the scribe does to the device on a new sheet.
    """
    state["key"] = rng.randrange(DISC)
    state["order"] = rng.sample(range(DISC), DISC)
    state["shift"] = (rng.randrange(DISC), rng.randrange(3 * DISC))


def write(machine: str, plain: list[str], rng: random.Random, hands: str = "123") -> tuple[list[str], int, list[tuple[int, str]], dict]:
    """
    The text written by a machine: the words, the letters of the input they took, the labels (page, word) of
    the machines that write labels, and what the machine itself knows (how much of the input reads back).
    """
    state = state_of(machine, hands)
    if machine == "P9":
        return write_list(state, plain, rng)
    units = [onset(s) for w in plain for s in syllabify(w, VOWELS)][:OUTPUT]
    rank = [ranking([u[k] for u in units]) for k in (0, 1)]
    out, labels, clear = [], [], 0
    for i, (head, rest) in enumerate(units):
        if i % SHEET == 0:
            turn(machine, state, rng)
        if i % PAGE == 0 and machine in ("P1", "P2"):
            if machine == "P1":
                state["key"] = rng.randrange(DISC)
            for n in range(LABELS):
                named = units[min(len(units) - 1, i + n * (PAGE // LABELS))]
                piece, count, tail = place(machine, state, -state["key"] % DISC if machine == "P1" else rank[0][named[0]], rank[1][named[1]])
                if machine == "P1":
                    labels.append((i // PAGE, piece + "e" * count + tail))
                else:
                    labels.append((i // PAGE, begin_of(piece, "", False, rng) + piece + "e" * count + tail + ("y" if tail in PAUSED and rng.random() < PAUSE else "")))
        state["start"] = i % LINE == 0
        piece, count, tail = place(machine, state, rank[0][head], rank[1][rest])
        word = piece + "e" * count + tail
        if machine == "P2":
            word = begin_of(piece, out[-1] if out else "", state["start"], rng) + word + ("y" if i % LINE == LINE - 1 and tail in PAUSED and rng.random() < PAUSE else "")
        if machine == "P5":
            state["last"] = state["front"].index(piece)
        if machine == "P6":
            clear += rank[1][rest] < len(opened(state, rank[0][head] % DISC))
        elif machine == "P7":
            clear += rank[1][rest] < len(visible(state, rank[0][head] % DISC))
        else:
            clear += rank[0][head] < DISC and rank[1][rest] < (2 if machine == "P9" else 3) * DISC
        out.append(word)
    return out, sum(len(head) + len(rest) for head, rest in units), labels, {"reads back": clear / len(units)}


def write_list(state: dict, plain: list[str], rng: random.Random) -> tuple[list[str], int, list, dict]:
    """
    P9: the LISTED commonest words of the input have a word of their own in the list of the sheet (a front
    piece, two e and a back piece, dealt anew for every sheet); every other word is spelled by syllables on the
    wheel, which keeps the rings without e and with one e.
    """
    listed = {w: n for n, (w, _) in enumerate(Counter(plain[:4 * OUTPUT]).most_common(LISTED))}
    units = [onset(s) for w in plain[: 2 * OUTPUT] for s in syllabify(w, VOWELS)]
    rank = [ranking([u[k] for u in units]) for k in (0, 1)]
    cells = [(a, b) for a in range(DISC) for b in range(DISC)]
    out, used, sheet, codes, clear, spelled = [], 0, -1, [], 0, 0
    for word in plain:
        if len(out) >= OUTPUT:
            break
        if len(out) // SHEET != sheet:
            sheet = len(out) // SHEET
            codes = rng.sample(cells, LISTED)
        used += len(word)
        if word in listed:
            a, b = codes[listed[word]]
            out.append(state["front"][a] + "ee" + state["back"][b])
            continue
        for part in syllabify(word, VOWELS):
            head, rest = onset(part)
            piece, count, tail = place("P9", state, rank[0].get(head, 0), rank[1].get(rest, 0))
            out.append(piece + "e" * count + tail)
            spelled += 1
            clear += rank[0].get(head, DISC) < DISC and rank[1].get(rest, 2 * DISC) < 2 * DISC
    return out[:OUTPUT], used, [], {"reads back": clear / max(1, spelled), "listed": 1 - spelled / len(out)}


def own(lines: list[list[str]], block_of: list[int], quire_of: list[int], labels: list[tuple[int, str]], page_of: list[int], rng: random.Random) -> dict:
    """
    The measures of the properties the machines are built on, taken the same way on a written text and on the
    manuscript. Lines are lists of words; every line has its block (the unit in which the device is reset: 300
    words), its quire (four blocks) and its page.
    """
    cut = [[pieces(w) for w in line] for line in lines]
    blocks_ = defaultdict(list)
    for line, block in zip(cut, block_of):
        blocks_[block] += [w[4] for w in line]
    units = [unit for unit in blocks_.values() if len(unit) >= 200]
    profile = turn_profile(units)
    pool = [p for unit in units for p in unit]
    rng.shuffle(pool)
    dealt, at = [], 0
    for unit in units:
        dealt.append(pool[at : at + len(unit)])
        at += len(unit)
    zero = turn_profile(dealt)
    out = {"sheet rank": profile["rank"], "sheet top": profile["top"], "sheet sorted": profile["sorted"] - zero["sorted"], "sheet bits": profile["bits"] - zero["bits"]}
    fronts = [[w[2] for w in line] for line in cut if len(line) >= 4]
    same = lambda texts: sum(a == b for line in texts for a, b in zip(line, line[1:])) / sum(len(line) - 1 for line in texts)
    out["front held"] = same(fronts) - statistics.mean(same([rng.sample(line, len(line)) for line in fronts]) for _ in range(3))
    groups = defaultdict(list)
    for line, block in zip(cut, block_of):
        groups[block] += [(a[5], b[0]) for a, b in zip(line, line[1:])]
    seam_ = above(list(groups.values()), rng, 3)
    out["seam bits"] = seam_[0] - seam_[1]
    groups = defaultdict(list)
    for line, block in zip(cut, block_of):
        groups[block] += [(w[3], w[4]) for w in line]
    tied = above(list(groups.values()), rng, 3)
    out["e back bits"] = tied[0] - tied[1]
    by_back = defaultdict(list)
    for line in cut:
        for w in line:
            by_back[w[4]].append(w[3] != "-")
    total = sum(len(v) for v in by_back.values())
    out["e polar"] = sum(len(v) for v in by_back.values() if len(v) >= total / 100 and not 0.05 <= sum(v) / len(v) <= 0.6) / sum(len(v) for v in by_back.values() if len(v) >= total / 100)
    front, back, _ = discs()
    fit = [exact(w) for line in lines for w in line]
    inside = [w for w in fit if w and len(w[1]) < 3 and w[0] in front and w[2] in back]
    out["cells used"] = len(set(inside)) / (3 * DISC * DISC)
    out["in closed cells"] = sum(bool(ruled(*w)) for w in inside) / max(1, len(inside))
    words = [(w, quire, block) for line, block, quire in zip(lines, block_of, quire_of) for w in line]
    real = mutual([(block, w) for w, _, block in words])
    by_quire = defaultdict(list)
    for w, quire, block in words:
        by_quire[quire].append((block, w))
    mixed = []
    for _ in range(3):
        pairs = []
        for group in by_quire.values():
            values = [w for _, w in group]
            rng.shuffle(values)
            pairs += [(block, v) for (block, _), v in zip(group, values)]
        mixed.append(mutual(pairs))
    out["word sheet bits"] = real - statistics.mean(mixed)
    if labels:
        firsts = defaultdict(list)
        for page, label in labels:
            firsts[page].append(FIRST.findall(label)[0])
        out["label same first"] = statistics.mean(sum(a == b for i, a in enumerate(group) for b in group[i + 1 :]) / (len(group) * (len(group) - 1) / 2) for group in firsts.values() if len(group) > 1)
        out["label o"] = sum(label.startswith("o") for _, label in labels) / len(labels)
        tall = [label for _, label in labels if re.match(r"^(qo|o|q|d|y|s(?!h))?(k|t|p|f)", label)]
        out["label o before tall"] = sum(label.startswith("o") for label in tall) / max(1, len(tall))
        top = {}
        text = defaultdict(list)
        for line, page in zip(cut, page_of):
            text[page] += [w[4] for w in line]
        for page, values in text.items():
            top[page] = Counter(values).most_common(1)[0][0]
        told = above([[(top[page], FIRST.findall(label)[0]) for page, label in labels if page in top]], rng, 40)
        out["label first to page fashion"] = told[0] - told[1]
    return out


def measure(job: tuple[str, str]) -> dict | None:
    """
    One machine on one text, measured like the family of ciphers (scripts/cipher_family.py), with the measures
    of the machine's own property added. P4 is the cipher "syllables, two discs" of cipher_family.py, whose
    table is in cipher_family_run3.txt, so only its own measures are taken here.
    """
    name, machine = job
    plain = [w for w in read_text(name) if w]
    letters = [c for w in plain[:20000] for c in w][:20000]
    if sum(c in "abcdefghijklmnopqrstuvwxyz" for c in letters) <= 18000:
        return None
    rng = random.Random(name + machine)
    written, used, labels, knows = write(machine, plain, rng)
    if len(written) < OUTPUT:
        return None
    words = [tuple(GLYPHS.findall(w)) for w in written]
    lines = [words[i : i + LINE] for i in range(0, len(words), LINE)]
    paragraphs = [lines[i : i + PARAGRAPH] for i in range(0, len(lines), PARAGRAPH)]
    row = {"text": name, "machine": machine, "length": sum(len(w) for w in words) / used, **knows}
    texts = [written[i : i + LINE] for i in range(0, len(written), LINE)]
    row["own"] = own(texts, [n * LINE // SHEET for n in range(len(texts))], [n * LINE // (4 * SHEET) for n in range(len(texts))], labels, [n * LINE // PAGE for n in range(len(texts))], rng)
    row["kinds"], row["once"] = variety(written)[1][1:]
    row["found"] = sum(w in known_words() for w in written) / len(written)
    if machine == "P10":
        other = write(machine, plain, random.Random(name + machine), "1")[0]
        row["own"]["found in A with the discs of hand 1"] = sum(w in known_words("A") for w in other) / len(other)
    if machine == "P4":
        return row
    context = Context(paragraphs)
    failed, values = [], {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)
    seam_, spot, head = traces(paragraphs)
    row.update({"passed": len(FACTS) - len(failed), "failed": failed, "word gain": values[GAIN], "core gain": gain(cores(paragraphs)), "ending to core": seam_, "place to ending": spot, "four cores": head})
    return row


@lru_cache(maxsize=None)
def known_words(language: str = "B") -> frozenset[str]:
    return frozenset("".join(w) for p in voynich_paragraphs(language) for line in p for w in line)


def chosen_texts() -> list[str]:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    return sorted(groups.values())


def machines(names: list[str]) -> None:
    """
    Run the machines on one text of every language group, two processes at a time, keeping every row.
    """
    done = {}
    if ROWS.exists():
        for line in ROWS.read_text().splitlines():
            row = json.loads(line)
            done[(row["text"], row["machine"])] = row
    latin = [name for name in chosen_texts() if sum(c in "abcdefghijklmnopqrstuvwxyz" for c in "".join(read_text(name)[:20000])[:20000]) > 18000]
    jobs = [(name, machine) for machine in MACHINES if not names or machine in names for name in latin if (name, machine) not in done]
    print(f"  {len(done)} rows kept, {len(jobs)} to run", flush=True)
    with Pool(2) as pool, ROWS.open("a") as out:
        for n, row in enumerate(pool.imap_unordered(measure, jobs)):
            if row:
                out.write(json.dumps(row) + "\n")
                out.flush()
            if n % 25 == 0:
                print(f"  {n} of {len(jobs)}", flush=True)


def manuscript_own(rows: list[Row], rng: random.Random) -> dict[str, dict]:
    """
    The same measures on the manuscript: the paragraph lines of every hand, cut into blocks of 300 words inside
    every sheet, the quire as the larger unit, and the labels of the pages that have them.
    """
    out = {}
    pages = sorted({row.page for row in rows})
    for hand in "123":
        text = [row for row in rows if row.hand == hand and row.kind.startswith("P") and row.words]
        count, block_of = defaultdict(int), []
        for row in text:
            block_of.append(hash((row.sheet, count[row.sheet] // SHEET)))
            count[row.sheet] += len(row.words)
        found = [(pages.index(row.page), row.words[0]) for row in rows if row.hand == hand and row.kind.startswith("L") and row.words and len(FIRST.findall(row.words[0])) >= 2]
        out[hand] = own([row.words for row in text], block_of, [hash(row.quire) for row in text], found if len(found) > 50 else [], [pages.index(row.page) for row in text], rng)
    return out


def summary(rows: list[Row], rng: random.Random) -> None:
    kept = [json.loads(line) for line in ROWS.read_text().splitlines()] if ROWS.exists() else []
    print(f"\n== MACHINES: {len(kept)} rows; one text of every language group written in Latin letters, {OUTPUT} words of each; medians")
    print("   the manuscript in these columns: word gain 0.005; core gain 0.000 to 0.003; ending -> next core 0.030 (A), 0.082 (B); four cores 45 % (A), 53 % (B); different words in 20 000: 3290 (B)")
    middle = lambda values: statistics.median(values) if values else math.nan
    print(f"   {'machine':<46}{'texts':>6}{'facts':>7}{'word gain':>11}{'core gain':>11}{'end->core':>11}{'place->end':>12}{'four cores':>12}{'in B':>7}{'length':>8}{'kinds':>7}{'reads back':>12}")
    for machine, title in MACHINES.items():
        mine = [row for row in kept if row["machine"] == machine]
        if not mine:
            continue
        cells = [f"{middle([row[key] for row in mine if key in row]):>{width}.{digits}f}" for key, width, digits in (("passed", 7, 0), ("word gain", 11, 3), ("core gain", 11, 3), ("ending to core", 11, 3), ("place to ending", 12, 3))]
        print(f"   {machine + ' ' + title:<46}{len(mine):>6}" + "".join(cells) + f"{middle([row['four cores'] for row in mine if 'four cores' in row]):>12.0%}{middle([row['found'] for row in mine]):>7.0%}{middle([row['length'] for row in mine]):>8.2f}{middle([row['kinds'] for row in mine]):>7.0f}{middle([row['reads back'] for row in mine]):>12.1%}")
        lowest = [row["word gain"] for row in mine if "word gain" in row]
        if lowest:
            often = Counter(f for row in mine for f in row.get("failed", []))
            print(f"      word gain lowest {min(lowest):.3f}, at most 0.025 in {sum(v <= 0.025 for v in lowest)} texts; fails in more than half: " + ", ".join(f"{f} ({n})" for f, n in often.most_common() if n > len(mine) / 2))
    keys = ("sheet rank", "sheet top", "sheet sorted", "sheet bits", "front held", "seam bits", "e back bits", "e polar", "cells used", "in closed cells", "word sheet bits", "label same first", "label o", "label o before tall", "label first to page fashion")
    print("\n   the measures of the properties, the same function on the machines and on the manuscript (blocks of 300 words)")
    print("     sheet rank: rank correlation of the shares of the back pieces of two blocks; sheet top: two blocks with the same commonest back piece;")
    print("     sheet sorted: how far the sorted shares of two blocks are apart, above the same pieces dealt at random; sheet bits: block -> back piece, above dealing at random;")
    print("     front held: neighbours in a line with the same front piece, above the line shuffled; seam bits: last glyph -> first glyph of the next word, above shuffling inside the block;")
    print("     e back bits: count of e ~ back piece, above shuffling inside the block; e polar: words whose back piece takes e in under 5 % or over 60 % of its uses;")
    print("     cells used: used cells of the table 17 x 3 x 17 of the manuscript; in closed cells: words in cells the three stops close; word sheet bits: block -> whole word above shuffling in the quire;")
    print("     label same first: pairs of labels of a page with the same first glyph; label o: labels that begin with o; label first to page fashion: first glyph of the label -> commonest back piece of the text of its page, bits")
    print(f"   {'':<30}" + "".join(f"{key[:13]:>14}" for key in keys))
    for hand, values in manuscript_own(rows, rng).items():
        print(f"   {'manuscript, hand ' + hand:<30}" + "".join(f"{values[key]:>14.3f}" if key in values else f"{'':>14}" for key in keys))
    for machine in MACHINES:
        mine = [row["own"] for row in kept if row["machine"] == machine]
        if mine:
            print(f"   {machine:<30}" + "".join(f"{middle([row[key] for row in mine if key in row]):>14.3f}" if any(key in row for row in mine) else f"{'':>14}" for key in keys))
    extra = [row["own"]["found in A with the discs of hand 1"] for row in kept if row["machine"] == "P10"]
    if extra:
        print(f"   P10 with the discs of hand 1: written words found in Voynich A, median {statistics.median(extra):.0%}")
    listed = [row["listed"] for row in kept if row["machine"] == "P9"]
    if listed:
        print(f"   P9: written words that come from the list of the sheet, median {statistics.median(listed):.0%}")


def spell(machine: str, message: str, state: dict, tables: tuple) -> list[dict]:
    """
    A message written by a machine syllable by syllable, as the first words of a line, with everything a figure
    needs: the syllable, its two halves and their ranks, the state before the step, the pieces and the word, and
    whether the word reads back to this syllable alone.
    """
    heads, rests = tables[0], tables[1]
    steps, before = [], state.get("before", "")
    for n, part in enumerate(part for word in message.lower().split() for part in syllabify(word, VOWELS)):
        head, rest = onset(part)
        a, r = heads.index(head), rests.index(rest)
        state["start"] = n == 0 and not state.get("inside")
        seen = dict(state)
        piece, count, tail = place(machine, state, a, r)
        begin = begin_main(piece, before, state["start"]) if machine == "P2" else ""
        word = begin + piece + "e" * count + tail
        steps.append({"part": part, "head": head, "rest": rest, "a": a, "r": r, "state": seen, "piece": piece, "count": count, "tail": tail, "begin": begin, "word": word, "before": before, "clear": read_back(machine, state, piece + "e" * count + tail)[:1] == [(a, r)]})
        if machine == "P5":
            state["last"] = state["front"].index(piece)
        before = word
    return steps


def begin_main(piece: str, before: str, start: bool) -> str:
    """
    P2 in the figures: the commonest beginning of the row of the seam table, so that the example is the same
    every time it is drawn.
    """
    if piece[:1] not in TALL:
        return ""
    if not before and not start:
        return "o"
    begins, weights = seam_table().get("^" if start else before[-1], seam_table()["other"])
    return begins[weights.index(max(weights))]


def frame(x: float, y: float, w: float, h: float, fill: str = "#ffffff", stroke: str = PALE, width: float = 2) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def written(items: list[str], x: float, y: float, values: list[str], size: int = 14, gap: float = 25) -> float:
    for k, value in enumerate(values):
        heavy = value.startswith("!")
        items.append(text(x, y + gap * k, value.lstrip("!"), size, "start", "bold" if heavy else "normal", RUST if heavy else INK))
    return y + gap * len(values)


def volvelle(items: list[str], cx: float, cy: float, machine: str, state: dict, tables: tuple, a: int | None = None, r: int | None = None, moved: bool = False) -> None:
    """
    The wheel of the machines: from the rim inwards the beginnings of syllables, the front pieces under them,
    the rings of the rests of syllables (one ring per count of e) and the disc of back pieces in the middle.
    The picked beginning, front piece, rest and back piece are marked and an arrow leads from the rest to the
    back piece; the part that turns gets a curved arrow.
    """
    heads, rests = tables[0], tables[1]
    front = list(state["mids"] if machine == "P2" else state["front"])
    back = list(state["back"])
    rest_rings = 2 if machine == "P9" else 3
    sector_, ring_ = (None, None) if r is None else (r % DISC, r % (3 * DISC) // DISC)
    turned = state["last"] if machine == "P5" and not state["start"] else 0
    outer = [{"labels": [h or "∅" for h in heads], "inner": 199, "outer": 221, "picked": a, "size": 13}, {"labels": [f or "∅" for f in front], "inner": 165, "outer": 199, "fill": BLUE, "offset": turned, "picked": None if a is None else (a + turned) % DISC, "size": 12}]
    if machine == "P5":
        outer = [{**outer[1], "inner": 189, "outer": 221}, {**outer[0], "inner": 165, "outer": 189}]
    rings = outer + [{"labels": list(rests[n * DISC : (n + 1) * DISC]), "inner": 143 - 22 * n, "outer": 165 - 22 * n, "fill": ("#ffffff", PALE, "#dfe4ea")[n], "picked": sector_ if ring_ == n else None, "size": 10} for n in range(rest_rings)]
    low = 165 - 22 * rest_rings
    hub = low - 35
    if machine == "P3":
        rings.append({"labels": [back[state["order"][j]] or "∅" for j in range(DISC)], "inner": hub, "outer": low, "fill": GREEN, "picked": sector_, "size": 11})
    else:
        key = state["key"] if machine in ("P1", "P4", "P8") else 0
        rings.append({"labels": [b or "∅" for b in back], "inner": hub, "outer": low, "fill": GREEN, "offset": key, "picked": None if r is None else (sector_ + key) % DISC, "size": 11})
    wheel(items, cx, cy, rings)
    step = 360 / DISC
    for n, tag in enumerate(("0", "e", "ee")[:rest_rings]):
        x, y = polar(cx, cy, 154 - 22 * n, -step / 2)
        items.append(f'<rect x="{x - 8:.1f}" y="{y - 7:.1f}" width="16" height="13" rx="3" fill="#ffffff" stroke="{RUST}" stroke-width="1"/>')
        items.append(text(x, y + 3.5, tag, 9, weight="bold", fill=RUST, mono=True))
    if machine in ("P1", "P8"):
        edge = (-state["key"] - 0.5) * step if machine == "P8" else -state["key"] * step
        x0, y0 = polar(cx, cy, hub, edge)
        x1, y1 = polar(cx, cy, low, edge)
        if machine == "P8":
            items.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{RUST}" stroke-width="4"/>')
        else:
            items.append(polygon([polar(cx, cy, hub - 2, edge), polar(cx, cy, hub - 22, edge - 14), polar(cx, cy, hub - 22, edge + 14)], RUST, RUST, 1))
    if r is not None:
        x0, y0 = polar(cx, cy, 143 - 22 * ring_, sector_ * step)
        x1, y1 = polar(cx, cy, low + 2, sector_ * step)
        if ring_ < rest_rings - 1:
            items.append(arrow(x0, y0, x1, y1))
    if moved:
        items.append(turning(cx, cy, 232 if machine == "P5" else hub - 30, 200, 330) if machine != "P5" else turning(cx, cy, 232, 20, 60))


def grid(items: list[str], x: float, y: float, columns: list[str], rows: list[str], cells: list[list[str]], shut: set, pick: tuple[int, int] | None, size: tuple[float, float] = (50, 27), head: float = 70, cover: str = "#c9ced6") -> float:
    """
    A table whose shut cells are covered: a stop or the solid part of a grille. The open cells carry what is
    written in them and the picked cell is marked, with arrows from its row and its column.
    """
    w, h = size
    for c, label in enumerate(columns):
        chosen = pick is not None and pick[1] == c
        items.append(f'<rect x="{x + head + c * w:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{MARK if chosen else GREEN}" stroke="{INK}" stroke-width="1"/>')
        items.append(text(x + head + c * w + w / 2, y + h * 0.68, label, 12, weight="bold", mono=True))
    for n, label in enumerate(rows):
        top = y + (n + 1) * h
        chosen = pick is not None and pick[0] == n
        items.append(f'<rect x="{x:.1f}" y="{top:.1f}" width="{head:.1f}" height="{h:.1f}" fill="{MARK if chosen else BLUE}" stroke="{INK}" stroke-width="1"/>')
        items.append(text(x + head / 2, top + h * 0.68, label, 12, weight="bold", mono=True))
        for c, value in enumerate(cells[n]):
            left = x + head + c * w
            if (n, c) in shut:
                items.append(f'<rect x="{left:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{cover}" stroke="{SOFT}" stroke-width="0.7"/>')
                items.append(f'<line x1="{left + 6:.1f}" y1="{top + h - 6:.1f}" x2="{left + w - 6:.1f}" y2="{top + 6:.1f}" stroke="{SOFT}" stroke-width="1"/>')
                continue
            here = pick == (n, c)
            items.append(f'<rect x="{left:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{MARK if here else "#ffffff"}" stroke="{INK if here else SOFT}" stroke-width="{2.2 if here else 0.7}"/>')
            items.append(text(left + w / 2, top + h * 0.68, value, 12, weight="bold" if here else "normal", mono=True))
    if pick is not None:
        items.append(arrow(x - 26, y + (pick[0] + 1) * h + h / 2, x - 3, y + (pick[0] + 1) * h + h / 2))
        items.append(arrow(x + head + pick[1] * w + w / 2, y - 24, x + head + pick[1] * w + w / 2, y - 3))
    return y + (len(rows) + 1) * h + 8


def said(machine: str, step: dict, n: int) -> list[str]:
    """
    The steps of writing one syllable on the wheel, in words.
    """
    key = step["state"]["key"]
    ring_, sector_ = divmod(step["r"] % (3 * DISC), DISC)
    piece, tail = step["piece"] or "∅ (žádný)", step["tail"] or "∅ (žádný)"
    where = "Slabika začíná samohláskou: políčko ∅ na vnějším kruhu." if not step["head"] else f"Začátek slabiky je „{step['head']}“: najdi ho na vnějším kruhu."
    out = [f"① {where}"]
    if machine == "P5":
        out = [f"① {where.replace('na vnějším kruhu', 'v druhém kruhu od kraje')}", "     Nad ním stojí na modrém kotouči, jak je právě natočený,", f"     přední kus: {piece}."]
    elif machine == "P2":
        out.append(f"     Pod ním stojí v modrém kruhu střed slova: {piece}.")
    else:
        out.append(f"     Pod ním stojí v modrém kruhu přední kus: {piece}.")
    out.append(f"② Zbytek slabiky je „{step['rest']}“. Leží v kruhu se štítkem {('0', 'e', 'ee')[ring_]}.")
    if machine == "P8":
        carry = (sector_ + key) // DISC
        out.append("     Od ukazatele po směru hodin leží " + ("za červenou značkou kotouče:" if carry else "před červenou značkou kotouče:"))
        out.append(f"     {'jedno e navíc (přenos)' if carry else 'žádné e navíc'}. Dohromady {('žádné e', 'jedno e', 'dvě e')[step['count']]}" + (" (po dvou e se počítá znovu od žádného)." if ring_ + carry > 2 else "."))
    else:
        out.append(f"     Slovo má {('žádné e', 'jedno e', 'dvě e')[step['count']]}.")
    out.append(f"③ Jdi od něj po šipce dovnitř na zelený kotouč: {tail}.")
    if machine == "P2":
        if step["piece"][:1] in TALL:
            out.append(f"④ Střed začíná vysokým znakem: začátek podle tabulky švu: {step['begin'] or 'nic'}.")
        else:
            out.append("④ Začátek se píše jen před holým vysokým znakem: tady nic.")
    out.append(f"{'⑤' if machine == 'P2' else '④'} Napiš: " + " + ".join(x for x in (step["begin"], step["piece"], "e" * step["count"], step["tail"]) if x))
    if machine == "P5":
        last = step["state"]["front"].index(step["piece"])
        same = last == (step["state"]["last"] if not step["state"]["start"] else 0)
        out.append("!⑤ " + (f"Kus {step['piece']} už pod ukazatelem stojí: kotouč se nehýbe." if same else f"Otoč modrým kotoučem, až bude {step['piece']} pod ukazatelem."))
        if n == 0:
            out.append("!     Další slabika od samohlásky tak dostane tentýž přední kus.")
    return out


def figure(machine: str) -> str:
    """
    The figure of a machine in three parts: the device at rest with its parts named, the word AQUA written step
    by step with the device as it stands when it is read, and the outcome with what another setting changes.
    """
    tables = disc_tables()
    heads, rests = tables[0], tables[1]
    title, material = TITLES[machine], MATERIAL[machine]
    items = [text(500, 32, f"{machine}: {title}", 21, weight="bold"), text(500, 56, material, 13, fill=SOFT)]
    first, second = state_of(machine), state_of(machine)
    first.update(SETTING[machine][0])
    second.update(SETTING[machine][1])
    if machine == "P10":
        first, second = state_of(machine, "1"), state_of(machine, "2")
    y = 92
    items.append(text(20, y, "1. Pomůcka v klidu", 17, "start", "bold"))
    y += 12
    if machine in ("P6", "P7"):
        y = rest_table(items, y, machine, first, tables)
    elif machine == "P9":
        y = rest_list(items, y, first, tables)
    else:
        items.append(frame(10, y, 980, 510))
        volvelle(items, 245, y + 270, machine, first, tables, moved=machine in ("P1", "P3", "P4", "P5", "P8"))
        bottom = written(items, 500, y + 40, described(machine, first, second), 13, 23)
        extra(items, machine, first, second, tables, bottom + 6)
        y += 510
    y += 38
    items.append(text(20, y, "2. Zápis slova AQUA krok za krokem (slabiky a, qua)", 17, "start", "bold"))
    y += 12
    made = spell(machine, MESSAGE, dict(first), tables) if machine != "P9" else []
    if machine == "P9":
        y = steps_list(items, y, first, tables)
    for n, step in enumerate(made):
        if machine in ("P6", "P7"):
            y = step_table(items, y, machine, step, n, tables)
            continue
        items.append(frame(10, y, 980, 510))
        volvelle(items, 245, y + 270, machine, step["state"], tables, step["a"], step["r"], moved=machine == "P5" and step["state"]["front"].index(step["piece"]) != (0 if step["state"]["start"] else step["state"]["last"]))
        items.append(text(500, y + 38, f"{n + 1}. slabika: {step['part']}", 18, "start", "bold"))
        bottom = written(items, 500, y + 70, said(machine, step, n), 13, 25)
        items.append(text(760, bottom + 24, "= " + step["word"], 25, "start", "bold", mono=True))
        if machine == "P2":
            seam_rows(items, 500, bottom + 52, step, n)
        y += 522
    y += 26
    items.append(text(20, y, "3. Výsledek a co se změní při jiném nastavení", 17, "start", "bold"))
    y = outcome(items, y + 12, machine, first, second, tables)
    return svg(1000, int(y + 16), items)


def described(machine: str, first: dict, second: dict) -> list[str]:
    """
    The parts of the device at rest, in words (lines beginning with ! are set in red).
    """
    fixed = "vnější kruh, modrý kruh a šedé kruhy jsou na desce a nehýbou se"
    rings = ["vnější kruh (pevný): čím slabika začíná", "modrý kruh (pevný): přední kus slova pod každým začátkem", "tři šedé kruhy (pevné): zbytek slabiky; kruh říká, kolik e slovo má"]
    if machine == "P1":
        return rings + ["zelený kotouč (otočný): zadní kusy slova; červený hrot je jeho značka", "", "!U každé kresby písař kotouč nově natočí. Kam, to řekne popisek:", "!začíná předním kusem, na který ukazuje značka zeleného kotouče.", f"Tady značka ukazuje na {first['front'][-first['key'] % DISC]}, popisek tedy začíná {first['front'][-first['key'] % DISC]}. Text vedle kresby", "se píše i čte s tímhle natočením."]
    if machine == "P2":
        return ["vnější kruh: čím slabika začíná", "modrý kruh: střed slova (lavice a vysoké znaky) pod každým začátkem", "tři šedé kruhy: zbytek slabiky; kruh říká, kolik e slovo má", "zelený kotouč: zadní kusy slova; je přilepený, nic se neotáčí", "tabulka švu (u kroků níž): začátek o-, qo-, y- před vysokým znakem", "podle toho, čím skončilo slovo před tím; zprávu nenese", "", "!Popisek je slovo, před kterým nic nestojí: dostane vždycky o-.", "!Tady popisek k růži (první slabika ro):"]
    if machine == "P3":
        return [fixed, "zelený kotouč: zadní kusy slova", "", "!Na každém archu se zelený kotouč sundá a nasadí se jiný,", "!na kterém stojí tytéž zadní kusy v jiném pořadí.", "Kdo čte, musí vědět, který kotouč patří ke kterému archu."]
    if machine == "P4":
        return [fixed, "zelený kotouč (otočný): zadní kusy slova", "", "!Na každém archu se zelený kotouč pootočí a nechá stát.", f"Tady stojí pod ukazatelem kus {first['back'][first['key']]}.", "Kdo čte, musí vědět, který kus byl na kterém archu pod ukazatelem."]
    if machine == "P5":
        return ["modrý kotouč na kraji (otočný): přední kusy slova", "druhý kruh od kraje (pevná deska): čím slabika začíná", "šedé kruhy a zelený střed (jeden kotouč nahoře): zbytek slabiky", "a pod ním zadní kus slova", "", "!Modrý kotouč se po každém slově otočí tak, aby právě napsaný", "!přední kus stál pod ukazatelem. Na začátku řádku se vrátí domů.", "Začátek slabiky tedy neříká přední kus, ale o kolik se kotouč pootočí.", "Nejčastější začátek (samohláska) nepootočí o nic: přední kus se drží."]
    if machine == "P6":
        return ["tři kroužky na tyčce: přední kus (17 stran), počet e (3 strany)", "a zadní kus (17 stran); čte se řada stran obrácených k písaři", "!Zarážky pustí jen některé polohy:", "!1. e jde nastavit jen po předním kusu s lavicí nebo vysokým znakem", "!2. po e smí stát jen zadní kus na o nebo d, nebo y, nebo s", "!3. holý koncový znak (l, r) nebo nic smí stát jen po holém předním kusu", "K tomu dva seznamy na kousku pergamenu (dole)."]
    if machine == "P7":
        return ["Tabulka: řádek pro každý přední kus; sloupce zadních kusů třikrát vedle sebe (bez e, s jedním e, se dvěma e).", "Mřížka (hnědá) je list s vyřezanými okénky; bílá políčka jsou okénka, kterými je tabulka vidět.", "Začátek slabiky vybere řádek. Zbytek slabiky říká, kolikáté viditelné políčko v řádku se má opsat.", "!Na každém archu se mřížka přiloží jinak (posunutá dolů a doprava), takže jsou vidět jiná políčka."]
    if machine == "P8":
        return [fixed, "zelený kotouč (otočný): zadní kusy; červená čára je jeho značka", "(místo, kde končí poslední kus a začíná první)", "", "!Počet e se nečte jen z kruhu: leží-li zbytek slabiky za značkou", "!kotouče (od ukazatele po směru hodin), přidá se jedno e.", "Je to přenos jako na počítadle: kotouč přešel přes svůj začátek.", "Na každém archu se kotouč pootočí, a s ním i místo přenosu."]
    if machine == "P9":
        return ["Seznam: čtyřicet nejčastějších slov a ke každému hotové slovo", "(přední kus + ee + zadní kus). Na každém archu se píše nový.", "Kolo: všechna ostatní slova po slabikách. Má jen kruhy 0 a e;", "dvě e patří seznamu, takže se slovo ze seznamu pozná.", "!Nic se neotáčí, mění se jen seznam."]
    return ["Kolo ruky 1 (podoba A). Stavba je stejná jako u P4, jen je zelený", "kotouč přilepený a nic se neotáčí.", "!Druhý písař má jiné kolo: tytéž začátky a zbytky slabik,", "!ale jiné přední a zadní kusy (podoba B).", "přední kusy 1:  " + " ".join(x or "∅" for x in first["front"]), "přední kusy 2:  " + " ".join(x or "∅" for x in second["front"]), "zadní kusy 1:  " + " ".join(x or "∅" for x in first["back"]), "zadní kusy 2:  " + " ".join(x or "∅" for x in second["back"])]


def extra(items: list[str], machine: str, first: dict, second: dict, tables: tuple, y: float) -> None:
    """
    What stands next to the wheel at rest: the label by a drawing (P1, P2), the second disc (P3), the pebbles
    that keep the count of e (P8), the pieces of the second set (P10).
    """
    if machine in ("P1", "P2"):
        named = spell(machine, "aqua", dict(first), tables)[0]
        if machine == "P1":
            label = "".join(str(x) if isinstance(x, str) else "e" * x for x in place("P1", first, -first["key"] % DISC, named["r"]))
        else:
            thing = spell("P2", "rosa", dict(first), tables)[0]
            label = begin_main(thing["piece"], "", False) + thing["piece"] + "e" * thing["count"] + thing["tail"]
        items.append(frame(560, y + 8, 300, 150, "#fbf7ee", SOFT, 1))
        items.append(f'<path d="M640,{y + 122} q-40,-48 0,-84 q40,36 0,84 M640,{y + 122} l0,18" fill="{GREEN}" stroke="{INK}" stroke-width="1.5"/>')
        items.append(text(760, y + 76, label, 24, weight="bold", mono=True))
        items.append(text(760, y + 100, "popisek u kresby", 11, fill=SOFT))
        items.append(text(710, y + 176, "kresba na stránce", 11, fill=SOFT))
    if machine == "P3":
        back = second["back"]
        wheel(items, 740, y + 160, [{"labels": [back[second["order"][j]] or "∅" for j in range(DISC)], "inner": 64, "outer": 99, "fill": GREEN, "size": 11}])
        items.append(text(740, y + 286, "kotouč pro další arch", 12, fill=SOFT))
    if machine == "P8":
        for n in range(2):
            items.append(f'<ellipse cx="{520 + 34 * n}" cy="{y + 30}" rx="13" ry="9" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>')
        items.append(text(590, y + 35, "dva kamínky: kolik e se má napsat", 12, "start", fill=SOFT))


def seam_rows(items: list[str], x: float, y: float, step: dict, n: int) -> None:
    """
    P2: the seam table as a small sheet, with the row picked by what stands before the word.
    """
    table_ = seam_table()
    rows_ = [("začátek řádku", "^"), ("po -y", "y"), ("po -n", "n"), ("po -r", "r"), ("po -l", "l")]
    columns = ["", "o", "qo", "y"]
    cells = []
    for _, key in rows_:
        begins, weights = table_[key]
        cells.append([f"{dict(zip(begins, weights)).get(c, 0) / sum(weights):.0%}" for c in columns])
    rows_.append(("nic před tím", ""))
    cells.append(["", "vždy", "", ""])
    row = 0 if step["state"]["start"] else next((k for k, (_, key) in enumerate(rows_) if key == step["before"][-1:]), None)
    pick = None
    if step["piece"][:1] in TALL and row is not None:
        pick = (row, columns.index(step["begin"]))
    items.append(text(x, y + 10, "tabulka švu: jak často který začátek stojí před vysokým znakem", 12, "start", fill=SOFT))
    table(items, x + 34, y + 44, ["nic", "o-", "qo-", "y-"], [name for name, _ in rows_], cells, pick=pick, cell=(64, 22), head=120, corner="před slovem")


def rest_table(items: list[str], y: float, machine: str, state: dict, tables: tuple) -> float:
    """
    P6 and P7 at rest: the rod with three rings and its stops, or the table with the grille laid on it.
    """
    heads, rests = tables[0], tables[1]
    front, back = state["front"], state["back"]
    if machine == "P6":
        items.append(frame(10, y, 980, 300))
        bottom = prism(items, 90, y + 30, [{"faces": [f or "∅" for f in front], "front": 0, "name": "přední kus", "picked": False}, {"faces": ["∅", "e", "ee"], "front": 0, "name": "počet e", "picked": False}, {"faces": [b or "∅" for b in back], "front": 0, "name": "zadní kus", "picked": False}], width=84, face=46)
        for n in range(2):
            left = 90 + (n + 1) * 94 - 9
            items.append(f'<rect x="{left:.1f}" y="{y + 118:.1f}" width="8" height="26" fill="{RUST}" stroke="{INK}" stroke-width="0.8"/>')
        items.append(text(232, y + 204, "červeně: zarážky (kolíčky mezi kroužky)", 11, fill=RUST))
        written(items, 430, y + 36, described(machine, state, state), 13, 23)
        written(items, 30, y + 232, ["začátky slabik v pořadí předních kusů:  " + "  ".join(h or "∅" for h in heads), "zbytky slabik v pořadí, v jakém se počítají polohy:  " + " ".join(rests[:30]) + " …"], 12, 20)
        return y + 300
    items.append(frame(10, y, 980, 370))
    left, top, w, h = 100, y + 46, 13, 13
    for n, tag in enumerate(("žádné e", "jedno e", "dvě e")):
        items.append(text(left + (n * DISC + DISC / 2) * w, top - 8, tag, 11, fill=SOFT))
    for a in range(DISC):
        items.append(text(left - 8, top + a * h + 10, front[a] or "∅", 9, "end", mono=True))
        for c in range(3 * DISC):
            seen = GRILLE[(a + state["shift"][0]) % DISC][(c + state["shift"][1]) % (3 * DISC)]
            items.append(f'<rect x="{left + c * w:.1f}" y="{top + a * h:.1f}" width="{w}" height="{h}" fill="{"#ffffff" if seen else WOOD}" stroke="{SOFT}" stroke-width="{0.9 if seen else 0.3}"/>')
    items.append(f'<rect x="{left - 3:.1f}" y="{top - 3:.1f}" width="{3 * DISC * w + 6:.1f}" height="{DISC * h + 6:.1f}" fill="none" stroke="{RUST}" stroke-width="2.5"/>')
    items.append(arrow(left + 3 * DISC * w + 14, top + 60, left + 3 * DISC * w + 54, top + 60))
    items.append(arrow(left + 3 * DISC * w + 14, top + 60, left + 3 * DISC * w + 14, top + 100))
    items.append(text(left + 3 * DISC * w + 20, top + 122, "mřížka se na každém archu", 11, "start", fill=RUST))
    items.append(text(left + 3 * DISC * w + 20, top + 136, "přiloží jinak", 11, "start", fill=RUST))
    written(items, 30, top + DISC * h + 26, described(machine, state, state), 13, 20)
    return y + 370


def row_cells(machine: str, state: dict, a: int) -> tuple[list[list[str]], set]:
    """
    The row of the table of one front piece as three rows of back pieces (no e, one e, two e): the number of
    every open cell in the order they are counted, and the shut cells.
    """
    cells = opened(state, a) if machine == "P6" else [divmod(c, DISC) for c in visible(state, a)]
    number = {cell: n + 1 for n, cell in enumerate(cells)}
    table_ = [[str(number.get((count, b), "")) for b in range(DISC)] for count in range(3)]
    return table_, {(count, b) for count in range(3) for b in range(DISC) if (count, b) not in number}


def step_table(items: list[str], y: float, machine: str, step: dict, n: int, tables: tuple) -> float:
    state = step["state"]
    front, back = state["front"], state["back"]
    items.append(frame(10, y, 980, 338))
    items.append(text(30, y + 32, f"{n + 1}. slabika: {step['part']}", 18, "start", "bold"))
    if machine == "P6":
        prism(items, 660, y + 6, [{"faces": [f or "∅" for f in front], "front": step["a"], "name": "přední kus"}, {"faces": ["∅", "e", "ee"], "front": step["count"], "name": "počet e", "turns": step["count"] > 0}, {"faces": [b or "∅" for b in back], "front": back.index(step["tail"]), "name": "zadní kus", "turns": True}], width=70, face=36)
    cells, shut = row_cells(machine, state, step["a"])
    kind = "zarážky" if machine == "P6" else "mřížka"
    shown = step["piece"] or "∅"
    values = [
        f"① {'Slabika začíná samohláskou' if not step['head'] else 'Začátek slabiky je „' + step['head'] + '“'}: v seznamu začátků je na {step['a'] + 1}. místě,",
        f"     tedy přední kus {shown}" + (" (první kroužek)." if machine == "P6" else " (řádek tabulky)."),
        f"② Zbytek slabiky je „{step['rest']}“: v seznamu zbytků je na {step['r'] + 1}. místě.",
        f"③ Počítej jen políčka, která {kind} nechá otevřená: {step['r'] + 1}. otevřené" if step["r"] < len(cells[0]) * 3 - len(shut) else f"③ Otevřených políček je jen {3 * DISC - len(shut)}: počítá se dokola.",
        f"     je {('žádné e', 'jedno e', 'dvě e')[step['count']]} a zadní kus {step['tail'] or '∅'}.",
    ]
    written(items, 30, y + 62, values, 13, 24)
    items.append(text(700 if machine == "P6" else 620, y + 176 if machine == "P6" else y + 120, "= " + step["word"], 25, "start", "bold", mono=True))
    grid(items, 50, y + 226, [b or "∅" for b in back], ["žádné e", "e", "ee"], cells, shut, (step["count"], back.index(step["tail"])), cover="#c9ced6" if machine == "P6" else WOOD)
    items.append(text(30, y + 190, f"Řádek tabulky pro přední kus {shown}; " + ("šedá políčka drží zarážky" if machine == "P6" else "hnědá políčka zakrývá mřížka") + ", čísla jsou pořadí otevřených políček.", 12, "start", fill=SOFT))
    return y + 350


def rest_list(items: list[str], y: float, state: dict, tables: tuple) -> float:
    """
    P9 at rest: the list of the sheet next to the wheel.
    """
    items.append(frame(10, y, 980, 510))
    volvelle(items, 245, y + 270, "P9", state, tables)
    codes = sheet_list(state, 1)
    items.append(text(660, y + 34, "seznam prvního archu (začátek)", 13, weight="bold"))
    for n, (word, code) in enumerate(list(codes.items())[:12]):
        left, top = 510 + 150 * (n // 6), y + 46 + 24 * (n % 6)
        items.append(f'<rect x="{left}" y="{top}" width="140" height="22" fill="{MARK if word == "aqua" else "#fbf7ee"}" stroke="{SOFT}" stroke-width="0.8"/>')
        items.append(text(left + 8, top + 16, word, 12, "start"))
        items.append(text(left + 132, top + 16, code, 12, "end", "bold", mono=True))
    written(items, 500, y + 230, described("P9", state, state), 13, 23)
    return y + 510


def sheet_list(state: dict, seed: int) -> dict[str, str]:
    plain = [w for w in read_text(SOURCE) if w]
    listed = [w for w, _ in Counter(plain[: 4 * OUTPUT]).most_common(LISTED)]
    codes = random.Random(seed).sample([(a, b) for a in range(DISC) for b in range(DISC)], LISTED)
    return {word: state["front"][a] + "ee" + state["back"][b] for word, (a, b) in zip(listed, codes)}


def steps_list(items: list[str], y: float, state: dict, tables: tuple) -> float:
    codes = sheet_list(state, 1)
    items.append(frame(10, y, 980, 150))
    place_ = list(codes).index("aqua") + 1
    items.append(text(30, y + 34, "slovo aqua", 18, "start", "bold"))
    written(items, 30, y + 64, [f"① Je aqua v seznamu archu? Ano, na {place_}. řádku.", f"② Opiš, co stojí vedle: {codes['aqua']}. Kolo se vůbec nepoužije.", "!Slovo ze seznamu má vždycky dvě e; slova psaná kolem mají nejvýš jedno."], 14, 26)
    items.append(text(640, y + 80, "= " + codes["aqua"], 25, "start", "bold", mono=True))
    y += 162
    for n, step in enumerate(spell("P9", "vite", dict(state), tables)):
        items.append(frame(10, y, 980, 510))
        volvelle(items, 245, y + 270, "P9", step["state"], tables, step["a"], step["r"])
        items.append(text(500, y + 38, f"slovo vite v seznamu není; {n + 1}. slabika: {step['part']}", 16, "start", "bold"))
        bottom = written(items, 500, y + 70, said("P9", step, n), 13, 25)
        items.append(text(760, bottom + 24, "= " + step["word"], 25, "start", "bold", mono=True))
        y += 522
    return y


def outcome(items: list[str], y: float, machine: str, first: dict, second: dict, tables: tuple) -> float:
    """
    The last part of a figure: AQUA and a longer phrase under the first and the second setting, and the notes.
    """
    names = NAMES[machine]
    for message in (MESSAGE, PHRASE):
        if machine == "P9":
            lists = [sheet_list(first, 1), sheet_list(first, 2)]
            rows_ = [("slova a slabiky", [part for word in message.split() for part in ([word] if word in lists[0] else syllabify(word, VOWELS))], False, "#ffffff")]
            for codes, name, fill in zip(lists, names, (MARK, GREEN)):
                cells = []
                for word in message.split():
                    cells += [codes[word]] if word in codes else [step["word"] for step in spell("P9", word, dict(first), tables)]
                rows_.append((name, cells, True, fill))
        else:
            made = [spell(machine, message, dict(first), tables), spell("plain" if machine == "P6" else machine, message, dict(second), tables)]
            if machine == "P2":
                made[1] = [spell("P2", part, {**first, "inside": True}, tables)[0] for part in (step["part"] for step in made[0])]
            rows_ = [("slabiky", [step["part"] for step in made[0]], False, "#ffffff")] + [(name, [step["word"] for step in steps], True, fill) for steps, name, fill in zip(made, names, (MARK, GREEN))]
        items.append(text(20, y + 16, f"{message.upper()}", 13, "start", "bold"))
        y = aligned(items, y + 26, rows_) + 12
    if machine == "P2":
        ways = [("popisek", {"inside": True}), ("začátek řádku", {}), ("po slově chedy", {"before": "chedy", "inside": True}), ("po slově daiin", {"before": "daiin", "inside": True})]
        made = [spell("P2", "rosa", {**first, **change}, tables) for _, change in ways]
        items.append(text(20, y + 16, "ROSA (popisek je jen první slabika)", 13, "start", "bold"))
        y = aligned(items, y + 26, [("slabiky", [step["part"] for step in made[0]], False, "#ffffff")] + [(name, [step["word"] for step in steps][: 1 if name == "popisek" else 2] + [""] * (name == "popisek"), True, fill) for (name, _), steps, fill in zip(ways, made, (BLUE, MARK, GREEN, GREEN))]) + 12
    return written(items, 20, y + 18, NOTES[machine], 13, 22)


def samples() -> None:
    """
    The examples quoted in the document: AQUA and the phrase under both settings of every machine, and whether
    every word reads back to its syllable alone.
    """
    tables = disc_tables()
    print("  beginnings of syllables: " + " ".join(h or "-" for h in tables[0]))
    print("  rests of syllables: " + " ".join(tables[1]))
    for machine in MACHINES:
        first, second = state_of(machine), state_of(machine)
        first.update(SETTING[machine][0])
        second.update(SETTING[machine][1])
        if machine == "P10":
            first, second = state_of(machine, "1"), state_of(machine, "2")
        print(f"\n  {machine} {TITLES[machine]}")
        for message in (MESSAGE, PHRASE, "rosa"):
            if machine == "P9":
                for seed in (1, 2):
                    codes = sheet_list(first, seed)
                    print(f"     {message:<22} {NAMES[machine][seed - 1]:<16} " + " ".join(codes[word] if word in codes else " ".join(step["word"] for step in spell("P9", word, dict(first), tables)) for word in message.split()))
                continue
            for state, name, engine in ((first, NAMES[machine][0], machine), (second, NAMES[machine][1], "plain" if machine == "P6" else machine)):
                made = spell(engine, message, dict(state), tables)
                if machine == "P2" and state is second:
                    made = [spell("P2", step["part"], {**first, "inside": True}, tables)[0] for step in spell("P2", message, dict(first), tables)]
                print(f"     {message:<22} {name:<16} " + " ".join(step["word"] for step in made) + f"     reads back alone: {sum(step['clear'] for step in made)} of {len(made)}")
        if machine == "P1":
            for state in (first, second):
                print("     label of the thing aqua: " + "".join(str(x) if isinstance(x, str) else "e" * x for x in place("P1", state, -state["key"] % DISC, tables[1].index("a"))))
        if machine == "P2":
            thing = spell("P2", "rosa", {**first, "inside": True}, tables)[0]
            print("     label of the thing rosa: " + thing["word"])


def figures(wanted: list[str]) -> None:
    out = Path("../images/stroje")
    out.mkdir(parents=True, exist_ok=True)
    for machine, name in FILES.items():
        if wanted and machine not in wanted:
            continue
        body = figure(machine)
        (out / f"{name}.svg").write_text(body, encoding="utf-8")
        print(f"  {name}.svg  {len(body)} bytes")


if __name__ == "__main__":
    main()
