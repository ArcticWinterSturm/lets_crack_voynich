"""
The rest of the second count of procedures 3 and 4, after the first agent's scripts were opened.

 1 The count (c) with the first agent's rule said again in my code: an item of rings 1, 3 and 4 is carried when
   its body (t as k, f as p, sh as ch, a gallows in a bench as bench and gallows, a run of e as one e, edy as
   ey, the beginning off) of four glyphs and more stands inside a word of the line made alike the same way;
   near is REACH degrees between the middle of the item and the middle of a copy of the sign of the line in the
   row. Then the same with the gallows kept as it stands (k is not t), as step 3 of procedure 4 says.
   Two deals: the signs dealt anew among the counted lines (keeps the lines and how often a sign stands; loses
   which sign is at which line), and the row turned as one piece against the rings by half degrees (keeps the
   signs at their lines and the order and spacing of the row; loses only where the row stands).
 2 The arcs of the thirteen lines of f66r in the reading of RemoteFox (pack.json, leaf_remotefox).
 3 Lines that carry three items of one ring in the order of the ring (places rising, at most SKIP words of the
   ring passed over between two), words compared undressed (b_paprsky.undressed) or one glyph apart; first
   lines of paragraphs and the other lines, with the words of every line in a new order as the null.
 4 The stations of ring 3 with the bar under the marks s and sh of ring 1 (for the hand run of procedure 4 on
   f66r.52 and f66r.53), and the places of the leaf's signs.
 5 Small things: how often shofol stands in the book; the first lines of paragraphs that begin like ring 3.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import json
import telo
import corpus
import random
import b_paprsky
import word_parts
import f57v_virtual_wheel as virtual
from pathlib import Path
from burst_structure import edit_distance

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
SPLIT = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|e+|.")
MERGED = {"t": ("k",), "f": ("p",), "sh": ("ch",), "ckh": ("ch", "k"), "cth": ("ch", "k"), "cph": ("ch", "p"), "cfh": ("ch", "p")}
KEPT = {"f": ("p",), "sh": ("ch",), "ckh": ("ch", "k"), "cth": ("ch", "t"), "cph": ("ch", "p"), "cfh": ("ch", "p")}
LONG = 4
REACH = 12.0
DEALS = 5000
SEED = 20261011
ROW_SIGN = {"f": "f", "p": "f", "195": "172", "169": "169v"}
SKIP = 2
SHUFFLES = 100


def main() -> None:
    wheel = telo.wheel()
    pack = json.loads(PACK.read_text())
    address(wheel, pack)
    remotefox(pack)
    in_ring_order(wheel)
    stations_for_marks(wheel)
    small(wheel)


def alike(word: str, table: dict) -> tuple[str, ...]:
    found: list[str] = []
    for glyph in SPLIT.findall(word):
        if glyph.startswith("e"):
            found.append("e")
        elif glyph.startswith("i"):
            found.append("i")
        else:
            found.extend(table.get(glyph, (glyph,)))
    if len(found) >= 3 and found[-3:] == ["e", "d", "y"]:
        del found[-2]
    return tuple(found)


def body(word: str, table: dict) -> tuple[str, ...]:
    glyphs = alike(word, table)
    return glyphs[len(word_parts.split(glyphs)[0]) :]


def inside(part: tuple[str, ...], whole: tuple[str, ...]) -> bool:
    return any(whole[place : place + len(part)] == part for place in range(len(whole) - len(part) + 1))


def address(wheel, pack: dict) -> None:
    print("## 1 adresa: řádek nese tělo položky kola (čtyři glyfy a víc) do 12° od kopie svého znaku v řadě")
    row = wheel.standing(virtual.ROW)
    where: dict[str, list[float]] = {}
    for item in row:
        where.setdefault("f" if item.text == "p" else item.text, []).append(item.middle)
    items = [(name, item) for name in ("prstenec1", "prstenec3", "prstenec4") for item in wheel.standing(name) if not b_paprsky.is_mark(item.text) or (name == "prstenec4" and item.text == "ar")]
    lines = [(line["sign"], line["locus"], line["words"]) for block in pack["leaf_project"] for line in block["lines"] if line.get("words")]
    for said, table in (("vysoký znak sloučený (t jako k), jak počítal první agent", MERGED), ("vysoký znak, jak stojí (k není t), jak říká krok 3 postupu", KEPT)):
        judged = []
        for sign, locus, words in lines:
            found = [(name, item, word) for name, item in items if len(body(item.text, table)) >= LONG for word in words if inside(body(item.text, table), alike(word, table))]
            own = ROW_SIGN.get(sign, sign)
            if own in where and found:
                angles = sorted({item.middle for _, item, _ in found})
                judged.append((locus, own, angles, [(name, item.text, word) for name, item, word in found]))
        fits = [(locus, own, min(virtual.apart(angle, place) for angle in angles for place in where[own])) for locus, own, angles, _ in judged]
        near = [locus for locus, _, far in fits if far <= REACH]
        rng = random.Random(SEED)
        dealt = []
        for _ in range(DEALS):
            given = [own for _, own, _, _ in judged]
            rng.shuffle(given)
            dealt.append(sum(1 for (_, _, angles, _), own in zip(judged, given) if min(virtual.apart(angle, place) for angle in angles for place in where[own]) <= REACH))
        turned = []
        for half in range(720):
            turned.append(sum(1 for _, own, angles, _ in judged if min(virtual.apart(angle, place + half / 2) for angle in angles for place in where[own]) <= REACH))
        print(f"   {said}")
        print(f"      řádků se znakem řady, které nesou aspoň jednu položku: {len(judged)}; do {REACH:.0f}°: {len(near)} ({' '.join(locus.split('.')[1] for locus in near)})")
        print(f"      znaky rozdané znovu mezi ty řádky: průměr {sum(dealt) / DEALS:.1f}, tolik nebo víc v {100 * sum(1 for value in dealt if value >= len(near)) / DEALS:.1f} %")
        print(f"      řada otočená vcelku proti prstencům (720 poloh): průměr {sum(turned) / 720:.1f}, nejvíc {max(turned)}, tolik nebo víc jako nakreslená v {sum(1 for value in turned if value >= len(near))} polohách ze 720")
        for (locus, own, far), (_, _, _, found) in zip(fits, judged):
            print(f"      {locus} [{own}] {far:5.1f}°  " + "; ".join(f"{word} nese {name[-1]}:{text}" for name, text, word in found))
    print()


def remotefox(pack: dict) -> None:
    print("## 2 obloučky na přepisu RemoteFox (první bloky listu); vedle čtení projektu")
    project = [line for block in pack["leaf_project"] for line in block["lines"] if line.get("words")]
    place = 0
    for block in pack["leaf_remotefox"]:
        for line in block["lines"]:
            words = [as_read(word) for word in line["as_written"]]
            counts = [telo.arcs(telo.glyphs(word)) for word in words]
            other = project[place]
            theirs = [telo.arcs(telo.glyphs(word)) for word in other["words"]]
            print(f"   {other['locus']} [{line['sign']}] {' '.join(words)}")
            print(f"      RemoteFox: {' '.join(map(str, counts))}   projekt: {' '.join(map(str, theirs))}{'' if counts == theirs else '   <- liší se'}")
            place += 1
    print()


def as_read(written: str) -> str:
    """
    A word of RemoteFox's reading as plain EVA: of two readings the first, brackets and bars off.
    """
    word = re.sub(r"\{([^/{}]*)/[^{}]*[})]", r"\1", written)
    return re.sub(r"[|(){},]", "", word)


def in_ring_order(wheel) -> None:
    print(f"## 3 řádky, které nesou tři položky jednoho prstence v pořadí prstence (mezi dvěma nejvýš {SKIP} slova prstence vynechaná)")
    rings = {name: [b_paprsky.undressed(telo.glyphs(item.text)) for item in wheel.standing(name) if not b_paprsky.is_mark(item.text)] for name in telo.RING_WORDS}
    paragraphs = corpus.paragraph_tokens()
    kinds = {
        "první řádky odstavců": [(f"{line[0].page}.{line[0].locus}", [token.written for token in line], [b_paprsky.undressed(telo.glyphs(token.written), place == 0) for place, token in enumerate(line)]) for line in (paragraph[0] for paragraph in paragraphs) if line],
        "ostatní řádky": [(f"{line[0].page}.{line[0].locus}", [token.written for token in line], [b_paprsky.undressed(telo.glyphs(token.written)) for token in line]) for paragraph in paragraphs for line in paragraph[1:] if line],
    }
    rng = random.Random(SEED)
    for reach in (0, 1):
        cache: dict = {}
        for said, lines in kinds.items():
            found = [(locus, written, run) for locus, written, bare in lines if (run := ordered_run(bare, rings, reach, cache))]
            dealt = 0.0
            for _ in range(SHUFFLES):
                dealt += sum(1 for _, _, bare in lines if ordered_run(rng.sample(bare, len(bare)), rings, reach, cache)) / SHUFFLES
            print(f"   svlečené slovo nejvýš o {reach} glyf vedle, {said}: {len(found)} z {len(lines)}; slova řádku v novém pořadí {dealt:.1f}")
            for locus, written, (name, start, places) in found[:30]:
                print(f"      {locus}: {' '.join(written[start : start + 3])} = {name[-1]}. prstenec, slova {', '.join(str(place + 1) for place in places)} ({' '.join(telo.text_of(rings[name][place]) for place in places)} svlečené)")
    print()


def ordered_run(bare: list[telo.Word], rings: dict[str, list[telo.Word]], reach: int, cache: dict) -> tuple[str, int, tuple[int, int, int]] | None:
    """
    Three words in a row that are three words of one ring in its order, the first found; nothing otherwise.
    """
    for name, ring in rings.items():
        found = [matching(word, name, ring, reach, cache) for word in bare]
        for start in range(len(bare) - 2):
            for one in found[start]:
                for two in found[start + 1]:
                    if not 0 < two - one <= SKIP + 1:
                        continue
                    for three in found[start + 2]:
                        if 0 < three - two <= SKIP + 1:
                            return name, start, (one, two, three)
    return None


def matching(word: telo.Word, name: str, ring: list[telo.Word], reach: int, cache: dict) -> list[int]:
    key = (word, name)
    if key not in cache:
        if len(word) < 2:
            cache[key] = []
        else:
            cache[key] = [place for place, item in enumerate(ring) if len(item) >= 2 and (item == word if reach == 0 else len(word) >= 3 and edit_distance(item, word) <= reach)]
    return cache[key]


def stations_for_marks(wheel) -> None:
    print("## 4 stanice třetího prstence od čáry, když čára stojí pod značkou prvního prstence")
    ring1 = wheel.standing("prstenec1")
    for mark in ("s", "sh", "y", "o", "d", "f", "x"):
        for item in ring1:
            if item.text != mark:
                continue
            turn = (item.middle - b_paprsky.BAR) % 360
            placed = b_paprsky.stations(wheel, turn)[:10]
            print(f"   značka {mark} prvního prstence na {item.middle:.1f}°, kotouč o {turn:.1f}°: " + " | ".join(f"{' '.join(group)} / {' '.join(above) or '·'}" for group, _, _, above in placed))
    print()


def small(wheel) -> None:
    print("## 5 drobnosti")
    lines = telo.raw_lines(joined=False)
    for wanted in ("shofol", "ofol", "pchchy", "dshdy", "kshdy", "shddy", "kedar", "pshesy", "shes"):
        found = [locus for locus, (_, _, _, words, _) in lines.items() if telo.glyphs(wanted) in words]
        print(f"   {wanted}: {len(found)}krát ({' '.join(found[:12])})")
    start = [b_paprsky.undressed(telo.glyphs(text)) for text in ("daiin", "otey", "ofchey")]
    paragraphs = corpus.paragraph_tokens()
    print(f"   odstavců {len(paragraphs)}")
    for count in (3, 2):
        found = []
        for paragraph in paragraphs:
            line = paragraph[0]
            words = [b_paprsky.undressed(telo.glyphs(token.written), place == 0) for place, token in enumerate(line)]
            if words[:count] == start[:count]:
                found.append(f"{line[0].page}.{line[0].locus}: {' '.join(token.written for token in line[:6])}")
        print(f"   první řádky odstavců, jejichž prvních {count} slov je svlečených jako začátek třetího prstence: {len(found)}")
        for text in found[:25]:
            print(f"      {text}")


if __name__ == "__main__":
    main()
