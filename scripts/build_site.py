"""
Build the static, offline HTML presentation of the project.

Writes `index.html` into the project root and everything else into `site/`.
Run from the project root: `uv run python scripts/build_site.py [--jobs N] [--full]`.

A build is incremental. `site/.cache/build.pickle` keeps what is costly to compute again, each under a
key of everything its result depends on: the rendered markdown of a document (sha256 of the source plus a
fingerprint of what links resolve against: the list of files and their pages, FAKTA, the page of machines,
the SVGs, which pictures get previews, this script and label_pages.py), the anchors and links of every
generated page (sha256 of the page), and the sizes of pictures (size and mtime of the file). Every page is
still put together in memory on every build and written only when its text changed, so the menu, captions
and backlinks never go stale, and the check of links runs over all pages. Previews of pictures are made
again only when the picture is newer than the preview, as before. `--full` ignores the cache.
"""

from __future__ import annotations

import os
import re
import csv
import sys
import html
import json
import pickle
import fnmatch
import hashlib
import logging
import argparse
import posixpath
import unicodedata
import multiprocessing
from pathlib import Path
from typing import TypeVar
from datetime import datetime
from html.parser import HTMLParser
from collections.abc import Callable
from urllib.parse import quote
from urllib.parse import unquote
from dataclasses import field
from dataclasses import dataclass

from PIL import Image
from markdown_it import MarkdownIt
from markdown_it.token import Token
from label_pages import SCANS
from label_pages import read as read_loci

log = logging.getLogger("build_site")
Item = TypeVar("Item")
Result = TypeVar("Result")
WORKER_SITE: Site | None = None

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = "site"
SITE_NAME = "Voynich"
HOME_SOURCE = "KARTA.md"

CACHE_FILE = f"{SITE_DIR}/.cache/build.pickle"
DEFAULT_JOBS = 2

SKIPPED_DIRS = {
    ".claude",
    ".venv",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    ".git",
    SITE_DIR,
}
SKIPPED_FILES = {"index.html", "uv.lock", ".gitignore", "RELACE.md", "README.md", "data/naibbe/README.md"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
TEXT_SUFFIXES = {".py", ".txt", ".tsv", ".csv", ".log", ".xml", ".toml", ".json"}
TABLE_SUFFIXES = {".tsv": "\t", ".csv": ","}
MAX_VIEWABLE_BYTES = 200_000
BULK_DIR_FILE_COUNT = 60
THUMBNAIL_SIZE = (360, 360)
ARTICLE_IMAGE_SIZE = (1600, 2400)
ARTICLE_IMAGE_BYTES = 500_000
TOC_MAX_LEVEL = 3

LAST_SECTION = "Náměty na články"
SECTION_TITLES = {
    ".": "Čtení",
    "remotefox": "RemoteFox výzkum",
    "docs": "Podklady",
    "tools": "Nástroje",
    "scripts": "Scripty",
    "docs/pozorovani": "Pozorování",
    "docs/gramatika": "Gramatika",
    "docs/hypotezy_agenti": "Hypotézy agentů",
    "docs/reserse": "Rešerše",
    "docs/popisky": "Popisky",
    "docs/rodiny": "Rodiny pokusů",
    "docs/clanky": LAST_SECTION,
}
MANIFEST_SECTION = "Korpusy"
PINNED_DOCUMENTS = [
    "KARTA.md",
    "RUKOPIS.md",
    "DIVNE.md",
    "ZMENY.md",
    "remotefox/INDEX.md",
    "remotefox/remotefox_teorie.md",
    "remotefox/remotefox_analyza_kola.md",
    "remotefox/remotefox_analyza_kola_pokusy.md",
    "remotefox/remotefox_analyza_spojeni_dokumentu.md",
    "remotefox/remotefox_abeceda.md",
    "remotefox/remotefox_f66r_alt_prepis.md",
    "SYSTEM.md",
    "VLASTNOSTI.md",
    "docs/HYPOTEZY.md",
    "SIFRA.md",
    "PISARI.md",
    "TODO.md",
    "docs/EXPERIMENTY.md",
    "docs/FAKTA.md",
    "docs/log.md",
    "docs/rodiny/README.md",
    "docs/pozorovani/SOUHRN.md",
    "docs/pozorovani/poradi_slov.md",
    "docs/pozorovani/hranice_slov.md",
    "docs/reserse/LITERATURA.md",
    "docs/popisky/PREHLED.md",
    "docs/popisky/SLOVA.md",
    "docs/gramatika/SYNTEZA.md",
    "docs/gramatika/KATALOG.md",
    "docs/gramatika/PARALELY.md",
    "docs/gramatika/navod_pisare.md",
    "scripts/INDEX.md",
    "data/KORPUSY.md",
    "data/JAZYKY.md",
]
HOME_CARDS = [
    ("RUKOPIS.md", "Rukopis", "historie, znaky, přepis"),
    ("DIVNE.md", "Co je na rukopisu divné", "vypadá to jako jazyk, šifra i nesmysl, a není to nic z toho"),
    ("ZMENY.md", "Co je nového", "výsledky podle data, nejnovější nahoře"),
    ("VLASTNOSTI.md", "Vlastnosti", "co text dělá a nedělá"),
    ("docs/HYPOTEZY.md", "Hypotézy", "co to není, co to může být a proč"),
    ("SIFRA.md", "Vlastnosti šifry", "co by šifra musela umět: jednotka, stav, klíč, pořadí"),
    ("PISARI.md", "Písaři", "pět rukou a čím se liší"),
    ("remotefox/remotefox_teorie.md", "RemoteFoxova teorie", "krátce: co si myslí, co to podporuje a co ne"),
    ("remotefox/remotefox_analyza_kola.md", "Analýza kola", "kolo na f57v znak po znaku: naše čtení, řada značek, střed, list naproti a co je změřeno"),
    ("remotefox/remotefox_analyza_kola_pokusy.md", "Analýza kola: pokusy", "zápisy všech pokusů o kole, sloupcích značek a teorii kola"),
    ("remotefox/remotefox_analyza_spojeni_dokumentu.md", "Spojení kola a listu f66r", "jak k sobě kolo a list naproti patří: hra s písmenky, teorie a co z nich zbylo"),
    ("remotefox/remotefox_abeceda.md", "Abeceda", "co víme o každém znaku EVA: kde je na kole, kde chybí, kde přepis čte jinak"),
    ("remotefox/remotefox_f66r_alt_prepis.md", "f66r: přepis z papíru", "list f66r, jak ho RemoteFox přečetl sám, a čím se liší od přepisu ZL"),
    ("tools/reverse_index/index.html", "Slova po stránkách", "kde které slovo stojí: na stránce, v odstavci, v popisku, v kruhu, na okraji řádku"),
    ("tools/f57v_pohyb/index.html", "Kolo f57v v pohybu", "kolo nakreslené inkoustem, vnitřní prstence se otáčejí a index skládá řádek (obrázek, ne měření)"),
    ("SYSTEM.md", "Jak měříme", "korpusy, míry, tabulky a stroje: jedna cesta měření"),
    ("TODO.md", "Co dál", "otevřené otázky a plány"),
    ("docs/EXPERIMENTY.md", "Experimenty", "všechny pokusy a jak dopadly"),
    ("docs/FAKTA.md", "Tabulky měření", "čísla ke každému tvrzení"),
    ("docs/log.md", "Log", "vyprávění po nocích a záznamy měření"),
    ("docs/pozorovani/SOUHRN.md", "Pozorování", "čtení rukopisu po částech"),
]

MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])
TOGGLE = "[toggle]"
PATH_LIKE = re.compile(r"^[\w.~/-]+$")
# Documents name scripts by their old top-level path `scripts/X.py`; the refactor moves them into folders of
# scripts/ (the archive first), so such a path is found by the file name in the tree. These folders keep names
# of their own that repeat elsewhere (glyphs/lines.py, plants/segment.py, the examples of box/control) and are
# always named by their full path.
SCRIPTS_NOT_FOUND_BY_NAME = ("scripts/glyphs/", "scripts/plants/", "scripts/box/control/examples/")
FACTS_SOURCE = "docs/FAKTA.md"
MACHINES_SOURCE = "docs/hypotezy_agenti/mechanismus.md"
UNLINKED_SOURCES = (
    "docs/log.md",
    "docs/hypotezy_agenti/kralyk_naibbe_c.md",
    "docs/hypotezy_agenti/kralyk_pevny_odstup.md",
)
# Documents where A1, M11 or T5 are the codes of the project. Elsewhere (surveys, grammars by hand, proposals
# of the agents, manifests) the same shapes are numbers of their own and only "FAKTA D1" is linked.
CODED_SOURCES = (
    "KARTA.md",
    "DIVNE.md",
    "remotefox/remotefox_teorie.md",
    "remotefox/remotefox_analyza_kola.md",
    "remotefox/remotefox_analyza_kola_pokusy.md",
    "remotefox/remotefox_analyza_spojeni_dokumentu.md",
    "remotefox/remotefox_abeceda.md",
    "remotefox/remotefox_f66r_alt_prepis.md",
    "ZMENY.md",
    "VLASTNOSTI.md",
    "docs/HYPOTEZY.md",
    "SIFRA.md",
    "PISARI.md",
    "TODO.md",
    "docs/EXPERIMENTY.md",
    "RUKOPIS.md",
    "docs/FAKTA.md",
    "docs/hypotezy_agenti/mechanismus.md",
    "docs/hypotezy_agenti/kralyk.md",
    "docs/gramatika/SYNTEZA.md",
    "docs/clanky/NAMETY.md",
    "docs/pozorovani/dluzne_testy.md",
    "docs/pozorovani/periody_kol.md",
    "docs/pozorovani/f57v_nakres_kotoucu.md",
    "docs/pozorovani/f57v_kotouc.md",
    "docs/pozorovani/krouzky.md",
    "docs/pozorovani/znacky_nastaveni.md",
    "docs/pozorovani/cisla.md",
    "docs/pozorovani/rada_znacek.md",
    "docs/pozorovani/popisky_zodiak_astro.md",
    "docs/pozorovani/hranice_slov.md",
    "docs/pozorovani/poradi_slov.md",
    "docs/pozorovani/strom_slovnik.md",
    "docs/pozorovani/opravy.md",
    "docs/pozorovani/okraje_skenu.md",
)
CODE = re.compile(r"(?<![\w/.-])(M\d{1,2}b?|[A-PSTW]\d{1,3})(?![\w-])")
FOLIO = re.compile(r"(?<![\w/.-])(f\d{1,3}[rv]\d?)(?!\w)")
SCAN_DIRECTORY = "data/scans"
TRANSLITERATION = "data/ZL3b-n.txt"
TRANSLITERATION_GUIDE = "RUKOPIS.md"
TRANSLITERATION_LOCUS = re.compile(r"<((f\w+)\.\d+),[^>]*>\s*(.*)")
WORD_BREAK = re.compile(r"(<[^>]*>|[.,\s]+)")
SCAN_HEIGHT = "130vh"
LINE_BOXES = "data/line_boxes"
LABEL_BOXES = "data/labels"
LINES_NOT_FOUND = "U tohoto listu se řádky nepodařilo spolehlivě najít ({why}), proto je jejich přepis jen pod obrázkem."
LINES_NOT_SOUGHT = {
    "several pages on one scan": "Na snímku je několik stránek vedle sebe. Řádky písma se na takovém snímku hledají jen u stránek, kterým někdo ručně vymezil jejich část snímku; stránka {page} mezi nimi není (její text je otočený nebo psaný do výsečí kruhu), proto je její přepis jen pod obrázkem.",
    "circular or radial text": "Text je tu psaný do kruhů a paprsků; na takových stránkách se řádky písma nehledaly, proto je jejich přepis jen pod obrázkem.",
    "text in several columns": "Text tu stojí ve více sloupcích; na takových stránkách se řádky písma nehledaly, proto je jejich přepis jen pod obrázkem.",
}
FILE_FOLIO = re.compile(r"(f\d{1,3}[rv])(\d*)|fRos")
# Pictures put together from several scans whose file name does not say so; the pages come from the captions
# of the pictures in docs/pozorovani/cisla.md.
DERIVED_FROM = {
    "images/cisla/sloupec_kruh_srovnani.jpg": ["f49v", "f57v"],
    "images/cisla/sloupec_kruh_e_obloucek.jpg": ["f49v", "f57v", "f66r"],
}
OPEN_GROUP_SIZE = 24
EXPERIMENTS_SOURCE = "docs/EXPERIMENTY.md"
MAX_ANALYSES = 3
CAPTION_SLOT = re.compile("\x02(\\d+)\x03")
# Who writes which pictures: the pattern of the path (`*` runs across folders too, the first pattern that fits
# counts), what the picture is when no script of ours drew it, and the scripts. Only patterns whose writing
# code was found in the script are here; a picture that fits none has no origin written down in the project.
IMAGE_ORIGINS = [
    ("data/scans/hires/*", "sken stažený ve větším rozlišení", ["scripts/plants/hires.py"]),
    ("data/scans/gothic/*", "stažený sken jiného rukopisu (Lipsko, UB, Ms 758)", ["scripts/glyphs/gothic.py"]),
    (
        "data/scans/*",
        "stažený sken rukopisu",
        [
            "scripts/glyphs/fetch_all.py",
            "scripts/glyphs/fetch_scans.py",
            "scripts/glyphs/fetch_more.py",
            "scripts/plants/fetch.py",
        ],
    ),
    ("data/plants/herbal/*", "", ["scripts/plants/crops.py"]),
    ("data/plants/pharma/*", "", ["scripts/plants/crops.py"]),
    ("data/plants/overlay_*", "", ["scripts/plants/crops.py"]),
    ("data/plants/montage_*", "", ["scripts/plants/report.py"]),
    ("data/plants/rating/sheet_*", "", ["scripts/plants/rating_sheets.py"]),
    ("docs/system/system.svg", "", ["scripts/system_diagram.py"]),
    ("images/lamac/*", "", ["scripts/lamac_system_figures.py"]),
    ("images/popisky/*", "", ["scripts/label_images.py"]),
    ("images/popisky_opakovane/*", "", ["scripts/label_crops.py"]),
    ("images/cisla/f57v_pasy.jpg", "", ["scripts/ring_strips.py"]),
    ("images/cisla/f57v_prepis.svg", "", ["scripts/f57v_drawing.py"]),
    ("images/mechanismus/m7b_hranol.svg", "", ["scripts/machine_prism.py"]),
    ("images/mechanismus/m[1-7]_*", "", ["scripts/mechanism_figures.py"]),
    ("images/mechanismus/m[89]_*", "", ["scripts/mark_figures.py"]),
    ("images/mechanismus/m1[01]_*", "", ["scripts/mark_figures.py"]),
    ("images/stroje/dily_ukazka.svg", "", ["scripts/figure_parts.py"]),
    ("images/stroje/f57v_0*", "", ["scripts/f57v_device.py"]),
    ("images/stroje/mrizka_*", "", ["scripts/grille_figures.py"]),
    ("images/stroje/okraje_*", "", ["scripts/machines_edges.py"]),
    ("images/stroje/periody_*", "", ["scripts/wheel_periods.py"]),
    ("images/stroje/popisky_*", "", ["scripts/machines_labels.py"]),
    ("images/stroje/slova_*", "", ["scripts/machines_words.py"]),
    ("images/stroje/synteza_*", "", ["scripts/synthesis_figures.py"]),
    ("images/glyphs/audit_clean_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/audit_strict_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/audit_loose_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/cluster_k*", "", ["scripts/glyphs/analysis.py"]),
    ("images/glyphs/eva_*", "", ["scripts/glyphs/montage.py"]),
    ("images/glyphs/hands_*", "", ["scripts/glyphs/hand.py"]),
    ("images/glyphs/probe_*", "", ["scripts/glyphs/hidden_probe.py"]),
    ("images/glyphs/split_*", "", ["scripts/glyphs/hidden_run.py"]),
    ("images/glyphs/segview_m1.png", "", ["scripts/glyphs/segview.py"]),
]
FACT_ROW = re.compile(r"^\| ([A-P]\d{1,3})\b[^|]*\|([^|]*)\|")
MACHINE_CODE = re.compile(r"\b(M\d{1,2}b?|[FOPWGST]\d{1,2})\b")
MACHINE_RANGE = re.compile(r"\b([FOPWGSTM])(\d{1,2}) až \1(\d{1,2})\b")
SHEET_BEFORE = re.compile(r"(arch|archu|archy|archem|archů|sheet|složk[ay])\s*$")
FACTS_BEFORE = re.compile(r"FAKTA\s*$")
OWN_NUMBER_BEFORE = re.compile(r"(oddíl|oddílu|oddíly|Hypotéza|hypotéza|hypotézy)\s*„?$")
MACHINE_TALK = re.compile(r"stroj|Stroj|pomůck|\b(M\d|O\d|W\d|S[123])\b")
URL_SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
SIDE_NAVIGATION = re.compile(r"<nav>.*?</nav>", re.DOTALL)
MODULE_DOCSTRING = re.compile(
    r"\A(?:\s*#[^\n]*\n)*\s*[rR]?(\"\"\"|''')(.*?)\1", re.DOTALL
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--jobs",
        type=int,
        default=DEFAULT_JOBS,
        help=f"worker processes for previews, markdown and the check of links (default {DEFAULT_JOBS})",
    )
    parser.add_argument("--full", action="store_true", help="ignore the cache and render everything again")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    Image.MAX_IMAGE_PIXELS = None

    site = build(jobs=arguments.jobs, full=arguments.full)

    log.info("documents (md): %d, rendered again: %d", len(site.documents), site.documents_rendered)
    log.info("file pages: %d", len(site.viewable_files))
    log.info("files only listed: %d", len(site.listed_files) - len(site.viewable_files))
    log.info("pictures in the gallery: %d in %d folders", len(site.images), len(site.image_dirs()))
    log.info("previews created: %d", site.thumbnails_created)
    log.info(
        "pictures assigned to a scan: %d, with a page in the name but unassigned: %d",
        len(site.scans_behind),
        len(site.unassigned_images),
    )
    log.info("links in md to a missing target (shown as text): %d", len(site.missing_references))
    log.info("stale files removed from site/: %d", site.removed)
    log.info(
        "HTML pages: %d, files rewritten: %d, pages parsed again for the check of links: %d",
        sum(1 for out in site.written if out.endswith(".html")),
        site.rewritten,
        site.pages_parsed,
    )
    log.info("broken links and pictures: %d", len(site.broken))

    if site.broken:
        raise ValueError(f"{len(site.broken)} broken references in generated HTML")


def build(jobs: int = DEFAULT_JOBS, full: bool = False) -> Site:
    """
    Build the whole site and check its links.

    Args:
        jobs: Worker processes; 1 runs everything in this process.
        full: Ignore the cache of the previous build.

    Returns:
        The site with its counters and the list of broken references in `broken`.
    """
    cache = BuildCache() if full else BuildCache.load(ROOT / CACHE_FILE)
    site = Site(cache=cache, jobs=jobs)
    site.discover_sources()
    site.make_thumbnails()
    site.render_documents()
    site.write_document_pages()
    site.write_file_pages()
    site.write_files_overview()
    site.write_gallery()
    site.write_search_index()
    site.write_assets()
    site.removed = site.remove_stale_outputs()

    site.broken = find_broken_references(site.collect_references())
    for page, reference in site.broken:
        log.info("broken link: %s -> %s", page, reference)

    site.save_cache()
    return site


class Site:
    def __init__(self, cache: BuildCache | None = None, jobs: int = 1) -> None:
        self.cache = cache or BuildCache()
        self.next_cache = BuildCache()
        self.jobs = jobs
        self.rendering = RenderedDocument()
        self.thumbnails: dict[str, tuple[int, int]] = {}
        self.pages: dict[str, tuple[str, str]] = {}
        self.navigation_texts: dict[str, str] = {}
        self.documents_rendered = 0
        self.rewritten = 0
        self.pages_parsed = 0
        self.removed = 0
        self.broken: list[tuple[str, str]] = []
        self.documents: list[Document] = []
        self.images: list[str] = []
        self.listed_files: list[str] = []
        self.viewable_files: list[str] = []
        self.targets: dict[str, str] = {}
        self.dir_targets: dict[str, tuple[str, str]] = {}
        self.paths_by_name: dict[str, list[str]] = {}
        self.scripts_by_name: dict[str, list[str]] = {}
        self.missing_references: list[tuple[str, str]] = []
        self.scans_behind: dict[str, list[str]] = {}
        self.derived_images: dict[str, list[str]] = {}
        self.transliteration: dict[str, list[str]] = {}
        self.locus_texts: dict[str, str] = {}
        self.located_loci: dict[str, list[LocatedLocus]] = {}
        self.line_searches: dict[str, list[dict]] = {}
        self.scan_sizes: dict[str, tuple[int, int]] = {}
        self.pages_on_scan: dict[str, list[str]] = {}
        self.unassigned_images: list[str] = []
        self.image_uses: dict[str, list[ImageUse]] = {}
        self.scan_mentions: dict[str, list[ImageUse]] = {}
        self.experiments: list[tuple[Heading, str]] = []
        self.analyses: dict[str, list[Heading]] = {}
        self.home_pages: dict[str, Document] = {}
        self.shared_navigations: dict[str, str] = {}
        self.search_pages: list[dict[str, str]] = []
        self.search_sections: list[dict[str, str | int]] = []
        self.written: set[str] = set()
        self.thumbnails_created = 0

    def discover_sources(self) -> None:
        sources = find_project_files()
        files_per_dir: dict[str, int] = {}
        for path in sources:
            if suffix_of(path) not in IMAGE_SUFFIXES:
                files_per_dir[parent_of(path)] = (
                    files_per_dir.get(parent_of(path), 0) + 1
                )

        self.scripts_by_name = scripts_by_name(sources)
        for path in sources:
            suffix = suffix_of(path)
            self.paths_by_name.setdefault(posixpath.basename(path), []).append(path)
            self.targets[path] = path

            if suffix == ".md":
                self.documents.append(
                    Document(source=path, out=document_out_path(path))
                )
                self.targets[path] = document_out_path(path)
                continue

            if suffix in IMAGE_SUFFIXES:
                self.images.append(path)
                self.targets[path] = image_out_path(path)
                continue

            self.listed_files.append(path)
            is_bulk = (
                path.startswith("data/")
                and files_per_dir[parent_of(path)] > BULK_DIR_FILE_COUNT
            )
            is_small = (ROOT / path).stat().st_size <= MAX_VIEWABLE_BYTES
            if suffix in TEXT_SUFFIXES and is_small and not is_bulk:
                self.viewable_files.append(path)
                self.targets[path] = f"{SITE_DIR}/f/{path}.html"

        self.documents.sort(key=document_sort_key)
        for directory in self.image_dirs():
            self.dir_targets[directory] = (gallery_out_path(directory), "")
        for directory in self.file_dirs():
            self.dir_targets[directory] = (
                f"{SITE_DIR}/soubory.html",
                dir_anchor(directory),
            )

        self.relate_images_to_scans()
        self.relate_pages_to_scans()
        self.locate_loci_on_scans()

    def image_dirs(self) -> list[str]:
        return sorted({parent_of(path) for path in self.images}, key=natural_key)

    def file_dirs(self) -> list[str]:
        return sorted({parent_of(path) for path in self.listed_files}, key=natural_key)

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
        that passed its checks carry lines) and the labels located by eye for scripts/label_images.py, whose
        number n is the n-th label of the page that has words, as on the label pages.
        """
        for file in sorted((ROOT / LINE_BOXES).glob("*.json")):
            found = json.loads(file.read_text(encoding="utf-8"))
            scan = f"{SCAN_DIRECTORY}/{found['scan']}"
            self.scan_sizes[scan] = (found["width"], found["height"])
            self.line_searches[scan] = found["pages"]
            for page in found["pages"]:
                for line in page.get("lines", []):
                    self.located_loci.setdefault(scan, []).append(LocatedLocus(line["locus"], line["polygons"]))

        pages = read_loci(ROOT / TRANSLITERATION)
        for file in sorted((ROOT / LABEL_BOXES).glob("*.json")):
            located = json.loads(file.read_text(encoding="utf-8"))
            labels = [line.locus for line in pages[file.stem].lines if line.kind.startswith("L") and line.words]
            for label in located["labels"]:
                scan = f"{SCAN_DIRECTORY}/{label.get('scan', located['scan'])}"
                corners = [[[x0, y0], [x1, y0], [x1, y1], [x0, y1]] for x0, y0, x1, y1 in label["boxes"]]
                self.located_loci.setdefault(scan, []).append(LocatedLocus(labels[label["n"] - 1], corners, is_label=True))

    def relate_images_to_scans(self) -> None:
        for path in self.images:
            scans = self.find_scans_behind(path)
            if not scans:
                continue

            self.scans_behind[path] = scans
            for scan in scans:
                self.derived_images.setdefault(scan, []).append(path)

    def find_scans_behind(self, path: str) -> list[str]:
        """
        The scans a picture was cut from or drawn after, told by the pages in its file name
        (f57v_rada.jpg, f102v2.31.jpg, f49v_e_proti_f57v.jpg) or by `DERIVED_FROM`.

        Copies of scans in the folders under the scans belong to the scan of the same name and to nothing
        else, because those folders also hold other manuscripts. A page followed by more digits (f76r17) is
        a page and a line; it is taken only when reading the first digit as a part of a foldout gives the
        same scan.
        """
        if parent_of(path) == SCAN_DIRECTORY:
            return []

        if path.startswith(SCAN_DIRECTORY + "/"):
            same_name = f"{SCAN_DIRECTORY}/{posixpath.basename(path)}"
            return [same_name] if same_name in self.targets else []

        stem = posixpath.splitext(posixpath.basename(path))[0]
        scans: list[str] = []
        for token in DERIVED_FROM.get(path) or re.split(r"[_.]", stem):
            page = FILE_FOLIO.fullmatch(token)
            if page is None:
                continue

            leaf, digits = page.group(1), page.group(2)
            readings = {self.scan_of(token)}
            if digits and len(digits) > 1:
                readings = {self.scan_of(leaf + digits[0]), self.scan_of(leaf)}

            scan = readings.pop()
            if readings or scan is None:
                self.unassigned_images.append(path)
            elif scan not in scans:
                scans.append(scan)

        return scans

    def scan_of(self, folio: str) -> str | None:
        """
        The scan that shows a page of the manuscript; parts of foldouts are on the scan of the whole leaf.
        """
        for name in [*SCANS.get(folio, []), folio, folio.rstrip("0123456789")]:
            path = f"{SCAN_DIRECTORY}/{name}.jpg"
            if (ROOT / path).is_file():
                return path

        return None

    def make_thumbnails(self) -> None:
        """
        Make every preview the pages will ask for before any page is put together, in the workers: a small
        one of every picture for the gallery and a larger one of every heavy picture for the pages that show
        it. A preview newer than its picture is kept.
        """
        wanted = []
        for path in self.images:
            if suffix_of(path) == ".svg":
                continue

            wanted.append((path, THUMBNAIL_SIZE, f"{SITE_DIR}/t/{path}.jpg"))
            if (ROOT / path).stat().st_size > ARTICLE_IMAGE_BYTES:
                wanted.append((path, ARTICLE_IMAGE_SIZE, f"{SITE_DIR}/p/{path}.jpg"))

        stale = []
        for path, size, out in wanted:
            self.written.add(out)
            preview = ROOT / out
            if preview.exists() and preview.stat().st_mtime >= (ROOT / path).stat().st_mtime:
                self.thumbnails[out] = self.image_size(out)
            else:
                stale.append((path, size, out))

        for (_, _, out), dimensions in zip(stale, map_in_workers(self, create_thumbnail, stale)):
            self.thumbnails[out] = dimensions
        self.thumbnails_created = len(stale)

    def render_documents(self) -> None:
        """
        Render the markdown of every document whose text or whose surroundings (`render_fingerprint`)
        changed since the last build, in the workers; take the others from the cache. The captions under
        pictures name things found only after all documents are read, so they are filled in afterwards for
        every document.
        """
        self.index_codes()
        fingerprint = self.render_fingerprint()
        keys = [(sha256_of((ROOT / document.source).read_bytes()), fingerprint) for document in self.documents]
        stale = [
            position
            for position, document in enumerate(self.documents)
            if self.cache.documents.get(document.source, (None, None))[0] != keys[position]
        ]
        rendered = dict(zip(stale, map_in_workers(self, render_in_worker, stale)))
        self.documents_rendered = len(stale)

        for position, document in enumerate(self.documents):
            record = rendered[position] if position in rendered else self.cache.documents[document.source][1]
            self.next_cache.documents[document.source] = (keys[position], record)
            self.take_rendered(document, record)

        self.index_experiments()
        self.find_home_pages()
        for document in self.documents:
            document.body = CAPTION_SLOT.sub(
                lambda slot, document=document: self.render_caption(document, *document.captions[int(slot.group(1))]),
                document.body,
            )

    def render_fingerprint(self) -> str:
        """
        Everything besides its own text that the markdown of a document is rendered against: where every
        file and folder of the project leads (links, bare file names, scans of pages), the rows of FAKTA and
        the page of machines (codes), the SVGs that go inline and which pictures are shown as previews.
        """
        svgs = [(path, *file_signature(path)) for path in self.images if suffix_of(path) == ".svg"]
        previewed = [
            path
            for path in self.images
            if suffix_of(path) != ".svg" and (ROOT / path).stat().st_size > ARTICLE_IMAGE_BYTES
        ]
        sources = [
            (ROOT / source).read_bytes() for source in (FACTS_SOURCE, MACHINES_SOURCE) if (ROOT / source).is_file()
        ]
        state = (sorted(self.targets.items()), sorted(self.dir_targets.items()), svgs, previewed, sources)
        return sha256_of(repr(state).encode())

    def take_rendered(self, document: Document, record: RenderedDocument) -> None:
        document.title = record.title
        document.body = record.body
        document.headings = record.headings
        document.sections = record.sections
        document.captions = record.captions
        for note in record.image_notes:
            uses = self.scan_mentions if note.mentioned else self.image_uses
            uses.setdefault(note.image, []).append(
                ImageUse(
                    document=document,
                    anchor=note.anchor,
                    heading=note.heading,
                    caption=note.caption,
                    embedded=note.embedded,
                )
            )
        self.missing_references += record.missing_references

    def index_codes(self) -> None:
        """
        Where every code of the project points: rows of the tables of measurements (A1, D18, P43) and the
        machines and tests of the page of mechanisms (M11, O2, S1, T5), each with a title for the tooltip.
        """
        outs = {document.source: document.out for document in self.documents}
        self.facts: dict[str, tuple[str, str, str]] = {}
        self.machines: dict[str, tuple[str, str, str]] = {}
        if FACTS_SOURCE in outs:
            for line in (ROOT / FACTS_SOURCE).read_text(encoding="utf-8").splitlines():
                row = FACT_ROW.match(line)
                if row:
                    claim = re.sub(r"[*`]", "", row.group(2)).strip()
                    self.facts[row.group(1)] = (outs[FACTS_SOURCE], row.group(1), claim)

        if MACHINES_SOURCE not in outs:
            return

        rank: dict[str, int] = {}
        used: set[str] = set()
        tokens = MARKDOWN.parse((ROOT / MACHINES_SOURCE).read_text(encoding="utf-8"))
        for position, token in enumerate(tokens):
            if token.type != "heading_open":
                continue

            title = plain_text(tokens[position + 1])
            anchor = unique_slug(title, used)
            codes = set(MACHINE_CODE.findall(title))
            for letter, first, last in MACHINE_RANGE.findall(title):
                codes |= {f"{letter}{n}" for n in range(int(first), int(last) + 1)}
            starts_with_code = bool(MACHINE_CODE.match(title))
            priority = 3 if starts_with_code else 2 if title.startswith(("Stroje", "Test")) else 1
            for code in codes:
                if priority > rank.get(code, 0):
                    rank[code] = priority
                    self.machines[code] = (outs[MACHINES_SOURCE], anchor, title)

    def code_target(self, document: Document, code: str, before: str, context: str) -> tuple[str, str, str] | None:
        """
        A code that is both a machine and a row of the tables (P1 to P10, F1 to F3, G1 to G4) is a machine on
        the page of mechanisms and wherever the sentence talks about machines, a row elsewhere.
        """
        if SHEET_BEFORE.search(before):
            return None

        fact, machine = self.facts.get(code), self.machines.get(code)
        if FACTS_BEFORE.search(before):
            return fact

        if document.source not in CODED_SOURCES or document.source in UNLINKED_SOURCES or OWN_NUMBER_BEFORE.search(before):
            return None

        if document.source.endswith("kralyk.md") and code.startswith("S"):
            return None

        if fact and machine:
            return machine if document.source == MACHINES_SOURCE or MACHINE_TALK.search(context) else fact

        return fact or machine

    def link_codes(self, document: Document, inline: Token) -> None:
        context = plain_text(inline)
        children, inside_link = [], False
        for child in inline.children or []:
            if child.type in ("link_open", "link_close"):
                inside_link = child.type == "link_open"

            if child.type != "text" or inside_link:
                children.append(child)
                continue

            found_all = sorted([*CODE.finditer(child.content), *FOLIO.finditer(child.content)], key=lambda m: m.start())
            pieces, last = [], 0
            for found in found_all:
                if found.start() < last:
                    continue

                name = found.group(1)
                if found.re is FOLIO:
                    scan = self.scan_of(name)
                    if scan is None:
                        continue

                    link = f'<a class="folio" href="{relative_href(document.out, self.targets[scan])}" target="_blank" title="sken {posixpath.basename(scan)}">{name}</a>'
                    self.note_image(scan, document, mentioned=True)
                else:
                    target = self.code_target(document, name, child.content[: found.start()], context)
                    if target is None:
                        continue

                    out, anchor, title = target
                    link = f'<a class="ref" href="{relative_href(document.out, out, anchor)}" title="{html.escape(title, quote=True)}">{name}</a>'

                pieces.append(html.escape(child.content[last : found.start()]))
                pieces.append(link)
                last = found.end()

            if not pieces:
                children.append(child)
                continue

            pieces.append(html.escape(child.content[last:]))
            linked = Token("html_inline", "", 0)
            linked.content = "".join(pieces)
            children.append(linked)
        inline.children = children

    def render_document(self, document: Document) -> RenderedDocument:
        """
        Render the markdown of a fresh document. Nothing of the site changes: what the document tells about
        the others (the pictures it uses, links to nowhere, captions to fill in) comes back in the record.
        """
        self.rendering = RenderedDocument()
        text = (ROOT / document.source).read_text(encoding="utf-8")
        tokens = MARKDOWN.parse(text)
        used_slugs: set[str] = set()
        stem = posixpath.basename(document.source).removesuffix(".md")
        preamble = SearchSection(heading="", anchor="")
        sections = [preamble]
        heading_inline: Token | None = None
        first_cells: set[int] = set()
        inside_table = False

        for position, token in enumerate(tokens):
            if token.type == "heading_open":
                heading_inline = tokens[position + 1]
                heading = Heading(
                    level=int(token.tag[1]),
                    text=plain_text(heading_inline),
                    anchor=unique_slug(plain_text(heading_inline), used_slugs),
                )
                token.attrSet("id", heading.anchor)
                document.headings.append(heading)
                sections.append(
                    SearchSection(heading=heading.text, anchor=heading.anchor)
                )
                append_permalink(heading_inline, heading.anchor)

            elif token.type == "tr_open" and document.source == FACTS_SOURCE:
                cell = tokens[position + 2] if position + 2 < len(tokens) else None
                row = re.match(r"([A-P]\d{1,3})\b", cell.content) if cell is not None and cell.type == "inline" else None
                if row and row.group(1) in self.facts:
                    token.attrSet("id", row.group(1))
                    first_cells.add(id(cell))

            elif token.type in ("table_open", "table_close"):
                inside_table = token.type == "table_open"

            elif token.type == "inline":
                if token is not heading_inline:
                    sections[-1].texts.append(plain_text(token))
                self.rewrite_references(document, token, captioned=not inside_table)
                if token is not heading_inline and id(token) not in first_cells:
                    self.link_codes(document, token)

            elif token.type in ("fence", "code_block"):
                sections[-1].texts.append(token.content)

        first = document.headings[0] if document.headings else None
        document.title = first.text if first and first.level == 1 else stem
        preamble.heading = f"{document.source} — {document.title}"
        document.sections = sections
        document.body = wrap_tables(
            MARKDOWN.renderer.render(folded(tokens), MARKDOWN.options, {})
        ).replace("<blockquote>\n<p>!! ", '<blockquote class="alert">\n<p>').replace("<blockquote>\n<p>++ ", '<blockquote class="confirmed">\n<p>').replace("<blockquote>\n<p>?? ", '<blockquote class="hypothesis">\n<p>')

        record = self.rendering
        record.title = document.title
        record.body = document.body
        record.headings = document.headings
        record.sections = document.sections
        return record

    def note_image(
        self,
        image: str,
        document: Document,
        caption: str = "",
        embedded: bool = False,
        mentioned: bool = False,
    ) -> None:
        """
        Note that the document uses a picture (`mentioned`: names the page of its scan) under the heading
        being rendered.
        """
        section = document.headings[-1] if document.headings else Heading(level=1, text="", anchor="")
        self.rendering.image_notes.append(
            ImageNote(
                image=image,
                anchor=section.anchor,
                heading=section.text,
                caption=caption,
                embedded=embedded,
                mentioned=mentioned,
            )
        )

    def rewrite_references(self, document: Document, inline: Token, captioned: bool) -> None:
        children, inside_link = [], False
        for position, child in enumerate(inline.children or []):
            if child.type == "link_open":
                inside_link = True
                image = self.rewrite_link(document, child)
                if image is not None:
                    self.note_image(image, document, link_text(inline.children, position))
            elif child.type == "link_close":
                inside_link = False
            elif child.type == "image":
                caption = plain_text(child)
                image = self.rewrite_image(document, child, caption)
                if image is not None and not inside_link:
                    children.extend(self.frame_image(document, child, image, caption, captioned))
                    continue
            elif child.type == "code_inline" and not inside_link:
                self.link_code_path(document, child)

            children.append(child)
        inline.children = children

    def frame_image(
        self, document: Document, shown: Token, image: str, caption: str, captioned: bool
    ) -> list[Token]:
        """
        A picture in the text leads to its page in the gallery and has a line under it that says what it is
        and where it comes from. The line is filled in after all documents are read, because it names the
        analysis and the overview of the folder. A diagram with links of its own is not wrapped in a link.
        """
        framed = [shown]
        if shown.type == "image":
            href = relative_href(document.out, self.targets[image])
            framed = [html_token(f'<a href="{href}">'), shown, html_token("</a>")]

        if captioned:
            framed.append(html_token(f"\x02{len(self.rendering.captions)}\x03"))
            self.rendering.captions.append((image, caption))

        return framed

    def rewrite_link(self, document: Document, link: Token) -> str | None:
        """
        Point a link of the text at the generated page.

        Returns:
            Project path of the picture when the link leads to one.
        """
        reference = str(link.attrGet("href") or "")
        if URL_SCHEME.match(reference) or reference.startswith("#"):
            return None

        path, _, fragment = reference.partition("#")
        found = self.find_referenced_path(document, unquote(path))
        if found is None:
            self.rendering.missing_references.append((document.source, reference))
            link.attrs.pop("href")
            link.attrSet("class", "missing")
            link.attrSet("title", "Cíl odkazu v projektu neexistuje")
            return None

        target_out, target_fragment = self.target_of(found)
        link.attrSet(
            "href", relative_href(document.out, target_out, fragment or target_fragment)
        )
        return found if is_image(found) else None

    def rewrite_image(self, document: Document, image: Token, caption: str) -> str | None:
        """
        Point an embedded picture at its file or preview and note that the document uses it.

        Returns:
            Project path of the picture; None for a picture from elsewhere and a missing one.
        """
        reference = str(image.attrGet("src") or "")
        if URL_SCHEME.match(reference):
            return None

        source = self.find_referenced_path(document, unquote(reference))
        if source is None or not is_image(source):
            self.rendering.missing_references.append((document.source, reference))
            image.type = "text"
            image.content = f"[obrázek chybí: {reference}]"
            return None

        self.note_image(source, document, caption, embedded=True)
        if suffix_of(source) == ".svg" and "<a " in (ROOT / source).read_text(encoding="utf-8"):
            image.type = "html_inline"
            image.content = self.inline_diagram(document, source)
            return source

        image.attrSet("src", relative_href(document.out, self.preview_of(source)))
        image.attrSet("loading", "lazy")
        return source

    def preview_of(self, path: str) -> str:
        """
        What a page shows in place of a picture: a smaller copy of a heavy one, otherwise the picture itself.
        """
        if suffix_of(path) == ".svg" or (ROOT / path).stat().st_size <= ARTICLE_IMAGE_BYTES:
            return path

        return self.make_thumbnail(path, ARTICLE_IMAGE_SIZE, "p")[0]

    def inline_diagram(self, document: Document, source: str) -> str:
        """
        An SVG with links goes into the page itself (links inside an <img> do not work); its links are
        paths from the project root and are rewritten and checked like the links of the text.
        """

        def rewritten(found: re.Match) -> str:
            path, _, fragment = found.group(1).partition("#")
            linked = self.find_referenced_path(document, unquote(path))
            if linked is None:
                self.rendering.missing_references.append((source, found.group(1)))
                return 'class="missing"'

            if is_image(linked):
                self.note_image(linked, document)

            target = self.target_of(linked)
            return f'href="{relative_href(document.out, target[0], fragment or target[1])}"'

        return re.sub(r'href="(?!#)([^"]+)"', rewritten, (ROOT / source).read_text(encoding="utf-8"))

    def link_code_path(self, document: Document, code: Token) -> None:
        content = code.content
        if not PATH_LIKE.match(content) or not ("." in content or "/" in content):
            return

        found = self.find_referenced_path(document, content)
        if found is None:
            return

        if is_image(found):
            self.note_image(found, document)

        href = relative_href(document.out, *self.target_of(found))
        code.type = "html_inline"
        code.content = (
            f'<a class="path" href="{href}"><code>{html.escape(content)}</code></a>'
        )

    def find_referenced_path(self, document: Document, reference: str) -> str | None:
        """
        Find the file or folder of the project a path written in a document points to.

        Tries the path from the project root, then relative to the document, then
        as a unique path suffix (documents usually name scripts by bare filename).
        """
        cleaned = reference.rstrip("/")
        if not cleaned:
            return None

        candidates = [
            posixpath.normpath(cleaned),
            posixpath.normpath(posixpath.join(parent_of(document.source), cleaned)),
        ]
        for candidate in candidates:
            if candidate in self.targets or candidate in self.dir_targets:
                return candidate

        for candidate in candidates:
            moved = self.find_moved_script(candidate)
            if moved is not None:
                return moved

        same_name = self.paths_by_name.get(posixpath.basename(cleaned), [])
        suffix = re.sub(r"^(\.\./)+", "", cleaned)
        matching = [
            path
            for path in same_name
            if path == suffix or path.endswith("/" + suffix)
        ]
        if len(matching) == 1:
            return matching[0]

        return None

    def find_moved_script(self, path: str) -> str | None:
        """
        The file a top-level script path `scripts/X` written in a document or in IMAGE_ORIGINS stands at now
        that X moved into a folder of scripts/ (the archive). None when nothing moved or the name is not unique.
        """
        if not path.startswith("scripts/") or path.count("/") != 1:
            return None

        found = self.scripts_by_name.get(posixpath.basename(path), [])
        return found[0] if len(found) == 1 else None

    def script_page(self, script: str) -> str:
        """Output path of the page of a script named in IMAGE_ORIGINS, wherever in scripts/ it stands now."""
        if script in self.targets:
            return self.targets[script]

        return self.targets[self.find_moved_script(script)]

    def target_of(self, path: str) -> tuple[str, str]:
        """
        Returns:
            Output path from the project root of the page generated for a file or folder, and a fragment.
        """
        if path in self.targets:
            return self.targets[path], ""

        return self.dir_targets[path]

    def index_experiments(self) -> None:
        for document in self.documents:
            if document.source != EXPERIMENTS_SOURCE:
                continue

            for heading, section in zip(document.headings, document.sections[1:]):
                if heading.level == 3:
                    self.experiments.append((heading, " ".join(section.texts)))

    def find_home_pages(self) -> None:
        """
        A document that shows most pictures of a folder in its text is the overview of that folder. Where
        a folder has a document for every page of the manuscript (the labels), the same holds for the
        pictures of the folder cut from one scan.
        """
        shown: dict[tuple[str, str], set[str]] = {}
        by_source = {document.source: document for document in self.documents}
        for image, uses in self.image_uses.items():
            for use in uses:
                if use.embedded:
                    for group in self.groups_of(image):
                        shown.setdefault((group, use.document.source), set()).add(image)

        sizes: dict[str, int] = {}
        for image in self.images:
            for group in self.groups_of(image):
                sizes[group] = sizes.get(group, 0) + 1

        most: dict[str, int] = {}
        for (group, source), images in shown.items():
            if sizes[group] > 1 and 2 * len(images) > max(sizes[group], 2 * most.get(group, 0)):
                most[group] = len(images)
                self.home_pages[group] = by_source[source]

    def groups_of(self, image: str) -> list[str]:
        """
        Returns:
            The folder of the picture and, for a picture made from scans, the folder with those scans.
        """
        folder = parent_of(image)
        scans = self.scans_behind.get(image)
        return [folder, f"{folder} {' '.join(scans)}"] if scans else [folder]

    def find_home_page(self, image: str) -> tuple[str, Document] | None:
        labels = ["přehled složky", "stránka o listu"]
        for label, group in zip(labels, self.groups_of(image)):
            if group in self.home_pages:
                return label, self.home_pages[group]

        return None

    def render_caption(self, document: Document, image: str, caption: str) -> str:
        parts = [html.escape(caption)] if caption else []
        parts.append(f'<a href="{relative_href(document.out, self.targets[image])}">obrázek v galerii</a>')
        parts += self.render_origin(document.out, image)
        for scan in self.scans_behind.get(image, []):
            name = posixpath.basename(scan).removesuffix(".jpg")
            parts.append(f'sken <a href="{relative_href(document.out, self.targets[scan])}">{name}</a>')

        return f'<span class="caption">{" · ".join(parts)}</span>'

    def render_origin(self, page_out: str, image: str) -> list[str]:
        """
        What is known about where a picture comes from, each as a short phrase with links: the scripts that
        write it, the experiments it belongs to and the overview of its folder. Empty when nothing is known.
        """
        note, scripts = origin_of(image)
        parts = []
        if scripts:
            links = ", ".join(
                f'<a href="{relative_href(page_out, self.script_page(script))}"><code>{posixpath.basename(script)}</code></a>'
                for script in scripts
            )
            verb = "skriptem" if len(scripts) == 1 else "skripty"
            parts.append(f"{note}, {verb} {links}" if note else f"vznikl {verb} {links}")
        elif note:
            parts.append(note)

        analyses = self.find_analyses(image)
        if analyses:
            links = ", ".join(
                f'<a href="{relative_href(page_out, self.targets[EXPERIMENTS_SOURCE], heading.anchor)}">'
                f"{html.escape(heading.text)}</a>"
                for heading in analyses
            )
            parts.append(f"analýza: {links}")

        home = self.find_home_page(image)
        if home is not None and home[1].out != page_out:
            parts.append(
                f'{home[0]}: <a href="{relative_href(page_out, home[1].out)}">{html.escape(home[1].title)}</a>'
            )

        return parts

    def find_analyses(self, image: str) -> list[Heading]:
        """
        The entries of the list of experiments a picture belongs to: those that show or link the picture,
        otherwise those that name a script writing it or its folder. More than a few is no answer.
        """
        shown_in = {
            use.anchor for use in self.image_uses.get(image, []) if use.document.source == EXPERIMENTS_SOURCE
        }
        entries = [heading for heading, _ in self.experiments if heading.anchor in shown_in]
        if not entries:
            names = [*origin_of(image)[1], parent_of(image)]
            key = " ".join(names)
            if key not in self.analyses:
                named = re.compile("|".join(rf"(?<![\w/]){re.escape(name)}/?(?![\w/])" for name in names))
                self.analyses[key] = [heading for heading, text in self.experiments if named.search(text)]
            entries = self.analyses[key]

        return entries if len(entries) <= MAX_ANALYSES else []

    def write_document_pages(self) -> None:
        for document in self.documents:
            toc = render_toc(document)
            meta = self.render_source_meta(document.out, document.source)
            body = document.body
            if document.source == HOME_SOURCE:
                body = self.render_home_cards(document.out) + body

            self.write_page(document.out, document.title, meta + body, toc=toc)
            self.add_search_page(
                document.out, f"{document.source} — {document.title}", document.sections
            )

    def render_home_cards(self, page_out: str) -> str:
        cards = [
            (self.targets[source], label, note)
            for source, label, note in HOME_CARDS
            if source in self.targets
        ]
        cards.append(
            (
                f"{SITE_DIR}/g/index.html",
                "Galerie",
                f"{len(self.images)} obrázků a skenů",
            )
        )
        cards.append(
            (
                f"{SITE_DIR}/soubory.html",
                "Soubory",
                f"{len(self.listed_files)} skriptů a výstupů",
            )
        )
        items = "".join(
            f'<a class="card" href="{relative_href(page_out, out)}"><strong>{html.escape(label)}</strong>'
            f"<span>{html.escape(note)}</span></a>"
            for out, label, note in cards
        )
        return f'<div class="cards">{items}</div>'

    def render_source_meta(self, page_out: str, source: str) -> str:
        stats = (ROOT / source).stat()
        return (
            f'<p class="meta">Zdroj: <a href="{relative_href(page_out, source)}">{html.escape(source)}</a>'
            f" · {format_size(stats.st_size)} · poslední změna {format_time(stats.st_mtime)}</p>"
        )

    def write_file_pages(self) -> None:
        for path in self.viewable_files:
            out = self.targets[path]
            text = (ROOT / path).read_text(encoding="utf-8", errors="replace")
            delimiter = TABLE_SUFFIXES.get(suffix_of(path))
            content = (
                render_delimited_table(text, delimiter)
                if delimiter
                else f"<pre>{html.escape(text)}</pre>"
            )
            back = f'<p class="crumbs"><a href="{relative_href(out, SITE_DIR + "/soubory.html", dir_anchor(parent_of(path)))}">Soubory</a> / {html.escape(parent_of(path))}</p>'
            heading = f"<h1>{html.escape(posixpath.basename(path))}</h1>"
            body = back + heading + self.render_source_meta(out, path) + content

            self.write_page(out, path, body, wide=True)
            description = describe_file(path)
            self.add_search_page(
                out, path, [SearchSection(heading=path, anchor="", texts=[description])]
            )

    def write_files_overview(self) -> None:
        out = f"{SITE_DIR}/soubory.html"
        parts = [
            "<h1>Soubory</h1>",
            '<p class="meta">Skripty, testy a datové výstupy. Malé textové soubory mají vlastní stránku; '
            "velké korpusy a binární soubory jsou jen vyjmenované s odkazem na originál.</p>",
            '<input id="ui-filter" type="search" placeholder="Filtrovat podle názvu…">',
        ]
        by_directory = group_by_folder(self.listed_files)
        for directory in self.file_dirs():
            paths = by_directory[directory]
            total = sum((ROOT / path).stat().st_size for path in paths)
            rows = "".join(
                self.render_file_row(out, path)
                for path in sorted(paths, key=natural_key)
            )
            parts.append(
                f'<details class="dir" id="{dir_anchor(directory)}"><summary><strong>{html.escape(directory)}/</strong>'
                f" <span>{len(paths)} souborů · {format_size(total)}</span></summary>"
                f'<div class="tw"><table class="files"><thead><tr><th>soubor</th><th>velikost</th>'
                f"<th>změněno</th><th>popis</th></tr></thead><tbody>{rows}</tbody></table></div></details>"
            )

        self.write_page(out, "Soubory", "".join(parts), wide=True)

    def render_file_row(self, page_out: str, path: str) -> str:
        stats = (ROOT / path).stat()
        name = posixpath.basename(path)
        note = (
            describe_file(path)
            if path in self.viewable_files
            else "jen odkaz na originál"
        )
        return (
            f'<tr data-name="{html.escape(name.lower())}">'
            f'<td><a href="{relative_href(page_out, self.targets[path])}">{html.escape(name)}</a></td>'
            f'<td class="num">{format_size(stats.st_size)}</td><td class="num">{format_time(stats.st_mtime)}</td>'
            f"<td>{html.escape(note)}</td></tr>"
        )

    def write_gallery(self) -> None:
        index_out = f"{SITE_DIR}/g/index.html"
        groups = []
        by_directory = group_by_folder(self.images)
        for directory in self.image_dirs():
            paths = sorted(by_directory[directory], key=natural_key)
            out = gallery_out_path(directory)
            self.write_image_pages(paths)
            figures = "".join(self.render_thumbnail(out, path) for path in paths)
            total = sum((ROOT / path).stat().st_size for path in paths)
            summary = f"{len(paths)} obrázků · {format_size(total)}"
            body = (
                f'<p class="crumbs"><a href="{relative_href(out, index_out)}">Galerie</a></p>'
                f"<h1>{html.escape(directory)}/</h1>"
                f'<p class="meta">{summary}</p>'
                f"{self.render_folder_origin(out, paths)}"
                f'<div class="gallery">{figures}</div>'
            )
            self.write_page(out, f"Galerie: {directory}", body, wide=True)

            previews = "".join(
                self.render_thumbnail(index_out, path, with_caption=False)
                for path in paths[:5]
            )
            groups.append(
                f'<section class="group"><h2><a href="{relative_href(index_out, out)}">{html.escape(directory)}/</a></h2>'
                f'<p class="meta">{summary}</p><div class="gallery preview">{previews}</div></section>'
            )

        intro = f'<h1>Galerie</h1><p class="meta">{len(self.images)} obrázků, seskupeno po složkách.</p>'
        self.write_page(index_out, "Galerie", intro + "".join(groups), wide=True)

    def write_image_pages(self, paths: list[str]) -> None:
        for position, path in enumerate(paths):
            previous = paths[position - 1] if position else None
            following = paths[position + 1] if position + 1 < len(paths) else None
            self.write_image_page(path, previous, following)

    def write_image_page(self, path: str, previous: str | None, following: str | None) -> None:
        """
        The page of one picture: what it is, where it comes from, the picture, who uses it. The only page
        that links to the file of the picture.
        """
        out = self.targets[path]
        directory = parent_of(path)
        name = html.escape(posixpath.basename(path))
        steps = ""
        if previous is not None:
            steps += f'<a rel="prev" href="{relative_href(out, self.targets[previous])}">‹ {html.escape(posixpath.basename(previous))}</a>'
        if following is not None:
            steps += f'<a rel="next" href="{relative_href(out, self.targets[following])}">{html.escape(posixpath.basename(following))} ›</a>'

        body = (
            f'<p class="crumbs"><a href="{relative_href(out, SITE_DIR + "/g/index.html")}">Galerie</a>'
            f' / <a href="{relative_href(out, gallery_out_path(directory))}">{html.escape(directory)}/</a></p>'
            f"<h1>{name}</h1>"
            f'<p class="meta">{html.escape(path)} · {self.describe_image(path)}'
            f' · <a href="{relative_href(out, path)}">původní soubor</a></p>'
            f'<div class="about">{self.render_descriptions(out, path)}{self.render_origin_section(out, path)}</div>'
            f'<p class="steps">{steps}</p>'
            + self.render_shown_image(out, path, name)
            + self.render_transliteration(out, path)
            +            '<div class="about">'
            + self.render_backlinks(out, "Použit v", self.image_uses.get(path, []), "Žádný dokument obrázek nepoužívá.")
            + self.render_backlinks(out, "Zmíněn v", self.scan_mentions.get(path, []), "")
            + "</div>"
            + self.render_derived_images(out, path)
        )
        self.write_page(out, path, body, wide=True)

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
            notes[0] += " Na tomhle listu hledání řádků opravila ruka (co řádek není, který chybí); kontrolou délek a rozestupů proti přepisu pak prošlo."

        reasons = []
        for search in self.line_searches.get(scan, []):
            if search["status"] == "failed" and search["reason"].startswith("count"):
                reasons.append(LINES_NOT_FOUND.format(why=f"v obrázku jich vyšlo {search['found']}, přepis jich má {search['loci']}"))
            elif search["status"] == "failed":
                reasons.append(LINES_NOT_FOUND.format(why="počet sedí, ale délky nebo rozestupy řádků neodpovídají přepisu"))
            elif search["reason"] in LINES_NOT_SOUGHT:
                reasons.append(LINES_NOT_SOUGHT[search["reason"]].format(page=search["page"]))

        return notes + list(dict.fromkeys(reasons))

    def scan_size(self, scan: str) -> tuple[int, int]:
        if scan not in self.scan_sizes:
            self.scan_sizes[scan] = self.image_size(scan)

        return self.scan_sizes[scan]

    def image_size(self, path: str) -> tuple[int, int]:
        """
        Width and height of a picture, read from the file only when its size or mtime changed.
        """
        signature = file_signature(path)
        cached = self.cache.images.get(path)
        if cached is not None and cached[0] == signature:
            size = cached[1]
        else:
            with Image.open(ROOT / path) as image:
                size = image.size

        self.next_cache.images[path] = (signature, size)
        return size

    def describe_image(self, path: str) -> str:
        size = format_size((ROOT / path).stat().st_size)
        if suffix_of(path) == ".svg":
            return size

        width, height = self.image_size(path)
        return f"{size} · {width} × {height} px"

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
        source = f'<a href="{relative_href(page_out, self.targets[TRANSLITERATION])}">{html.escape(TRANSLITERATION)}</a>'
        guide = f'<a href="{relative_href(page_out, self.targets[TRANSLITERATION_GUIDE], "prepis")}">jak se přepis čte</a>'
        return (
            '<div class="about"><h2>Přepis</h2>'
            f'<p class="meta">Každý řádek písma zvlášť, před ním jeho označení; tečka je mezera mezi slovy. Zdroj: {source} · {guide}</p>'
            f"{blocks}</div>"
        )

    def render_descriptions(self, page_out: str, image: str) -> str:
        """
        What the documents say the picture is: the caption of every place that shows it and the text of every
        link to it, each wording once for a document.
        """
        rows, seen = [], set()
        for use in self.image_uses.get(image, []):
            wording = (use.document.source, use.caption)
            is_path = PATH_LIKE.match(use.caption) and ("." in use.caption or "/" in use.caption)
            if not use.caption or is_path or wording in seen:
                continue

            seen.add(wording)
            rows.append(f"<li>{html.escape(use.caption)} <small>({render_use_link(page_out, use)})</small></li>")

        if not rows:
            return "<h2>Co to je</h2><p>Žádný dokument obrázek nepopisuje.</p>"

        return f'<h2>Co to je</h2><ul>{"".join(rows)}</ul>'

    def render_origin_section(self, page_out: str, image: str) -> str:
        parts = self.render_origin(page_out, image)
        if origin_of(image) == ("", []):
            parts.insert(0, "původ není v projektu zapsán")

        scans = self.scans_behind.get(image, [])
        if scans:
            links = ", ".join(
                f'<a href="{relative_href(page_out, self.targets[scan])}">{html.escape(posixpath.basename(scan))}</a>'
                for scan in scans
            )
            parts.append(f"{describe_relation_to_scans(image, len(scans))}: {links}")

        rows = "".join(f"<li>{part[0].upper()}{part[1:]}</li>" for part in parts)
        return f"<h2>Čím vznikl</h2><ul>{rows}</ul>"

    def render_backlinks(self, page_out: str, title: str, uses: list[ImageUse], when_none: str) -> str:
        if not uses:
            return f"<h2>{title}</h2><p>{when_none}</p>" if when_none else ""

        first: dict[str, ImageUse] = {}
        counts: dict[str, int] = {}
        for use in uses:
            first.setdefault(use.document.source, use)
            counts[use.document.source] = counts.get(use.document.source, 0) + 1

        rows = "".join(
            f"<li>{render_use_link(page_out, use)} <small>{html.escape(source)}"
            f'{f" · {counts[source]}×" if counts[source] > 1 else ""}</small></li>'
            for source, use in first.items()
        )
        return f"<h2>{title}</h2><ul>{rows}</ul>"

    def render_derived_images(self, page_out: str, scan: str) -> str:
        by_dir: dict[str, list[str]] = {}
        for path in self.derived_images.get(scan, []):
            by_dir.setdefault(parent_of(path), []).append(path)

        if not by_dir:
            return ""

        groups = "".join(
            f'<details class="dir"{" open" if len(paths) <= OPEN_GROUP_SIZE else ""}>'
            f"<summary><strong>{html.escape(directory)}/</strong> <span>{count_images(len(paths))}</span></summary>"
            f'<div class="gallery">{"".join(self.render_thumbnail(page_out, path) for path in paths)}</div></details>'
            for directory, paths in by_dir.items()
        )
        return f"<h2>Odvozené obrázky</h2>{groups}"

    def render_folder_origin(self, page_out: str, paths: list[str]) -> str:
        scripts: list[str] = []
        unknown = 0
        for path in paths:
            written_by = origin_of(path)[1]
            unknown += not written_by
            scripts += [script for script in written_by if script not in scripts]

        home = self.home_pages.get(parent_of(paths[0]))
        overview = (
            f' Přehled složky: <a href="{relative_href(page_out, home.out)}">{html.escape(home.title)}</a>.'
            if home is not None
            else ""
        )
        if not scripts:
            return f'<p class="meta">Původ obrázků této složky není v projektu zapsán.{overview}</p>'

        links = ", ".join(
            f'<a href="{relative_href(page_out, self.script_page(script))}"><code>{posixpath.basename(script)}</code></a>'
            for script in scripts
        )
        writers = f"Obrázky zapisuje skript {links}" if len(scripts) == 1 else f"Obrázky zapisují skripty {links}"
        rest = f"; u {unknown} z {len(paths)} obrázků není původ v projektu zapsán" if unknown else ""
        return f'<p class="meta">{writers}{rest}.{overview}</p>'

    def render_thumbnail(
        self, page_out: str, path: str, with_caption: bool = True
    ) -> str:
        thumbnail, width, height = self.make_thumbnail(path)
        name = html.escape(posixpath.basename(path))
        caption = f"<span>{name}</span>" if with_caption else ""
        return (
            f'<a class="thumb" href="{relative_href(page_out, self.targets[path])}" title="{html.escape(path)}">'
            f'<img loading="lazy" src="{relative_href(page_out, thumbnail)}" width="{width}" height="{height}" '
            f'alt="{name}">{caption}</a>'
        )

    def make_thumbnail(
        self, path: str, size: tuple[int, int] = THUMBNAIL_SIZE, folder: str = "t"
    ) -> tuple[str, int, int]:
        """
        The JPEG preview of an image, made beforehand by `make_thumbnails`.

        Returns:
            Output path of the preview from the project root, its width and height.
        """
        if suffix_of(path) == ".svg":
            return path, size[0], size[1]

        out = f"{SITE_DIR}/{folder}/{path}.jpg"
        width, height = self.thumbnails[out]
        return out, width, height

    def add_search_page(
        self, out: str, title: str, sections: list[SearchSection]
    ) -> None:
        page_index = len(self.search_pages)
        self.search_pages.append({"u": quote(out), "t": title})
        for section in sections:
            text = unicodedata.normalize(
                "NFC", " ".join(" ".join(section.texts).split())
            )
            if not text and not section.heading:
                continue

            self.search_sections.append(
                {
                    "p": page_index,
                    "h": unicodedata.normalize("NFC", section.heading),
                    "a": section.anchor,
                    "x": text,
                }
            )

    def write_search_index(self) -> None:
        index = {"p": self.search_pages, "s": self.search_sections}
        payload = json.dumps(index, ensure_ascii=False, separators=(",", ":"))
        self.write_text(
            f"{SITE_DIR}/a/search_index.js", f"window.SEARCH_INDEX={payload};\n"
        )

    def write_assets(self) -> None:
        self.write_text(f"{SITE_DIR}/a/style.css", STYLE)
        self.write_text(f"{SITE_DIR}/a/site.js", SCRIPT)

    def write_page(
        self, out: str, title: str, body: str, toc: str = "", wide: bool = False
    ) -> None:
        root_prefix = relative_href(out, ".") + "/" if "/" in out else ""
        full_title = SITE_NAME if out == "index.html" else f"{title} · {SITE_NAME}"
        navigation = self.render_navigation(out)
        page = PAGE_TEMPLATE.format(
            title=html.escape(full_title),
            root=root_prefix,
            navigation=navigation,
            classes="content wide" if wide else "content",
            toc=toc,
            body=body,
        )
        if navigation not in self.navigation_texts:
            self.navigation_texts[navigation] = sha256_of(navigation.encode("utf-8"))
        digest = self.write_text(out, page)
        self.pages[out] = (digest, self.navigation_texts[navigation])

    def render_navigation(self, page_out: str) -> str:
        """
        Pages that are not in the navigation themselves (files, pictures) get the same navigation as their
        neighbours in the folder, so it is rendered once for the folder.
        """
        listed = {document.out for document in self.documents} | {
            f"{SITE_DIR}/g/index.html",
            f"{SITE_DIR}/soubory.html",
        }
        if page_out in listed:
            return self.render_navigation_from(page_out)

        folder = posixpath.dirname(page_out)
        if folder not in self.shared_navigations:
            self.shared_navigations[folder] = self.render_navigation_from(page_out)

        return self.shared_navigations[folder]

    def render_navigation_from(self, page_out: str) -> str:
        sections: dict[str, list[Document]] = {}
        for document in self.documents:
            sections.setdefault(section_title(document.source), []).append(document)

        parts = []
        for position, (title, documents) in enumerate(sections.items()):
            links = "".join(
                render_navigation_link(page_out, document) for document in documents
            )
            is_open = position < 2 or any(
                document.out == page_out for document in documents
            )
            parts.append(
                f'<details{" open" if is_open else ""}><summary>{html.escape(title)}</summary>{links}</details>'
            )

        extras = [
            (f"{SITE_DIR}/g/index.html", "Galerie"),
            (f"{SITE_DIR}/soubory.html", "Soubory"),
        ]
        links = "".join(
            f'<a{" class=current" if out == page_out else ""} href="{relative_href(page_out, out)}">{label}</a>'
            for out, label in extras
        )
        parts.append(
            f"<details open><summary>Obrázky a soubory</summary>{links}</details>"
        )
        return "".join(parts)

    def write_text(self, out: str, content: str) -> str:
        """
        Write a file of the site unless it already holds the text: known from the cache, or else read.

        Returns:
            sha256 of the text.
        """
        self.written.add(out)
        digest = sha256_of(content.encode("utf-8"))
        self.next_cache.written[out] = digest
        file = ROOT / out
        if self.cache.written.get(out) == digest and file.exists():
            return digest

        if file.exists() and file.read_text(encoding="utf-8") == content:
            return digest

        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
        self.rewritten += 1
        return digest

    def remove_stale_outputs(self) -> int:
        self.written.add(CACHE_FILE)
        removed = 0
        site_root = ROOT / SITE_DIR
        for file in sorted(site_root.rglob("*"), reverse=True):
            if file.is_file() and file.relative_to(ROOT).as_posix() not in self.written:
                file.unlink()
                removed += 1
            elif file.is_dir() and not any(file.iterdir()):
                file.rmdir()

        return removed

    def collect_references(self) -> dict[str, PageReferences]:
        """
        The anchors and links of every generated page: parsed again, in the workers, only where the text of
        the page changed since the last build. The navigation at the side is the same text on most pages of
        a folder and is parsed once for each text.
        """
        outs = sorted(out for out in self.written if out.endswith(".html"))
        stale = [out for out in outs if self.cache.references.get(out, (None,))[0] != self.pages[out][0]]
        parsed = dict(zip(stale, map_in_workers(self, parse_page, stale)))
        self.pages_parsed = len(stale)

        navigations = {digest: text for text, digest in self.navigation_texts.items()}
        pages = {}
        for out in outs:
            digest, navigation = self.pages[out]
            anchors, references = parsed[out] if out in parsed else self.cache.references[out][1:]
            self.next_cache.references[out] = (digest, anchors, references)
            side = self.next_cache.navigations.get(navigation) or self.cache.navigations.get(navigation)
            if side is None:
                side = parse_navigation(navigations[navigation])
            self.next_cache.navigations[navigation] = side
            pages[out] = PageReferences(anchors=anchors, references=references + side)

        return pages

    def save_cache(self) -> None:
        self.next_cache.version = code_version()
        file = ROOT / CACHE_FILE
        file.parent.mkdir(parents=True, exist_ok=True)
        partial = file.with_suffix(".partial")
        partial.write_bytes(pickle.dumps(self.next_cache, protocol=pickle.HIGHEST_PROTOCOL))
        partial.replace(file)


def find_project_files() -> list[str]:
    """
    Every file of the project, without the folders in `SKIPPED_DIRS` (not entered at all) and the
    copies Syncthing leaves behind.
    """
    found = []
    for directory, subdirectories, files in os.walk(ROOT):
        subdirectories[:] = [name for name in subdirectories if name not in SKIPPED_DIRS]
        prefix = os.path.relpath(directory, ROOT).replace(os.sep, "/") + "/"
        prefix = prefix.removeprefix("./")
        for name in files:
            relative = prefix + name
            if (
                name in SKIPPED_DIRS
                or ".sync-conflict-" in name
                or name.startswith(".syncthing.")
                or relative in SKIPPED_FILES
                or not os.path.isfile(os.path.join(directory, name))
            ):
                continue

            found.append(relative)

    return sorted(found, key=natural_key)


def map_in_workers(site: Site, function: Callable[[Item], Result], items: list[Item]) -> list[Result]:
    """
    `function` over the items in `site.jobs` forked workers, which see the site as it is now through
    `WORKER_SITE`; in this process when there is one job or one item. The results keep the order of items.
    """
    global WORKER_SITE
    WORKER_SITE = site
    if site.jobs <= 1 or len(items) < 2:
        return [function(item) for item in items]

    with multiprocessing.get_context("fork").Pool(site.jobs) as pool:
        return pool.map(function, items, chunksize=max(1, len(items) // (8 * site.jobs)))


def render_in_worker(position: int) -> RenderedDocument:
    document = WORKER_SITE.documents[position]
    return WORKER_SITE.render_document(Document(source=document.source, out=document.out))


def create_thumbnail(job: tuple[str, tuple[int, int], str]) -> tuple[int, int]:
    path, size, out = job
    thumbnail_file = ROOT / out
    thumbnail_file.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(ROOT / path) as image:
        image.draft("RGB", size)
        preview = image.convert("RGB")
        preview.thumbnail(size)
        preview.save(thumbnail_file, "JPEG", quality=80, optimize=True)

    return preview.width, preview.height


def parse_page(out: str) -> tuple[set[str], list[str]]:
    """
    Returns:
        The anchors and the links of a generated page, without its navigation at the side.
    """
    text = (ROOT / out).read_text(encoding="utf-8")
    navigation = SIDE_NAVIGATION.search(text)
    collector = ReferenceCollector()
    collector.feed(text[: navigation.start()] + text[navigation.end() :])
    return collector.anchors, collector.references


def parse_navigation(navigation: str) -> list[str]:
    collector = ReferenceCollector()
    collector.feed(f"<nav>{navigation}</nav>")
    return collector.references


def code_version() -> str:
    script = Path(__file__)
    return sha256_of(script.read_bytes() + script.with_name("label_pages.py").read_bytes())


def group_by_folder(paths: list[str]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for path in paths:
        groups.setdefault(parent_of(path), []).append(path)

    return groups


def file_signature(path: str) -> tuple[int, int]:
    stats = (ROOT / path).stat()
    return stats.st_size, stats.st_mtime_ns


def sha256_of(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def document_out_path(source: str) -> str:
    if source == HOME_SOURCE:
        return "index.html"

    return f"{SITE_DIR}/d/{source.removesuffix('.md')}.html"


def gallery_out_path(directory: str) -> str:
    return f"{SITE_DIR}/g/{slugify(directory)}.html"


def image_out_path(path: str) -> str:
    return f"{SITE_DIR}/g/i/{path}.html"


def scripts_by_name(paths: list[str]) -> dict[str, list[str]]:
    """
    The files under scripts/ by file name, without the folders of SCRIPTS_NOT_FOUND_BY_NAME; a name with more
    than one file is not found by name (tests/test_build_site.py keeps them unique).
    """
    found: dict[str, list[str]] = {}
    for path in paths:
        if path.startswith("scripts/") and not path.startswith(SCRIPTS_NOT_FOUND_BY_NAME):
            found.setdefault(posixpath.basename(path), []).append(path)

    return found


def is_image(path: str) -> bool:
    return suffix_of(path) in IMAGE_SUFFIXES


def origin_of(image: str) -> tuple[str, list[str]]:
    """
    Returns:
        What the picture is when no script of ours drew it, and the scripts that write it; both empty when
        the project does not say.
    """
    for pattern, note, scripts in IMAGE_ORIGINS:
        if fnmatch.fnmatchcase(image, pattern):
            return note, scripts

    return "", []


def describe_relation_to_scans(image: str, scan_count: int) -> str:
    scans = "skenu" if scan_count == 1 else "skenů"
    if image.startswith(SCAN_DIRECTORY + "/"):
        return f"jiná kopie {scans}"
    if suffix_of(image) == ".svg":
        return f"nákres ke {scans}" if scan_count == 1 else f"nákres ke {scans}m"

    return f"výřez nebo úprava {scans}"


def count_images(count: int) -> str:
    noun = "obrázek" if count == 1 else "obrázky" if count in (2, 3, 4) else "obrázků"
    return f"{count} {noun}"


def read_transliteration() -> dict[str, list[str]]:
    """
    The lines of the transliteration by page, without the comments of the file.
    """
    pages: dict[str, list[str]] = {}
    for line in (ROOT / TRANSLITERATION).read_text(encoding="utf-8").splitlines():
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
    polygons = "".join(
        f'<polygon points="{" ".join(f"{x},{y}" for x, y in polygon)}"/>' for polygon in locus.polygons
    )
    kind = "locus label" if locus.is_label else "locus"
    return f'<g class="{kind}" data-locus="{html.escape(locus.name)}" data-text="{html.escape(text)}">{polygons}</g>'


def name_located(located: list[LocatedLocus], line: str, label: str, joined: str = "a") -> str:
    kinds = [word for word, is_label in ((line, False), (label, True)) if any(locus.is_label == is_label for locus in located)]
    return f" {joined} ".join(kinds)


def render_use_link(page_out: str, use: ImageUse) -> str:
    section = f" → {use.heading}" if use.heading and use.heading != use.document.title else ""
    return (
        f'<a href="{relative_href(page_out, use.document.out, use.anchor)}">'
        f"{html.escape(use.document.title + section)}</a>"
    )


def dir_anchor(directory: str) -> str:
    return "d-" + slugify(directory)


def document_sort_key(document: Document) -> tuple[int, int, list[str | int]]:
    titles = list(SECTION_TITLES.values())
    title = section_title(document.source)
    section_rank = (
        titles.index(title)
        if title in titles
        else len(titles) + (title == MANIFEST_SECTION)
    )
    if title == LAST_SECTION:
        section_rank = len(titles) + 2
    pinned_rank = (
        PINNED_DOCUMENTS.index(document.source)
        if document.source in PINNED_DOCUMENTS
        else len(PINNED_DOCUMENTS)
    )
    return section_rank, pinned_rank, natural_key(document.source)


def section_title(source: str) -> str:
    directory = parent_of(source)
    if directory in SECTION_TITLES:
        return SECTION_TITLES[directory]
    if directory.startswith("data"):
        return MANIFEST_SECTION

    return directory


def plain_text(inline: Token) -> str:
    pieces = []
    for child in inline.children or []:
        if child.type in ("text", "code_inline"):
            pieces.append(child.content)
        elif child.type in ("softbreak", "hardbreak"):
            pieces.append(" ")

    return "".join(pieces)


def link_text(children: list[Token], link_position: int) -> str:
    pieces = []
    for child in children[link_position + 1 :]:
        if child.type == "link_close":
            break
        if child.type in ("text", "code_inline"):
            pieces.append(child.content)

    return "".join(pieces)


def html_token(content: str) -> Token:
    token = Token("html_inline", "", 0)
    token.content = content
    return token


def append_permalink(heading_inline: Token, anchor: str) -> None:
    permalink = Token("html_inline", "", 0)
    permalink.content = (
        f' <a class="anchor" href="#{anchor}" title="Odkaz na tento nadpis">#</a>'
    )
    heading_inline.children = [*(heading_inline.children or []), permalink]


def folded(tokens: list[Token]) -> list[Token]:
    """
    A paragraph that starts with [toggle] folds what follows it into a block that stays closed until the
    reader opens it; the rest of the paragraph is what the closed block shows. Outside a quoted box the block
    runs to the next heading of the level of the heading above it (or a higher one), inside a box to the end
    of the box.
    """
    out: list[Token] = []
    level = 0
    folded_under: int | None = None
    folded_in_box: int | None = None
    position = 0
    while position < len(tokens):
        token = tokens[position]
        if token.type == "heading_open":
            if folded_under is not None and int(token.tag[1]) <= folded_under:
                out.append(raw_block("</details>\n"))
                folded_under = None
            level = int(token.tag[1])

        if folded_in_box is not None and token.type == "blockquote_close" and token.level == folded_in_box:
            out.append(raw_block("</details>\n"))
            folded_in_box = None

        if token.type == "paragraph_open" and tokens[position + 1].content.startswith(TOGGLE) and (folded_in_box if token.level else folded_under) is None:
            shown = tokens[position + 1].content.removeprefix(TOGGLE).strip() or "Podrobnosti"
            out.append(raw_block(f'<details class="fold"><summary>{html.escape(shown)}</summary>\n'))
            if token.level:
                folded_in_box = token.level - 1
            else:
                folded_under = level
            position += 3
            continue

        out.append(token)
        position += 1

    if folded_under is not None:
        out.append(raw_block("</details>\n"))
    return out


def raw_block(content: str) -> Token:
    token = Token("html_block", "", 0)
    token.content = content
    return token


def unique_slug(text: str, used: set[str]) -> str:
    base = slugify(text) or "sekce"
    slug = base
    counter = 2
    while slug in used:
        slug = f"{base}-{counter}"
        counter += 1

    used.add(slug)
    return slug


def slugify(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text)
    ascii_text = "".join(char for char in decomposed if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")


def wrap_tables(body: str) -> str:
    return body.replace("<table>", '<div class="tw"><table>').replace(
        "</table>", "</table></div>"
    )


def render_toc(document: Document) -> str:
    headings = [
        heading for heading in document.headings if heading.level <= TOC_MAX_LEVEL
    ]
    if headings and headings[0].level == 1 and headings[0].text == document.title:
        headings = headings[1:]
    if len(headings) < 2:
        return ""

    links = "".join(
        f'<a class="l{heading.level}" href="#{heading.anchor}">{html.escape(heading.text)}</a>'
        for heading in headings
    )
    return f'<details class="toc" open><summary>Obsah stránky</summary><nav>{links}</nav></details>'


def render_navigation_link(page_out: str, document: Document) -> str:
    label = posixpath.basename(document.source).removesuffix(".md")
    current = " class=current" if document.out == page_out else ""
    subtitle = (
        f"<small>{html.escape(document.title)}</small>"
        if document.title != label
        else ""
    )
    return f'<a{current} href="{relative_href(page_out, document.out)}">{html.escape(label)}{subtitle}</a>'


def render_delimited_table(text: str, delimiter: str) -> str:
    rows = list(
        csv.reader(text.splitlines(), delimiter=delimiter, quoting=csv.QUOTE_NONE)
    )
    if not rows:
        return "<p>Prázdný soubor.</p>"

    header = "".join(f"<th>{html.escape(cell)}</th>" for cell in rows[0])
    lines = "".join(
        "<tr>" + "".join(f"<td>{html.escape(cell)}</td>" for cell in row) + "</tr>"
        for row in rows[1:]
    )
    return (
        f'<p class="meta">{len(rows) - 1} řádků</p><div class="tw"><table class="data">'
        f"<thead><tr>{header}</tr></thead><tbody>{lines}</tbody></table></div>"
    )


def describe_file(path: str) -> str:
    if suffix_of(path) != ".py":
        return ""

    match = MODULE_DOCSTRING.match(
        (ROOT / path).read_text(encoding="utf-8", errors="replace")
    )
    if match is None:
        return ""

    lines = [line.strip() for line in match.group(2).strip().splitlines()]
    return lines[0] if lines else ""


def relative_href(page_out: str, target_out: str, fragment: str = "") -> str:
    relative = posixpath.relpath(target_out, posixpath.dirname(page_out) or ".")
    return quote(relative) + (f"#{quote(fragment)}" if fragment else "")


def parent_of(path: str) -> str:
    return posixpath.dirname(path) or "."


def suffix_of(path: str) -> str:
    return posixpath.splitext(path)[1].lower()


def natural_key(path: str) -> list[str | int]:
    return [
        int(piece) if piece.isdigit() else piece.lower()
        for piece in re.split(r"(\d+)", path)
    ]


def format_size(size: int) -> str:
    for limit, unit in ((1e9, "GB"), (1e6, "MB"), (1e3, "kB")):
        if size >= limit:
            return f"{size / limit:.1f} {unit}".replace(".", ",")

    return f"{size} B"


def format_time(timestamp: float) -> str:
    moment = datetime.fromtimestamp(timestamp)
    return f"{moment.day}. {moment.month}. {moment.year} {moment:%H:%M}"


def find_broken_references(pages: dict[str, PageReferences]) -> list[tuple[str, str]]:
    """
    Check every href and src of every generated page against the filesystem and the anchors of the pages.

    Returns:
        Pairs of (page, reference) whose target file or anchor does not exist.
    """
    broken = []
    targets: dict[tuple[str, str], str] = {}
    existing: dict[str, bool] = {}
    for out, collector in pages.items():
        folder = posixpath.dirname(out)
        for reference in collector.references:
            if URL_SCHEME.match(reference):
                continue

            path, _, fragment = reference.partition("#")
            if (folder, path) not in targets:
                targets[folder, path] = posixpath.normpath(posixpath.join(folder, unquote(path)))

            target = targets[folder, path] if path else out
            if target not in existing:
                existing[target] = not target.startswith("..") and (ROOT / target).exists()

            if not existing[target]:
                broken.append((out, reference))
            elif (
                fragment
                and target in pages
                and unquote(fragment) not in pages[target].anchors
            ):
                broken.append((out, reference))

    return broken


class ReferenceCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.anchors: set[str] = set()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if value is None:
                continue
            if name == "id":
                self.anchors.add(value)
            elif name in ("href", "src"):
                self.references.append(value)


@dataclass
class Heading:
    level: int
    text: str
    anchor: str


@dataclass
class SearchSection:
    heading: str
    anchor: str
    texts: list[str] = field(default_factory=list)


@dataclass
class ImageUse:
    document: Document
    anchor: str
    heading: str
    caption: str = ""
    embedded: bool = False


@dataclass
class LocatedLocus:
    name: str
    polygons: list[list[list[int]]]
    is_label: bool = False


@dataclass
class Document:
    source: str
    out: str
    title: str = ""
    body: str = ""
    headings: list[Heading] = field(default_factory=list)
    sections: list[SearchSection] = field(default_factory=list)
    captions: list[tuple[str, str]] = field(default_factory=list)


@dataclass
class ImageNote:
    image: str
    anchor: str
    heading: str
    caption: str
    embedded: bool
    mentioned: bool


@dataclass
class RenderedDocument:
    """
    The markdown of one document rendered, with what it tells about the rest of the site. The body holds
    numbered slots for the captions under pictures, which are filled in once all documents are read.
    """

    title: str = ""
    body: str = ""
    headings: list[Heading] = field(default_factory=list)
    sections: list[SearchSection] = field(default_factory=list)
    image_notes: list[ImageNote] = field(default_factory=list)
    captions: list[tuple[str, str]] = field(default_factory=list)
    missing_references: list[tuple[str, str]] = field(default_factory=list)


@dataclass
class PageReferences:
    anchors: set[str]
    references: list[str]


@dataclass
class BuildCache:
    """
    What the previous build computed, each value under the key it was computed from (see the docstring of
    the module). A cache written by another version of the script is not used.
    """

    version: str = ""
    documents: dict[str, tuple[tuple[str, str], RenderedDocument]] = field(default_factory=dict)
    written: dict[str, str] = field(default_factory=dict)
    references: dict[str, tuple[str, set[str], list[str]]] = field(default_factory=dict)
    navigations: dict[str, list[str]] = field(default_factory=dict)
    images: dict[str, tuple[tuple[int, int], tuple[int, int]]] = field(default_factory=dict)

    @classmethod
    def load(cls, file: Path) -> BuildCache:
        if not file.exists():
            return cls()

        cache = pickle.loads(file.read_bytes())
        return cache if cache.version == code_version() else cls()


PAGE_TEMPLATE = """<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}site/a/style.css">
</head>
<body data-root="{root}">
<header class="topbar"><button id="ui-menu" type="button">Menu</button><a href="{root}index.html">Voynich</a></header>
<div class="layout">
<aside id="ui-side" class="side">
<a class="brand" href="{root}index.html">Voynich<small>výzkum rukopisu</small></a>
<input id="ui-q" type="search" placeholder="Hledat ve všech dokumentech…" autocomplete="off">
<nav>{navigation}</nav>
</aside>
<main>
<div id="ui-results" hidden></div>
<div id="ui-content" class="{classes}">
<article>
{body}
</article>
{toc}
</div>
</main>
</div>
<script src="{root}site/a/site.js"></script>
</body>
</html>
"""

STYLE = """
:root {
  --bg: #fbfaf6; --panel: #f2efe7; --text: #22201c; --muted: #6d675c; --line: #ddd7c9;
  --accent: #8a4b12; --code: #efebe0; --mark: #ffe08a; --shade: rgba(0,0,0,.04);
  color-scheme: light dark;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #17181a; --panel: #1f2124; --text: #e3dfd6; --muted: #9a958a; --line: #34373c;
    --accent: #e3a566; --code: #25282c; --mark: #6b5310; --shade: rgba(255,255,255,.04);
  }
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { scroll-padding-top: 1rem; }
body { margin: 0; background: var(--bg); color: var(--text);
  font: 17px/1.62 Georgia, "Noto Serif", "DejaVu Serif", serif; }
a { color: var(--accent); text-decoration-thickness: 1px; text-underline-offset: 2px; }
a.missing { color: var(--muted); text-decoration: underline dotted; }
a.ref { text-decoration: none; border-bottom: 1px dotted currentColor; }
a.folio { text-decoration: none; border-bottom: 1px dotted currentColor; }
tr:target { outline: 2px solid var(--accent, #c80); }
.topbar { display: none; }
.layout { display: flex; align-items: flex-start; }
.side { position: sticky; top: 0; flex: 0 0 17.5rem; height: 100vh; overflow-y: auto; padding: 1rem;
  background: var(--panel); border-right: 1px solid var(--line);
  font: 14px/1.4 system-ui, "DejaVu Sans", sans-serif; }
.brand { display: block; font: bold 1.5rem Georgia, serif; color: var(--text); text-decoration: none; }
.brand small { display: block; font: .8rem system-ui, sans-serif; color: var(--muted); }
input[type=search] { width: 100%; margin: .8rem 0; padding: .5rem .6rem; font: inherit;
  color: var(--text); background: var(--bg); border: 1px solid var(--line); border-radius: 6px; }
.side summary { cursor: pointer; padding: .35rem 0; font-weight: 600; color: var(--muted);
  text-transform: uppercase; letter-spacing: .04em; font-size: .78rem; }
.side nav a { display: block; padding: .25rem .5rem; border-radius: 5px; color: var(--text);
  text-decoration: none; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.side nav a small { display: block; color: var(--muted); font-size: .76rem;
  overflow: hidden; text-overflow: ellipsis; }
.side nav a:hover { background: var(--shade); }
.side nav a.current { background: var(--accent); color: var(--bg); }
.side nav a.current small { color: inherit; opacity: .85; }
main { flex: 1 1 auto; min-width: 0; padding: 1.5rem 2rem 5rem; }
.content { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 50rem) minmax(16rem, 1fr);
  gap: 2.5rem; align-items: start; }
.content > article { grid-column: 2; }
.content > .toc { grid-column: 3; justify-self: end; width: 16rem; }
.content.wide { grid-template-columns: minmax(0, 1fr); }
.content.wide > article { grid-column: 1; }
article { min-width: 0; overflow-wrap: break-word; }
article img { display: block; max-width: 100%; height: auto; margin: 1rem auto;
  border: 1px solid var(--line); border-radius: 4px; }
.caption { display: block; margin: -.5rem 0 1rem; text-align: center; color: var(--muted);
  font: .8rem/1.45 system-ui, "DejaVu Sans", sans-serif; }
.shown img { max-height: 130vh; width: auto; }
.note { max-width: 50rem; margin: .5rem 0; font: .9rem/1.5 system-ui, "DejaVu Sans", sans-serif; }
.located { margin: .8rem 0 1rem; font: .85rem system-ui, "DejaVu Sans", sans-serif; }
.located { overflow-x: auto; }
.located > input { margin: 0 .4rem 0 0; }
.located > label { margin-right: 1.5rem; }
.scan { position: relative; margin: .6rem auto 0; outline: 1px solid var(--line); }
.located > #ui-full-size:checked ~ .scan { width: var(--full); max-width: none !important; }
.located > .shrink { display: none; }
.located > #ui-full-size:checked ~ .shrink { display: block; position: fixed; top: .6rem; right: .6rem; z-index: 10;
  margin: 0; padding: .45rem .8rem; cursor: pointer; background: var(--bg); color: var(--text);
  border: 1px solid var(--accent); border-radius: 6px; box-shadow: 0 2px 10px rgba(0,0,0,.35); }
.scan img { width: 100%; height: 100%; max-height: none; margin: 0; border: 0; border-radius: 0; }
.scan svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.scan .locus polygon { fill: transparent; stroke: none; stroke-width: 2px; stroke-linejoin: round;
  vector-effect: non-scaling-stroke; pointer-events: all; cursor: pointer; }
.located > #ui-all-loci:checked ~ .scan .locus polygon { stroke: #1565c0; stroke-width: 1px; }
.located > #ui-all-loci:checked ~ .scan .locus.label polygon { stroke: #2e7d32; }
.scan .locus:hover polygon, .scan .locus.on polygon { fill: rgba(255,208,60,.2); stroke: #c62828; stroke-width: 2px; }
.tip { position: absolute; z-index: 2; max-width: min(100%, 46rem); padding: .35rem .6rem; pointer-events: none;
  background: var(--bg); color: var(--text); border: 1px solid var(--accent); border-radius: 6px;
  box-shadow: 0 2px 10px rgba(0,0,0,.35); white-space: pre-wrap; overflow-wrap: anywhere;
  font: .8rem/1.4 "DejaVu Sans Mono", Menlo, Consolas, monospace; }
.tip b { margin-right: 1em; color: var(--accent); }
.tip.pinned { pointer-events: auto; }
.tip.pinned .word { cursor: pointer; }
.tip .word.on, .loci .word.on, .loci .word:target { background: #ffd03c; color: #000; border-radius: 2px; }
.tip.pinned .word:hover, .loci .locus.placed .word:hover { text-decoration: underline; }
.loci { background: var(--code); padding: .9rem 1rem; border-radius: 6px; overflow-x: auto;
  font-family: "DejaVu Sans Mono", Menlo, Consolas, monospace; font-size: .86em; line-height: 1.45; }
.loci .locus { white-space: pre; width: max-content; min-width: 100%; }
.loci .locus.placed { cursor: pointer; }
.loci .locus:hover, .loci .locus.on, .loci .locus:target { background: var(--mark); }
.steps { display: flex; justify-content: space-between; gap: 1rem; font: .85rem system-ui, sans-serif; }
.steps a[rel=next] { margin-left: auto; }
.about { max-width: 50rem; font: .9rem/1.5 system-ui, "DejaVu Sans", sans-serif; }
.about h2 { font-size: 1.05rem; margin: 1.2em 0 .3em; border: 0; }
.about ul, .about p { margin: .2em 0; }
.about small { color: var(--muted); }
h1, h2, h3, h4 { line-height: 1.25; margin: 2em 0 .6em; }
h1 { font-size: 1.9rem; margin-top: .3em; }
article h1:not(:first-of-type) { margin-top: 2.5em; padding-top: .8em; border-top: 2px solid var(--line); }
h2 { font-size: 1.4rem; padding-bottom: .2em; border-bottom: 1px solid var(--line); }
h3 { font-size: 1.15rem; }
a.anchor { visibility: hidden; text-decoration: none; font-weight: normal; color: var(--muted); }
:is(h1, h2, h3, h4, h5, h6):hover a.anchor { visibility: visible; }
.meta, .crumbs { color: var(--muted); font: .82rem system-ui, sans-serif; }
code, pre { font-family: "DejaVu Sans Mono", Menlo, Consolas, monospace; font-size: .86em; }
code { background: var(--code); padding: .08em .3em; border-radius: 4px; }
pre { background: var(--code); padding: .9rem 1rem; border-radius: 6px; overflow-x: auto; line-height: 1.45; }
pre code { background: none; padding: 0; font-size: 1em; }
blockquote { margin: 1em 0; padding: .1em 1em; border-left: 3px solid var(--accent); color: var(--muted); }
blockquote.alert { border: 2px solid #c62828; border-left-width: 8px; background: rgba(198,40,40,.10); color: inherit; border-radius: 4px; }
blockquote.alert strong:first-child { color: #c62828; }
blockquote.confirmed { border: 2px solid #1565c0; border-left-width: 8px; background: rgba(21,101,192,.10); color: inherit; border-radius: 4px; }
blockquote.confirmed strong:first-child { color: #1565c0; }
blockquote.hypothesis { border: 2px solid #2e7d32; border-left-width: 8px; background: rgba(46,125,50,.10); color: inherit; border-radius: 4px; }
blockquote.hypothesis strong:first-child { color: #2e7d32; }
details.fold { margin: 1em 0; padding: .1em 1em; border: 1px solid var(--line); border-radius: 4px; }
details.fold > summary { cursor: pointer; padding: .4em 0; color: var(--muted); }
details.fold[open] > summary { margin-bottom: .4em; }
blockquote details.fold { border: 0; padding: 0; margin: .2em 0 .6em; }
.tw { overflow-x: auto; margin: 1.2em 0; }
table { border-collapse: collapse; font: .88rem/1.45 system-ui, "DejaVu Sans", sans-serif; }
th, td { border: 1px solid var(--line); padding: .35rem .6rem; vertical-align: top; text-align: left; }
th { background: var(--panel); position: sticky; top: 0; }
tbody tr:nth-child(even) { background: var(--shade); }
table.data td, table.files td.num { white-space: nowrap; }
table.files { width: 100%; }
.toc { position: sticky; top: 1rem; max-height: calc(100vh - 2rem); overflow-y: auto;
  font: .82rem/1.35 system-ui, sans-serif; border-left: 1px solid var(--line); padding-left: 1rem; }
.toc summary { cursor: pointer; font-weight: 600; color: var(--muted); margin-bottom: .4rem; }
.toc a { display: block; padding: .18rem 0; color: var(--text); text-decoration: none; }
.toc a:hover { color: var(--accent); }
.toc a.l1 { font-weight: 600; margin-top: .4rem; }
.toc a.l3 { padding-left: 1rem; color: var(--muted); }
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(11rem, 1fr)); gap: .7rem; margin: 0 0 1.5rem; }
.card { display: block; padding: .7rem .9rem; border: 1px solid var(--line); border-radius: 8px;
  background: var(--panel); text-decoration: none; font-family: system-ui, sans-serif; }
.card span { display: block; color: var(--muted); font-size: .8rem; }
.gallery { display: grid; grid-template-columns: repeat(auto-fill, minmax(10.5rem, 1fr)); gap: .7rem; }
.thumb { display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: .3rem;
  padding: .4rem; border: 1px solid var(--line); border-radius: 6px; background: var(--panel);
  text-decoration: none; color: var(--muted); font: .72rem system-ui, sans-serif; }
.thumb img { width: 100%; height: 9.5rem; object-fit: contain; }
.thumb span { max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.thumb:hover { border-color: var(--accent); }
.group { margin-bottom: 2rem; }
details.dir { border: 1px solid var(--line); border-radius: 6px; margin: .5rem 0; padding: .4rem .8rem; }
details.dir summary { cursor: pointer; font-family: system-ui, sans-serif; }
details.dir summary span { color: var(--muted); font-size: .85rem; }
#ui-filter { max-width: 24rem; }
#ui-results { max-width: 50rem; }
.hit { display: block; padding: .7rem 0; border-bottom: 1px solid var(--line); text-decoration: none; color: var(--text); }
.hit b { color: var(--accent); font-family: system-ui, sans-serif; }
.hit small { display: block; color: var(--muted); font-family: system-ui, sans-serif; }
.hit p { margin: .3rem 0 0; font-size: .92rem; }
mark { background: var(--mark); color: inherit; border-radius: 2px; }
@media (max-width: 1150px) {
  .content { grid-template-columns: minmax(0, 1fr); gap: 0; }
  .content > article, .content > .toc { grid-column: 1; }
  .content > .toc { justify-self: stretch; width: auto; }
  .toc { position: static; order: -1; max-height: none; border: 1px solid var(--line); border-radius: 6px;
    padding: .5rem .9rem; margin-bottom: 1rem; }
  .toc summary { margin: 0; }
}
@media (max-width: 800px) {
  body { font-size: 16px; }
  .topbar { display: flex; gap: 1rem; align-items: center; position: sticky; top: 0; z-index: 10;
    padding: .5rem .8rem; background: var(--panel); border-bottom: 1px solid var(--line);
    font-family: system-ui, sans-serif; }
  .topbar a { font-weight: bold; color: var(--text); text-decoration: none; }
  .topbar button { font: inherit; padding: .3rem .7rem; border: 1px solid var(--line); border-radius: 6px;
    background: var(--bg); color: var(--text); }
  html { scroll-padding-top: 3.5rem; }
  .side { display: none; position: fixed; top: 2.8rem; left: 0; bottom: 0; z-index: 9; width: min(20rem, 88vw);
    height: auto; box-shadow: 4px 0 20px rgba(0,0,0,.3); }
  .side.open { display: block; }
  .side .brand { display: none; }
  main { padding: 1rem 1rem 4rem; }
  h1 { font-size: 1.55rem; }
  th { position: static; }
}
@media print {
  .side, .topbar, .toc { display: none; }
}
"""

SCRIPT = """
(function () {
  "use strict";
  const root = document.body.dataset.root;
  const side = document.getElementById("ui-side");
  const content = document.getElementById("ui-content");
  const results = document.getElementById("ui-results");
  const query = document.getElementById("ui-q");

  document.getElementById("ui-menu").addEventListener("click", () => side.classList.toggle("open"));
  document.addEventListener("keydown", (event) => {
    if (event.target.tagName === "INPUT" || event.ctrlKey || event.altKey || event.metaKey) return;
    const step = { ArrowLeft: "prev", ArrowRight: "next" }[event.key];
    const link = step && document.querySelector('a[rel="' + step + '"]');
    if (link) window.location.href = link.href;
  });
  const toc = document.querySelector("details.toc");
  if (toc && window.matchMedia("(max-width: 1150px)").matches) toc.removeAttribute("open");
  const current = side.querySelector("a.current");
  if (current) side.scrollTop = current.offsetTop - side.clientHeight / 2;
  const unfold = () => {
    const target = window.location.hash && document.getElementById(decodeURIComponent(window.location.hash.slice(1)));
    for (let node = target; node; node = node.parentElement) if (node.tagName === "DETAILS") node.open = true;
    if (target) target.scrollIntoView();
  };
  unfold();
  window.addEventListener("hashchange", unfold);

  const fold = (s) => s.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let index = null;
  let loading = false;

  function loadIndex(then) {
    if (index) return then();
    if (loading) return;
    loading = true;
    results.hidden = false;
    content.hidden = true;
    results.innerHTML = '<p class="meta">Načítám index…</p>';
    const tag = document.createElement("script");
    tag.src = root + "site/a/search_index.js";
    tag.onload = () => {
      index = window.SEARCH_INDEX;
      for (const s of index.s) { s.fh = fold(s.h); s.fx = fold(s.x); }
      then();
    };
    document.head.appendChild(tag);
  }

  function snippet(section, terms, position) {
    const start = Math.max(0, position - 70);
    const raw = section.x.slice(start, start + 240);
    const folded = section.fx.slice(start, start + 240);
    const marks = [];
    for (const t of terms) {
      let i = folded.indexOf(t);
      while (i >= 0) { marks.push([i, i + t.length]); i = folded.indexOf(t, i + t.length); }
    }
    marks.sort((a, b) => a[0] - b[0]);
    let out = start > 0 ? "… " : "";
    let at = 0;
    for (const [from, to] of marks) {
      if (from < at) continue;
      out += esc(raw.slice(at, from)) + "<mark>" + esc(raw.slice(from, to)) + "</mark>";
      at = to;
    }
    return out + esc(raw.slice(at)) + (start + 240 < section.x.length ? " …" : "");
  }

  function search() {
    const terms = fold(query.value).split(/\\s+/).filter((t) => t.length > 1);
    if (!terms.length) { results.hidden = true; content.hidden = false; return; }
    const hits = [];
    for (const s of index.s) {
      let score = 0;
      let position = -1;
      let matched = true;
      for (const t of terms) {
        const inHeading = s.fh.includes(t);
        const i = s.fx.indexOf(t);
        if (!inHeading && i < 0) { matched = false; break; }
        score += (inHeading ? 10 : 0) + (i >= 0 ? 2 : 0) + Math.min(4, s.fx.split(t).length - 2);
        if (i >= 0 && position < 0) position = i;
      }
      if (matched) hits.push({ s, score, position });
    }
    hits.sort((a, b) => b.score - a.score);
    const shown = hits.slice(0, 100);
    const note = hits.length > shown.length ? " (zobrazeno prvních " + shown.length + ")" : "";
    results.innerHTML = "<h1>Hledání: " + esc(query.value) + "</h1>" +
      '<p class="meta">Nalezeno ' + hits.length + " oddílů" + note + ". Všechna slova musí být v témže oddílu.</p>" +
      shown.map(({ s, position }) => {
        const page = index.p[s.p];
        return '<a class="hit" href="' + root + page.u + (s.a ? "#" + s.a : "") + '"><b>' + esc(s.h || page.t) +
          "</b><small>" + esc(page.t) + "</small><p>" + snippet(s, terms, Math.max(0, position)) + "</p></a>";
      }).join("");
    results.hidden = false;
    content.hidden = true;
    window.scrollTo(0, 0);
  }

  let timer = null;
  query.addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(() => loadIndex(search), 180);
  });
  results.addEventListener("click", (event) => {
    if (!event.target.closest("a.hit")) return;
    query.value = "";
    results.hidden = true;
    content.hidden = false;
    side.classList.remove("open");
  });

  const scan = document.querySelector(".scan");
  if (scan) {
    const tip = scan.querySelector(".tip");
    let pinned = null;

    function unmark() {
      for (const marked of document.querySelectorAll(".locus.on, .word.on")) marked.classList.remove("on");
      tip.hidden = true;
    }

    function withWord(text, wanted) {
      let number = 0;
      return text.split(/(<[^>]*>|[.,\\s]+)/).map((piece) => {
        if (!piece || /^(<[^>]*>|[.,\\s]+)$/.test(piece)) return esc(piece);
        number += 1;
        return '<span class="word' + (number === wanted ? " on" : "") + '" data-word="' + number + '">' + esc(piece) + "</span>";
      }).join("");
    }

    function mark(name, word) {
      unmark();
      const line = document.getElementById(name);
      if (line) line.classList.add("on");
      const written = word && document.getElementById(name + "." + word);
      if (written) written.classList.add("on");
      const shape = scan.querySelector('.locus[data-locus="' + name + '"]');
      if (!shape) return null;
      shape.classList.add("on");
      tip.innerHTML = "<b>" + esc(name) + "</b>" + withWord(shape.dataset.text, word);
      tip.dataset.locus = name;
      tip.classList.toggle("pinned", pinned !== null);
      tip.hidden = false;
      const frame = scan.getBoundingClientRect();
      const at = shape.getBoundingClientRect();
      const under = at.bottom - frame.top + 6;
      const over = at.top - frame.top - tip.offsetHeight - 6;
      tip.style.top = (under + tip.offsetHeight <= frame.height || over < 0 ? under : over) + "px";
      tip.style.left = Math.max(0, Math.min(at.left - frame.left, frame.width - tip.offsetWidth)) + "px";
      return shape;
    }

    const named = (event) => {
      const hit = event.target.closest(".locus");
      return hit ? hit.dataset.locus : null;
    };
    for (const area of [scan, ...document.querySelectorAll(".loci")]) {
      area.addEventListener("mouseover", (event) => {
        const name = named(event);
        if (name && !pinned) mark(name);
      });
      area.addEventListener("mouseout", (event) => {
        if (named(event) && !pinned) unmark();
      });
      area.addEventListener("click", (event) => {
        const name = named(event);
        if (!name) return;
        event.stopPropagation();
        const written = event.target.closest(".word");
        const address = written ? written.id : name;
        pinned = pinned === address || (!written && pinned && pinned.startsWith(name + ".")) ? null : address;
        history.replaceState(null, "", pinned ? "#" + pinned : window.location.pathname + window.location.search);
        const shape = mark(name, written && pinned ? Number(written.id.slice(name.length + 1)) : 0);
        if (shape && area !== scan) shape.scrollIntoView({ block: "center", behavior: "smooth" });
      });
    }
    document.addEventListener("click", (event) => {
      if (event.target.closest(".located > input, .located > label")) return;
      pinned = null;
      unmark();
    });
    tip.addEventListener("click", (event) => {
      event.stopPropagation();
      const written = event.target.closest(".word");
      if (!written) return;
      pinned = tip.dataset.locus + "." + written.dataset.word;
      history.replaceState(null, "", "#" + pinned);
      mark(tip.dataset.locus, Number(written.dataset.word));
    });

    function markAddressed() {
      const address = decodeURIComponent(window.location.hash.slice(1));
      const word = /^(.+\\.\\d+)\\.(\\d+)$/.exec(address);
      const name = word && document.getElementById(word[1]) ? word[1] : address;
      if (!scan.querySelector('.locus[data-locus="' + name + '"]')) return;
      pinned = address;
      mark(name, name === address ? 0 : Number(word[2])).scrollIntoView({ block: "center" });
    }
    window.addEventListener("hashchange", markAddressed);
    window.addEventListener("load", markAddressed);
    markAddressed();

    const fullSize = document.getElementById("ui-full-size");
    fullSize.addEventListener("change", () => {
      const picture = scan.querySelector("img");
      if (fullSize.checked) picture.src = picture.dataset.full;
      if (pinned) markAddressed();
      else scan.parentElement.scrollIntoView({ block: "start" });
    });
  }

  const filter = document.getElementById("ui-filter");
  if (filter) {
    filter.addEventListener("input", () => {
      const wanted = filter.value.trim().toLowerCase();
      for (const group of document.querySelectorAll("details.dir")) {
        let visible = 0;
        for (const row of group.querySelectorAll("tbody tr")) {
          row.hidden = wanted !== "" && !row.dataset.name.includes(wanted);
          if (!row.hidden) visible += 1;
        }
        group.hidden = visible === 0;
        group.open = wanted !== "" && visible > 0;
      }
    });
  }
})();
"""


if __name__ == "__main__":
    # The cache pickles the classes of this module; run them as build_site.X, not __main__.X, so that a
    # cache written by a build loads in the tests and the other way round.
    import build_site

    try:
        build_site.main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
