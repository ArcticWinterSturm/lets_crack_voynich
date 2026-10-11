"""
Do the columns of leaf f66r run along a ring of the wheel of f57v? (RemoteFox, 8 Oct 2026: "put everything
into arrays and slide the arrays against one another")

The leaf and the wheel are one sheet of parchment, and the column of signs of the leaf has signs that stand
nowhere but on the wheel. Here everything that stands in a row on the wheel is slid against everything that
stands in a row on the leaf.

Search    The arrays of the wheel: the items, the words and the single signs of rings 1, 3 and 4, the row of
          ring 2, rings 3 and 1 one after the other, all rings one after another, the words of the centre.
          The arrays of the leaf: the signs of the column, the words of the column, the first, the second
          and the last word of every line, the lines, the text word by word. A place of the leaf is laid on
          a place of the wheel, the next on the next one (or every other one), clockwise and anticlockwise,
          from every place of the ring. A pair fits when two signs are one sign (f and p count as one), when
          a word starts or ends with a sign, when two words differ by one glyph or share their first or last
          three glyphs; a line fits when one of its words does. Null: the array of the leaf in a random order,
          SEARCH_DEALS times, the best start taken each time. With so many comparisons a few come out rare by
          chance; the count of comparisons is printed and the rarest are to be multiplied by it.
Found     The column of words against ring 4 read anticlockwise. Counted again by itself with DEALS deals
          (a word fits when it starts or ends with the item of the ring), and under other readings: r and s
          as one sign (the item at 67 degrees and the one at 22 degrees have one shape, and the
          transliteration wavers between s and r), the faded l at 315 degrees as x, the second readings of
          the transliteration for the ring and for the column.
Dressed   Whether a word of the column is a sign of ring 4, a middle and a sign of the column of signs: it
          starts with its item of ring 4 and ends with a sign standing beside it. Null: the groups of signs
          dealt anew among the words.
Signs     Whether the signs beside a word of the column are the signs that stand on the wheel at its item
          of ring 4: the marks of ring 1, of ring 3 and the signs of the row whose middle lies between the
          neighbours of the item. Null: the groups of signs dealt anew among the words. And the column of
          signs laid on ring 4 anticlockwise place by place, with the longest run the two share.
Reading   The wheel as RemoteFox reads it (f57v_reading.py), the item vo of ring 3 as v and 169. The columns
          of the leaf as data/f66r_sloupce.tsv has them, the lines from the transliteration. Nothing of the
          text of the book is used.
Beside    Which signs of the second column stand beside a word of the first is taken twice. By height on the
          scan (groups_of_signs): a word has the signs from the one nearest to it to the one before the sign
          nearest to the next word. And as RemoteFox wrote the leaf down from paper (groups_on_paper,
          papir_prepis.txt): a word has the signs of its row and of the rows under it down to the next word,
          eleven words two signs and four words three. The two differ at ten words of fifteen; Dressed and
          Signs are printed for both.
Pictures  f66r_slova_proti_prstenci4.jpg: every word of the column cut from the scan beside its item of
          ring 4; f57v_kolo_sloupec_slov.jpg: the wheel with those fifteen items marked;
          f57v_f66r_znak_169.jpg: the sign 169 with its v in the row, in ring 3 and on the leaf, and the
          sign 170 beside them; f57v_hacky_r_s.jpg: every sign of the wheel read r or s.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_wheel_match.py > f66r_wheel_match_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import f57v_drawing
import f66r_figure as leaf
import f57v_turntable as wheel
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import CENTRE
from f57v_reading import joined
from f57v_ring_order import is_word
from theory_page_figures import code

Token = tuple[str, ...]

SEARCH_DEALS = 400
DEALS = 50000
STRIDES = (1, -1, 2, -2)
RING = "prstenec4"
PAPER = leaf.PAPER
BY_HEIGHT = "znaky u slov podle výšky na skenu"
ON_PAPER = "znaky u slov podle přepisu z papíru"
FITTING = "#00a651"
OTHER = "#7a7a7a"
NAMES = {"prstenec1": "1. prstenec", "prstenec3": "3. prstenec", "prstenec4": "4. prstenec", "prstenec2": "řada"}


def main() -> None:
    items = joined(wheel.ring_items())
    rows = leaf.read_rows()
    column = [glyphs(row.text) for row in rows["slovo"]]
    signs = [(shown(row.text),) for row in rows["znak"]]
    beside = groups_of_signs(rows)
    lines = [[glyphs(word) for word in words] for _, words in leaf.read_lines()]

    compared = search(items, column, signs, lines)
    ring = [token(text) for text, _, _ in items[RING]]
    start = words_on_ring(ring, column, [row.text for row in rows["slovo"]], beside, items[RING], compared)
    other_readings(ring, column)
    on_paper = groups_on_paper(rows)
    written = [row.text for row in rows["slovo"]]
    print(f"Znaky u slov podle přepisu z papíru: {', '.join(code(word) + ' ' + ' '.join(code(sign) for sign in group) for word, group in zip(written, on_paper))}. Od dělení podle výšky na skenu se liší u {sum(one != other for one, other in zip(beside, on_paper))} slov z {len(written)}.\n")
    for groups, named in ((beside, BY_HEIGHT), (on_paper, ON_PAPER)):
        dressed(ring, column, written, groups, start, named)
        signs_at_items(items, start, groups, named)

    signs_on_ring(ring, signs)
    pictures(items, rows, start, ring, column)
    numbered_signs(items, rows)
    hooks(items)


def search(items: dict, column: list[Token], signs: list[Token], lines: list[list[Token]]) -> int:
    rings = {name: tokens(name, items[name]) for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4")}
    centre = [glyphs(word) for text, *_ in f57v_drawing.ALONG + f57v_drawing.RAYS for word in CENTRE.get(text, text).split()]
    loop = rings["prstenec3"] + rings["prstenec1"]
    on_wheel = {
        "1. prstenec, položky": rings["prstenec1"], "1. prstenec, slova": words_of(rings["prstenec1"]), "1. prstenec, značky": signs_of(rings["prstenec1"]),
        "3. prstenec, položky": rings["prstenec3"], "3. prstenec, slova": words_of(rings["prstenec3"]), "3. prstenec, značky": signs_of(rings["prstenec3"]),
        "4. prstenec, položky": rings["prstenec4"], "4. prstenec, znaky": signs_of(rings["prstenec4"]), "řada": rings["prstenec2"],
        "prstence 3 a 1 za sebou, položky": loop, "prstence 3 a 1 za sebou, slova": words_of(loop), "prstence 3 a 1 za sebou, značky": signs_of(loop),
        "všechny prstence za sebou": rings["prstenec1"] + rings["prstenec2"] + rings["prstenec3"] + rings["prstenec4"], "slova středu": centre,
    }
    on_leaf = {
        "znaky sloupce": signs, "slova sloupce": column, "první slova řádků": [line[0] for line in lines], "druhá slova řádků": [line[1] for line in lines],
        "poslední slova řádků": [line[-1] for line in lines], "řádky": lines, "text slovo po slovu": [word for line in lines for word in line],
    }
    dealer = np.random.default_rng(0)
    found = []
    for wheel_name, ring in on_wheel.items():
        for leaf_name, sheet in on_leaf.items():
            table = np.array([[fits(piece, thing) for thing in sheet] for piece in ring])
            if not table.any():
                continue
            for stride in STRIDES:
                best, shift, dealt = slid(table, stride, SEARCH_DEALS, dealer)
                found.append(((dealt >= best).mean(), wheel_name, leaf_name, stride, best, dealt.mean(), shift, len(ring), len(sheet)))

    found.sort()
    print("### Hrubé hledání: každé pole z kola proti každému poli z listu\n")
    print(f"Porovnání: {len(found)}. Vzácnějších než 5 % je {sum(1 for entry in found if entry[0] < 0.05)} (náhodou by jich bylo asi {len(found) * 0.05:.0f}), vzácnějších než 1 % je {sum(1 for entry in found if entry[0] < 0.01)} (náhodou asi {len(found) * 0.01:.0f}).\n")
    print("| pole z kola | pole z listu | krok | od místa | sedí | při přeházení listu | stejně nebo víc |")
    print("|---|---|---|---|---|---|---|")
    for share, wheel_name, leaf_name, stride, best, mean, shift, ring_size, sheet_size in found[:8]:
        print(f"| {wheel_name} ({ring_size}) | {leaf_name} ({sheet_size}) | {stride:+d} | {shift} | {best:.0f} | {czech(mean, 1)} | {'pod ' + czech(100 / SEARCH_DEALS, 2) if share == 0 else czech(share * 100, 1)} % |")
    print()
    return len(found)


def words_on_ring(ring: list[Token], column: list[Token], written: list[str], beside: list[list[str]], items: list, compared: int) -> int:
    """
    The column of words laid on ring 4 anticlockwise: the table of the fit and how rare it is. Returns the
    place of the ring the first word lies on.
    """
    table = np.array([[float(edge(piece, word)) for word in column] for piece in ring])
    dealer = np.random.default_rng(1)
    print("### Sloupec slov proti čtvrtému prstenci\n")
    print("Slovo sedí, když začíná nebo končí položkou prstence, na kterou vyšlo.\n")
    print("| směr | nejlepší začátek | sedí | při přeházení slov | stejně nebo víc | po vynásobení počtem porovnání hledání |")
    print("|---|---|---|---|---|---|")
    start = 0
    for stride, name in ((-1, "proti směru hodin"), (1, "po směru hodin")):
        best, shift, dealt = slid(table, stride, DEALS, dealer)
        share = (dealt >= best).mean()
        print(f"| {name} | položka na {middle(items[shift]):.0f}° | {best:.0f} z {len(column)} | {czech(dealt.mean(), 1)} | {czech(share * 100, 3)} % | {czech(min(share * compared, 1) * 100, 0)} % |")
        if stride == -1:
            start = shift
    print()
    print("| slovo sloupce | znaky vedle něj | položka 4. prstence | kde | jak sedí |")
    print("|---|---|---|---|---|")
    for place, (word, text) in enumerate(zip(column, written)):
        item = items[(start - place) % len(ring)]
        piece = ring[(start - place) % len(ring)]
        how = "začíná" if word[: len(piece)] == piece else "končí" if word[-len(piece) :] == piece else "obsahuje" if held(piece, word) else "–"
        print(f"| {code(text)} | {' '.join(code(sign) for sign in beside[place])} | {code(item[0])} | {middle(item):.0f}° | {how} |")
    print()
    return start


def swapped(sequence: list[Token], changes: dict[str, str]) -> list[Token]:
    return [tuple(changes.get(sign, sign) for sign in piece) for piece in sequence]


def placed(sequence: list[Token], place: int, piece: Token) -> list[Token]:
    return sequence[:place] + [piece] + sequence[place + 1 :]


def other_readings(ring: list[Token], column: list[Token]) -> None:
    second_ring = placed(placed(placed(placed(placed(ring, 1, ("a",)), 10, ("r",)), 24, ("r",)), 33, ("r",)), 21, ("?",))
    readings = {
        "naše čtení": (ring, column),
        "`r` a `s` jako jeden znak": (swapped(ring, {"r": "s"}), swapped(column, {"r": "s"})),
        "vybledlé `l` na 315° jako `x`": (placed(ring, 2, ("x",)), column),
        "druhá čtení přepisu v prstenci (`a`, `r`, `r`, `r` místo `v`, `s`, `s`, `s`)": (second_ring, column),
        "druhé slovo sloupce `rals` místo `sals`": (ring, placed(column, 1, glyphs("rals"))),
        "třetí slovo sloupce `qon` místo `qor`": (ring, placed(column, 2, glyphs("qon"))),
    }
    dealer = np.random.default_rng(2)
    print("### Jak moc zarovnání stojí na čtení\n")
    print("| čtení | sedí proti směru hodin | při přeházení slov | stejně nebo víc |")
    print("|---|---|---|---|")
    for name, (wheel_side, leaf_side) in readings.items():
        table = np.array([[float(edge(piece, word)) for word in leaf_side] for piece in wheel_side])
        best, _, dealt = slid(table, -1, DEALS // 5, dealer)
        print(f"| {name} | {best:.0f} z {len(leaf_side)} | {czech(dealt.mean(), 1)} | {czech((dealt >= best).mean() * 100, 2)} % |")
    print()


def dressed(ring: list[Token], column: list[Token], written: list[str], beside: list[list[str]], start: int, named: str) -> None:
    """
    A word of the column as a sign of ring 4, a middle and a sign of the column of signs: the word starts with
    its item of ring 4 and ends with one of the signs that stand beside it on the leaf. Null: the groups of
    signs dealt anew among the words, the words left on their items.
    """
    pieces = [ring[(start - place) % len(ring)] for place in range(len(column))]
    front = [word[: len(piece)] == piece for word, piece in zip(column, pieces)]
    both = [starts and word[-1] in group for starts, word, group in zip(front, column, beside)]
    dealer = np.random.default_rng(5)
    dealt = np.array([sum(starts and word[-1] in beside[other] for starts, word, other in zip(front, column, dealer.permutation(len(column)))) for _ in range(DEALS)])
    print(f"### Slovo jako znak čtvrtého prstence, střed a znak ze sloupce znaků; {named}\n")
    print(f"Slov, která začínají svou položkou čtvrtého prstence, je {sum(front)}; z nich končí jedním ze znaků, které stojí vedle nich na listu, {sum(both)}. Při novém rozdání skupin znaků mezi slova v průměru {czech(dealt.mean(), 2)}; tolik nebo víc v {czech((dealt >= sum(both)).mean() * 100, 2)} %.\n")
    print("| slovo | znak 4. prstence vpředu | střed | znak ze sloupce vzadu |")
    print("|---|---|---|---|")
    for word, text, piece, group, fitting in zip(column, written, pieces, beside, both):
        if fitting:
            print(f"| {code(text)} | {code(''.join(piece))} | {code(''.join(word[len(piece) : -1]))} | {code(word[-1])} |")
    print()


def signs_at_items(items: dict, start: int, beside: list[list[str]], named: str) -> None:
    """
    The signs beside every word of the column against the signs of the wheel that stand at the item of ring 4
    the word lies on.
    """
    ring = items[RING]
    dealer = np.random.default_rng(3)
    print(f"### Znaky vedle slova proti tomu, co stojí na kole u jeho položky; {named}\n")
    print("U položky stojí to, co má střed mezi středy jejích sousedů ve čtvrtém prstenci.\n")
    print("| odkud z kola | společných znaků | při novém rozdání skupin znaků | stejně nebo víc |")
    print("|---|---|---|---|")
    for name in ("prstenec1", "prstenec3", "prstenec2"):
        at_items = []
        for place in range(len(beside)):
            index = (start - place) % len(ring)
            low = (middle(ring[index - 1]) + nearer(middle(ring[index]), middle(ring[index - 1]))) / 2
            high = (middle(ring[index]) + nearer(middle(ring[(index + 1) % len(ring)]), middle(ring[index]))) / 2
            here = [piece[0] for (text, begin, end), piece in ((item, part) for item in items[name] for part in tokens(name, [item])) if len(piece) == 1 and (middle((text, begin, end)) - low) % 360 <= (high - low) % 360]
            at_items.append(here)
        seen = sum(shared(here, group) for here, group in zip(at_items, beside))
        dealt = []
        for _ in range(DEALS // 5):
            order = dealer.permutation(len(beside))
            dealt.append(sum(shared(here, beside[other]) for here, other in zip(at_items, order)))
        dealt = np.array(dealt)
        print(f"| {NAMES[name]} | {seen} | {czech(dealt.mean(), 1)} | {czech((dealt >= seen).mean() * 100, 1)} % |")
    print()


def signs_on_ring(ring: list[Token], signs: list[Token]) -> None:
    single = signs_of(ring)
    table = np.array([[float(same(piece, sign)) for sign in signs] for piece in single])
    dealer = np.random.default_rng(4)
    best, shift, dealt = slid(table, -1, DEALS // 5, dealer)
    print("### Sloupec znaků proti čtvrtému prstenci\n")
    print(f"Znak proti znaku, čtvrtý prstenec (jen jednotlivé znaky, {len(single)}) proti směru hodin: nejvíc {best:.0f} shod z {len(signs)}, při přeházení sloupce {czech(dealt.mean(), 1)}, stejně nebo víc v {czech((dealt >= best).mean() * 100, 1)} %.\n")
    backward = single[::-1]
    for name, alike in (("znak přesně", lambda one, other: one == other), ("číslované znaky jako jeden", lambda one, other: one == other or (one[0].isdigit() and other[0].isdigit()))):
        run = longest(backward, signs, alike)
        pool = list(signs)
        longer = 0
        for _ in range(DEALS // 25):
            order = dealer.permutation(len(pool))
            longer += len(longest(backward, [pool[place] for place in order], alike)) >= len(run)
        print(f"- Nejdelší společný kus sloupce a prstence čteného proti směru hodin ({name}): {' '.join(code(sign[0]) for sign in run)}; stejně dlouhý nebo delší při přeházení sloupce v {czech(longer / (DEALS // 25) * 100, 1)} %.")
    print()


def longest(first: list[Token], second: list[Token], alike) -> list[Token]:
    best: list[Token] = []
    for start in range(len(first)):
        for other in range(len(second)):
            length = 0
            while start + length < len(first) and other + length < len(second) and alike(first[start + length], second[other + length]):
                length += 1
            if length > len(best):
                best = second[other : other + length]
    return best


def pictures(items: dict, rows: dict, start: int, ring: list[Token], column: list[Token]) -> None:
    """
    Every word of the column cut from the scan of the leaf beside its item of ring 4 cut upright from the scan
    of the wheel, with the readings between them; and the wheel with the fifteen items marked.
    """
    page = Image.open(leaf.SCAN).convert("RGB")
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    letters = ImageFont.truetype(figures.MONO, 30)
    small = ImageFont.truetype(figures.MONO, 20)
    strips = []
    shapes = []
    for place, row in enumerate(rows["slovo"]):
        item = items[RING][(start - place) % len(ring)]
        piece = ring[(start - place) % len(ring)]
        fitting = edge(piece, column[place])
        word = page.crop((70, row.top - 42, 400, row.bottom + 42))
        word = word.resize((round(word.width * 1.6), round(word.height * 1.6)), Image.LANCZOS)
        half = max(60, round((item[2] - item[1]) % 360 * 4.9) + 28)
        turned = scan.rotate(middle(item), center=(cx, cy), resample=Image.BICUBIC)
        sign = turned.crop((cx - half, cy - 628, cx + half, cy - 502))
        sign = sign.resize((sign.width * 2, sign.height * 2), Image.LANCZOS)
        strip = Image.new("RGB", (1330, max(word.height, sign.height) + 14), "#ffffff")
        strip.paste(word, (0, 7))
        strip.paste(sign, (930, 7))
        pen = ImageDraw.Draw(strip)
        pen.text((560, strip.height // 2 - 20), row.text, font=letters, fill=figures.WORD_INK, anchor="lm")
        pen.text((880, strip.height // 2 - 20), shown(item[0]), font=letters, fill=FITTING if fitting else OTHER, anchor="rm")
        note = "začíná" if column[place][: len(piece)] == piece else "končí" if fitting else "obsahuje" if held(piece, column[place]) else "nesedí"
        pen.text((560, strip.height // 2 + 22), f"{note}   {middle(item):.0f}°", font=small, fill=FITTING if fitting else OTHER, anchor="lm")
        strips.append(strip)
        shapes.append(figures.marked_over(RING, item, FITTING if fitting else OTHER))

    sheet = Image.new("RGB", (1330, sum(strip.height for strip in strips)), "#ffffff")
    down = 0
    for strip in strips:
        sheet.paste(strip, (0, down))
        down += strip.height
    sheet.save(figures.FOLDER / "f66r_slova_proti_prstenci4.jpg", quality=90)
    square = scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER))
    figures.overlaid(square, items, shapes).save(figures.FOLDER / "f57v_kolo_sloupec_slov.jpg", quality=88)


def numbered_signs(items: dict, rows: dict) -> None:
    """
    The sign 169 with its v from the four quarters of the row, the two small signs of ring 3 that the
    transliteration writes vo, the sign of the column of f66r that it writes 169, and the sign 170 of ring 4
    and of the row, side by side at one scale, each with what it is under it.
    """
    scan = Image.open(wheel.SCAN).convert("RGB")
    page = Image.open(leaf.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    tiles = []
    for name, wanted, top, bottom, said in (("prstenec2", "@169;v", 985, 865, "řada, 169 a v"), ("prstenec3", "vo", 790, 670, "3. prstenec"), ("prstenec4", "@170;", 625, 505, "4. prstenec, 170"), ("prstenec2", "@170;", 985, 865, "řada, 170")):
        found = [item for item in items[name] if item[0] == wanted]
        for item in found if wanted == "@169;v" else found[:1]:
            turned = scan.rotate(middle(item), center=(cx, cy), resample=Image.BICUBIC)
            tiles.append((said, turned.crop((cx - 70, cy - top, cx + 70, cy - bottom))))

    row = next(row for row in rows["znak"] if row.text == "@169;")
    tiles.insert(5, ("f66r, sloupec znaků", page.crop((235, row.middle - 60, 375, row.middle + 60))))
    letters = ImageFont.truetype(figures.MONO, 22)
    sheet = Image.new("RGB", (len(tiles) * 430, 400), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    for place, (said, tile) in enumerate(tiles):
        sheet.paste(tile.resize((420, 360), Image.LANCZOS), (place * 430, 0))
        pen.text((place * 430 + 210, 380), said, font=letters, fill="#222222", anchor="mm")
    sheet.save(figures.FOLDER / "f57v_f66r_znak_169.jpg", quality=90)


def hooks(items: dict) -> None:
    """
    The signs of the wheel that the transliteration writes r or s, cut upright at one scale: those of ring 4,
    the eight r of the row and the marks s of rings 1 and 3, each with its ring, its reading and its angle.
    Two of the fits of the column of words stand on reading the hook at 70 degrees as r and the one at 24
    degrees as s.
    """
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    bands = {"prstenec4": (628, 502), "prstenec2": (985, 865), "prstenec1": (1180, 1070), "prstenec3": (790, 670)}
    letters = ImageFont.truetype(figures.MONO, 20)
    tiles = []
    for name, wanted in (("prstenec4", ("r", "s")), ("prstenec2", ("r",)), ("prstenec1", ("s",)), ("prstenec3", ("s",))):
        for item in items[name]:
            if item[0] in wanted:
                top, bottom = bands[name]
                turned = scan.rotate(middle(item), center=(cx, cy), resample=Image.BICUBIC)
                tiles.append((f"{NAMES[name]}", f"{item[0]} {middle(item):.0f}°", turned.crop((cx - 55, cy - top, cx + 55, cy - top + 110)).resize((220, 220), Image.LANCZOS)))

    across = 8
    sheet = Image.new("RGB", (across * 228, -(-len(tiles) // across) * 280), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    for place, (ring, said, tile) in enumerate(tiles):
        left, down = place % across * 228, place // across * 280
        sheet.paste(tile, (left, down))
        pen.text((left + 110, down + 236), ring, font=letters, fill="#222222", anchor="mm")
        pen.text((left + 110, down + 260), said, font=letters, fill="#222222", anchor="mm")
    sheet.save(figures.FOLDER / "f57v_hacky_r_s.jpg", quality=90)


def slid(table: np.ndarray, stride: int, deals: int, dealer: np.random.Generator) -> tuple[float, int, np.ndarray]:
    """
    The leaf laid on the ring from every place of the ring, a place of the leaf a step of the ring: the most
    pairs that fit, the place of the ring it starts at, and the same most with the leaf in a random order.
    """
    places = np.arange(table.shape[1])
    rows = (places[None, :] * stride + np.arange(table.shape[0])[:, None]) % table.shape[0]
    scores = table[rows, places[None, :]].sum(axis=1)
    dealt = np.array([table[rows, dealer.permutation(table.shape[1])[None, :]].sum(axis=1).max() for _ in range(deals)])
    return float(scores.max()), int(scores.argmax()), dealt


def fits(piece: Token, thing) -> float:
    if thing and isinstance(thing[0], tuple):
        return max(fits(piece, word) for word in thing)

    if len(piece) == 1 and len(thing) == 1:
        return float(same(piece, thing))

    if len(piece) == 1 or len(thing) == 1:
        sign, word = (piece, thing) if len(piece) == 1 else (thing, piece)
        return float(edge(sign, word))

    return float(apart(piece, thing) <= 1 or (len(piece) > 3 and len(thing) > 3 and (piece[:3] == thing[:3] or piece[-3:] == thing[-3:])))


def same(one: Token, other: Token) -> bool:
    return one == other or {one[0], other[0]} == {"f", "p"}


def edge(piece: Token, word: Token) -> bool:
    return word[: len(piece)] == piece or word[-len(piece) :] == piece


def held(piece: Token, word: Token) -> bool:
    return any(word[place : place + len(piece)] == piece for place in range(len(word) - len(piece) + 1))


def apart(one: Token, other: Token) -> int:
    table = list(range(len(other) + 1))
    for row, sign in enumerate(one, 1):
        new = [row]
        for place, mark in enumerate(other, 1):
            new.append(min(table[place] + 1, new[place - 1] + 1, table[place - 1] + (sign != mark)))
        table = new
    return table[-1]


def shared(first: list[str], second: list[str]) -> int:
    left = list(second)
    count = 0
    for sign in first:
        if sign in left:
            left.remove(sign)
            count += 1
    return count


def groups_of_signs(rows: dict) -> list[list[str]]:
    """
    The signs of the second column by the word of the first column they stand at: a word has the signs from
    the one nearest to it down to the one before the sign nearest to the next word.
    """
    signs = rows["znak"]
    firsts = [min(range(len(signs)), key=lambda place: abs(signs[place].middle - word.middle)) for word in rows["slovo"]]
    return [[shown(sign.text) for sign in signs[first:last]] for first, last in zip(firsts, firsts[1:] + [len(signs)])]


def groups_on_paper(rows: dict) -> list[list[str]]:
    """
    The signs of the second column by the word of the first column, as the paper transliteration has them:
    a word has the signs of its row and of the rows under it down to the next word. The file gives how many
    signs a word has; the signs themselves are those of the table of the leaf, in its order.
    """
    sizes: list[int] = []
    for row in PAPER.read_text(encoding="utf-8").splitlines():
        if not row.strip() or row.startswith("#"):
            continue
        if row[: leaf.PAPER_SIGN].strip():
            sizes.append(0)
        sizes[-1] += bool(row[leaf.PAPER_SIGN : leaf.PAPER_TEXT].strip())

    signs = [shown(sign.text) for sign in rows["znak"]]
    if len(sizes) != len(rows["slovo"]) or sum(sizes) != len(signs):
        raise ValueError(f"{PAPER}: {len(sizes)} words with {sum(sizes)} signs, the table of the leaf has {len(rows['slovo'])} and {len(signs)}")

    ends = np.cumsum(sizes)
    return [signs[end - size : end] for size, end in zip(sizes, ends)]


def tokens(name: str, ring: list) -> list[Token]:
    out: list[Token] = []
    for item in ring:
        text = item[0]
        if name == "prstenec3" and text == "vo":
            out += [("v",), ("169",)]
        elif "@" in text:
            out += [(text[1:4],)] + [(sign,) for sign in text[5:]]
        elif is_word(name, item):
            out.append(glyphs(text))
        else:
            out += [(sign,) for sign in glyphs(text)]
    return out


def token(text: str) -> Token:
    return (text[1:4],) if "@" in text else glyphs(text)


def words_of(sequence: list[Token]) -> list[Token]:
    return [piece for piece in sequence if len(piece) > 1]


def signs_of(sequence: list[Token]) -> list[Token]:
    return [piece for piece in sequence if len(piece) == 1]


def glyphs(text: str) -> Token:
    return tuple(corpus.glyphs_of(text.replace(",", "").replace("'", ""), False))


def shown(text: str) -> str:
    return text.replace("@", "").replace(";", "")


def middle(item: tuple[str, float, float]) -> float:
    return (item[1] + ((item[2] - item[1]) % 360) / 2) % 360


def nearer(angle: float, to: float) -> float:
    return to + ((angle - to + 180) % 360) - 180


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
