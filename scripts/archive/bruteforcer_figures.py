"""
Pictures for the page remotefox_bruteforcer.md: what the sudoku by states (scripts/state_sudoku.py,
scripts/state_sudoku_fast.py) does, drawn on real data.

Drawn   lamac_stav.jpg          the state of a word: the wheel with its quarters (class of the word = where on
                                the wheel it would lie: words with `e` after the start line, with the family of `a`
                                before it), the half of the line and the last glyph of the word before; one real
                                line of hand 2 taken apart into states.
        lamac_znaky.jpg         how a word becomes signs (`ch` -> e e, a gallows in a bench -> gallows e e, runs of
                                i one sign) and what a key of one state is (22 signs -> 19 letters, two signs may
                                share a letter); the example key is random, as the breaker starts.
        lamac_architektura.jpg  the functions of the breaker and what flows between them.
        lamac_tah.jpg           one move of the annealing with incremental scoring: the positions a move touches
                                and the acceptance rule.
Printed the line used, its states and signs, and the example key.

Nothing is measured. Run from data/ (pictures to images/teorie/):
PYTHONPATH=../scripts uv run --project .. python ../scripts/bruteforcer_figures.py > bruteforcer_figures_run.txt
"""

from __future__ import annotations

import random
from pathlib import Path

import state_sudoku as sudoku
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from language_model import Language

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
OUT = Path("../images/teorie")
WHEEL = Path("../images/teorie/f57v_kolo_ctvrtiny.jpg")
INK = (30, 30, 30)
RED = (190, 30, 30)
BLUE = (30, 60, 190)
GREEN = (20, 130, 60)
GREY = (120, 120, 120)
PALE = (235, 235, 235)
CLASS_COLOUR = {"E": BLUE, "EA": (140, 30, 170), "A": RED, "N": GREY}


def main() -> None:
    rng = random.Random(11)
    lines = sudoku.lines_of("23")
    rng.shuffle(lines)
    words = lines[0]
    print("řádek:", " ".join(words))
    states = states_of_line(words)
    for w, st, signs in states:
        print(f"   {w:<10} {st}  {' '.join(signs)}")

    lang = Language("ofr", "medieval")
    letters = [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]
    signs = sorted({x for ws in lines[:250] for w in ws for x in sudoku.signs_of(w)})
    key = example_key(signs, letters, rng)
    print(f"{len(signs)} znaků, {len(letters)} písmen ofr; ukázkový náhodný klíč:", " ".join(f"{s}→{c}" for s, c in key.items()))

    draw_state(words, states).save(OUT / "lamac_stav.jpg", quality=92)
    draw_signs(key, letters).save(OUT / "lamac_znaky.jpg", quality=92)
    draw_architecture().save(OUT / "lamac_architektura.jpg", quality=92)
    draw_move().save(OUT / "lamac_tah.jpg", quality=92)
    print("obrázky: lamac_stav.jpg, lamac_znaky.jpg, lamac_architektura.jpg, lamac_tah.jpg")


def states_of_line(words: list[str]) -> list[tuple[str, tuple, list[str]]]:
    out, prev = [], None
    for i, w in enumerate(words):
        out.append((w, sudoku.state_of(w, i, len(words), prev), sudoku.signs_of(w)))
        prev = sudoku.GLYPHS.findall(w)[-1]
    return out


def example_key(signs: list[str], letters: list[str], rng: random.Random) -> dict[str, str]:
    cap = -(-len(signs) // len(letters))
    pool = [c for c in letters for _ in range(cap)]
    rng.shuffle(pool)
    return dict(zip(signs, pool))


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(MONO, size)


def canvas(width: int, height: int) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", (width, height), "white")
    return image, ImageDraw.Draw(image)


def draw_state(words: list[str], states: list[tuple[str, tuple, list[str]]]) -> Image.Image:
    wheel = Image.open(WHEEL).convert("RGB")
    wheel = wheel.resize((760, 760))
    image, d = canvas(1900, 820)
    image.paste(wheel, (20, 40))
    big, mid, small = font(30), font(24), font(20)
    d.text((20, 6), "Stav slova = třída (kolo) × půlka řádku × poslední znak slova před", font=big, fill=INK)
    for x, y, text, colour in (
        (300, 48, "1: E (má e, bez a) — za čárou začátku", BLUE),
        (560, 360, "2: EA", CLASS_COLOUR["EA"]),
        (300, 770, "3: EA → A", CLASS_COLOUR["EA"]),
        (24, 560, "4: A (rodina a, bez e)", RED),
        (24, 590, "před čárou začátku", RED),
        (24, 180, "čára začátku", (220, 0, 120)),
    ):
        w = d.textlength(text, font=mid)
        d.rectangle((x - 6, y - 4, x + w + 6, y + 30), fill="white")
        d.text((x, y), text, font=mid, fill=colour)

    x0, y0 = 820, 60
    d.text((x0, y0), "jeden řádek ruky 2, slovo po slově:", font=mid, fill=INK)
    head = f"{'slovo':<10} {'třída':<6} {'půlka':<7} {'před':<6} stav"
    d.text((x0, y0 + 40), head, font=mid, fill=GREY)
    for k, (w, (cls, half, prev), _signs) in enumerate(states):
        y = y0 + 80 + k * 34
        d.text((x0, y), f"{w:<10}", font=mid, fill=INK)
        d.text((x0 + 160, y), f"{cls:<6}", font=mid, fill=CLASS_COLOUR[cls])
        d.text((x0 + 260, y), "první" if half == 0 else "druhá", font=mid, fill=INK)
        d.text((x0 + 370, y), f"{prev:<6}", font=mid, fill=GREEN)
        d.text((x0 + 470, y), f"({cls}, {'1.' if half == 0 else '2.'}, {prev})", font=mid, fill=INK)
    y = y0 + 80 + len(states) * 34 + 20
    for line in (
        "třída: kde na kole slovo leží (I95: slova s e stojí v řádku vpředu, s a vzadu);",
        "       N = ani e, ani rodina a, na kole nic (qo, or, l)",
        "půlka: jemné počítadlo po řádku (I96: k vpředu, t vzadu)",
        "před: šev, poslední znak slova před (y n r l o d s, jiný, nic na začátku řádku)",
        "4 × 2 × 9 = 72 možných stavů, v textu 64; každý stav má vlastní klíč",
    ):
        d.text((x0, y), line, font=small, fill=INK)
        y += 30
    return image


def draw_signs(key: dict[str, str], letters: list[str]) -> Image.Image:
    image, d = canvas(1700, 720)
    big, mid, small = font(30), font(24), font(20)
    d.text((20, 6), "Co lamač dostane: slovo rozepsané na znaky, a klíč jednoho stavu", font=big, fill=INK)
    y = 70
    for w in ("shckhdchy", "aiin", "qokaly", "cthes"):
        signs = sudoku.signs_of(w)
        d.text((20, y), f"{w:<10}", font=mid, fill=INK)
        d.text((200, y), "→", font=mid, fill=GREY)
        d.text((250, y), "  ".join(signs), font=mid, fill=BLUE)
        y += 40
    for line in (
        "ch, sh → e e;  ckh cth cph cfh → k t p f + e e;  ii, iii jeden znak;  ostatní jak je psáno",
        "(čtení ze stránky abecedy; lamač ho nemění)",
    ):
        d.text((20, y), line, font=small, fill=GREY)
        y += 28

    y += 30
    d.text((20, y), f"klíč jednoho stavu: {len(key)} znaků → {len(letters)} písmen jazyka (ofr), náhodný start:", font=mid, fill=INK)
    y += 50
    x = 20
    for s, c in key.items():
        d.rectangle((x, y, x + 64, y + 90), outline=GREY, fill=PALE)
        d.text((x + 8, y + 6), s, font=mid, fill=BLUE)
        d.text((x + 22, y + 34), "↓", font=mid, fill=GREY)
        d.text((x + 20, y + 58), c, font=mid, fill=RED)
        x += 74
    y += 120
    for line in (
        "jedna ku jedné s výjimkou: znaků je víc než písmen, tak smí dva znaky sdílet jedno písmeno (strop 2)",
        "64 stavů × 22 znaků = 1408 políček klíče, všechna volná; jedno skóre přes celý text (trigramy jazyka)",
        "„jeden klíč“ = všech 64 políček téhož znaku drží stejné písmeno (obyčejná záměna)",
    ):
        d.text((20, y), line, font=small, fill=INK)
        y += 30
    return image


def draw_architecture() -> Image.Image:
    image, d = canvas(1860, 1180)
    big, mid, small = font(30), font(22), font(18)
    d.text((20, 6), "Architektura: funkce lamače a co mezi nimi teče (state_sudoku.py, state_sudoku_fast.py)", font=big, fill=INK)
    boxes = {
        "lines": (20, 70, 620, 170, "lines_of(hand)", ["přepis (label_pages) → odstavcové řádky ruky 2 a 3,", "bez f57v, aspoň 5 slov; náhodných SAMPLE=250 řádků"]),
        "prepare": (20, 230, 620, 360, "prepare(lines)", ["state_of: třída × půlka × znak před → číslo stavu", "signs_of: slovo → znaky (ch → e e …)", "výstup: řádek = [(stav, [znaky])]; 64 stavů, 11 965 znaků"]),
        "lang": (680, 70, 1260, 170, "Language(group, 'medieval')", ["jazyk z data/period přes osekanou abecedu;", "trigramy → bity na písmeno; slovník → segment()"]),
        "control": (1320, 70, 1840, 200, "control_items(lang)", ["zádržný text jazyka → falešná slova 3–7 písmen", "→ stavy stejným pravidlem → každý stav vlastní", "náhodný klíč → znaky S0…S18"]),
        "scorer": (680, 230, 1260, 390, "Scorer(items, lang)", ["decode(keys): znaky → písmena podle klíče stavu", "term(i): bity trigramu na místě i (cache)", "delta(positions): jen dotčená místa, ne celý text", "where[(stav, znak)] = místa v textu"]),
        "anneal": (680, 450, 1260, 650, "anneal(items, lang, single)", ["start: náhodný klíč v každém stavu", "MOVES = 2 000 000 tahů, teplota 0,08 → 0,001", "tah: znak jednoho stavu → jiné volné písmeno,", "nebo výměna písmen dvou znaků v jednom stavu", "single=True: tah mění všech 64 stavů naráz", "přijme horší s exp(−Δ / (T · dotčená místa))"]),
        "null": (20, 450, 620, 550, "relabel_random(items)", ["stavy slov zamíchané, stejné velikosti:", "kolik dá 64 klíčů jen tím, že je jich 64"]),
        "report": (680, 710, 1260, 910, "report(label, items, lang)", ["1) jeden klíč          anneal(single)", "2) klíče po stavech    anneal", "3) náhodné stavy       anneal(relabel) × DRAWS", "4) slovník             lang.segment(decode)", "tisk: 3) − 2) = zisk stavů; první slova slovníku"]),
        "main": (680, 970, 1260, 1130, "main()", ["kontrola: report na control_items, musí se vrátit", "do 0,25 bitu od čistého textu, jinak NEPROŠLA", "rukopis: report pro každý jazyk z LANGS"]),
    }
    for x1, y1, x2, y2, title, body in boxes.values():
        d.rectangle((x1, y1, x2, y2), outline=INK, width=2, fill=PALE)
        d.text((x1 + 12, y1 + 8), title, font=mid, fill=BLUE)
        for k, line in enumerate(body):
            d.text((x1 + 12, y1 + 40 + k * 24), line, font=small, fill=INK)
    arrows = [
        ("lines", "prepare", "řádky"),
        ("prepare", "scorer", "items"),
        ("lang", "scorer", "trigramy"),
        ("scorer", "anneal", "Δ bitů"),
        ("null", "report", "items s jinými stavy"),
        ("anneal", "report", "bity, klíče"),
        ("report", "main", "čtyři čísla"),
        ("control", "main", "zašifrovaný jazyk, čistý text"),
    ]
    for a, b, label in arrows:
        connect(d, boxes[a], boxes[b], label, small)
    return image


def connect(d: ImageDraw.ImageDraw, a: tuple, b: tuple, label: str, f: ImageFont.FreeTypeFont) -> None:
    """A straight arrow between boxes side by side or one above the other; otherwise down from a, then across to b."""
    ax1, ay1, ax2, ay2 = a[:4]
    bx1, by1, bx2, by2 = b[:4]
    width = d.textlength(label, font=f)
    if ax1 == bx1:
        start, end = ((ax1 + ax2) // 2, ay2), ((bx1 + bx2) // 2, by1)
        d.line((start, end), fill=GREEN, width=3)
        d.text((start[0] + 8, (start[1] + end[1]) // 2 - 12), label, font=f, fill=GREEN)
    elif ay1 == by1:
        start, end = (ax2, (ay1 + ay2) // 2), (bx1, (by1 + by2) // 2)
        d.line((start, end), fill=GREEN, width=3)
        d.text(((start[0] + end[0]) // 2 - width // 2, start[1] - 26), label, font=f, fill=GREEN)
    else:
        x = (ax1 + ax2) // 2
        y = (by1 + by2) // 2
        end = (bx1 if x < bx1 else bx2, y)
        d.line(((x, ay2), (x, y), end), fill=GREEN, width=3)
        lx = x + 8 if x < bx1 else x - width - 8
        d.text((lx, (ay2 + y) // 2 - 12), label, font=f, fill=GREEN)
    d.ellipse((end[0] - 6, end[1] - 6, end[0] + 6, end[1] + 6), fill=GREEN)


def draw_move() -> Image.Image:
    image, d = canvas(1700, 620)
    big, mid, small = font(30), font(24), font(20)
    d.text((20, 6), "Jeden tah žíhání s přírůstkovým skóre (state_sudoku_fast.py)", font=big, fill=INK)
    signs = "o k e e d y  e e o l  a ii n  t e e e y  q o k a l".split()
    states = [7, 7, 7, 7, 7, 7, 3, 3, 3, 3, 12, 12, 12, 7, 7, 7, 7, 7, 9, 9, 9, 9, 9]
    before = "u t e e d i  e e u l  a n s  t e e e i  q u t a l".split()
    after = "u d e e d i  e e u l  a n s  d e e e i  q u t a l".split()
    changed = [i for i in range(len(signs)) if before[i] != after[i]]
    touched = sorted({j for i in changed for j in (i, i + 1, i + 2) if j < len(signs)})
    x0, y0, step = 40, 110, 70
    d.text((20, 70), "tah: ve stavu 7 dostane znak k místo písmene t písmeno d", font=mid, fill=INK)
    rows = (("stav", [str(s) for s in states], GREY), ("znak", signs, BLUE), ("před", before, INK), ("po", after, RED))
    for r, (name, values, colour) in enumerate(rows):
        y = y0 + 50 + r * 50
        d.text((x0, y), name, font=mid, fill=GREY)
        for i, v in enumerate(values):
            x = x0 + 90 + i * step
            if name == "po" and i in touched:
                d.rectangle((x - 8, y - 6, x + 44, y + 34), fill=(255, 235, 200))
            if name == "po" and i in changed:
                d.rectangle((x - 8, y - 6, x + 44, y + 34), outline=RED, width=3)
            d.text((x, y), v, font=mid, fill=colour)
    y = y0 + 50 + 4 * 50 + 20
    for line in (
        "přepočítají se jen dotčená místa: každé změněné místo a dvě za ním (trigram, který ho vidí) — oranžově",
        "Δ = bity dotčených míst po − před; přijme se, když Δ ≤ 0, jinak s pravděpodobností exp(−Δ / (T · počet míst))",
        "T klesá lineárně 0,08 → 0,001 přes 2 000 000 tahů; pomalá verze (state_sudoku.py) skórovala po každém tahu celý",
        "text a za 40 000 tahů se nedostala ke dnu: kontrola nevrátila zasazený klíč",
        "kontrola na 30 řádcích: 20 000 tahů neprošla (3,37 bitu), 150 000 prošla (2,97; čistý text 3,02)",
    ):
        d.text((20, y), line, font=small, fill=INK)
        y += 30
    return image


if __name__ == "__main__":
    main()
