"""
Documents: render the markdown of every document (in workers, from the cache when nothing it depends on changed) and
write the pages of documents and of the other files of the project.
"""

from __future__ import annotations

import re
import html
import posixpath

from markdown_it.token import Token

from tools.site import config
from tools.site import workers
from tools.site import directives
from tools.site.config import SITE_DIR
from tools.site.markdown import folded
from tools.site.paths import parent_of
from tools.site.paths import sha256_of
from tools.site.paths import suffix_of
from tools.site.markdown import Heading
from tools.site.pages import render_toc
from tools.site.paths import dir_anchor
from tools.site.config import HOME_CARDS
from tools.site.markdown import Document
from tools.site.markdown import ImageUse
from tools.site.markdown import MARKDOWN
from tools.site.paths import format_size
from tools.site.paths import format_time
from tools.site.paths import natural_key
from tools.site.paths import unique_slug
from tools.site.config import HOME_SOURCE
from tools.site.config import FACTS_SOURCE
from tools.site.markdown import plain_text
from tools.site.paths import relative_href
from tools.site.markdown import wrap_tables
from tools.site.paths import file_signature
from tools.site.config import TABLE_SUFFIXES
from tools.site.paths import group_by_folder
from tools.site.config import MACHINES_SOURCE
from tools.site.markdown import SearchSection
from tools.site.markdown import describe_file
from tools.site.config import EXPERIMENTS_SOURCE
from tools.site.markdown import RenderedDocument
from tools.site.markdown import append_permalink
from tools.site.config import ARTICLE_IMAGE_BYTES
from tools.site.markdown import render_delimited_table

CAPTION_SLOT = re.compile("\x02(\\d+)\x03")


class Documents:
    """
    The part of the site that renders and writes documents and the pages of files.
    """

    def render_documents(self) -> None:
        """
        Render the markdown of every document whose text or whose surroundings (`render_fingerprint`)
        changed since the last build, in the workers; take the others from the cache. The captions under
        pictures name things found only after all documents are read, so they are filled in afterwards for
        every document.
        """
        self.index_codes()
        fingerprint = self.render_fingerprint()
        keys = [self.document_key(document, fingerprint) for document in self.documents]
        stale = [
            position
            for position, document in enumerate(self.documents)
            if self.cache.documents.get(document.source, (None, None))[0] != keys[position]
        ]
        rendered = dict(zip(stale, workers.map_in_workers(self, render_in_worker, stale)))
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
        file and folder of the project leads (links, bare file names, scans of pages, data on GitHub), the codes and
        claims of the register of facts and the page of machines (codes), the SVGs that go inline and which pictures
        are shown as previews.
        """
        svgs = [(path, *file_signature(path)) for path in self.images if suffix_of(path) == ".svg"]
        previewed = [
            path
            for path in self.images
            if suffix_of(path) != ".svg" and (config.ROOT / path).stat().st_size > ARTICLE_IMAGE_BYTES
        ]
        machines = (config.ROOT / MACHINES_SOURCE).read_bytes() if (config.ROOT / MACHINES_SOURCE).is_file() else b""
        state = (
            sorted(self.targets.items()),
            sorted(self.dir_targets.items()),
            sorted(self.github_targets.items()),
            svgs,
            previewed,
            sorted(self.facts.items()),
            machines,
        )
        return sha256_of(repr(state).encode())

    def document_key(self, document: Document, fingerprint: str) -> tuple[str, str, str]:
        """
        The key of the rendered markdown of a document: its text, its surroundings, and its directives.
        """
        source = (config.ROOT / document.source).read_bytes()
        return sha256_of(source), fingerprint, directives.key_of(document.source, source.decode("utf-8"))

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

    def render_document(self, document: Document) -> RenderedDocument:
        """
        Render the markdown of a fresh document. Nothing of the site changes: what the document tells about
        the others (the pictures it uses, links to nowhere, captions to fill in) comes back in the record.
        """
        self.rendering = RenderedDocument()
        text = (config.ROOT / document.source).read_text(encoding="utf-8")
        tokens = directives.expand(document.source, MARKDOWN.parse(text))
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
                sections.append(SearchSection(heading=heading.text, anchor=heading.anchor))
                append_permalink(heading_inline, heading.anchor)

            elif token.type == "tr_open" and document.source == FACTS_SOURCE:
                cell = tokens[position + 2] if position + 2 < len(tokens) else None
                row = (
                    re.match(r"([A-P]\d{1,3})\b", cell.content) if cell is not None and cell.type == "inline" else None
                )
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
        document.body = (
            wrap_tables(MARKDOWN.renderer.render(folded(tokens), MARKDOWN.options, {}))
            .replace("<blockquote>\n<p>!! ", '<blockquote class="alert">\n<p>')
            .replace("<blockquote>\n<p>++ ", '<blockquote class="confirmed">\n<p>')
            .replace("<blockquote>\n<p>?? ", '<blockquote class="hypothesis">\n<p>')
        )

        record = self.rendering
        record.title = document.title
        record.body = document.body
        record.headings = document.headings
        record.sections = document.sections
        return record

    def index_experiments(self) -> None:
        for document in self.documents:
            if document.source != EXPERIMENTS_SOURCE:
                continue

            for heading, section in zip(document.headings, document.sections[1:]):
                if heading.level == 3:
                    self.experiments.append((heading, " ".join(section.texts)))

    def write_document_pages(self) -> None:
        for document in self.documents:
            toc = render_toc(document)
            meta = self.render_source_meta(document.out, document.source)
            body = document.body
            if document.source == HOME_SOURCE:
                body = self.render_home_cards(document.out) + body

            self.write_page(document.out, document.title, meta + body, toc=toc)
            self.add_search_page(document.out, f"{document.source} — {document.title}", document.sections)

    def render_home_cards(self, page_out: str) -> str:
        cards = [(self.targets[source], label, note) for source, label, note in HOME_CARDS if source in self.targets]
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
                f"{len(self.listed_files)} skriptů a nástrojů",
            )
        )
        items = "".join(
            f'<a class="card" href="{relative_href(page_out, out)}"><strong>{html.escape(label)}</strong>'
            f"<span>{html.escape(note)}</span></a>"
            for out, label, note in cards
        )
        return f'<div class="cards">{items}</div>'

    def render_source_meta(self, page_out: str, source: str) -> str:
        stats = (config.ROOT / source).stat()
        return (
            f'<p class="meta">Zdroj: <a href="{relative_href(page_out, source)}">{html.escape(source)}</a>'
            f" · {format_size(stats.st_size)} · poslední změna {format_time(stats.st_mtime)}</p>"
        )

    def write_file_pages(self) -> None:
        for path in self.viewable_files:
            out = self.targets[path]
            text = (config.ROOT / path).read_text(encoding="utf-8", errors="replace")
            delimiter = TABLE_SUFFIXES.get(suffix_of(path))
            content = render_delimited_table(text, delimiter) if delimiter else f"<pre>{html.escape(text)}</pre>"
            back = f'<p class="crumbs"><a href="{relative_href(out, SITE_DIR + "/soubory.html", dir_anchor(parent_of(path)))}">Soubory</a> / {html.escape(parent_of(path))}</p>'
            heading = f"<h1>{html.escape(posixpath.basename(path))}</h1>"
            body = back + heading + self.render_source_meta(out, path) + content

            self.write_page(out, path, body, wide=True)
            description = describe_file(path)
            self.add_search_page(out, path, [SearchSection(heading=path, anchor="", texts=[description])])

    def write_files_overview(self) -> None:
        out = f"{SITE_DIR}/soubory.html"
        parts = [
            "<h1>Soubory</h1>",
            '<p class="meta">Skripty, testy a nástroje. Malé textové soubory mají vlastní stránku, ostatní jsou jen '
            "vyjmenované s odkazem na originál. Data (<code>data/</code>) tu nejsou, odkazy na ně vedou na GitHub.</p>",
            '<input id="ui-filter" type="search" placeholder="Filtrovat podle názvu…">',
        ]
        by_directory = group_by_folder(self.listed_files)
        for directory in self.file_dirs():
            paths = by_directory[directory]
            total = sum((config.ROOT / path).stat().st_size for path in paths)
            rows = "".join(self.render_file_row(out, path) for path in sorted(paths, key=natural_key))
            parts.append(
                f'<details class="dir" id="{dir_anchor(directory)}"><summary><strong>{html.escape(directory)}/</strong>'
                f" <span>{len(paths)} souborů · {format_size(total)}</span></summary>"
                f'<div class="tw"><table class="files"><thead><tr><th>soubor</th><th>velikost</th>'
                f"<th>změněno</th><th>popis</th></tr></thead><tbody>{rows}</tbody></table></div></details>"
            )

        self.write_page(out, "Soubory", "".join(parts), wide=True)

    def render_file_row(self, page_out: str, path: str) -> str:
        stats = (config.ROOT / path).stat()
        name = posixpath.basename(path)
        note = describe_file(path) if path in self.viewable_files else "jen odkaz na originál"
        return (
            f'<tr data-name="{html.escape(name.lower())}">'
            f'<td><a href="{relative_href(page_out, self.targets[path])}">{html.escape(name)}</a></td>'
            f'<td class="num">{format_size(stats.st_size)}</td><td class="num">{format_time(stats.st_mtime)}</td>'
            f"<td>{html.escape(note)}</td></tr>"
        )


def render_in_worker(position: int) -> RenderedDocument:
    document = workers.WORKER_SITE.documents[position]
    return workers.WORKER_SITE.render_document(Document(source=document.source, out=document.out))
