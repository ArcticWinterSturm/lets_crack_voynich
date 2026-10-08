"""
A page for every folio with labels: the picture, every label as a heading, and the places in the running
text where the same word stands, with the lines around them. (RemoteFox, 2 Oct 2026)

For the sections in SECTIONS, every page that has label loci gets ../docs/popisky/<page>.md:
- the scan with the labels circled and numbered (../images/popisky/<page>.jpg, drawn separately by eye; the
  plain scan is linked when it is missing),
- for every label: its words; for every word of three glyphs or more the lines of paragraph text that contain
  it (this page first, then the same sheet, then the rest), each with the line before and after; when the word
  is nowhere in the text, the text words one glyph away from it.
../docs/popisky/PREHLED.md lists the pages with the number of labels and how many of them occur in the text.
../docs/popisky/SLOVA.md lists every word used as a label: where, at what, and how often it stands in the text.
cteni_popisky/<page>.txt is the running text of every page with the label words marked in place, as
"[word](Popisek f99v.2, u kusu rostliny.)", for readers who go through the text page by page.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/label_pages.py
"""

from __future__ import annotations

import re
import json
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from dataclasses import field
from collections import Counter
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from collections import defaultdict
from burst_structure import edit_distance

SECTIONS = {"B": "lázně", "Z": "zodiak", "A": "astronomie", "C": "kosmologie", "P": "farmacie"}
NAMES = {"H": "herbář", "S": "recepty", "T": "text", **SECTIONS}
KINDS = {"Ln": "u postavy", "Lt": "u trubky, kádě nebo vody", "Lz": "u postavy v zodiaku", "Ls": "u hvězdy", "La": "v diagramu", "L0": "popisek", "Lc": "u nádoby", "Lf": "u kusu rostliny", "Lp": "u rostliny"}
SCANS = {
    "f67r1": ["f67r"], "f67r2": ["f67r"], "f67v1": ["f67v"], "f67v2": ["f67v"],
    "f68r1": ["f68r"], "f68r2": ["f68r"], "f68r3": ["f68r"], "f68v1": ["f68v"], "f68v2": ["f68v"], "f68v3": ["f68v"],
    "f69v": ["f70r"],
    "f70v1": ["c_70v_part"], "f70v2": ["c_70v_part"],
    "f71v": ["c_71v_and_72r"], "f72r1": ["c_71v_and_72r"], "f72r2": ["c_71v_and_72r"], "f72r3": ["c_71v_and_72r"],
    "f72v1": ["c_72v_part"], "f72v2": ["c_72v_part"], "f72v3": ["c_72v_part"],
    "fRos": ["c_85v_and_86r_foldout"],
    "f85r1": ["c_85r_part_part_of_85_86_foldout"],
    "f85r2": ["c_85r_part_86v_part_part_of_85_86_foldout"], "f86v4": ["c_85r_part_86v_part_part_of_85_86_foldout"],
    "f86v6": ["c_85r_part_86v_part_part_of_85_86_foldout"],
    "f86v5": ["c_86v_part_part_of_85_86_foldout"], "f86v3": ["c_86v_part_part_of_85_86_foldout"],
    "f88v": ["c_88v_and_89r"], "f89r1": ["c_88v_and_89r"], "f89r2": ["c_88v_and_89r"],
    "f89v1": ["c_89v_part_and_90r", "c_89v_part"], "f89v2": ["c_89v_part", "c_89v_part_and_90r"],
    "f90r1": ["c_89v_part_and_90r"], "f90r2": ["c_89v_part_and_90r"],
    "f100v": ["c_100v_and_101r"], "f101r": ["c_100v_and_101r"],
    "f101v": ["c_101v_part", "c_101v_part_and_102r"],
    "f102r1": ["c_101v_part_and_102r"], "f102r2": ["c_101v_part_and_102r"], "f102v1": ["c_102v_part"],
    "f102v2": ["c_102v_part_2"],
    "f90v1": ["c_90v_part"], "f90v2": ["f90r"],
    "f94v": ["c_94v_and_95r"], "f95r1": ["c_94v_and_95r"], "f95r2": ["c_94v_and_95r"],
    "f95v2": ["c_95v_part"],
}
SHOWN = 8
MINIMUM = 3
OUTPUT = Path("../docs/popisky")
PICTURES = Path("../images/popisky")

Word = tuple[str, ...]


@dataclass
class Line:
    locus: str
    kind: str
    words: list[Word]


@dataclass
class Page:
    name: str
    section: str
    hand: str
    sheet: str
    lines: list[Line] = field(default_factory=list)


def main() -> None:
    pages = read()
    places = defaultdict(list)
    for page in pages.values():
        text = [line for line in page.lines if line.kind.startswith("P")]
        for number, line in enumerate(text):
            for word in set(line.words):
                places[word].append((page, text, number))
    vocabulary = Counter(word for word, found in places.items() for _ in found)

    OUTPUT.mkdir(exist_ok=True)
    overview = ["# Popisky a kde se jejich slova vracejí v textu", "", "Generuje `scripts/label_pages.py`; ručně needitovat. U každé stránky s popisky: obrázek s očíslovanými popisky, každý popisek jako nadpis a pod ním řádky běžného textu, kde stojí totéž slovo, s řádkem před a po. Slovo je zapsané přepisem (viz `RUKOPIS.md`), takže „stejné slovo“ znamená stejnou řadu znaků.", "", "Všechna slova, která někde stojí jako popisek, jsou v `docs/popisky/SLOVA.md`. Co o popiscích víme, je ve `VLASTNOSTI.md`, oddíl „Popisky a obrázky“: popisek je většinou jedno vzácné slovo, asi 60 % jich jde najít někde v textu, a totéž slovo stojí u různých věcí. Stránka slouží k prohlížení; že se slovo popisku vrací v textu, samo neříká, že text o té věci mluví.", "", "| stránka | oddíl | ruka | popisků | z toho se slovem v textu |", "|---|---|---|---|---|"]
    for page in pages.values():
        labels = [line for line in page.lines if line.kind.startswith("L") and line.words]
        if page.section not in SECTIONS or not labels:
            continue
        found = sum(any(len(w) >= MINIMUM and vocabulary[w] for w in line.words) for line in labels)
        overview.append(f"| `docs/popisky/{page.name}.md` | {NAMES.get(page.section, page.section)} | {page.hand} | {len(labels)} | {found} |")
        (OUTPUT / f"{page.name}.md").write_text("\n".join(describe(page, labels, places, vocabulary)) + "\n")
    (OUTPUT / "PREHLED.md").write_text("\n".join(overview) + "\n")
    uses = collect(pages)
    words_page(uses, vocabulary)
    reading_files(pages, uses)
    print("\n".join(overview[6:]))


def collect(pages: dict[str, Page]) -> dict[Word, list[tuple[str, str, str]]]:
    uses = defaultdict(list)
    for page in pages.values():
        for line in page.lines:
            if line.kind.startswith("L"):
                for word in line.words:
                    if len(word) >= MINIMUM:
                        uses[word].append((line.locus, page.name, KINDS.get(line.kind, "popisek")))
    return uses


def words_page(uses: dict, vocabulary: Counter) -> None:
    out = ["# Všechna slova použitá jako popisek", "", "Generuje `scripts/label_pages.py`; ručně needitovat. Každé slovo o třech a více znacích, které někde v rukopisu stojí jako popisek u kresby: kolikrát, kde a u čeho, a na kolika řádcích běžného textu se vyskytuje. Seřazeno podle počtu popisků, pak podle výskytů v textu.", "", f"Celkem {len(uses)} různých slov v {sum(len(v) for v in uses.values())} popiscích; {sum(1 for w in uses if vocabulary[w])} z nich je i v běžném textu, {sum(1 for w, v in uses.items() if len(v) > 1)} stojí jako popisek víc než jednou.", "", "| slovo | popisků | kde (stránka: u čeho) | řádků textu |", "|---|---|---|---|"]
    for word, found in sorted(uses.items(), key=lambda item: (-len(item[1]), -vocabulary[item[0]], item[0])):
        where = ", ".join(f"`docs/popisky/{page}.md` ({locus}: {kind})" for locus, page, kind in found[:6])
        if len(found) > 6:
            where += f" a {len(found) - 6} dalších"
        out.append(f"| {''.join(word)} | {len(found)} | {where} | {vocabulary[word]} |")
    (OUTPUT / "SLOVA.md").write_text("\n".join(out) + "\n")


def reading_files(pages: dict[str, Page], uses: dict) -> None:
    folder = Path("cteni_popisky")
    folder.mkdir(exist_ok=True)
    index = []
    for page in pages.values():
        text = [line for line in page.lines if line.kind.startswith("P") and line.words]
        if not text:
            continue
        out = [f"# {page.name}: {NAMES.get(page.section, page.section)}, ruka {page.hand}, arch {page.sheet}", ""]
        marked = 0
        own = 0
        for line in text:
            shown = []
            for word in line.words:
                name = "".join(word)
                found = sorted(uses.get(word, []), key=lambda use: (use[1] != page.name, pages[use[1]].sheet != page.sheet, pages[use[1]].section != page.section))
                if found:
                    marked += 1
                    locus, _, kind = found[0]
                    more = f"; a {len(found) - 1} dalších" if len(found) > 1 else ""
                    own += found[0][1] == page.name
                    shown.append(f"[{name}](Popisek {locus}, {kind}{more}.)")
                else:
                    shown.append(name)
            out.append(f"{line.locus}: " + " ".join(shown))
        total = sum(len(line.words) for line in text)
        (folder / f"{page.name}.txt").write_text("\n".join(out) + "\n")
        index.append((own, page.name, marked, total, NAMES.get(page.section, page.section)))
    lines = ["page\tsection\twords\tlabel words\tof them labels of this page"] + [f"{name}\t{section}\t{total}\t{marked}\t{own}" for own, name, marked, total, section in sorted(index, reverse=True)]
    (folder / "PREHLED.tsv").write_text("\n".join(lines) + "\n")


def describe(page: Page, labels: list[Line], places: dict, vocabulary: Counter) -> list[str]:
    out = [f"# {page.name}: popisky ({NAMES.get(page.section, page.section)}, ruka {page.hand})", ""]
    found = scans(page.name)
    if (PICTURES / f"{page.name}.jpg").exists():
        out += [f"![{page.name}, popisky očíslované](../../images/popisky/{page.name}.jpg)", "", "Čísla v obrázku odpovídají číslům v nadpisech níže."]
    elif found:
        whole = "" if found[0] == page.name else " Sken je celý rozkládací list nebo dvoustrana; tahle stránka je jen jeho část."
        out += [f"![{page.name}](../../data/scans/{found[0]}.jpg)", "", "Popisky v obrázku zatím nejsou vyznačené." + whole]
    else:
        out += ["Sken stránky se nepodařilo přiřadit."]
    if found:
        out += ["", "Sken v plné velikosti: " + ", ".join(f"`data/scans/{name}.jpg`" for name in found) + "."]
    out += ["", "Přehled všech stránek s popisky: `docs/popisky/PREHLED.md`."]
    out.append("")
    for number, label in enumerate(labels, 1):
        text = " ".join("".join(w) for w in label.words)
        out += [f"## {number}. {text}", "", f"Popisek {label.locus}, {KINDS.get(label.kind, 'popisek')}.", ""]
        if (PICTURES / f"{page.name}_{number}.jpg").exists():
            out += [f"![{page.name}, popisek {number}: {text}](../../images/popisky/{page.name}_{number}.jpg)", ""]
        for word in label.words:
            if len(label.words) > 1:
                out += [f"### {''.join(word)}", ""]
            out += occurrences(word, page, places, vocabulary)
    return out


def occurrences(word: Word, page: Page, places: dict, vocabulary: Counter) -> list[str]:
    name = "".join(word)
    if len(word) < MINIMUM:
        return [f"Slovo `{name}` je kratší než {MINIMUM} znaky; v textu je všude, nehledám ho.", ""]
    found = places.get(word, [])
    if not found:
        near = sorted((w for w in vocabulary if abs(len(w) - len(word)) <= 1 and edit_distance(w, word) == 1), key=lambda w: -vocabulary[w])[:6]
        out = [f"V běžném textu slovo `{name}` není."]
        if near:
            out.append("Nejbližší slova textu (liší se jedním znakem): " + ", ".join(f"`{''.join(w)}` ({vocabulary[w]}×)" for w in near) + ".")
        return out + [""]
    order = sorted(found, key=lambda place: (place[0].name != page.name, place[0].sheet != page.sheet))
    here = sum(p.name == page.name for p, _, _ in found)
    sheet = sum(p.sheet == page.sheet and p.name != page.name for p, _, _ in found)
    sections = Counter(NAMES.get(p.section, p.section) for p, _, _ in found)
    out = [f"V běžném textu na {len(found)} {'řádku' if len(found) == 1 else 'řádcích'}: na této stránce {here}, jinde na témž archu {sheet}, jinde {len(found) - here - sheet} ({', '.join(f'{s} {n}' for s, n in sections.most_common())}).", ""]
    for place, text, number in order[:SHOWN]:
        where = "tato stránka" if place.name == page.name else f"{NAMES.get(place.section, place.section)}, ruka {place.hand}" + (", týž arch" if place.sheet == page.sheet else "")
        scan = "".join(f", sken `data/scans/{name}.jpg`" for name in scans(place.name)[:1])
        out.append(f"**{text[number].locus}** ({where}{scan})")
        out.append("")
        for line in text[max(0, number - 1) : number + 2]:
            shown = " ".join(f"**{''.join(w)}**" if w == word else "".join(w) for w in line.words)
            out.append(f"- {line.locus}: {shown}")
        out.append("")
    if len(found) > SHOWN:
        out += [f"Dalších {len(found) - SHOWN} řádků neukazuji.", ""]
    return out


def scans(page: str) -> list[str]:
    located = Path(f"labels/{page}.json")
    if located.exists():
        return [Path(json.loads(located.read_text())["scan"]).stem]
    return [name for name in SCANS.get(page, [page]) if Path(f"scans/{name}.jpg").exists()]


def read(source: Path = Path("ZL3b-n.txt")) -> dict[str, Page]:
    pages = {}
    page = None
    for raw in source.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VAR.findall(header.group(2)))
            page = Page(header.group(1), variables.get("I", "?"), variables.get("H", "?"), variables.get("Q", "?") + variables.get("B", "?"))
            pages[page.name] = page
            continue
        locus = LOCUS.match(raw)
        if not locus or page is None:
            continue
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(re.sub(r"<![^>]*>", "", locus.group(6))) if w and "?" not in w]
        page.lines.append(Line(f"{locus.group(1)}.{locus.group(2)}", locus.group(4) + locus.group(5), [w for w in words if w]))
    return pages


if __name__ == "__main__":
    main()
