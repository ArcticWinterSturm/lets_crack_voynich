"""
The turning grille: a square with windows cut in it, laid on the leaf, written through, turned by 90 degrees
and written through again, four times, until the square under it is full; the square is then copied out row
by row. (RemoteFox, 3 Oct 2026)

The grille does not make words, it only changes their order, so every machine here has two layers: a table that
turns the text into words of the manuscript (the syllable table of scripts/cipher_family.py, or its two discs
of front and back pieces) and a grille that moves them.
- G1: a square of 6 x 6 cells, a whole word in every window (two cuts of the windows: at random, and so that no
  two windows written one after the other are neighbours in the row),
- G2: a square of 6 x 6 half cells, a word is two half cells side by side; a window over a left half takes the
  next front piece, a window over a right half the next back piece, so the two halves of a written word come
  from different syllables,
- G3: a strip of 2 x 8 cells laid on two lines, a whole word in every window; the strip is turned end for end
  and turned over (four positions),
- G4: a square of another size (3, 4, 5 or 6 cells a side) on every sheet; in a square of odd size the middle
  cell comes under a window in every position and is written only in the first.
Each of them alone and with one more layer: when the square is copied into lines, a word whose core starts
with k or t takes the beginning that the last glyph of the word before asks for (the seam).

For one text of every second language group in Latin script (TEXTS of them): the measures of scripts/cipher_family.py and the
seam (what the last glyph of a word says about the first glyph of the next word, bits above the same words
shuffled inside blocks of 300), next to the same syllable table written in the order of speech. Every written
text is read back through the same grille and compared with what went in.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_grille.py
"""

from __future__ import annotations

import sys
import json
import math
import random
import statistics
import functools
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from facts import Context
from core_gain import gain
from core_gain import cores
from lm_gain import read_text
from variants import merge
from q_marker import LOCUS
from collections import Counter
from q_marker import tokenize
from q_marker import PAGE_VAR
from slot_rings import cut
from slot_rings import three
from slot_rings import settings
from multiprocessing import Pool
from variants import FREE_VARIANTS
from q_marker import PAGE_HEADER
from cipher_family import LINE
from cipher_family import SEAM
from cipher_family import SHEET
from cipher_family import onset
from cipher_family import stock
from cipher_family import halves
from cipher_family import OUTPUT
from cipher_family import traces
from cipher_family import VOWELS
from cipher_family import ENDINGS
from cipher_family import ranking
from cipher_family import variety
from cipher_family import PARAGRAPH
from rotating_web import mutual
from syllable_id import syllabify

MACHINES = ("in order", "G1 square 6x6", "G1 windows apart", "G2 pieces 6x6", "G3 strip 2x8", "G4 size by sheet")
SIEVED = ("G1 windows apart", "G2 pieces 6x6", "G3 strip 2x8", "G4 size by sheet")
SIDES = (3, 4, 5, 6)
TRIES = 1500
TEXTS = 12
ROWS = Path("machines_grille_rows.jsonl")
GAIN = "word-bigram gain (bits)"
REFERENCE = "latin_herbarium_egerton747"
SHORT = "aqua vitae bis in die recipe radicem et folia salviae"
LONG = "recipe radicem et folia salviae et coque in vino albo usque ad consumptionem medietatis et da bibere mane"

Cell = tuple[int, int]


def main() -> None:
    examples()
    manuscript()
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = [n for n in sorted(groups.values()) if latin(n)][::2][:TEXTS]
    chosen = [m for m in MACHINES if m in sys.argv[1:]] or MACHINES
    rows = [json.loads(line) for line in ROWS.read_text().splitlines()] if ROWS.exists() else []
    done = {(r["name"], r["machine"]) for r in rows}
    jobs = [(name, machine) for name in names for machine in chosen if (name, machine) not in done]
    with Pool(2) as pool, ROWS.open("a") as store:
        for row in pool.imap_unordered(run, jobs):
            if row:
                rows.append(row)
                store.write(json.dumps(row) + "\n")
                store.flush()
    report([r for r in rows if r["name"] in names])


def report(rows: list[dict]) -> None:
    for machine in MACHINES:
        mine = [r for r in rows if r["machine"] == machine]
        if not mine:
            continue
        med = lambda key: statistics.median(r[key] for r in mine)
        print(f"\n  {machine}: {len(mine)} texts", flush=True)
        if "facts" in mine[0]:
            often = Counter(f for r in mine for f in r["failed"])
            print(f"     facts passed of {len(FACTS)}: median {med('facts')}, best {max(r['facts'] for r in mine)}")
            print(f"     fails in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")
        print(f"     word gain: median {med('word gain'):.3f}, lowest {min(r['word gain'] for r in mine):.3f}, at most 0.025 in {sum(r['word gain'] <= 0.025 for r in mine)}")
        print(f"     core gain: median {med('core gain'):.3f}, lowest {min(r['core gain'] for r in mine):.3f}, at most 0.005 in {sum(r['core gain'] <= 0.005 for r in mine)}")
        print(f"     ending -> next core: median {med('ending core'):.3f}; place in line -> ending: median {med('place ending'):.3f}")
        print(f"     four commonest cores: median {med('four'):.0%} of the words, highest {max(r['four'] for r in mine):.0%}")
        print(f"     written words found in Voynich B: median {med('found'):.0%}")
        print(f"     glyphs per letter of the input: median {med('length'):.2f}")
        print(f"     different words in {OUTPUT}: median {med('kinds')}, lowest {min(r['kinds'] for r in mine)}, highest {max(r['kinds'] for r in mine)}; of them standing once: median {med('once'):.0%}")
        print(f"     seam, last glyph -> first glyph of the next word: median {med('seam'):.3f} bits; with the seam layer {med('seam layered'):.3f}")
        print(f"     with the seam layer: word gain median {med('word gain layered'):.3f}, written words found in Voynich B {med('found layered'):.0%}")
        print(f"     words read right after the seam layer is taken off again: median {med('seam back'):.1%}, lowest {min(r['seam back'] for r in mine):.1%}")
        print(f"     input neighbours that are neighbours in the writing: median {med('kept'):.0%}; read back equal to the input in {sum(r['back'] for r in mine)} of {len(mine)}")
        if "split" in mine[0]:
            print(f"     words whose two halves the reader cuts where the scribe joined them: median {med('split'):.0%}")


def run(job: tuple[str, str]) -> dict | None:
    name, machine = job
    plain = [w for w in read_text(name) if w]
    rng = random.Random(name + machine)
    units, used = pieces(plain, rng) if machine.startswith("G2") else (*syllable_words(plain, rng),)
    written, laid = write(machine, units, rng)
    if len(written) < OUTPUT * 0.9:
        return None
    order = laid[0]
    flat = ["".join(w) if isinstance(w, tuple) else w for w in written]
    row = {"name": name, "machine": machine, "back": read_back(written, laid) == units[: len(order)]}
    paragraphs = paged(flat)
    if machine in SIEVED:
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
        row.update({"facts": len(FACTS) - len(failed), "failed": failed, "word gain": values[GAIN]})
    else:
        row["word gain"] = word_gain(paragraphs)
    known = known_words()
    seam, spot, head = traces(paragraphs)
    kinds = variety(flat)[-1]
    layered = with_seam(flat)
    row["seam back"] = sum(a == b for a, b in zip(without_seam(layered), flat)) / len(flat)
    row.update({"core gain": gain(cores(paragraphs)), "ending core": seam, "place ending": spot, "four": head})
    row.update({"found": sum(w in known for w in flat) / len(flat), "length": sum(len(GLYPHS.findall(w)) for w in flat) / used * len(units) / len(flat)})
    row.update({"kinds": kinds[1] * OUTPUT // kinds[0], "once": kinds[2], "seam": seam_bits(lined(flat)), "seam layered": seam_bits(lined(layered))})
    row.update({"word gain layered": word_gain(paged(layered)), "found layered": sum(w in known for w in layered) / len(layered)})
    row["kept"] = sum(abs(a - b) == 1 for a, b in zip(order, order[1:])) / max(len(order) - 1, 1)
    if machine.startswith("G2"):
        row["split"] = sum(halved(w) == w for w in written) / len(written)
    return row


def latin(name: str) -> bool:
    letters = [c for w in read_text(name)[:6000] for c in w][:20000]
    return sum(c in "abcdefghijklmnopqrstuvwxyz" for c in letters) > 0.9 * len(letters)


def known_words() -> set[str]:
    from lines import voynich_paragraphs

    return {"".join(w) for p in voynich_paragraphs("B") for line in p for w in line}


def lined(flat: list[str]) -> list[list[tuple[str, ...]]]:
    words = [tuple(GLYPHS.findall(w)) for w in flat]
    return [words[i : i + LINE] for i in range(0, len(words), LINE)]


def paged(flat: list[str]) -> list[list[list[tuple[str, ...]]]]:
    lines = lined(flat)
    return [lines[i : i + PARAGRAPH] for i in range(0, len(lines), PARAGRAPH)]


def word_gain(paragraphs: list) -> float:
    fact = next(f for f in FACTS if f.name == GAIN)
    return fact.measure(Context(paragraphs))


def seam_bits(lines: list[list[tuple[str, ...]]], block: int = SHEET // LINE, shuffles: int = 5) -> float:
    """
    What the last glyph of a word says about the first glyph of the next word of the line, in bits, above the
    same words shuffled inside blocks of lines.
    """
    rng = random.Random(1)
    blocks = [lines[i : i + block] for i in range(0, len(lines), block)]
    pairs = lambda text: Counter((a[-1], b[0]) for group in text for line in group for a, b in zip(line, line[1:]))
    mixed = []
    for _ in range(shuffles):
        text = []
        for group in blocks:
            words = [w for line in group for w in line]
            rng.shuffle(words)
            at, lines_out = 0, []
            for line in group:
                lines_out.append(words[at : at + len(line)])
                at += len(line)
            text.append(lines_out)
        mixed.append(mutual(pairs(text)))
    return mutual(pairs(blocks)) - statistics.mean(mixed)


def with_seam(flat: list[str]) -> list[str]:
    """
    The layer put on while the square is copied into lines: a word that starts with k or t takes the beginning
    asked for by the last glyph of the word written before it in the line.
    """
    out = []
    for i, word in enumerate(flat):
        begin = SEAM.get(out[-1][-1], "") if i % LINE and word[:1] in ("k", "t") else ""
        out.append(begin + word)
    return out


def without_seam(layered: list[str]) -> list[str]:
    out = []
    for i, word in enumerate(layered):
        begin = SEAM.get(layered[i - 1][-1], "") if i % LINE else ""
        bare = word[len(begin) :] if begin and word.startswith(begin) and word[len(begin) : len(begin) + 1] in ("k", "t") else word
        out.append(bare)
    return out


def syllable_words(plain: list[str], rng: random.Random, limit: int = OUTPUT, tables: tuple | None = None) -> tuple[list[str], int]:
    """
    The syllable table of cipher_family ("syllables") without its beginnings: what stands up to the vowel gives
    the core, the rest the ending from a disc turned once in SHEET words.
    """
    units = [halves(s) for w in plain for s in syllabify(w, VOWELS)][:limit]
    rank, place = tables or tables_of(units)
    ring = ring_of_cores()
    out, key = [], 0
    for i, unit in enumerate(units):
        if i % SHEET == 0 and rng is not None:
            key = rng.randrange(len(ENDINGS))
        out.append(ring[rank.get(unit[0], len(rank)) % len(ring)] + ENDINGS[(place.get(unit[1], len(place)) + key) % len(ENDINGS)])
    return out, sum(len(x) for u in units for x in u)


@functools.lru_cache
def ring_of_cores() -> tuple[str, ...]:
    return tuple(stock())


def tables_of(units: list[tuple[str, str]]) -> tuple[dict, dict]:
    codas = ranking([u[1] for u in units])
    return ranking([u[0] for u in units]), {x: i for i, x in enumerate(sorted(codas))}


def pieces(plain: list[str], rng: random.Random, limit: int = OUTPUT, tables: tuple | None = None) -> tuple[list[tuple[str, str]], int]:
    """
    The two discs of cipher_family ("syllables, two discs"): what stands before the vowel picks the front
    piece, the rest the count of e and the back piece; the back disc is turned once in SHEET words. A syllable
    is a pair (front piece, count of e + back piece); a back half that would be empty takes the next place.
    """
    front, back = settings()
    units = [onset(s) for w in plain for s in syllabify(w, VOWELS)][:limit]
    rank = tables or [ranking([u[k] for u in units]) for k in (0, 1)]
    out, key = [], 0
    for i, (head, rest) in enumerate(units):
        if i % SHEET == 0 and rng is not None:
            key = rng.randrange(len(back))
        place = rank[1].get(rest, len(rank[1])) % (3 * len(back))
        b = (place + key) % len(back)
        count = "e" * (place // len(back))
        if not count + back[b]:
            b = (b + 1) % len(back)
        out.append((front[rank[0].get(head, len(rank[0])) % len(front)], count + back[b]))
    return out, sum(len(head) + len(rest) for head, rest in units)


def halved(word: tuple[str, str]) -> tuple[str, str] | None:
    """
    Where a reader who knows the build of the word (scripts/slot_rings.py) cuts a written word in two.
    """
    slots = cut(tuple(GLYPHS.findall("".join(word))))
    if not slots:
        return None
    front, count, back = three(slots)
    return front, count + back


def turns(kind: str, rows: int, columns: int) -> list:
    """
    The four positions of a grille as maps of a cell: a square is turned by a quarter each time, a strip is
    turned end for end, turned over and turned end for end again.
    """
    quarter = lambda cell: (cell[1], rows - 1 - cell[0])
    half = lambda cell: (rows - 1 - cell[0], columns - 1 - cell[1])
    over = lambda cell: (rows - 1 - cell[0], cell[1])
    steps = (quarter, quarter, quarter) if kind == "square" else (half, over, half)
    return steps


def positions(kind: str, rows: int, columns: int, windows: list[Cell]) -> list[list[Cell]]:
    """
    The windows in the four positions, every one in the order of writing (along the rows); a cell that came
    under a window before (the middle of a square of odd size) is not written again.
    """
    out, cells = [sorted(windows)], list(windows)
    for step in turns(kind, rows, columns):
        cells = [step(cell) for cell in cells]
        out.append(sorted(cells))
    seen, kept = set(), []
    for position in out:
        kept.append([cell for cell in position if cell not in seen])
        seen.update(position)
    return kept


def grille(kind: str, rows: int, columns: int, rng: random.Random, apart: bool = False) -> list[Cell]:
    """
    Cut the windows: of every four cells that the four positions bring onto each other one is cut out, so that
    every cell of the square comes under a window just once. With apart, the cut is tried again until no two
    cells written one after the other are neighbours in the row (or the fewest found in 4000 tries).
    """
    orbits, seen = [], set()
    for r in range(rows):
        for c in range(columns):
            if (r, c) in seen:
                continue
            orbit, cell = [(r, c)], (r, c)
            for step in turns(kind, rows, columns):
                cell = step(cell)
                orbit.append(cell)
            orbits.append(list(dict.fromkeys(orbit)))
            seen.update(orbit)
    best, least = None, None
    for _ in range(TRIES if apart else 1):
        windows = sorted(rng.choice(orbit) for orbit in orbits)
        order = filling(kind, rows, columns, windows)
        near = sum(abs(a - b) == 1 for a, b in zip(order, order[1:]))
        if least is None or near < least:
            best, least = windows, near
        if not near:
            break
    return best


def filling(kind: str, rows: int, columns: int, windows: list[Cell]) -> list[int]:
    """
    The place in the square (counted along the rows) that the first, second, third... written unit lands on.
    """
    return [r * columns + c for position in positions(kind, rows, columns, windows) for r, c in position]


def through(units: list, order: list[int]) -> list:
    """
    Write the units through the grille block after block and copy every full block out along the rows.
    """
    size = len(order)
    out = []
    for start in range(0, len(units) - size + 1, size):
        square = [None] * size
        for k, place in enumerate(order):
            square[place] = units[start + k]
        out.extend(square)
    return out


def back_through(written: list, order: list[int]) -> list:
    size = len(order)
    return [written[start + place] for start in range(0, len(written) - size + 1, size) for place in order]


def halves_order(side: int, windows: list[Cell]) -> tuple[list[int], list[int]]:
    """
    G2: the half cells in the order they are written, apart for the left halves (front pieces) and the right
    halves (back pieces); the number is the word of the square the half belongs to.
    """
    fronts, backs = [], []
    for position in positions("square", side, side, windows):
        for r, c in position:
            (backs if c % 2 else fronts).append(r * (side // 2) + c // 2)
    return fronts, backs


def write(machine: str, units: list, rng: random.Random) -> tuple[list, tuple[list[int], ...]]:
    """
    The written words and the grille as the reader needs it: for every written word the number of the input
    unit that stands there (for G2 two such lists, for the front halves and for the back halves).
    """
    numbers = list(range(len(units)))
    if machine == "in order":
        return list(units), (numbers,)
    if machine.startswith("G2"):
        fronts, backs = halves_order(6, grille("square", 6, 6, rng, apart=True))
        a, b = through(numbers, fronts), through(numbers, backs)
        return [(units[i][0], units[j][1]) for i, j in zip(a, b)], (a, b)
    if machine.startswith("G4"):
        out, at = [], 0
        made = {side: filling("square", side, side, grille("square", side, side, rng, apart=True)) for side in SIDES}
        while at < len(units):
            side = rng.choice(SIDES)
            order = made[side]
            take = math.ceil(SHEET / side**2) * side**2
            out.extend(through(numbers[at : at + take], order))
            at += take
        return [units[k] for k in out], (out,)
    if machine.startswith("G3"):
        order = filling("strip", 2, 8, grille("strip", 2, 8, rng, apart=True))
    else:
        order = filling("square", 6, 6, grille("square", 6, 6, rng, apart="apart" in machine))
    out = through(numbers, order)
    return [units[k] for k in out], (out,)


def read_back(written: list, laid: tuple[list[int], ...]) -> list:
    """
    The reader lays the same grille on the written square and reads the windows in the order of writing.
    """
    if len(laid) == 2:
        front = {k: i for i, k in enumerate(laid[0])}
        back = {k: i for i, k in enumerate(laid[1])}
        return [(written[front[k]][0], written[back[k]][1]) for k in sorted(front)]
    where = {k: i for i, k in enumerate(laid[0])}
    return [written[where[k]] for k in sorted(where)]


def examples() -> None:
    print("  examples (tables from the first 20 000 syllables of " + REFERENCE + ", ending disc not turned)")
    plain = [w for w in read_text(REFERENCE) if w]
    units = [halves(s) for w in plain for s in syllabify(w, VOWELS)][:OUTPUT]
    tables = tables_of(units)
    heads = [onset(s) for w in plain for s in syllabify(w, VOWELS)][:OUTPUT]
    discs = [ranking([u[k] for u in heads]) for k in (0, 1)]
    rng = random.Random(4)
    for label, kind, rows, columns, sentence in (("G1, square 4 x 4", "square", 4, 4, SHORT), ("G1, square 6 x 6", "square", 6, 6, LONG), ("G3, strip 2 x 8", "strip", 2, 8, SHORT)):
        windows = grille(kind, rows, columns, rng, apart=True)
        order = filling(kind, rows, columns, windows)
        syllables = [s for w in sentence.split() for s in syllabify(w, VOWELS)][: rows * columns]
        words, _ = syllable_words(sentence.split(), None, rows * columns, tables)
        print(f"\n  {label}; windows cut at (row, column): {' '.join(f'({r + 1},{c + 1})' for r, c in windows)}")
        print("     syllables: " + " ".join(syllables))
        print("     words:     " + " ".join(words))
        show(kind, rows, columns, windows, syllables, words)
        written = through(words, order)
        assert back_through(written, order) == words
        print("     copied out by rows: " + " ".join(written))
        print("     read back through the grille: " + " ".join(back_through(through(syllables, order), order)))
    windows = grille("square", 4, 4, rng, apart=True)
    fronts, backs = halves_order(4, windows)
    sentence = SHORT.split()
    syllables = [s for w in sentence for s in syllabify(w, VOWELS)][:8]
    made, _ = pieces(sentence, None, 8, discs)
    print(f"\n  G2, square 4 x 4 half cells (8 words); windows cut at: {' '.join(f'({r + 1},{c + 1})' for r, c in windows)}")
    print("     syllables: " + " ".join(syllables))
    print("     pieces:    " + " ".join(f"{a or '-'}|{b}" for a, b in made))
    queue = {0: iter(made), 1: iter(made)}
    square = {}
    for n, position in enumerate(positions("square", 4, 4, windows)):
        for r, c in position:
            square[r, c] = next(queue[c % 2])[c % 2]
        print(f"     position {n + 1}: " + " / ".join(" ".join(f"{square.get((r, c)) or ('-' if (r, c) in square else '.'):>5}" for c in range(4)) for r in range(4)))
    a, b = through([u[0] for u in made], fronts), through([u[1] for u in made], backs)
    print("     copied out by rows: " + " ".join(x + y for x, y in zip(a, b)))
    assert list(zip(back_through(a, fronts), back_through(b, backs))) == made
    print("     read back through the grille: " + " ".join(f"{x or '-'}|{y}" for x, y in zip(back_through(a, fronts), back_through(b, backs))))


def show(kind: str, rows: int, columns: int, windows: list[Cell], syllables: list[str], words: list[str]) -> None:
    square, k = {}, 0
    for n, position in enumerate(positions(kind, rows, columns, windows)):
        for cell in position:
            square[cell] = (syllables[k], words[k])
            k += 1
        new = set(position)
        for r in range(rows):
            print(f"     {'position ' + str(n + 1) if r == 0 else '':<12}" + " ".join(f"{('[' + square[r, c][1] + ']') if (r, c) in new else square[r, c][1] if (r, c) in square else '.':>10}" for c in range(columns)))


def manuscript_lines() -> dict[str, list[list[list[list[tuple[str, ...]]]]]]:
    """
    The paragraph text of the manuscript by hand: pages, in a page paragraphs, in a paragraph lines of words
    (free variants merged as in lines.voynich_paragraphs).
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    hands: dict[str, list] = {}
    page, open_paragraph = None, False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = []
            hands.setdefault(dict(PAGE_VAR.findall(header.group(2))).get("H", "?"), []).append(page)
            open_paragraph = False
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or page is None:
            continue
        text = locus.group(6)
        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(text) if w and "?" not in w]
        if "<%>" in text or locus.group(3) in "@*" or not open_paragraph:
            page.append([])
            open_paragraph = True
        if words:
            page[-1].append(words)
        if "<$>" in text:
            open_paragraph = False
    return {hand: [[p for p in page if p] for page in pages if any(page)] for hand, pages in hands.items()}


def manuscript() -> None:
    print("\n  the manuscript, paragraph text: seam, last glyph -> first glyph of the next word of the line (bits above the page shuffled)")
    for hand, pages in sorted(manuscript_lines().items()):
        if hand not in "123":
            continue
        count = sum(len(line) for page in pages for paragraph in page for line in paragraph)
        print(f"     hand {hand}: {count} words, seam {seam_pages(pages):.3f}")


def seam_pages(pages: list) -> float:
    rng = random.Random(1)
    pairs = lambda text: Counter((a[-1], b[0]) for page in text for line in page for a, b in zip(line, line[1:]))
    text = [[line for paragraph in page for line in paragraph] for page in pages]
    mixed = []
    for _ in range(5):
        other = []
        for page in text:
            words = [w for line in page for w in line]
            rng.shuffle(words)
            at, lines = 0, []
            for line in page:
                lines.append(words[at : at + len(line)])
                at += len(line)
            other.append(lines)
        mixed.append(mutual(pairs(other)))
    return mutual(pairs(text)) - statistics.mean(mixed)


if __name__ == "__main__":
    main()
