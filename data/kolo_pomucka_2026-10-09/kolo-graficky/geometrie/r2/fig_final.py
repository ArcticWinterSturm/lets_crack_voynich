"""
The pictures of the second run of the direction "geometry and drawing":

obr2_nit_odstavce.jpg   the sheet at the spine with the threads from the centre of the wheel to the sign
                        of every line of f66r, one colour to a paragraph, the items of ring 3 framed
obr2_nit_slova.jpg      the second quarter unrolled (what stands on one ray stands one over the other)
                        with the threads to the 15 words of the first column
obr2_sloupec_zrcadlo.jpg  the 15 words as pairs on places of the row symmetric about the ninth sign
obr2_arch_osa.jpg       the two halves of the sheet side by side with the horizontal axis of the wheel
"""
import sys
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sheet

HERE = Path(__file__).parent
OUT = HERE.parent
sys.path.insert(0, str(HERE.parent.parent / "zobacky"))
import zob

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PARAGRAPHS = {1: range(1, 8), 2: range(8, 14), 3: range(14, 18), 0: range(18, 19), 4: range(19, 22), 5: range(22, 35)}
COLOURS = {1: (214, 39, 40), 2: (31, 119, 180), 3: (44, 160, 44), 0: (0, 0, 0), 4: (148, 103, 189), 5: (230, 110, 0)}
NAMES = {1: "1st paragraph", 2: "2nd paragraph", 3: "3rd paragraph", 0: "sign without a line", 4: "4th paragraph", 5: "5th paragraph"}


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size)


def paragraph_of(sign_number: int) -> int:
    return next(name for name, members in PARAGRAPHS.items() if sign_number in members)


made = sheet.wheel()
wheel_scan = Image.open("scans/f57v.jpg").convert("RGB")
leaf_scan = Image.open("scans/f66r.jpg").convert("RGB")
cx, cy = sheet.CENTRE


def joined(width_of_leaf: int = 1500, height: int = 3000) -> Image.Image:
    left = wheel_scan.crop((0, 0, sheet.SPINE_WHEEL, height))
    right = leaf_scan.crop((sheet.SPINE_LEAF, 0, sheet.SPINE_LEAF + width_of_leaf, height))
    page = Image.new("RGB", (left.width + right.width, height), "white")
    page.paste(left, (0, 0))
    page.paste(right, (left.width, 0))
    return page


def threads_by_paragraph() -> None:
    page = joined()
    draw = ImageDraw.Draw(page, "RGBA")
    for number, (sign, x, y) in enumerate(sheet.SIGNS, start=1):
        colour = COLOURS[paragraph_of(number)]
        sx, sy = sheet.on_sheet(x, y)
        draw.line([(cx, cy), (sx - 24, sy)], fill=colour + (165,), width=4)
    inner, outer = sheet.BANDS["prstenec3"]
    for item in made.standing("prstenec3"):
        if not 44 <= item.middle <= 135:
            continue
        for radius in (inner + 8, outer - 8):
            draw.arc([cx - radius, cy - radius, cx + radius, cy + radius], item.start - 90, item.end - 90, fill=(0, 0, 0, 255), width=6)
        for angle in (item.start, item.end):
            a = math.radians(angle)
            draw.line([(cx + (inner + 8) * math.sin(a), cy - (inner + 8) * math.cos(a)), (cx + (outer - 8) * math.sin(a), cy - (outer - 8) * math.cos(a))], fill=(0, 0, 0, 255), width=6)
        a = math.radians(item.middle)
        radius = inner - 62
        draw.text((cx + radius * math.sin(a), cy - radius * math.cos(a)), item.shown, fill=(0, 0, 0, 255), font=font(40), anchor="mm", stroke_width=6, stroke_fill=(255, 255, 255, 255))
    draw.line([(cx, cy), (page.width, cy)], fill=(90, 90, 90, 220), width=3)
    for name, members in PARAGRAPHS.items():
        ys = [sheet.SIGNS[number - 1][2] for number in members]
        draw.text((sheet.SPINE_WHEEL + 1010, sum(ys) / len(ys)), NAMES[name], fill=COLOURS[name] + (255,), font=font(52), anchor="lm", stroke_width=7, stroke_fill=(255, 255, 255, 255))
    cut = page.crop((cx - 60, 170, sheet.SPINE_WHEEL + 1500, 2790))
    title = "Thread from the centre of the wheel to the sign before every line of folio f66r (colour = paragraph).\nFramed in black: items of the third ring in the quarter turned toward the folio. Grey line: horizontal axis of the wheel."
    head = Image.new("RGB", (cut.width, 150), "white")
    ImageDraw.Draw(head).multiline_text((14, 10), title, fill="black", font=font(46), spacing=10)
    whole = Image.new("RGB", (cut.width, cut.height + head.height), "white")
    whole.paste(head, (0, 0))
    whole.paste(cut, (0, head.height))
    whole = whole.resize((whole.width * 55 // 100, whole.height * 55 // 100), Image.LANCZOS)
    whole.save(OUT / "obr2_nit_odstavce.jpg", quality=88)
    print("obr2_nit_odstavce.jpg", whole.size)


PAIR_COLOURS = [(214, 39, 40), (31, 119, 180), (44, 160, 44), (148, 103, 189), (230, 110, 0), (0, 150, 150), (120, 120, 120), (140, 86, 75)]
TWINS = [("rary", "raral"), ("sals", "qolsa"), ("qor", "qokal"), ("dary", "doly"), ("ykeol", "ykaly"), ("saly", "qotesy")]


def colour_of(word: str) -> tuple[int, int, int]:
    for index, pair in enumerate(TWINS):
        if word in pair:
            return PAIR_COLOURS[index]
    return {"saiin": PAIR_COLOURS[3], "salf": (0, 0, 0), "fary": (90, 90, 90)}[word]


def threads_to_words() -> None:
    page = zob.Sheet(made, 42.0, 95.0, per_degree=24.0, zoom=0.62, rings=("prstenec1", "prstenec2", "prstenec3", "prstenec4"), top=64)
    for word, x, y, signs in sheet.WORDS:
        angle = sheet.thread(x, y)
        colour = colour_of(word)
        page.ray(angle, colour=colour, width=3)
        page.draw.text((page.x(angle), 34), word, fill=colour, font=font(19), anchor="mm", stroke_width=3, stroke_fill="white")
    axis = made.standing("prstenec2")[17 + 8]
    page.draw.text((page.x(axis.middle), 52), "axis (9th place)", fill=(0, 0, 0), font=font(13), anchor="mm", stroke_width=2, stroke_fill="white")
    page.save("../obr2_nit_slova.jpg", "Second quarter straightened (ring 1 at the top, then the row, rings 3 and 4). Vertical lines: threads from the centre of the wheel to the 15 words of the column of folio f66r.\nSame colour = words at places of the row symmetric around the ninth sign (f). Black salf (on the axis), grey fary.")


def word_cut(word: str) -> Image.Image:
    for name, x, y, signs in sheet.WORDS:
        if name == word:
            return leaf_scan.crop((92, y - 62, 292, y + 58))
    raise KeyError(word)


def sign_cut(place: int) -> Image.Image:
    item = made.standing("prstenec2")[17 + place - 1]
    span = (item.end - item.start) % 360
    return zob.band(840, 1008, item.start - 1.0, span + 2.0, 19.3, 1.2)


def mirror_table() -> None:
    quarter = made.standing("prstenec2")[17:34]
    placed: dict[int, list[str]] = {}
    for word, x, y, signs in sheet.WORDS:
        angle = sheet.thread(x, y)
        def distance(item) -> float:
            return 0.0 if item.covers(angle) else min(abs((item.start - angle + 180) % 360 - 180), abs((item.end - angle + 180) % 360 - 180))
        nearest = min(range(17), key=lambda index: distance(quarter[index]))
        placed.setdefault(nearest + 1, []).append(word)
    row_height, width = 250, 1560
    page = Image.new("RGB", (width, 9 * row_height + 110), "white")
    draw = ImageDraw.Draw(page)
    draw.multiline_text((14, 8), "Words of the column of folio f66r at the places of the row of the second quarter where the thread from the centre of the wheel points.\nOn the left a place before the axis, on the right its counterpart across the ninth sign (f). Cut-outs from the scans; in square brackets the signs next to the word.", fill="black", font=font(23), spacing=6)
    for index, place in enumerate(range(1, 10)):
        top = 100 + index * row_height
        twin = 18 - place
        draw.line([(0, top - 4), (width, top - 4)], fill=(190, 190, 190), width=1)
        sides = [(place, 16, 200)] if place == 9 else [(place, 16, 200), (twin, width - 200, 800)]
        for which, sign_x, words_x in sides:
            cut = sign_cut(which)
            page.paste(cut, (sign_x, top + 2))
            draw.text((sign_x, top + cut.height + 6), f"place {which}: {quarter[which - 1].shown}", fill=(120, 0, 120), font=font(19))
            at = words_x
            for word in placed.get(which, []):
                piece = word_cut(word).resize((300, 180), Image.LANCZOS)
                page.paste(piece, (at, top + 2))
                signs = next(signs for name, x, y, signs in sheet.WORDS if name == word)
                draw.text((at + 4, top + piece.height + 6), f"{word}  [{signs}]", fill=(10, 47, 156), font=font(22))
                at += piece.width + 14
            if not placed.get(which):
                draw.text((words_x + 20, top + 80), "no word", fill=(150, 150, 150), font=font(22))
        if place == 9:
            draw.text((800, top + 80), "axis of the quarter", fill=(0, 0, 0), font=font(24))
        else:
            draw.line([(735, top + 92), (775, top + 92)], fill=(0, 0, 0), width=4)
    page.save(OUT / "obr2_sloupec_zrcadlo.jpg", quality=90)
    print("obr2_sloupec_zrcadlo.jpg", page.size)


def sheet_axis() -> None:
    left = wheel_scan.crop((250, 0, sheet.SPINE_WHEEL, 3000))
    right = leaf_scan.crop((sheet.SPINE_LEAF, 0, sheet.SPINE_LEAF + 2450, 3000))
    page = Image.new("RGB", (left.width + right.width, 3000), "white")
    page.paste(left, (0, 0))
    page.paste(right, (left.width, 0))
    draw = ImageDraw.Draw(page, "RGBA")
    shift = left.width - sheet.SPINE_WHEEL
    draw.line([(0, cy), (page.width, cy)], fill=(220, 0, 0, 230), width=6)
    draw.line([(cx - 250, 0), (cx - 250, 3000)], fill=(220, 0, 0, 120), width=4)
    top, bottom = sheet.SIGNS[0][2], sheet.SIGNS[-1][2]
    x = left.width + 2250
    for y in (top, bottom):
        draw.line([(left.width + 150, y), (x + 40, y)], fill=(0, 90, 220, 200), width=4)
    draw.line([(x, top), (x, bottom)], fill=(0, 90, 220, 230), width=6)
    draw.text((x - 20, (top + cy) / 2), f"{cy - top} points\n17 signs", fill=(0, 60, 200, 255), font=font(54), anchor="rm", stroke_width=8, stroke_fill=(255, 255, 255, 255))
    draw.text((x - 20, (bottom + cy) / 2), f"{bottom - cy} points\n17 signs", fill=(0, 60, 200, 255), font=font(54), anchor="rm", stroke_width=8, stroke_fill=(255, 255, 255, 255))
    draw.text((left.width + 1250, cy - 40), "horizontal axis of the wheel (169 of the row, head of the right figure)", fill=(200, 0, 0, 255), font=font(50), anchor="mb", stroke_width=8, stroke_fill=(255, 255, 255, 255))
    for number in (17, 18):
        sign, sx, sy = sheet.SIGNS[number - 1]
        px, py = sheet.on_sheet(sx, sy)
        draw.ellipse([px + shift - 250 + 250 - 42, py - 42, px + shift + 42, py + 42], outline=(0, 90, 220, 255), width=6)
    small = page.resize((page.width * 4 // 10, page.height * 4 // 10), Image.LANCZOS)
    title = "Wheel (f57v) and folio f66r, two halves of one side of the sheet, aligned by the upper edge at the spine.\nThe block of text of the folio reaches as far above the horizontal axis of the wheel as below it; the 34 signs of the column are halved at it (circles: 17th and 18th sign)."
    head = Image.new("RGB", (small.width, 84), "white")
    ImageDraw.Draw(head).multiline_text((10, 8), title, fill="black", font=font(26), spacing=8)
    whole = Image.new("RGB", (small.width, small.height + head.height), "white")
    whole.paste(head, (0, 0))
    whole.paste(small, (0, head.height))
    whole.save(OUT / "obr2_arch_osa.jpg", quality=88)
    print("obr2_arch_osa.jpg", whole.size)


import sys as _sys
if "all" in _sys.argv:
    threads_by_paragraph()
    sheet_axis()
threads_to_words()
mirror_table()
