"""
Markdown and its tokens: the parser of the site, folding under [toggle], plain text of inline tokens, and the records
a rendered document is made of.
"""

from __future__ import annotations

import re
import csv
import html
from dataclasses import field
from dataclasses import dataclass

from markdown_it import MarkdownIt
from markdown_it.token import Token

from tools.site import config
from tools.site.paths import suffix_of

MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])
TOGGLE = "[toggle]"
PATH_LIKE = re.compile(r"^[\w.~/-]+$")
MODULE_DOCSTRING = re.compile(r"\A(?:\s*#[^\n]*\n)*\s*[rR]?(\"\"\"|''')(.*?)\1", re.DOTALL)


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


def raw_block(content: str) -> Token:
    token = Token("html_block", "", 0)
    token.content = content
    return token


def append_permalink(heading_inline: Token, anchor: str) -> None:
    permalink = Token("html_inline", "", 0)
    permalink.content = f' <a class="anchor" href="#{anchor}" title="Odkaz na tento nadpis">#</a>'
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

        if (
            token.type == "paragraph_open"
            and tokens[position + 1].content.startswith(TOGGLE)
            and (folded_in_box if token.level else folded_under) is None
        ):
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


def wrap_tables(body: str) -> str:
    return body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")


def render_delimited_table(text: str, delimiter: str) -> str:
    rows = list(csv.reader(text.splitlines(), delimiter=delimiter, quoting=csv.QUOTE_NONE))
    if not rows:
        return "<p>Prázdný soubor.</p>"

    header = "".join(f"<th>{html.escape(cell)}</th>" for cell in rows[0])
    lines = "".join("<tr>" + "".join(f"<td>{html.escape(cell)}</td>" for cell in row) + "</tr>" for row in rows[1:])
    return (
        f'<p class="meta">{len(rows) - 1} řádků</p><div class="tw"><table class="data">'
        f"<thead><tr>{header}</tr></thead><tbody>{lines}</tbody></table></div>"
    )


def describe_file(path: str) -> str:
    if suffix_of(path) != ".py":
        return ""

    match = MODULE_DOCSTRING.match((config.ROOT / path).read_text(encoding="utf-8", errors="replace"))
    if match is None:
        return ""

    lines = [line.strip() for line in match.group(2).strip().splitlines()]
    return lines[0] if lines else ""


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
