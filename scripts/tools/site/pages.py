"""
Pages of the site: the frame every page is written into, the menu at the side, the index of the search, the assets,
and the writing of files only when their text changed.
"""

from __future__ import annotations

import html
import json
import posixpath
import unicodedata
from pathlib import Path
from urllib.parse import quote

from tools.site import config
from tools.site.config import SITE_DIR
from tools.site.paths import parent_of
from tools.site.paths import sha256_of
from tools.site.config import SITE_NAME
from tools.site.config import CACHE_FILE
from tools.site.markdown import Document
from tools.site.paths import natural_key
from tools.site.config import LAST_SECTION
from tools.site.paths import relative_href
from tools.site.config import TOC_MAX_LEVEL
from tools.site.config import SECTION_TITLES
from tools.site.markdown import SearchSection
from tools.site.config import MANIFEST_SECTION
from tools.site.config import PINNED_DOCUMENTS

ASSETS = Path(__file__).resolve().parent / "assets"
STYLE = (ASSETS / "style.css").read_text(encoding="utf-8")
SCRIPT = (ASSETS / "site.js").read_text(encoding="utf-8")


class Pages:
    """
    The part of the site that puts pages together and writes them.
    """

    def add_search_page(self, out: str, title: str, sections: list[SearchSection]) -> None:
        page_index = len(self.search_pages)
        self.search_pages.append({"u": quote(out), "t": title})
        for section in sections:
            text = unicodedata.normalize("NFC", " ".join(" ".join(section.texts).split()))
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
        self.write_text(f"{SITE_DIR}/a/search_index.js", f"window.SEARCH_INDEX={payload};\n")

    def write_assets(self) -> None:
        self.write_text(f"{SITE_DIR}/a/style.css", STYLE)
        self.write_text(f"{SITE_DIR}/a/site.js", SCRIPT)

    def write_page(self, out: str, title: str, body: str, toc: str = "", wide: bool = False) -> None:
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
            links = "".join(render_navigation_link(page_out, document) for document in documents)
            is_open = position < 2 or any(document.out == page_out for document in documents)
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
        parts.append(f"<details open><summary>Obrázky a soubory</summary>{links}</details>")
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
        file = config.ROOT / out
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
        site_root = config.ROOT / SITE_DIR
        for file in sorted(site_root.rglob("*"), reverse=True):
            if file.is_file() and file.relative_to(config.ROOT).as_posix() not in self.written:
                file.unlink()
                removed += 1
            elif file.is_dir() and not any(file.iterdir()):
                file.rmdir()

        return removed


def render_toc(document: Document) -> str:
    headings = [heading for heading in document.headings if heading.level <= TOC_MAX_LEVEL]
    if headings and headings[0].level == 1 and headings[0].text == document.title:
        headings = headings[1:]
    if len(headings) < 2:
        return ""

    links = "".join(
        f'<a class="l{heading.level}" href="#{heading.anchor}">{html.escape(heading.text)}</a>' for heading in headings
    )
    return f'<details class="toc" open><summary>Obsah stránky</summary><nav>{links}</nav></details>'


def render_navigation_link(page_out: str, document: Document) -> str:
    label = posixpath.basename(document.source).removesuffix(".md")
    current = " class=current" if document.out == page_out else ""
    subtitle = f"<small>{html.escape(document.title)}</small>" if document.title != label else ""
    return f'<a{current} href="{relative_href(page_out, document.out)}">{html.escape(label)}{subtitle}</a>'


def document_sort_key(document: Document) -> tuple[int, int, list[str | int]]:
    titles = list(SECTION_TITLES.values())
    title = section_title(document.source)
    section_rank = titles.index(title) if title in titles else len(titles) + (title == MANIFEST_SECTION)
    if title == LAST_SECTION:
        section_rank = len(titles) + 2
    pinned_rank = (
        PINNED_DOCUMENTS.index(document.source) if document.source in PINNED_DOCUMENTS else len(PINNED_DOCUMENTS)
    )
    return section_rank, pinned_rank, natural_key(document.source)


def section_title(source: str) -> str:
    directory = parent_of(source)
    if directory in SECTION_TITLES:
        return SECTION_TITLES[directory]
    if directory.startswith("data"):
        return MANIFEST_SECTION

    return directory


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
