"""
{include}, view `oddil`: a section of another page, kept where it is and shown here too (a synced block). The section
runs from the heading with the anchor `kotva` to the next heading of the same or a higher level; its headings move
to the level `uroven` (by default one below the heading the directive stands under), its relative links are written
from the project root, and a line under its heading links the source. Arguments: `stranka` (path from the project
root), `kotva` (anchor of the heading on the site), `uroven`.
"""

from __future__ import annotations

import posixpath
from pathlib import Path

from tools.site.markdown import MARKDOWN
from tools.site.paths import unique_slug
from tools.site.markdown import plain_text
from tools.site.directives.rows import rooted_links
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"stranka", "kotva", "uroven"}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    missing = sorted({"stranka", "kotva"} - set(args))
    if missing:
        raise ValueError(f"{{include}} needs the arguments {', '.join(missing)}")

    return [Path(args["stranka"])]


def render(args: dict, data: dict[Path, str]) -> str:
    page, anchor = args["stranka"], args["kotva"]
    text = data[Path(page)]
    lines = text.split("\n")
    tokens = MARKDOWN.parse(text)
    headings = find_headings(tokens)
    found = [position for position, (_, heading_anchor, _) in enumerate(headings) if heading_anchor == anchor]
    if not found:
        raise ValueError(f"{page} has no heading with the anchor {anchor!r}")

    first = found[0]
    token, _, title = headings[first]
    level = int(token.tag[1])
    following = [other for other, _, _ in headings[first + 1 :] if int(other.tag[1]) <= level]
    start, end = token.map[0], following[0].map[0] if following else len(lines)
    target_level = args.get("uroven", args["_heading_level"] + 1)

    code_lines = {
        number
        for block in tokens
        if block.type in ("fence", "code_block") and block.map
        for number in range(*block.map)
    }
    heading_lines = {}
    for other, _, _ in headings[first:]:
        if other.map[0] >= end:
            break
        if not other.markup.startswith("#"):
            raise ValueError(f"{page}: the section {anchor!r} has an underlined heading; only # headings can move")
        heading_lines[other.map[0]] = int(other.tag[1])

    section = []
    for number in range(start, end):
        line = lines[number]
        if number in heading_lines:
            moved = min(6, max(1, heading_lines[number] + target_level - level))
            line = "#" * moved + line.lstrip()[heading_lines[number] :]
        elif number not in code_lines:
            line = rooted_links(line, page)
        section.append(line)
        if number == start:
            section += ["", f"*zdroj: [{posixpath.basename(page)} → {title}]({page}#{anchor})*"]

    return "\n".join(section).rstrip("\n") + "\n"


def find_headings(tokens: list) -> list[tuple]:
    """
    Every heading with the anchor the site gives it and its plain text, as `Documents.render_document` counts them.
    """
    used: set[str] = set()
    headings = []
    for position, token in enumerate(tokens):
        if token.type == "heading_open":
            title = plain_text(tokens[position + 1])
            headings.append((token, unique_slug(title, used), title))

    return headings
