"""
The rod with ten rings as a cipher: can a text be written on it, and does the result look like the manuscript?

The tool: a rod with ten small rings, one for every place of the word (scripts/slot_rings.py); a ring has two to
six faces, the first face is the rest "-". The word is the row of faces turned to the scribe. Three ways to write:
- syllable as a number: the syllables of the text stand in a list by how common they are; the rings count like
  the wheels of a counter, the ring that rests least in the manuscript turning fastest, and settings whose word
  could be read two ways are passed over; the n-th syllable is the n-th setting,
- word as a number: the same with whole words of the text,
- syllable in three pieces: what stands before the vowel sets the four front rings, the vowels set the three
  counts (e, a/o, i; never all three at rest), what follows the vowels sets the three back rings.
Measured for one text of every language group written in Latin letters, as scripts/cipher_family.py does, and
two measures of the tool itself next to the manuscript: the share of the rest face on every place, and how much
the places inside a word know of each other (bits above the same values dealt among the words of the page).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machine_prism.py
   words:    the same with the word "words" (measures the word as a number too; about half as long again)
   examples: the same with the word "examples" (AQUA and one sentence, step by step, read back)
   figure:   the same with the word "figure" (writes images/mechanismus/m7b_hranol.svg)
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
from facts import Context
from slot_rings import cut
from core_gain import gain
from functools import cache
from core_gain import cores
from label_pages import read
from lm_gain import read_text
from slot_rings import mutual
from figure_parts import svg
from figure_parts import INK
from figure_parts import text
from figure_parts import RUST
from figure_parts import SOFT
from figure_parts import prism
from slot_rings import entropy
from slot_rings import PLACES
from cipher_family import GAIN
from cipher_family import LINE
from collections import Counter
from cipher_family import SHEET
from cipher_family import traces
from cipher_family import OUTPUT
from cipher_family import VOWELS
from multiprocessing import Pool
from cipher_family import variety
from cipher_family import ranking
from syllable_id import syllabify
from cipher_family import PARAGRAPH
from lines import voynich_paragraphs

RINGS = (
    ("začátek", ("-", "o", "qo", "d", "y", "s")),
    ("lavice", ("-", "ch", "sh")),
    ("vysoký znak", ("-", "k", "t", "p", "cth", "ckh")),
    ("lavice 2", ("-", "ch")),
    ("počet e", ("-", "e", "ee")),
    ("a/o", ("-", "a", "o")),
    ("počet i", ("-", "ii", "i")),
    ("d", ("-", "d")),
    ("koncový znak", ("-", "l", "n", "r", "s", "m")),
    ("y", ("-", "y")),
)
FRONT = (0, 1, 2, 3)
COUNTS = (4, 5, 6)
BACK = (7, 8, 9)
WAYS = ("syllable as a number", "word as a number", "syllable in three pieces")
STORE = Path("machine_prism")
SOURCE = "latin_herbarium_egerton747"
OTHER = "latin_legenda_aurea"
MESSAGE = "aqua"
PHRASE = "aqua vite bis in die"
SHUFFLES = 3
HANDS = "123"
SPLIT = re.compile(f"^([^{VOWELS}]*)([{VOWELS}]*)(.*)$")

Setting = tuple[int, ...]


def main() -> None:
    if "examples" in sys.argv[1:]:
        return examples()
    if "figure" in sys.argv[1:]:
        return figure()
    order = turning()
    print("  the tool: " + "; ".join(f"{PLACES[k]} {len(RINGS[k][1])}" for k in range(10)))
    print(f"     settings: {math.prod(len(faces) for _, faces in RINGS)}; written apart from every other (read back by the pattern): {len(counted())}")
    print("     order of turning, the fastest ring first (by the share of rest in hands 1, 2, 3): " + ", ".join(PLACES[k] for k in order))
    front, middle, back = pieces()
    table = lookup()
    print(f"     three pieces: {len(front)} front settings, {len(middle)} of the counts, {len(back)} back settings; {len(front) * len(middle) * len(back)} words, {sum(len(v) > 1 for v in table.values())} of them written by two settings")
    manuscript()
    controls()
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    STORE.mkdir(exist_ok=True)
    chosen = WAYS if "words" in sys.argv[1:] else (WAYS[0], WAYS[2])
    jobs = [(name, way) for name in sorted(groups.values()) for way in chosen]
    with Pool(2) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    for way in WAYS:
        mine = [r for r in rows if r["way"] == way]
        if not mine:
            continue

        def mid(key: str, k: int | None = None) -> float:
            return statistics.median(r[key] if k is None else r[key][k] for r in mine)

        often = Counter(f for r in mine for f in r["failed"])
        print(f"\n  {way}: {len(mine)} texts", flush=True)
        print(f"     facts passed of {len(FACTS)}: median {mid('passed')}, best {max(r['passed'] for r in mine)}")
        print(f"     word gain: median {mid('word gain'):.3f}, lowest {min(r['word gain'] for r in mine):.3f}")
        print(f"     core gain: median {mid('core gain'):.3f}, lowest {min(r['core gain'] for r in mine):.3f}")
        print(f"     ending -> next core: median {mid('seam'):.3f};  place in line -> ending: median {mid('spot'):.3f}")
        print(f"     four commonest cores: median {mid('head'):.0%} of the words")
        print(f"     written words found in Voynich B: median {mid('found'):.0%}")
        print(f"     glyphs per letter of the input: median {mid('length'):.2f}")
        print(f"     different words in the first {OUTPUT // 2}: median {mid('kinds half')}, in {OUTPUT}: median {mid('kinds')}; of them standing once: median {mid('once'):.0%}")
        print(f"     read back: median {mid('read back'):.1%} of the written words, lowest {min(r['read back'] for r in mine):.1%};  units that have a setting of their own: median {mid('covered'):.1%}")
        print("     share of rest on every place:  " + "  ".join(f"{PLACES[k]} {mid('rest', k):.0%}" for k in range(10)))
        print(f"     places tied inside the word: strongest front tie median {mid('front tie'):.3f}, strongest back tie median {mid('back tie'):.3f}, strongest tie of a front and a back place {mid('across tie'):.3f}")
        print(f"     strongest tie of any two places: median {statistics.median(float(re.search(r'-?[0-9.]+(?=  |$)', r['strongest'])[0]) for r in mine):.3f};  which: {', '.join(f'{pair} ({n})' for pair, n in Counter(re.match(r'(.+?) -?[0-9.]+(  |$)', r['strongest'])[1] for r in mine).most_common(3))}")
        print(f"     bits of a word: median {mid('bits'):.2f}; if the places were free of each other: {mid('apart'):.2f}; different settings: {mid('settings')}")
        print(f"     rings turned from one word to the next: median {mid('moved'):.2f} of 10")
        print(f"     fails in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")


def run(job: tuple[str, str]) -> dict | None:
    name, way = job
    kept = STORE / f"{name}.{way.replace(' ', '_')}.json"
    if kept.exists():
        return json.loads(kept.read_text())
    plain = [w for w in read_text(name) if w]
    letters = [c for w in plain[:300] for c in w]
    if sum(c in "abcdefghijklmnopqrstuvwxyz" for c in letters) < 0.9 * len(letters):
        return None
    units = (plain if way == WAYS[1] else [s for w in plain for s in syllabify(w, VOWELS)])[:OUTPUT]
    if len(units) < OUTPUT:
        return None
    scribe = Scribe(way, units)
    made = [scribe.write(u) for u in units]
    written = [spell(s) for s in made]
    words = [tuple(GLYPHS.findall(w)) for w in written]
    lines = [words[i : i + LINE] for i in range(0, len(words), LINE)]
    paragraphs = [lines[i : i + PARAGRAPH] for i in range(0, len(lines), PARAGRAPH)]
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
    known = {"".join(w) for p in voynich_paragraphs("B") for line in p for w in line}
    seam, spot, head = traces(paragraphs)
    half, whole = variety(written)
    row = {
        "name": name,
        "way": way,
        "passed": len(FACTS) - len(failed),
        "failed": failed,
        "word gain": values[GAIN],
        "core gain": gain(cores(paragraphs)),
        "found": sum(w in known for w in written) / len(written),
        "length": sum(len(w) for w in words) / sum(len(u) for u in units),
        "seam": seam,
        "spot": spot,
        "head": head,
        "kinds half": half[1],
        "kinds": whole[1],
        "once": whole[2],
        "read back": sum(scribe.read(w) == u for w, u in zip(written, units)) / len(units),
        "covered": sum(scribe.fits(u) for u in units) / len(units),
        "moved": statistics.mean(sum(x != y for x, y in zip(a, b)) for a, b in zip(made, made[1:])),
        **shape([[cut((w,)) for w in written[i : i + SHEET]] for i in range(0, len(written), SHEET)]),
    }
    kept.write_text(json.dumps(row))
    return row


class Scribe:
    """
    The lists a scribe would keep next to the rod, made from the text itself: the commonest unit first.
    """

    def __init__(self, way: str, units: list[str]):
        self.way = way
        if way == WAYS[2]:
            split = [three(u) for u in units]
            self.rank = [ranking([s[k] for s in split]) for k in range(3)]
            self.back = [{i: x for x, i in rank.items()} for rank in self.rank]
        else:
            self.rank = ranking(units)
            self.back = {i: x for x, i in self.rank.items()}

    def fits(self, unit: str) -> bool:
        if self.way != WAYS[2]:
            return self.rank[unit] < len(counted())
        return all(self.rank[k][part] < len(piece) for k, (part, piece) in enumerate(zip(three(unit), pieces())))

    def write(self, unit: str) -> Setting:
        if self.way != WAYS[2]:
            return counted()[self.rank[unit] % len(counted())]
        chosen = [piece[self.rank[k][part] % len(piece)] for k, (part, piece) in enumerate(zip(three(unit), pieces()))]
        return tuple(sum(faces) for faces in zip(*chosen))

    def read(self, word: str) -> str | None:
        """
        The unit a reader with the same lists gets from the written word; None when the word can be read two ways.
        """
        if self.way != WAYS[2]:
            return self.back.get(number(word))
        found = lookup().get(word, [])
        if len(found) != 1:
            return None
        return "".join(self.back[k].get(n, "?") for k, n in enumerate(found[0]))


def three(syllable: str) -> tuple[str, str, str]:
    return SPLIT.match(syllable).groups()


def spell(setting: Setting) -> str:
    return "".join(RINGS[k][1][face] for k, face in enumerate(setting)).replace("-", "")


def faces(setting: Setting) -> tuple[str, ...]:
    return tuple(RINGS[k][1][face] for k, face in enumerate(setting))


def dial(n: int, places: tuple[int, ...]) -> Setting:
    """
    The number n counted on the given rings, the first of them turning fastest; the other rings rest.
    """
    setting = [0] * len(RINGS)
    for k in places:
        n, setting[k] = divmod(n, len(RINGS[k][1]))
    return tuple(setting)


@cache
def turning() -> tuple[int, ...]:
    """
    The rings from the one that rests least in the manuscript to the one that rests most.
    """
    rest = [statistics.mean(share[k] for share in shares().values()) for k in range(len(RINGS))]
    return tuple(sorted(range(len(RINGS)), key=lambda k: rest[k]))


@cache
def shares() -> dict[str, list[float]]:
    out = {}
    for hand, pages in hands().items():
        fit = [w for page in pages for w in page if w]
        out[hand] = [sum(w[k] == "-" for w in fit) / len(fit) for k in range(len(RINGS))]
    return out


@cache
def hands() -> dict[str, list[list]]:
    pages = read()
    return {hand: [[cut(w) for line in page.lines if line.kind.startswith("P") for w in line.words] for page in pages.values() if page.hand == hand] for hand in HANDS}


@cache
def counted() -> list[Setting]:
    """
    The settings in the order of counting, without those whose word the pattern would read as another setting
    and without the one that writes nothing.
    """
    order = turning()
    total = math.prod(len(f) for _, f in RINGS)
    return [s for s in (dial(n, order) for n in range(1, total)) if cut((spell(s),)) == faces(s)]


@cache
def number(word: str) -> int | None:
    return places().get(word)


@cache
def places() -> dict[str, int]:
    return {spell(s): n for n, s in enumerate(counted())}


@cache
def pieces() -> tuple[list[Setting], list[Setting], list[Setting]]:
    """
    The settings of the four front rings (without those the pattern reads otherwise), of the three counts
    (without the rest of all three) and of the three back rings, each group counted on its own rings.
    """
    order = turning()
    groups = []
    for group, first in ((FRONT, 0), (COUNTS, 1), (BACK, 0)):
        mine = tuple(k for k in order if k in group)
        total = math.prod(len(RINGS[k][1]) for k in group)
        found = [dial(n, mine) for n in range(first, total)]
        if group == FRONT:
            found = [s for s in found if not any(s) or cut((spell(s),)) == faces(s)]
        groups.append(found)
    return tuple(groups)


@cache
def lookup() -> dict[str, list[tuple[int, int, int]]]:
    front, middle, back = pieces()
    out = {}
    for a, x in enumerate(front):
        for b, y in enumerate(middle):
            for c, z in enumerate(back):
                out.setdefault(spell(x) + spell(y) + spell(z), []).append((a, b, c))
    return out


def shape(pages: list[list]) -> dict:
    """
    The two measures of the tool: the share of rest on every place, and what the places inside a word share.
    """
    fit = [w for page in pages for w in page if w]
    rng = random.Random(1)
    ties = {}
    for a in range(len(RINGS)):
        for b in range(a + 1, len(RINGS)):
            raw = mutual([(w[a], w[b]) for w in fit])
            mixed = []
            for _ in range(SHUFFLES):
                dealt = []
                for page in pages:
                    words = [w for w in page if w]
                    seconds = [w[b] for w in words]
                    rng.shuffle(seconds)
                    dealt += [(w[a], s) for w, s in zip(words, seconds)]
                mixed.append(mutual(dealt))
            ties[a, b] = raw - statistics.mean(mixed)
    return {
        "fit": len(fit) / sum(len(page) for page in pages),
        "rest": [sum(w[k] == "-" for w in fit) / len(fit) for k in range(len(RINGS))],
        "front tie": max(v for (a, b), v in ties.items() if b in FRONT),
        "back tie": max(v for (a, b), v in ties.items() if a in BACK + COUNTS[1:]),
        "across tie": max(v for (a, b), v in ties.items() if a in FRONT and b in BACK + COUNTS[1:]),
        "bits": entropy(Counter(fit)),
        "apart": sum(entropy(Counter(w[k] for w in fit)) for k in range(len(RINGS))),
        "settings": len(set(fit)),
        "strongest": "  ".join(f"{PLACES[a]}~{PLACES[b]} {v:.3f}" for v, a, b in sorted(((v, a, b) for (a, b), v in ties.items()), reverse=True)[:5]),
    }


def report(title: str, found: dict) -> None:
    print(f"  {title}")
    print("     share of rest on every place:  " + "  ".join(f"{PLACES[k]} {found['rest'][k]:.0%}" for k in range(10)))
    print(f"     strongest front tie {found['front tie']:.3f}, strongest back tie {found['back tie']:.3f}, strongest tie of a front and a back place {found['across tie']:.3f};  {found['strongest']}")
    print(f"     bits of a word: {found['bits']:.2f}; if the places were free of each other: {found['apart']:.2f}; different settings: {found['settings']}; {found['fit']:.1%} of the words fit the pattern", flush=True)


def manuscript() -> None:
    for hand, pages in hands().items():
        report(f"manuscript, hand {hand}", shape(pages))


def controls() -> None:
    """
    The measure of ties on a text where it must give nothing (every place dealt among the words of the page on
    its own; words drawn from free rings) and on one where a tie is planted (the y ring shows y when the closing
    ring rests).
    """
    rng = random.Random(1)
    dealt = []
    for page in hands()["2"]:
        words = [w for w in page if w]
        columns = [[w[k] for w in words] for k in range(len(RINGS))]
        for column in columns:
            rng.shuffle(column)
        dealt.append(list(zip(*columns)))
    report("control, hand 2 with every place dealt among the words of the page on its own", shape(dealt))
    fit = [w for page in hands()["2"] for w in page if w]
    columns = [[w[k] for w in fit] for k in range(len(RINGS))]
    free = [tuple(rng.choice(column) for column in columns) for _ in range(OUTPUT)]
    report("control, words drawn from free rings with the shares of hand 2", shape([free[i : i + SHEET] for i in range(0, OUTPUT, SHEET)]))
    planted = [w[:9] + ("y" if w[8] == "-" else "-",) for w in free]
    report("control, the same with a tie planted: y stands exactly when the closing ring rests", shape([planted[i : i + SHEET] for i in range(0, OUTPUT, SHEET)]))


@cache
def lists(name: str, way: str) -> Scribe:
    plain = [w for w in read_text(name) if w]
    return Scribe(way, (plain if way == WAYS[1] else [s for w in plain for s in syllabify(w, VOWELS)])[:OUTPUT])


def steps(way: str, phrase: str, name: str = SOURCE) -> list[dict]:
    """
    Every unit of the phrase with its place in the lists, the setting, the rings moved from the word before
    (from rest for the first one), the written word and the word read back; the reading is checked.
    """
    scribe = lists(name, way)
    units = phrase.split() if way == WAYS[1] else [s for w in phrase.split() for s in syllabify(w, VOWELS)]
    out, last = [], (0,) * len(RINGS)
    for unit in units:
        setting = scribe.write(unit)
        word = spell(setting)
        if scribe.read(word) != unit:
            raise ValueError(f"{unit} is written {word} and read back {scribe.read(word)}")
        ranks = [scribe.rank[k][part] for k, part in enumerate(three(unit))] if way == WAYS[2] else [scribe.rank[unit]]
        out.append({"unit": unit, "parts": three(unit), "ranks": ranks, "setting": setting, "moved": [k for k in range(len(RINGS)) if setting[k] != last[k]], "word": word})
        last = setting
    return out


def examples() -> None:
    for way in WAYS:
        print(f"\n  {way}")
        for phrase in (MESSAGE, PHRASE):
            missing = [w for w in phrase.split() if way == WAYS[1] and w not in lists(SOURCE, way).rank]
            if missing:
                print(f"     {phrase}: not in the list of words: {' '.join(missing)}")
                continue
            made = steps(way, phrase)
            print(f"     {phrase}  ->  {' '.join(s['word'] for s in made)}   ({sum(len(GLYPHS.findall(s['word'])) for s in made) / len(phrase.replace(' ', '')):.2f} glyphs per letter; read back: {' '.join(s['unit'] for s in made)})")
            for s in made:
                print(f"        {s['unit']:<6} places in the lists (from 0) {s['ranks']}  parts {s['parts'] if way == WAYS[2] else ''}  rings {' '.join(faces(s['setting']))}  turned: {', '.join(PLACES[k] for k in s['moved'])}  ->  {s['word']}")
        print(f"     {MESSAGE} with the lists made from {OTHER}:  {' '.join(s['word'] for s in steps(way, MESSAGE, OTHER))}")


def drawn(setting: Setting, moved: list[int]) -> list[dict]:
    return [{"faces": list(RINGS[k][1]), "front": setting[k], "name": RINGS[k][0], "picked": k in moved, "turns": k in moved} for k in range(len(RINGS))]


def figure() -> None:
    order = turning()
    x, width = 120, 64
    edge = x + len(RINGS) * (width + 10) + 22
    items = [text(500, 30, "Hranol s deseti navlečenými kroužky", 20, weight="bold")]
    items.append(text(500, 52, "Tyčka, na ní deset kroužků o dvou, třech nebo šesti stranách. Slovo je řada stran obrácených k písaři; strana „-“ znamená nic.", 13, fill=SOFT))
    items.append(text(40, 84, "1. Pomůcka v klidu", 16, "start", weight="bold"))
    bottom = prism(items, x, 96, drawn((0,) * len(RINGS), []), width)
    for k in range(len(RINGS)):
        items.append(text(x + k * (width + 10) + width / 2, bottom + 6, f"točí se {order.index(k) + 1}.", 11, fill=RUST))
    items.append(text(edge, 96 + 64 + 4, "tyčka", 10, "start", fill=SOFT))
    items.append(text(edge, 96 + 64 + 28, "strana, která", 10, "start", fill=SOFT))
    items.append(text(edge, 96 + 64 + 40, "přijde otočením", 10, "start", fill=SOFT))
    items.append(text(500, bottom + 30, "Všechny kroužky v klidu nepíšou nic. Pořadí pod kroužky říká, který se při počítání točí nejdřív: ten, který je v rukopisu nejméně často v klidu.", 12, fill=SOFT))
    y = bottom + 66
    titles = {
        WAYS[0]: ("2a. Slabika jako číslo", "Slabiky stojí v seznamu od nejčastější. Pořadí slabiky se na kroužcích napočítá jako na počítadle; častá slabika nechá skoro všechny kroužky v klidu."),
        WAYS[2]: ("2b. Slabika po kusech", "Tři krátké seznamy. Začátek slabiky nastaví čtyři přední kroužky, samohlásky tři počty (e, a/o, i), konec slabiky tři zadní kroužky."),
    }
    results = {}
    for way in (WAYS[0], WAYS[2]):
        items.append(text(40, y, titles[way][0], 16, "start", weight="bold"))
        items.append(text(40, y + 20, titles[way][1], 12, "start", fill=SOFT))
        y += 30
        made = steps(way, MESSAGE)
        results[way] = made
        for n, step in enumerate(made):
            bottom = prism(items, x, y, drawn(step["setting"], step["moved"]), width)
            if way == WAYS[0]:
                note = f"slabika „{step['unit']}“ je v seznamu {step['ranks'][0] + 1}."
            else:
                note = "slabika „{}“: začátek „{}“ je ve svém seznamu {}., samohlásky „{}“ {}., konec „{}“ {}.".format(step["unit"], *(v for part, rank in zip(step["parts"], step["ranks"]) for v in (part or "nic", rank + 1)))
            turned = ", ".join(RINGS[k][0] for k in step["moved"]) or "žádný"
            items.append(text(40, bottom + 18, f"Krok {n + 1}: {note}", 13, "start"))
            items.append(text(40, bottom + 38, f"Otočit kroužky: {turned}. Zleva doprava se čte:", 13, "start"))
            items.append(text(40 + 7.4 * len(f"Otočit kroužky: {turned}. Zleva doprava se čte:") + 14, bottom + 39, step["word"], 17, "start", weight="bold", mono=True, fill=RUST))
            y = bottom + 56
        y += 26
    items.append(text(40, y, "3. Výsledek", 16, "start", weight="bold"))
    y += 26
    rows = [(f"AQUA, slabika jako číslo:", " ".join(s["word"] for s in results[WAYS[0]])), (f"AQUA, slabika po kusech:", " ".join(s["word"] for s in results[WAYS[2]]))]
    for way, name in ((WAYS[0], "číslo"), (WAYS[2], "po kusech")):
        made = steps(way, PHRASE)
        rows.append((f"{PHRASE.upper()}, {name}:", " ".join(s["word"] for s in made)))
        rows.append(("přečteno zpět:", " ".join(s["unit"] for s in made)))
    for way, name in ((WAYS[0], "číslo"), (WAYS[2], "po kusech")):
        rows.append((f"AQUA se seznamy z jiného textu, {name}:", " ".join(s["word"] for s in steps(way, MESSAGE, OTHER))))
    for label, value in rows:
        items.append(text(400, y, label, 13, "end", fill=SOFT if label.startswith("přečteno") else INK))
        items.append(text(416, y, value, 14, "start", weight="normal" if label.startswith("přečteno") else "bold", mono=True))
        y += 24
    items.append(text(500, y + 8, "Pomůcka nemá stav: totéž slovo vyjde pokaždé stejně. Jiný seznam slabik dá jiná slova.", 12, fill=SOFT))
    out = Path(__file__).resolve().parent.parent / "images" / "mechanismus" / "m7b_hranol.svg"
    out.write_text(svg(1000, int(y + 30), items), encoding="utf-8")
    print(f"  written {out}")


if __name__ == "__main__":
    main()
