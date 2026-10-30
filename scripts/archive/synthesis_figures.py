"""
Pictures of the machines S1 to S3 of scripts/machines_synthesis.py as things one holds: the sheet with the
table and the words of the list, the slip of prefixes and the slip of the seam, and the grille (S1), the cells
of the homophones (S2) or the wheel of the chain (S3). Every picture has the device at rest, the word AQUA
written step by step and the result with another setting. Everything shown is computed by the machines.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_synthesis.py figures
"""

from __future__ import annotations

import random
from pathlib import Path
from figure_parts import svg
from figure_parts import INK
from figure_parts import MARK
from figure_parts import PALE
from figure_parts import RUST
from figure_parts import SOFT
from figure_parts import WOOD
from figure_parts import BLUE
from figure_parts import text
from figure_parts import GREEN
from figure_parts import arrow
from figure_parts import table
from figure_parts import wheel
from lm_gain import read_text
from collections import Counter
from machines_grille import grille
from machines_grille import filling
from machines_grille import positions
import machines_synthesis as ms

PICTURES = Path("../images/stroje")
WIDTH = 1040
SHOWN_ROWS = 6
SHOWN_COLUMNS = 7
NAMES = {"S1": "synteza_01_seznam_a_mrizka", "S2": "synteza_02_seznam_s_dvojniky", "S3": "synteza_03_seznam_na_retezu"}
TITLES = {
    "S1": "S1. List se seznamem slov, mřížka po arších a pravidla opisu",
    "S2": "S2. List se seznamem, kde častá slova mají dvojníky",
    "S3": "S3. List na řetězu s dorazem (kolo se dvěma prsteny)",
}


def figures() -> None:
    PICTURES.mkdir(parents=True, exist_ok=True)
    plain = [w for w in read_text(ms.REFERENCE) if w][: ms.OUTPUT]
    for machine in ms.MACHINES:
        (PICTURES / f"{NAMES[machine]}.svg").write_text(figure(machine, plain), encoding="utf-8")
        print(f"  {NAMES[machine]}.svg", flush=True)


def plain_word(writer: ms.Writer, rc: tuple[int, int]) -> str:
    table_ = ms.sheet()
    k = table_.ranked.index(rc) if rc in table_.ranked else -1
    for word, ks in writer.plan.cells.items():
        if k in ks:
            return word
    return ""


def sheet_drawing(items: list[str], x: float, y: float, writer: ms.Writer, pick: tuple[int, int] | None, homophones: str | None = None) -> float:
    """
    The corner of the sheet: the commonest rows and columns, every open cell with its written word and, small
    under it, the word of the list that stands on it; struck-out cells crossed.
    """
    table_ = ms.sheet()
    rows = list(range(SHOWN_ROWS))
    columns = list(range(SHOWN_COLUMNS))
    if pick is not None:
        if pick[0] not in rows:
            rows[-1] = pick[0]
        if pick[1] not in columns:
            columns[-1] = pick[1]
    cell = (92, 40)
    head = 70
    values = [[ms.written_cell((r, c)) if (r, c) in table_.open else "" for c in columns] for r in rows]
    shown = None if pick is None else (rows.index(pick[0]), columns.index(pick[1]))
    bottom = table(items, x, y, ["".join(table_.columns[c]) or "–" for c in columns], [table_.rows[r] or "–" for r in rows], values, pick=shown, cell=cell, head=head, corner="jádro")
    marked = set(writer.plan.cells.get(homophones, [])) if homophones else set()
    for i, r in enumerate(rows):
        for j, c in enumerate(columns):
            left, top = x + head + j * cell[0], y + (i + 1) * cell[1]
            if (r, c) not in table_.open:
                items.append(f'<line x1="{left + 6}" y1="{top + 6}" x2="{left + cell[0] - 6}" y2="{top + cell[1] - 6}" stroke="{SOFT}" stroke-width="1.2"/>')
                items.append(f'<line x1="{left + 6}" y1="{top + cell[1] - 6}" x2="{left + cell[0] - 6}" y2="{top + 6}" stroke="{SOFT}" stroke-width="1.2"/>')
                continue
            word = plain_word(writer, (r, c))
            if word:
                k = table_.ranked.index((r, c))
                colour = RUST if k in marked else SOFT
                items.append(text(left + cell[0] / 2, top + cell[1] - 4, word, 10, fill=colour))
    items.append(text(x, bottom + 8, "Proškrtnutá políčka se nepíšou (zarážky). Malé šedé slovo je slovo seznamu, které na políčku stojí; prázdná otevřená políčka berou zkratky.", 11, "start", fill=SOFT))
    return bottom + 24


def slips(items: list[str], x: float, y: float) -> float:
    """
    The slip of prefixes (class of the last letter of the word) and the slip of the seam (the commonest beginning
    by the last glyph of the word before and the first glyph of the body).
    """
    table_ = ms.sheet()
    plain = [w for w in read_text(ms.REFERENCE) if w][: ms.OUTPUT]
    finals = [c for c, _ in Counter(w[-1] for w in plain).most_common(3)]
    items.append(text(x, y + 14, "Lísteček předpon (jen pro zkratky): konec slova → předpona", 13, "start", weight="bold"))
    table(items, x, y + 30, [f"-{finals[0]}", f"-{finals[1]}", f"-{finals[2]}", "ostatní"], ["předpona"], [["nic", table_.prefixes[0], table_.prefixes[1], "nic"]], cell=(70, 30), head=90)
    groups = {"po -y": ("y",), "po -n -l -r": ("n", "l", "r"), "po -s -m": ("s", "m"), "po jiném": ("o", "a", "e", "d", "i", "h")}
    heads = {"k t (vysoký)": ("k", "t", "p", "f", "ckh", "cth"), "ch sh": ("ch", "sh"), "a o": ("a", "o")}
    cells = []
    for _, lasts in groups.items():
        row = []
        for _, firsts in heads.items():
            seen = Counter()
            for (last, first), counts in table_.seam.items():
                if last in lasts and first in firsts:
                    seen.update(counts)
            begin, n = seen.most_common(1)[0] if seen else ("", 0)
            row.append(f"{begin or 'nic'} {round(100 * n / max(1, sum(seen.values())))} %")
        cells.append(row)
    start = []
    for _, firsts in heads.items():
        seen = Counter()
        for first, counts in table_.start.items():
            if first in firsts:
                seen.update(counts)
        begin, n = seen.most_common(1)[0]
        start.append(f"{begin or 'nic'} {round(100 * n / sum(seen.values()))} %")
    cells.append(start)
    cells.append(["o", "nic", "nic"])
    sx = x + 470
    items.append(text(sx, y + 14, "Lísteček švu (při opisu): začátek slova", 13, "start", weight="bold"))
    bottom = table(items, sx, y + 30, list(heads), list(groups) + ["začátek řádku", "popisek"], cells, cell=(118, 28), head=120)
    items.append(text(sx, bottom + 6, "nejčastější začátek a jeho podíl v rukopisu; písař volí podle podílů", 11, "start", fill=SOFT))
    return bottom + 22


def grille_square(items: list[str], x: float, y: float, side: int, windows: list, filled: dict[int, str], new: set[int], cell: float = 86) -> float:
    """
    A square of parchment with the windows cut out, laid on the square of the sheet; words written so far stand
    in their cells, the cells under the windows are white.
    """
    open_ = {r * side + c for r, c in windows}
    for r in range(side):
        for c in range(side):
            place = r * side + c
            fill = MARK if place in new else ("#ffffff" if place in open_ else WOOD)
            items.append(f'<rect x="{x + c * cell:.1f}" y="{y + r * 32:.1f}" width="{cell:.1f}" height="32" fill="{fill}" stroke="{INK if place in open_ else SOFT}" stroke-width="{1.6 if place in open_ else 0.6}"/>')
            if place in filled:
                items.append(text(x + c * cell + cell / 2, y + r * 32 + 21, filled[place], 11, weight="bold" if place in new else "normal", fill=INK if place in open_ else SOFT, mono=True))
    items.append(f'<circle cx="{x + 7}" cy="{y + 7}" r="4" fill="{RUST}"/>')
    return y + side * 32 + 8


def wheel_drawing(items: list[str], cx: float, cy: float, turn: tuple[int, int], picked: tuple[int, int] | None) -> float:
    table_ = ms.sheet()
    rows = [table_.rows[r] or "–" for r in table_.ring]
    columns = ["".join(c) or "–" for c in table_.columns]
    rings = [
        {"labels": columns, "inner": 190, "outer": 260, "fill": GREEN, "offset": turn[1] % len(columns), "picked": None if picked is None else picked[1], "size": 9, "turns": True},
        {"labels": rows, "inner": 120, "outer": 185, "fill": BLUE, "offset": turn[0] % len(rows), "picked": None if picked is None else picked[0], "size": 10, "turns": True},
    ]
    return wheel(items, cx, cy, rings, "osa")


def figure(machine: str, plain: list[str]) -> str:
    items: list[str] = [text(WIDTH / 2, 30, ms_title(machine), 19, weight="bold")]
    writer = ms.Writer(machine, plain, random.Random(machine))
    y = 50
    items.append(text(30, y + 22, "1. Pomůcka v klidu", 16, "start", weight="bold"))
    y += 34
    aqua_cell = ms.sheet().ranked[writer.plan.cells["aqua"][0]] if "aqua" in writer.plan.cells else None
    homophone = "et" if machine == "S2" else None
    y = sheet_drawing(items, 30, y + 26, writer, None, homophone)
    if machine == "S2":
        ks = writer.plan.cells["et"]
        items.append(text(30, y + 4, f"Slovo et má {len(ks)} políček (červeně): " + ", ".join(ms.written_cell(ms.sheet().ranked[k]) for k in ks[:12]) + " a další. Písař vezme kterékoli, raději to s koncem, který je módou archu.", 12, "start", fill=RUST))
        y += 22
    y = slips(items, 30, y + 6)
    if machine == "S1":
        side = 4
        windows = grille("square", side, side, random.Random("S1 picture"), apart=True)
        items.append(text(30, y + 14, "Mřížka z tuhého pergamenu (na archu 1 velikost 3 × 3, na archu 2 4 × 4, pak 5 × 5, 6 × 6 a znovu): okénka bílá, roh se značkou", 13, "start", weight="bold"))
        y = grille_square(items, 30, y + 26, side, windows, {}, set()) + 10
    if machine == "S3":
        items.append(text(30, y + 14, "Kolo z pergamenu: vnitřní prsten jader (34 míst, častá jádra víckrát), vnější prsten sloupců listu (60 míst); oba se po slově otočí", 13, "start", weight="bold"))
        y = wheel_drawing(items, WIDTH / 2, y + 330, (0, 0), None) + 10
    items.append(text(30, y + 22, "2. Zápis slova AQUA krok za krokem", 16, "start", weight="bold"))
    y += 40
    y = aqua_steps(items, y, machine, writer, aqua_cell, plain)
    items.append(text(30, y + 22, "3. Výsledek a jiné nastavení", 16, "start", weight="bold"))
    y += 40
    y = result(items, y, machine, plain)
    return svg(WIDTH, int(y + 20), items)


def ms_title(machine: str) -> str:
    return TITLES[machine]


def aqua_steps(items: list[str], y: float, machine: str, writer: ms.Writer, cell: tuple[int, int] | None, plain: list[str]) -> float:
    table_ = ms.sheet()
    k = writer.plan.cells["aqua"][0]
    body = ms.written_cell(cell)
    items.append(text(30, y + 14, f"a) AQUA je v seznamu ({Counter(plain).most_common().index(('aqua', Counter(plain)['aqua'])) + 1}. nejčastější slovo textu): najdi ho na listu; řádek {table_.rows[cell[0]] or '–'}, sloupec {''.join(table_.columns[cell[1]])}, slovo {body}.", 13, "start"))
    y = sheet_drawing(items, 30, y + 40, writer, cell, None)
    if machine == "S2":
        ks = writer.plan.cells["aqua"]
        items.append(text(30, y + 4, f"AQUA má {len(ks)} políček: " + ", ".join(ms.written_cell(table_.ranked[x]) for x in ks) + (". Písař vezme to první." if len(ks) > 1 else "; dvojníky má jen šedesát nejčastějších slov."), 12, "start", fill=RUST))
        y += 22
    if machine == "S1":
        side = 4
        windows = grille("square", side, side, random.Random("S1 picture"), apart=True)
        order = filling("square", side, side, windows)
        words = (ms.PHRASE + " usque").split()[:16]
        bodies = []
        w2 = ms.Writer("S1", plain, random.Random("S1"))
        for n, word in enumerate(words):
            bodies.append(w2.body(word, n, n == 0))
        items.append(text(30, y + 14, "b) Slovo napiš do dalšího okénka mřížky. AQUA je první slovo věty, takže jde do prvního okénka; po zaplnění okének mřížku otoč o čtvrt kruhu.", 13, "start"))
        y += 28
        laid = positions("square", side, side, windows)
        filled: dict[int, str] = {}
        x = 30
        for p, cells in enumerate(laid):
            new = set()
            for r, c in cells:
                place = r * side + c
                n = order.index(place)
                filled[place] = bodies[n]
                new.add(place)
            items.append(text(x + 2 * 86, y + 12, f"poloha {p + 1}" + (" (AQUA = " + bodies[0] + ")" if p == 0 else ""), 12, fill=RUST if p == 0 else SOFT))
            mini(items, x, y + 20, side, cells, dict(filled), new)
            x += 255
        y += 20 + side * 26 + 18
        copied = [filled[place] for place in range(side * side)]
        items.append(text(30, y + 10, "Plný čtverec se opíše po řádcích: " + " ".join(copied), 12, "start", mono=True))
        y += 26
    if machine == "S3":
        items.append(text(30, y + 14, "b) Na začátku řádku stojí oba prsteny v klidu, AQUA se čte bez otočení (vyznačené k a ar). Po napsání slova", 13, "start"))
        items.append(text(30, y + 32, "se vnitřní prsten otočí o tolik míst, kolikátý je napsaný sloupec, vnější o tolik, kolikáté je místo jádra.", 13, "start"))
        y += 18
        w3 = ms.Writer("S3", plain, random.Random("S3"))
        w3.body("aqua", 0, True)
        turn = w3.turn
        y = wheel_drawing(items, WIDTH / 2, y + 330, (0, 0), (table_.ring.index(cell[0]), cell[1])) + 4
        items.append(text(30, y + 10, f"po slově AQUA: vnitřní prsten o {turn[0] % ms.RING} míst, vnější o {turn[1]} míst", 12, "start", fill=RUST))
        y += 24
    paragraphs = ms.lay(ms.PHRASE.split() if machine != "S1" else ms.grilled(ms.PHRASE.split(), random.Random("S1")), ms.Writer(machine, plain, random.Random(machine)), random.Random(machine + "copy"))
    line = paragraphs[0][0]
    items.append(text(30, y + 14, "c) Při opisu do knihy dostane slovo začátek podle lístečku švu (podle posledního znaku slova před ním), první slovo odstavce p nebo t:", 13, "start"))
    y += 32
    for n, word in enumerate(line[:6]):
        begin, rest = (word[0], word[1:]) if n == 0 else ms.split_begin(word)
        before = ms.last_glyph(line[n - 1]) if n else "začátek odstavce"
        items.append(text(50, y + 12, f"{rest:<14}", 12, "start", mono=True))
        items.append(arrow(190, y + 8, 230, y + 8, width=1.6))
        items.append(text(240, y + 12, f"před ním: {before}", 12, "start", fill=SOFT))
        items.append(text(470, y + 12, word, 13, "start", weight="bold", mono=True))
        y += 22
    return y + 6


def mini(items: list[str], x: float, y: float, side: int, windows: list, filled: dict[int, str], new: set[int]) -> None:
    open_ = {r * side + c for r, c in windows}
    for r in range(side):
        for c in range(side):
            place = r * side + c
            fill = MARK if place in new else ("#ffffff" if place in open_ else WOOD)
            items.append(f'<rect x="{x + c * 58:.1f}" y="{y + r * 26:.1f}" width="58" height="26" fill="{fill}" stroke="{SOFT}" stroke-width="0.6"/>')
            if place in filled:
                items.append(text(x + c * 58 + 29, y + r * 26 + 17, filled[place], 9, weight="bold" if place in new else "normal", mono=True))


def result(items: list[str], y: float, machine: str, plain: list[str]) -> float:
    words = ms.PHRASE.split()
    items.append(text(30, y + 12, "Věta: " + ms.PHRASE, 12, "start", fill=SOFT))
    y += 26
    if machine == "S1":
        settings = [("arch s mřížkou 4 × 4", "S1"), ("jiný arch, mřížka 5 × 5", "S1 other")]
    elif machine == "S2":
        settings = [("arch, kde je módou -y", "S2"), ("arch, kde je módou -aiin", "S2 other")]
    else:
        settings = [("řádek začíná větou", "S3"), ("uprostřed řádku, po qokeedy", "S3 other")]
    for label, seed in settings:
        writer = ms.Writer(machine, plain, random.Random(seed))
        if machine == "S2":
            writer.sheet_no = 0
            writer.fashion = {"y", "dy"} if seed == "S2" else {"aiin", "ain"}
        order = words
        if machine == "S1":
            order = ms.grilled(words, random.Random(seed)) if seed == "S1" else grilled_side(words, 5, random.Random(seed))
        if machine == "S3" and seed == "S3 other":
            writer.body("qokeedy", 0, True)
            bodies = [writer.body(w, n + 1, False) for n, w in enumerate(order)]
        else:
            bodies = [writer.body(w, n, n == 0 and machine == "S3") for n, w in enumerate(order)]
        items.append(text(30, y + 12, label + ":", 12, "start", weight="bold"))
        items.append(text(300, y + 12, " ".join(bodies), 12, "start", mono=True))
        y += 22
    items.append(text(30, y + 12, "Slova jsou bez začátků, které přidá až opis. Slova bez předpony a mimo seznam jsou zkratky: první slabika vybere políčko, konec slova předponu.", 11, "start", fill=SOFT))
    return y + 26


def grilled_side(words: list[str], side: int, rng: random.Random) -> list[str]:
    order = filling("square", side, side, grille("square", side, side, rng, apart=True))
    square = {place: word for place, word in zip(order, words)}
    return [square[p] for p in sorted(square)]
