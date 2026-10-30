"""
Schemes for docs/archiv/lamac_design_2026-10-15.md: the breaker as agreed with RemoteFox on 13 Oct 2026, drawn.

Drawn   lamac_schema_tok.jpg       the flow: text -> units -> state of every unit -> key of that state -> letters
                                   -> score against a language, and the two places where a key is compared
                                   (random states, control).
        lamac_schema_jednotky.jpg  the units of the key on one word: glyph, run, part of the word, whole word;
                                   a cell of the key may give 0 to 3 letters.
        lamac_schema_stavy.jpg     where the letters are set when decoding: one line of the book with every
                                   setting point we assume (page, start of the line, word before, place in the
                                   line, class of the word = quarter of the wheel, part of the word).
        lamac_schema_kolo.jpg      the two-stage breaker through the wheel: stage one sign -> sign by the wheel
                                   (facing, ray, rules) with the turn set by the state, stage two one free key.
Nothing is measured. Run from data/ (pictures to images/teorie/):
PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/lamac_design_figures.py > lamac_design_figures_run.txt
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
OUT = Path("../images/teorie")
WHEEL = Path("../images/teorie/f57v_kolo_ctvrtiny.jpg")
INK = (30, 30, 30)
RED = (190, 30, 30)
BLUE = (30, 60, 190)
GREEN = (20, 130, 60)
PURPLE = (140, 30, 170)
GREY = (120, 120, 120)
PALE = (235, 235, 235)
ORANGE = (255, 235, 200)


def main() -> None:
    draw_flow().save(OUT / "lamac_schema_tok.jpg", quality=92)
    draw_units().save(OUT / "lamac_schema_jednotky.jpg", quality=92)
    draw_settings().save(OUT / "lamac_schema_stavy.jpg", quality=92)
    draw_wheel_stages().save(OUT / "lamac_schema_kolo.jpg", quality=92)
    print("obrázky: lamac_schema_tok.jpg, lamac_schema_jednotky.jpg, lamac_schema_stavy.jpg, lamac_schema_kolo.jpg")


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(MONO, size)


def canvas(width: int, height: int) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", (width, height), "white")
    return image, ImageDraw.Draw(image)


def box(d: ImageDraw.ImageDraw, x1: int, y1: int, x2: int, y2: int, title: str, body: list[str], colour=BLUE, fill=PALE) -> None:
    d.rectangle((x1, y1, x2, y2), outline=INK, width=2, fill=fill)
    d.text((x1 + 12, y1 + 8), title, font=font(22), fill=colour)
    for k, line in enumerate(body):
        d.text((x1 + 12, y1 + 40 + k * 24), line, font=font(18), fill=INK)


def arrow(d: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int], label: str = "", colour=GREEN) -> None:
    d.line((start, end), fill=colour, width=3)
    d.ellipse((end[0] - 6, end[1] - 6, end[0] + 6, end[1] + 6), fill=colour)
    if label:
        d.text(((start[0] + end[0]) // 2 + 8, (start[1] + end[1]) // 2 - 24), label, font=font(18), fill=colour)


def draw_flow() -> Image.Image:
    image, d = canvas(1860, 760)
    d.text((20, 6), "Tok lamače: od textu k číslu", font=font(30), fill=INK)
    box(d, 20, 70, 440, 200, "1 text", ["řádky knihy (ruce 2 a 3), nebo", "slova z listů f66r, f57v, f49v, f76r;", "řádek vcelku, slova bez mezer"])
    box(d, 500, 70, 920, 200, "2 jednotky", ["glyf / běh / část slova / slovo", "lavice a rodina a jako vlastní znaky", "(air ≠ ain, vždycky)"])
    box(d, 980, 70, 1400, 200, "3 stav jednotky", ["z čeho se nastavuje klíč:", "stránka, začátek řádku, slovo před,", "místo v řádku, třída (kolo), část slova"])
    box(d, 1460, 70, 1840, 200, "4 klíč stavu", ["tabulka jednotka → 0 až 3 písmena", "(nebo třída písmen: samohláska /", "souhláska); jedna tabulka na stav"])
    box(d, 980, 300, 1400, 430, "5 písmena", ["rozluštěný text: pro každou jednotku", "to, co jí dá klíč jejího stavu"])
    box(d, 1460, 300, 1840, 430, "6 skóre", ["bity na písmeno z trigramů jazyka,", "slovník od pěti písmen jako rozhodčí;", "jazyky z data/period"])
    box(d, 500, 300, 920, 430, "žíhání", ["mění políčka klíče, nechá si, co", "skóre zlepší; miliony tahů,", "přepočet jen dotčených míst"], colour=PURPLE)
    box(d, 20, 520, 600, 720, "nula: náhodné stavy, přeházené kolo", ["stejný text, stavy jednotek zamíchané (3×);", "u kolových variant položky kola přeházené;", "co lamač najde tady, je jen volnost klíče", "zisk = skutečné stavy − náhodné"], colour=RED)
    box(d, 660, 520, 1240, 720, "kontrola: jazyk zašifrovaný tou šifrou", ["kus jazyka, zašifrovaný přesně tím, co lamač", "hledá (stavy, 0 až 3 písmena, kolo…);", "musí se vrátit do 0,25 bitu od čistého textu,", "jinak NEPROŠLA a čísla rukopisu neplatí"], colour=RED)
    box(d, 1300, 520, 1840, 720, "výstup", ["čtyři čísla na jazyk (jeden klíč, klíče po", "stavech, náhodné stavy, slovník);", "klíče všech stavů vypsané; pár rozluštěných", "řádků; u kola: kde se který znak chytil"], colour=GREEN)
    arrow(d, (440, 135), (500, 135))
    arrow(d, (920, 135), (980, 135))
    arrow(d, (1400, 135), (1460, 135))
    arrow(d, (1650, 200), (1650, 300), "klíč")
    arrow(d, (1460, 365), (1400, 365))
    arrow(d, (980, 365), (920, 365))
    d.text((930, 300 - 26), "Δ bitů", font=font(18), fill=GREEN)
    arrow(d, (710, 300), (710, 200), "nový klíč")
    arrow(d, (1190, 430), (1190, 520))
    arrow(d, (310, 430), (310, 520))
    d.line(((310, 430), (310, 200)), fill=GREEN, width=3)
    d.text((320, 440), "stejný rám", font=font(18), fill=GREEN)
    arrow(d, (1650, 430), (1650, 520))
    return image


def draw_units() -> Image.Image:
    image, d = canvas(1860, 720)
    d.text((20, 6), "Jednotky klíče na jednom slově: qokchedaiin", font=font(30), fill=INK)
    glyphs = ["q", "o", "k", "ch", "e", "d", "aiin"]
    widths = [60, 60, 60, 90, 60, 60, 130]
    rows = (
        ("glyf", [[g] for g in glyphs], "každý glyf jedno políčko; lavice ch a rodina a jsou vlastní znaky (dohoda)", BLUE),
        ("část slova", [["q", "o"], ["k", "ch", "e"], ["d", "aiin"]], "začátek · jádro · koncovka (word_parts): každá část jedno políčko, nebo uvnitř části po glyfech", PURPLE),
        ("slovo", [glyphs], "celé slovo jedno políčko; jde jen pro pár set častých slov, zbytek po glyfech", RED),
    )
    y = 70
    for name, groups, note, colour in rows:
        d.text((20, y + 14), name, font=font(22), fill=colour)
        x = 220
        k = 0
        for group in groups:
            w = sum(widths[k:k + len(group)]) + 10 * (len(group) - 1)
            d.rectangle((x, y, x + w, y + 56), outline=colour, width=3, fill=PALE)
            gx = x + 10
            for g in group:
                d.text((gx, y + 12), g, font=font(26), fill=INK)
                gx += widths[k] + 10
                k += 1
            x += w + 24
        d.text((220, y + 66), note, font=font(18), fill=GREY)
        y += 120
    y += 10
    d.text((20, y), "Co políčko klíče smí dát (v každém stavu zvlášť):", font=font(22), fill=INK)
    y += 44
    for text, colour in (
        ("0 písmen    znak je jen nastavení, obsah nenese (lamač to zjistí sám, nepředpokládá se)", GREY),
        ("1 písmeno   obyčejná záměna", INK),
        ("2–3 písmena lavice nebo rodina a nese víc písmen (ch → en, aiin → ain …); jen lavice a rodina a", BLUE),
        ("třída       místo písmene jen samohláska / souhláska; hrubý klíč napřed, písmena až co projde", PURPLE),
    ):
        d.text((40, y), text, font=font(20), fill=colour)
        y += 32
    y += 10
    d.text((20, y), "Stejná volnost pro nulu i pro „jeden klíč“, jinak se zisk nafoukne.", font=font(20), fill=RED)
    return image


def draw_settings() -> Image.Image:
    image, d = canvas(1860, 820)
    d.text((20, 6), "Kde se při dekódování nastavují písmena (co může měnit klíč)", font=font(30), fill=INK)
    d.rectangle((20, 60, 1840, 330), outline=GREY, width=2)
    d.text((34, 68), "jedna stránka ruky 2 — jedna barva pro celou stránku (I112)", font=font(20), fill=PURPLE)
    lines = (
        ("d", ["tarar", "cheey", "cheokeol", "chcheey", "cthes", "aiin", "ctheey", "ctharad", "shee", "qo", "tchey", "taram"]),
        ("", ["tchedy", "chdy", "olaiin", "chedy", "shckhdchy", "chol", "or", "ordy", "chees", "aly", "okalcheg"]),
    )
    y = 120
    for extra, words in lines:
        x = 60
        if extra:
            d.rectangle((x - 6, y - 6, x + 26, y + 36), fill=ORANGE)
            d.text((x, y), extra, font=font(26), fill=RED)
        x += 50
        n = len(words)
        for i, w in enumerate(words):
            colour = BLUE if "e" in w and "a" not in w else RED if "a" in w and "e" not in w else PURPLE if "a" in w else GREY
            d.text((x, y), w, font=font(26), fill=colour)
            if i == n // 2:
                d.line(((x - 14, y - 10), (x - 14, y + 40)), fill=GREEN, width=3)
            x += len(w) * 16 + 26
        y += 90
    y = 350
    for mark, title, body, colour in (
        ("stránka", "klíč na stránku", "barva řádku je barva stránky (I112); stav = stránka chce vzorek z celých stránek", PURPLE),
        ("d", "písmeno navíc na začátku řádku", "nastavuje první slovo jako šev, ostřeji, nikdy před q (I99); není tam slovo před, tak se nastaví takhle", RED),
        ("slovo před", "šev: poslední znak slova před", "0,26 bitu o prvním znaku; třída slova před nepřidá nic, slovo je výstup stavu (I101)", GREEN),
        ("│", "místo v řádku", "k vpředu, t vzadu (27 → 38 %); půlka nebo čtvrtina řádku jako počítadlo (I96)", GREEN),
        ("barva slov", "třída slova = čtvrtina kola", "modře s e, červeně s a, fialově obojí; e vpředu, a vzadu v řádku (I95)", BLUE),
        ("qo·k·edy", "část slova", "začátek a vysoký znak jsou spíš klíč, koncovka spíš obsah (I103); klíč na část slova (POSITION)", INK),
    ):
        d.text((40, y), f"{mark:<11}", font=font(22), fill=colour)
        d.text((220, y), title, font=font(22), fill=colour)
        d.text((640, y), body, font=font(18), fill=INK)
        y += 46
    y += 20
    d.text((40, y), "Co se nastavuje po slovech, po řádcích a po stránkách, lamač nepředpokládá: každé z toho je stav v jiné variantě a zisk řekne, co klíč mění.", font=font(18), fill=GREY)
    d.text((40, y + 30), "Jak se tím točí kolo (zobáček, prstence, předchozí slovo), je další krok, ne tenhle design.", font=font(18), fill=GREY)
    return image


def draw_wheel_stages() -> Image.Image:
    wheel = Image.open(WHEEL).convert("RGB").resize((520, 520))
    image, d = canvas(1860, 640)
    d.text((20, 6), "Dvoustupňový lamač přes kolo: závislost na stavu nese kolo, volný je jen jeden klíč", font=font(30), fill=INK)
    image.paste(wheel, (20, 80))
    box(d, 580, 80, 1200, 330, "1. stupeň: kolo, znak → znak", [
        "vstupní znak se najde na prstenci 4, na řadě (2),",
        "nebo na prstencích 1 a 3; když tam není, skočí se",
        "na další prstenec v daném pořadí (2 → 1 → 3 → 4)",
        "výstup: naproti přes deváté místo / na témž paprsku /",
        "pravidlo (co stojí pod ním, v každé čtvrtině jinak)",
        "stav = o kolik je vnitřní kolo otočené (0 až 16)",
        "výstupem může být i celé slovo prstence 1 nebo 3",
    ])
    box(d, 1260, 80, 1840, 330, "2. stupeň: jeden volný klíč", [
        "znak → 0 až 3 písmena, jedna tabulka",
        "pro všechny stavy; žíhání jako jinde",
        "",
        "hledá se: otočení na stav (17 možností)",
        "× jedna tabulka; prostor o řád menší",
        "než 64 volných tabulek",
    ])
    box(d, 580, 380, 1180, 600, "nula a kontrola", [
        "nula: položky kola přeházené na prstencích,",
        "nebo náhodná otočení po stavech",
        "kontrola: jazyk zašifrovaný přes kolo",
        "(stejný stupeň 1 pozpátku, náhodný klíč 2)",
    ], colour=RED)
    box(d, 1240, 380, 1840, 600, "varianty 1. stupně, každá jeden běh", [
        "vstupní prstenec a pořadí skoků",
        "× výstupní prstenec",
        "× naproti / paprsek / pravidlo",
        "× co se točí (vnitřní kolo, řada) × směr",
        "výpis: pro každý znak, kde se chytil",
    ], colour=GREEN)
    arrow(d, (540, 200), (580, 200))
    arrow(d, (1200, 200), (1260, 200))
    d.text((545, 170), "znaky", font=font(16), fill=GREEN)
    d.text((1203, 170), "z kola", font=font(16), fill=GREEN)
    return image


if __name__ == "__main__":
    main()
