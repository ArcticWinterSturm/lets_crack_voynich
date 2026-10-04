"""
Build the static, offline HTML presentation of the project.

Writes `index.html` into the project root and everything else into `site/`.
Run from the project root: `uv run python scripts/build_site.py`.
"""

from __future__ import annotations

import re
import csv
import sys
import html
import json
import logging
import argparse
import posixpath
import unicodedata
from pathlib import Path
from datetime import datetime
from html.parser import HTMLParser
from urllib.parse import quote
from urllib.parse import unquote
from dataclasses import field
from dataclasses import dataclass

from PIL import Image
from markdown_it import MarkdownIt
from markdown_it.token import Token
from label_pages import SCANS

log = logging.getLogger("build_site")

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = "site"
SITE_NAME = "Voynich"
HOME_SOURCE = "KARTA.md"

SKIPPED_DIRS = {
    ".venv",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    ".git",
    SITE_DIR,
}
SKIPPED_FILES = {"index.html", "uv.lock", ".gitignore"}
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
    "docs": "Podklady",
    "docs/pozorovani": "Pozorování",
    "docs/gramatika": "Gramatika",
    "docs/hypotezy_agenti": "Hypotézy agentů",
    "docs/reserse": "Rešerše",
    "docs/popisky": "Popisky",
    "docs/clanky": LAST_SECTION,
}
MANIFEST_SECTION = "Korpusy"
PINNED_DOCUMENTS = [
    "KARTA.md",
    "RUKOPIS.md",
    "DIVNE.md",
    "ZMENY.md",
    "ZNACKY.md",
    "SYSTEM.md",
    "VLASTNOSTI.md",
    "HYPOTEZY.md",
    "SIFRA.md",
    "PISARI.md",
    "TODO.md",
    "EXPERIMENTY.md",
    "docs/FAKTA.md",
    "docs/log.md",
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
    "data/JAZYKY.md",
]
HOME_CARDS = [
    ("RUKOPIS.md", "Rukopis", "historie, znaky, přepis"),
    ("DIVNE.md", "Co je na rukopisu divné", "vypadá to jako jazyk, šifra i nesmysl, a není to nic z toho"),
    ("ZMENY.md", "Co je nového", "výsledky podle data, nejnovější nahoře"),
    ("VLASTNOSTI.md", "Vlastnosti", "co text dělá a nedělá"),
    ("HYPOTEZY.md", "Hypotézy", "co to není, co to může být a proč"),
    ("SIFRA.md", "Vlastnosti šifry", "co by šifra musela umět: jednotka, stav, klíč, pořadí"),
    ("PISARI.md", "Písaři", "pět rukou a čím se liší"),
    ("ZNACKY.md", "Řada značek", "f57v, f49v, f66r: zapsané nastavení pomůcky? pracovní spis"),
    ("SYSTEM.md", "Jak měříme", "korpusy, míry, tabulky a stroje: jedna cesta měření"),
    ("TODO.md", "Co dál", "otevřené otázky a plány"),
    ("EXPERIMENTY.md", "Experimenty", "všechny pokusy a jak dopadly"),
    ("docs/FAKTA.md", "Tabulky měření", "čísla ke každému tvrzení"),
    ("docs/log.md", "Log", "vyprávění po nocích a záznamy měření"),
    ("docs/pozorovani/SOUHRN.md", "Pozorování", "čtení rukopisu po částech"),
]

MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])
PATH_LIKE = re.compile(r"^[\w.~/-]+$")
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
    "ZNACKY.md",
    "ZMENY.md",
    "VLASTNOSTI.md",
    "HYPOTEZY.md",
    "SIFRA.md",
    "PISARI.md",
    "TODO.md",
    "EXPERIMENTY.md",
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
CODE = re.compile(r"(?<![\w/.-])(M\d{1,2}b?|[A-PSTW]\d{1,2})(?![\w-])")
FOLIO = re.compile(r"(?<![\w/.-])(f\d{1,3}[rv]\d?)(?!\w)")
SCAN_DIRECTORY = "data/scans"
FACT_ROW = re.compile(r"^\| ([A-P]\d{1,2})\b[^|]*\|([^|]*)\|")
MACHINE_CODE = re.compile(r"\b(M\d{1,2}b?|[FOPWGST]\d{1,2})\b")
MACHINE_RANGE = re.compile(r"\b([FOPWGSTM])(\d{1,2}) až \1(\d{1,2})\b")
SHEET_BEFORE = re.compile(r"(arch|archu|archy|archem|archů|sheet|složk[ay])\s*$")
FACTS_BEFORE = re.compile(r"FAKTA\s*$")
OWN_NUMBER_BEFORE = re.compile(r"(oddíl|oddílu|oddíly|Hypotéza|hypotéza|hypotézy)\s*„?$")
MACHINE_TALK = re.compile(r"stroj|Stroj|pomůck|\b(M\d|O\d|W\d|S[123])\b")
URL_SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
MODULE_DOCSTRING = re.compile(
    r"\A(?:\s*#[^\n]*\n)*\s*[rR]?(\"\"\"|''')(.*?)\1", re.DOTALL
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    Image.MAX_IMAGE_PIXELS = None

    site = Site()
    site.discover_sources()
    site.render_documents()
    site.write_document_pages()
    site.write_file_pages()
    site.write_files_overview()
    site.write_gallery()
    site.write_search_index()
    site.write_assets()
    removed = site.remove_stale_outputs()

    broken = find_broken_references(site.written)
    for page, reference in broken:
        log.info("rozbitý odkaz: %s -> %s", page, reference)

    log.info("dokumentů (md): %d", len(site.documents))
    log.info("stránek souborů: %d", len(site.viewable_files))
    log.info(
        "souborů jen vyjmenovaných: %d",
        len(site.listed_files) - len(site.viewable_files),
    )
    log.info(
        "obrázků v galerii: %d ve %d složkách", len(site.images), len(site.image_dirs())
    )
    log.info("náhledů nově vytvořeno: %d", site.thumbnails_created)
    log.info(
        "odkazů v md na neexistující cíl (vypsány jako text): %d",
        len(site.missing_references),
    )
    log.info("zastaralých souborů v site/ odstraněno: %d", removed)
    log.info(
        "HTML stránek celkem: %d",
        sum(1 for out in site.written if out.endswith(".html")),
    )
    log.info("rozbitých odkazů a obrázků: %d", len(broken))

    if broken:
        raise ValueError(f"{len(broken)} broken references in generated HTML")


class Site:
    def __init__(self) -> None:
        self.documents: list[Document] = []
        self.images: list[str] = []
        self.listed_files: list[str] = []
        self.viewable_files: list[str] = []
        self.targets: dict[str, str] = {}
        self.dir_targets: dict[str, tuple[str, str]] = {}
        self.paths_by_name: dict[str, list[str]] = {}
        self.missing_references: list[tuple[str, str]] = []
        self.linked_codes = 0
        self.linked_folios = 0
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

    def image_dirs(self) -> list[str]:
        return sorted({parent_of(path) for path in self.images}, key=natural_key)

    def file_dirs(self) -> list[str]:
        return sorted({parent_of(path) for path in self.listed_files}, key=natural_key)

    def render_documents(self) -> None:
        self.index_codes()
        for document in self.documents:
            self.render_document(document)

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

    def scan_of(self, folio: str) -> str | None:
        """
        The scan that shows a page of the manuscript; parts of foldouts are on the scan of the whole leaf.
        """
        for name in [*SCANS.get(folio, []), folio, folio.rstrip("0123456789")]:
            path = f"{SCAN_DIRECTORY}/{name}.jpg"
            if (ROOT / path).is_file():
                return path

        return None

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

                    link = f'<a class="folio" href="{relative_href(document.out, scan)}" target="_blank" title="sken {posixpath.basename(scan)}">{name}</a>'
                    self.linked_folios += 1
                else:
                    target = self.code_target(document, name, child.content[: found.start()], context)
                    if target is None:
                        continue

                    out, anchor, title = target
                    link = f'<a class="ref" href="{relative_href(document.out, out, anchor)}" title="{html.escape(title, quote=True)}">{name}</a>'
                    self.linked_codes += 1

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

    def render_document(self, document: Document) -> None:
        text = (ROOT / document.source).read_text(encoding="utf-8")
        tokens = MARKDOWN.parse(text)
        used_slugs: set[str] = set()
        stem = posixpath.basename(document.source).removesuffix(".md")
        preamble = SearchSection(heading="", anchor="")
        sections = [preamble]
        heading_inline: Token | None = None
        first_cells: set[int] = set()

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
                row = re.match(r"([A-P]\d{1,2})\b", cell.content) if cell is not None and cell.type == "inline" else None
                if row and row.group(1) in self.facts:
                    token.attrSet("id", row.group(1))
                    first_cells.add(id(cell))

            elif token.type == "inline":
                if token is not heading_inline:
                    sections[-1].texts.append(plain_text(token))
                self.rewrite_references(document, token)
                if token is not heading_inline and id(token) not in first_cells:
                    self.link_codes(document, token)

            elif token.type in ("fence", "code_block"):
                sections[-1].texts.append(token.content)

        first = document.headings[0] if document.headings else None
        document.title = first.text if first and first.level == 1 else stem
        preamble.heading = f"{document.source} — {document.title}"
        document.sections = sections
        document.body = wrap_tables(
            MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
        ).replace("<blockquote>\n<p>!! ", '<blockquote class="alert">\n<p>')

    def rewrite_references(self, document: Document, inline: Token) -> None:
        inside_link = False
        for child in inline.children or []:
            if child.type == "link_open":
                inside_link = True
                self.rewrite_link(document, child)
            elif child.type == "link_close":
                inside_link = False
            elif child.type == "image":
                self.rewrite_image(document, child)
            elif child.type == "code_inline" and not inside_link:
                self.link_code_path(document, child)

    def rewrite_link(self, document: Document, link: Token) -> None:
        reference = str(link.attrGet("href") or "")
        if URL_SCHEME.match(reference) or reference.startswith("#"):
            return

        path, _, fragment = reference.partition("#")
        target = self.resolve_reference(document, unquote(path))
        if target is None:
            self.missing_references.append((document.source, reference))
            link.attrs.pop("href")
            link.attrSet("class", "missing")
            link.attrSet("title", "Cíl odkazu v projektu neexistuje")
            return

        target_out, target_fragment = target
        link.attrSet(
            "href", relative_href(document.out, target_out, fragment or target_fragment)
        )

    def rewrite_image(self, document: Document, image: Token) -> None:
        reference = str(image.attrGet("src") or "")
        if URL_SCHEME.match(reference):
            return

        target = self.resolve_reference(document, unquote(reference))
        if target is None:
            self.missing_references.append((document.source, reference))
            image.type = "text"
            image.content = f"[obrázek chybí: {reference}]"
            return

        source = target[0]
        if suffix_of(source) == ".svg" and "<a " in (ROOT / source).read_text(encoding="utf-8"):
            image.type = "html_inline"
            image.content = self.inline_diagram(document, source)
            return

        if (
            suffix_of(source) != ".svg"
            and (ROOT / source).is_file()
            and (ROOT / source).stat().st_size > ARTICLE_IMAGE_BYTES
        ):
            preview, _, _ = self.make_thumbnail(source, ARTICLE_IMAGE_SIZE, "p")
            image.attrSet("data-full", relative_href(document.out, source))
            source = preview
        image.attrSet("src", relative_href(document.out, source))
        image.attrSet("loading", "lazy")

    def inline_diagram(self, document: Document, source: str) -> str:
        """
        An SVG with links goes into the page itself (links inside an <img> do not work); its links are
        paths from the project root and are rewritten and checked like the links of the text.
        """

        def rewritten(found: re.Match) -> str:
            path, _, fragment = found.group(1).partition("#")
            target = self.resolve_reference(document, unquote(path))
            if target is None:
                self.missing_references.append((source, found.group(1)))
                return 'class="missing"'
            return f'href="{relative_href(document.out, target[0], fragment or target[1])}"'

        return re.sub(r'href="(?!#)([^"]+)"', rewritten, (ROOT / source).read_text(encoding="utf-8"))

    def link_code_path(self, document: Document, code: Token) -> None:
        content = code.content
        if not PATH_LIKE.match(content) or not ("." in content or "/" in content):
            return

        target = self.resolve_reference(document, content)
        if target is None:
            return

        href = relative_href(document.out, target[0], target[1])
        code.type = "html_inline"
        code.content = (
            f'<a class="path" href="{href}"><code>{html.escape(content)}</code></a>'
        )

    def resolve_reference(
        self, document: Document, reference: str
    ) -> tuple[str, str] | None:
        """
        Find the generated page (or original file) a path written in a document points to.

        Tries the path from the project root, then relative to the document, then
        as a unique path suffix (documents usually name scripts by bare filename).

        Returns:
            Output path from the project root and a fragment, or None when nothing fits.
        """
        cleaned = reference.rstrip("/")
        if not cleaned:
            return None

        candidates = [
            posixpath.normpath(cleaned),
            posixpath.normpath(posixpath.join(parent_of(document.source), cleaned)),
        ]
        for candidate in candidates:
            if candidate in self.targets:
                return self.targets[candidate], ""
            if candidate in self.dir_targets:
                return self.dir_targets[candidate]

        same_name = self.paths_by_name.get(posixpath.basename(cleaned), [])
        matching = [
            path
            for path in same_name
            if path == cleaned or path.endswith("/" + cleaned)
        ]
        if len(matching) == 1:
            return self.targets[matching[0]], ""

        return None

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
        for directory in self.file_dirs():
            paths = [path for path in self.listed_files if parent_of(path) == directory]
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
        for directory in self.image_dirs():
            paths = sorted(
                (path for path in self.images if parent_of(path) == directory),
                key=natural_key,
            )
            out = gallery_out_path(directory)
            figures = "".join(self.render_thumbnail(out, path) for path in paths)
            total = sum((ROOT / path).stat().st_size for path in paths)
            summary = f"{len(paths)} obrázků · {format_size(total)}"
            body = (
                f'<p class="crumbs"><a href="{relative_href(out, index_out)}">Galerie</a></p>'
                f"<h1>{html.escape(directory)}/</h1>"
                f'<p class="meta">{summary} · kliknutím zvětšit, šipkami listovat, Esc zavřít</p>'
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

    def render_thumbnail(
        self, page_out: str, path: str, with_caption: bool = True
    ) -> str:
        thumbnail, width, height = self.make_thumbnail(path)
        name = html.escape(posixpath.basename(path))
        caption = f"<span>{name}</span>" if with_caption else ""
        return (
            f'<a class="thumb" href="{relative_href(page_out, path)}" data-caption="{html.escape(path)}">'
            f'<img loading="lazy" src="{relative_href(page_out, thumbnail)}" width="{width}" height="{height}" '
            f'alt="{name}">{caption}</a>'
        )

    def make_thumbnail(
        self, path: str, size: tuple[int, int] = THUMBNAIL_SIZE, folder: str = "t"
    ) -> tuple[str, int, int]:
        """
        Create a small JPEG preview of an image unless an up-to-date one exists.

        Returns:
            Output path of the preview from the project root, its width and height.
        """
        if suffix_of(path) == ".svg":
            return path, size[0], size[1]

        out = f"{SITE_DIR}/{folder}/{path}.jpg"
        self.written.add(out)
        source_file = ROOT / path
        thumbnail_file = ROOT / out
        if (
            thumbnail_file.exists()
            and thumbnail_file.stat().st_mtime >= source_file.stat().st_mtime
        ):
            with Image.open(thumbnail_file) as existing:
                return out, existing.width, existing.height

        thumbnail_file.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(source_file) as image:
            image.draft("RGB", size)
            preview = image.convert("RGB")
            preview.thumbnail(size)
            preview.save(thumbnail_file, "JPEG", quality=80, optimize=True)

        self.thumbnails_created += 1
        return out, preview.width, preview.height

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
        page = PAGE_TEMPLATE.format(
            title=html.escape(full_title),
            root=root_prefix,
            navigation=self.render_navigation(out),
            classes="content wide" if wide else "content",
            toc=toc,
            body=body,
        )
        self.write_text(out, page)

    def render_navigation(self, page_out: str) -> str:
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

    def write_text(self, out: str, content: str) -> None:
        self.written.add(out)
        file = ROOT / out
        if file.exists() and file.read_text(encoding="utf-8") == content:
            return

        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")

    def remove_stale_outputs(self) -> int:
        removed = 0
        site_root = ROOT / SITE_DIR
        for file in sorted(site_root.rglob("*"), reverse=True):
            if file.is_file() and file.relative_to(ROOT).as_posix() not in self.written:
                file.unlink()
                removed += 1
            elif file.is_dir() and not any(file.iterdir()):
                file.rmdir()

        return removed


def find_project_files() -> list[str]:
    found = []
    for file in ROOT.rglob("*"):
        relative = file.relative_to(ROOT)
        if (
            ".sync-conflict-" in file.name
            or not file.is_file()
            or SKIPPED_DIRS & set(relative.parts)
            or relative.as_posix() in SKIPPED_FILES
        ):
            continue

        found.append(relative.as_posix())

    return sorted(found, key=natural_key)


def document_out_path(source: str) -> str:
    if source == HOME_SOURCE:
        return "index.html"

    return f"{SITE_DIR}/d/{source.removesuffix('.md')}.html"


def gallery_out_path(directory: str) -> str:
    return f"{SITE_DIR}/g/{slugify(directory)}.html"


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


def append_permalink(heading_inline: Token, anchor: str) -> None:
    permalink = Token("html_inline", "", 0)
    permalink.content = (
        f' <a class="anchor" href="#{anchor}" title="Odkaz na tento nadpis">#</a>'
    )
    heading_inline.children = [*(heading_inline.children or []), permalink]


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


def find_broken_references(written: set[str]) -> list[tuple[str, str]]:
    """
    Check every href and src in the generated HTML against the filesystem.

    Returns:
        Pairs of (page, reference) whose target file or anchor does not exist.
    """
    pages: dict[str, ReferenceCollector] = {}
    for out in sorted(written):
        if out.endswith(".html"):
            collector = ReferenceCollector()
            collector.feed((ROOT / out).read_text(encoding="utf-8"))
            pages[out] = collector

    broken = []
    for out, collector in pages.items():
        for reference in collector.references:
            if URL_SCHEME.match(reference):
                continue

            path, _, fragment = reference.partition("#")
            target = (
                posixpath.normpath(
                    posixpath.join(posixpath.dirname(out), unquote(path))
                )
                if path
                else out
            )
            if target.startswith("..") or not (ROOT / target).exists():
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
class Document:
    source: str
    out: str
    title: str = ""
    body: str = ""
    headings: list[Heading] = field(default_factory=list)
    sections: list[SearchSection] = field(default_factory=list)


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
article img { display: block; max-width: 100%; height: auto; margin: 1rem auto; cursor: zoom-in;
  border: 1px solid var(--line); border-radius: 4px; }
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
#ui-lightbox { position: fixed; inset: 0; z-index: 20; background: rgba(0,0,0,.93); color: #eee;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  font: .85rem system-ui, sans-serif; }
#ui-lightbox img { max-width: 96vw; max-height: calc(100vh - 4.5rem); object-fit: contain; }
#ui-lightbox p { margin: .6rem 1rem 0; text-align: center; }
#ui-lightbox a { color: #f0c090; }
#ui-lightbox button { position: absolute; background: rgba(255,255,255,.12); color: #fff; border: 0;
  font-size: 1.8rem; width: 3rem; height: 3rem; border-radius: 50%; cursor: pointer; }
#ui-lightbox .close { top: 1rem; right: 1rem; }
#ui-lightbox .prev { left: 1rem; top: 50%; }
#ui-lightbox .next { right: 1rem; top: 50%; }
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
  document.querySelectorAll("article img").forEach((image) => {
    if (image.closest("a.thumb")) return;
    image.addEventListener("click", () => window.open(image.dataset.full || image.src, "_blank"));
  });
  const toc = document.querySelector("details.toc");
  if (toc && window.matchMedia("(max-width: 1150px)").matches) toc.removeAttribute("open");
  const current = side.querySelector("a.current");
  if (current) side.scrollTop = current.offsetTop - side.clientHeight / 2;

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

  const thumbs = Array.from(document.querySelectorAll("a.thumb"));
  if (thumbs.length) {
    const box = document.createElement("div");
    box.id = "ui-lightbox";
    box.hidden = true;
    box.innerHTML = '<button class="close" type="button" title="Zavřít (Esc)">×</button>' +
      '<button class="prev" type="button" title="Předchozí (←)">‹</button>' +
      '<button class="next" type="button" title="Další (→)">›</button><img alt=""><p></p>';
    document.body.appendChild(box);
    const image = box.querySelector("img");
    const caption = box.querySelector("p");
    let shown = 0;

    const show = (i) => {
      shown = (i + thumbs.length) % thumbs.length;
      const link = thumbs[shown];
      image.src = link.href;
      caption.innerHTML = esc(link.dataset.caption) + " · " + (shown + 1) + " / " + thumbs.length +
        ' · <a href="' + link.getAttribute("href") + '" target="_blank">otevřít originál</a>';
      box.hidden = false;
    };
    const close = () => { box.hidden = true; image.removeAttribute("src"); };

    thumbs.forEach((link, i) => link.addEventListener("click", (event) => { event.preventDefault(); show(i); }));
    box.querySelector(".close").addEventListener("click", close);
    box.querySelector(".prev").addEventListener("click", () => show(shown - 1));
    box.querySelector(".next").addEventListener("click", () => show(shown + 1));
    box.addEventListener("click", (event) => { if (event.target === box) close(); });
    document.addEventListener("keydown", (event) => {
      if (box.hidden) return;
      if (event.key === "Escape") close();
      if (event.key === "ArrowLeft") show(shown - 1);
      if (event.key === "ArrowRight") show(shown + 1);
    });
  }
})();
"""


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
