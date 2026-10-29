"""
A picture: one copy of the row of seventeen of f57v cut from the scan sign by sign (second quarter, the clearest),
and under every sign how often it begins a word, ends a word and is taken off as the extra sign of a line or of
a paragraph (text of paragraphs, corpus layer letters). Odd places green, even places blue.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

import json
import corpus
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from lines import GLYPHS
from cuts import RADIUS
from cuts import wheel_tile
from collections import Counter

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent.parent / "isolog" / "pack.json").read_text())
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
QUARTER = 1
CELL = 150
ODD, EVEN = "#1b7a2f", "#1a4fa8"


def main() -> None:
    tokens = [t for t in corpus.tokens() if t.kind == "P" and t.noise == "-" and t.length > 1]
    words = [GLYPHS.findall(t.written) for t in tokens]
    first, last = Counter(w[0] for w in words), Counter(w[-1] for w in words)
    extra = Counter(t.letter[2:] for t in corpus.tokens() if t.letter != "-")
    scan = Image.open("scans/f57v.jpg")
    sheet = Image.new("RGB", (17 * CELL + 330, 470), "white")
    pen = ImageDraw.Draw(sheet)
    big, small = ImageFont.truetype(MONO, 24), ImageFont.truetype(MONO, 18)
    pen.text((12, 10), "Řada sedmnácti: liché místo nese znak, kterým slovo začíná, sudé znak, kterým končí", font=big, fill="black")
    for row, label in ((238, "místo"), (268, "znak"), (306, "začíná slovo"), (336, "končí slovo"), (366, "znak navíc"), (396, "(řádek + odstavec)")):
        pen.text((12, row), label, font=small, fill="black")
    for place in range(17):
        item = next(r for r in PACK["row"] if r["place"] == place and r["quarter"] == QUARTER)
        tile = wheel_tile(scan, item["middle"], RADIUS["row"], 52, 62).resize((int(104 * 1.35), int(124 * 1.35)), Image.LANCZOS)
        x = 330 + place * CELL
        ink = ODD if place % 2 == 0 else EVEN
        sheet.paste(tile, (x + 4, 56))
        pen.rectangle((x + 2, 54, x + 4 + tile.width + 1, 56 + tile.height + 1), outline=ink, width=4)
        looked = ["f", "p"] if item["sign"] == "f" else [item["sign"]]
        a, b, e = (sum(counter[g] for g in looked) for counter in (first, last, extra))
        written = a + b >= 20
        pen.text((x + 8, 238), f"{place + 1}", font=small, fill=ink)
        pen.text((x + 8, 268), "f / p" if item["sign"] == "f" else item["sign"], font=big, fill=ink)
        pen.text((x + 8, 306), f"{a / len(words):.1%}".replace(".", ",") if written else "–", font=small, fill="black" if a > 2 * b else "#888888")
        pen.text((x + 8, 336), f"{b / len(words):.1%}".replace(".", ",") if written else "–", font=small, fill="black" if b > 2 * a else "#888888")
        pen.text((x + 8, 366), f"{e}×" if e else ("–" if not written else "0"), font=small, fill="black" if e else "#888888")
        print(f"place {place + 1:>2} {item['sign']:<5} begins {a:>5} ends {b:>5} extra {e:>4}")
    pen.text((12, 432), "tučně černě: častější strana slova; šedě: řidší. Znak bez čísel kniha v běžném textu nepíše.", font=small, fill="#333333")
    sheet.save(HERE / "f57v_rada_lichy_sudy.jpg", quality=90)
    print(sheet.size)


main()
