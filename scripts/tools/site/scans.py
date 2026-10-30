"""
Scans of the manuscript: which scan shows which page, the transliteration of the pages a scan shows, and where its
lines and labels stand on the scan.
"""

from __future__ import annotations

import re
import html
import json
from dataclasses import dataclass

from box.sources.labels import SCANS
from box.sources.labels import read as read_loci

from tools.site import config
from tools.site.paths import relative_href

SCAN_DIRECTORY = "data/scans"
TRANSLITERATION = "data/ZL3b-n.txt"
TRANSLITERATION_GUIDE = "RUKOPIS.md"
TRANSLITERATION_LOCUS = re.compile(r"<((f\w+)\.\d+),[^>]*>\s*(.*)")
WORD_BREAK = re.compile(r"(<[^>]*>|[.,\s]+)")
SCAN_HEIGHT = "130vh"
LINE_BOXES = "data/line_boxes"
LABEL_BOXES = "data/labels"
LINES_NOT_FOUND = (
    "U tohoto listu se řádky nepodařilo spolehlivě najít ({why}), proto je jejich přepis jen pod obrázkem."
)
LINES_NOT_SOUGHT = {
    "several pages on one scan": "Na snímku je několik stránek vedle sebe. Řádky písma se na takovém snímku hledají jen u stránek, kterým někdo ručně vymezil jejich část snímku; stránka {page} mezi nimi není (její text je otočený nebo psaný do výsečí kruhu), proto je její přepis jen pod obrázkem.",
    "circular or radial text": "Text je tu psaný do kruhů a paprsků; na takových stránkách se řádky písma nehledaly, proto je jejich přepis jen pod obrázkem.",
    "text in several columns": "Text tu stojí ve více sloupcích; na takových stránkách se řádky písma nehledaly, proto je jejich přepis jen pod obrázkem.",
}


class Scans:
    """
    The part of the site that knows the scans, the transliteration and the located lines and labels.
    """

    def relate_pages_to_scans(self) -> None:
        self.transliteration = read_transliteration()
        for page, lines in self.transliteration.items():
            scan = self.scan_of(page)
            if scan is not None:
                self.pages_on_scan.setdefault(scan, []).append(page)
            for line in lines:
                locus = TRANSLITERATION_LOCUS.match(line)
                self.locus_texts[locus.group(1)] = locus.group(3)

    def locate_loci_on_scans(self) -> None:
        """
        Where the text stands on the scans: the lines found and checked by scripts/line_boxes.py (only pages
        that passed its checks carry lines) and the labels located by eye for scripts/figures/label_images.py, whose
        number n is the n-th label of the page that has words, as on the label pages.
        """
        for file in sorted((config.ROOT / LINE_BOXES).glob("*.json")):
            found = json.loads(file.read_text(encoding="utf-8"))
            scan = f"{SCAN_DIRECTORY}/{found['scan']}"
            self.scan_sizes[scan] = (found["width"], found["height"])
            self.line_searches[scan] = found["pages"]
            for page in found["pages"]:
                for line in page.get("lines", []):
                    self.located_loci.setdefault(scan, []).append(LocatedLocus(line["locus"], line["polygons"]))

        pages = read_loci(config.ROOT / TRANSLITERATION)
        for file in sorted((config.ROOT / LABEL_BOXES).glob("*.json")):
            located = json.loads(file.read_text(encoding="utf-8"))
            labels = [line.locus for line in pages[file.stem].lines if line.kind.startswith("L") and line.words]
            for label in located["labels"]:
                scan = f"{SCAN_DIRECTORY}/{label.get('scan', located['scan'])}"
                corners = [[[x0, y0], [x1, y0], [x1, y1], [x0, y1]] for x0, y0, x1, y1 in label["boxes"]]
                self.located_loci.setdefault(scan, []).append(
                    LocatedLocus(labels[label["n"] - 1], corners, is_label=True)
                )

    def scan_of(self, folio: str) -> str | None:
        """
        The scan that shows a page of the manuscript; parts of foldouts are on the scan of the whole leaf.
        """
        for name in [*SCANS.get(folio, []), folio, folio.rstrip("0123456789")]:
            path = f"{SCAN_DIRECTORY}/{name}.jpg"
            if (config.ROOT / path).is_file():
                return path

        return None

    def render_shown_image(self, page_out: str, path: str, name: str) -> str:
        """
        The picture itself. A scan with located text carries a layer of the same size in pixels of the scan:
        one shape for every line and label, unseen until the reader points at it; the script of the site
        then shows the transliteration of that locus beside it and marks it in the transliteration below.
        """
        image = f'<img src="{relative_href(page_out, self.preview_of(path))}" data-full="{relative_href(page_out, path)}" alt="{name}">'
        located = self.located_loci.get(path, [])
        notes = "".join(f'<p class="note">{note}</p>' for note in self.describe_text_layer(path))
        if not located:
            return f'{notes}<p class="shown">{image}</p>'

        width, height = self.scan_size(path)
        shapes = "".join(render_located_locus(locus, self.locus_texts[locus.name]) for locus in located)
        return (
            f'{notes}<div class="located"><input type="checkbox" id="ui-all-loci">'
            f'<label for="ui-all-loci">ukázat všechny {name_located(located, "řádky", "popisky")}</label>'
            '<input type="checkbox" id="ui-full-size"><label for="ui-full-size">skutečná velikost skenu</label>'
            '<label for="ui-full-size" class="shrink">zmenšit sken</label>'
            f'<div class="scan" style="aspect-ratio: {width} / {height}; --full: {width}px; max-width: min(100%, calc({SCAN_HEIGHT} * {width / height:.4f}))">'
            f'{image}<svg viewBox="0 0 {width} {height}" preserveAspectRatio="none">{shapes}</svg>'
            '<div class="tip" hidden></div></div></div>'
        )

    def describe_text_layer(self, scan: str) -> list[str]:
        """
        What the reader can do on the picture of a scan, and why lines of text are not marked where they
        are not; nothing for pictures that show no page of the transliteration.
        """
        if scan not in self.pages_on_scan:
            return []

        located = self.located_loci.get(scan, [])
        notes = []
        if located:
            what = name_located(located, "řádek písma", "popisek", joined="nebo")
            notes.append(
                f"Po najetí myší na {what} v obrázku (na dotykové obrazovce po klepnutí) se u něj ukáže jeho přepis"
                " a tentýž řádek se zvýrazní v oddílu Přepis pod obrázkem; najetí na řádek přepisu naopak orámuje jeho místo v obrázku."
            )
        if any(not locus.is_label for locus in located):
            notes[0] += " Rámeček ukazuje řádek jako celek, ne hranice slov, a jeho konce jsou jen přibližné."
        if any(search.get("by_hand") and search["status"] == "ok" for search in self.line_searches.get(scan, [])):
            notes[
                0
            ] += " Na tomhle listu hledání řádků opravila ruka (co řádek není, který chybí); kontrolou délek a rozestupů proti přepisu pak prošlo."

        reasons = []
        for search in self.line_searches.get(scan, []):
            if search["status"] == "failed" and search["reason"].startswith("count"):
                reasons.append(
                    LINES_NOT_FOUND.format(
                        why=f"v obrázku jich vyšlo {search['found']}, přepis jich má {search['loci']}"
                    )
                )
            elif search["status"] == "failed":
                reasons.append(
                    LINES_NOT_FOUND.format(why="počet sedí, ale délky nebo rozestupy řádků neodpovídají přepisu")
                )
            elif search["reason"] in LINES_NOT_SOUGHT:
                reasons.append(LINES_NOT_SOUGHT[search["reason"]].format(page=search["page"]))

        return notes + list(dict.fromkeys(reasons))

    def scan_size(self, scan: str) -> tuple[int, int]:
        if scan not in self.scan_sizes:
            self.scan_sizes[scan] = self.image_size(scan)

        return self.scan_sizes[scan]

    def render_transliteration(self, page_out: str, scan: str) -> str:
        """
        The transliteration of the pages a scan shows, line by line as the file has it; every locus is an
        element of its own, named by the locus, so that it can be linked and marked from the picture.
        """
        pages = self.pages_on_scan.get(scan, [])
        if not pages:
            return ""

        located = {locus.name for locus in self.located_loci.get(scan, [])}
        blocks = "".join(
            f'<h3 id="{html.escape(page)}">{html.escape(page)}</h3>'
            f'<div class="loci">{"".join(render_locus_line(line, located) for line in self.transliteration[page])}</div>'
            for page in pages
        )
        source = (
            f'<a href="{self.href_of(page_out, TRANSLITERATION)}">{html.escape(TRANSLITERATION)}</a>'
        )
        guide = (
            f'<a href="{relative_href(page_out, self.targets[TRANSLITERATION_GUIDE], "prepis")}">jak se přepis čte</a>'
        )
        return (
            '<div class="about"><h2>Přepis</h2>'
            f'<p class="meta">Každý řádek písma zvlášť, před ním jeho označení; tečka je mezera mezi slovy. Zdroj: {source} · {guide}</p>'
            f"{blocks}</div>"
        )


def read_transliteration() -> dict[str, list[str]]:
    """
    The lines of the transliteration by page, without the comments of the file.
    """
    pages: dict[str, list[str]] = {}
    for line in (config.ROOT / TRANSLITERATION).read_text(encoding="utf-8").splitlines():
        locus = TRANSLITERATION_LOCUS.match(line)
        if locus:
            pages.setdefault(locus.group(2), []).append(line)
    return pages


def render_locus_line(line: str, located: set[str]) -> str:
    """
    A line of the transliteration as the file has it. Every word is an element of its own, named by the locus
    and the number of the word in the line (f4v.8.1), so that a word can be linked; a word is what stands
    between spaces, certain or not (a dot, a comma), and marks in angle brackets.
    """
    locus = TRANSLITERATION_LOCUS.match(line)
    name = html.escape(locus.group(1))
    placed = " placed" if name in located else ""
    pieces, number = [], 0
    for piece in WORD_BREAK.split(locus.group(3)):
        if piece and not WORD_BREAK.fullmatch(piece):
            number += 1
            pieces.append(f'<span class="word" id="{name}.{number}">{html.escape(piece)}</span>')
        else:
            pieces.append(html.escape(piece))

    head = html.escape(line[: locus.start(3)])
    return f'<div class="locus{placed}" id="{name}" data-locus="{name}">{head}{"".join(pieces)}</div>'


def render_located_locus(locus: LocatedLocus, text: str) -> str:
    polygons = "".join(f'<polygon points="{" ".join(f"{x},{y}" for x, y in polygon)}"/>' for polygon in locus.polygons)
    kind = "locus label" if locus.is_label else "locus"
    return f'<g class="{kind}" data-locus="{html.escape(locus.name)}" data-text="{html.escape(text)}">{polygons}</g>'


def name_located(located: list[LocatedLocus], line: str, label: str, joined: str = "a") -> str:
    kinds = [
        word
        for word, is_label in ((line, False), (label, True))
        if any(locus.is_label == is_label for locus in located)
    ]
    return f" {joined} ".join(kinds)


@dataclass
class LocatedLocus:
    name: str
    polygons: list[list[list[int]]]
    is_label: bool = False
