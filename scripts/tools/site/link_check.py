"""
The check of links: every href and src of every generated page against the files and the anchors of the pages.
"""

from __future__ import annotations

import re
import posixpath
from urllib.parse import unquote
from dataclasses import dataclass
from html.parser import HTMLParser

from tools.site import config
from tools.site import workers
from tools.site.paths import URL_SCHEME

SIDE_NAVIGATION = re.compile(r"<nav>.*?</nav>", re.DOTALL)


class LinkCheck:
    """
    The part of the site that collects the anchors and links of the generated pages.
    """

    def collect_references(self) -> dict[str, PageReferences]:
        """
        The anchors and links of every generated page: parsed again, in the workers, only where the text of
        the page changed since the last build. The navigation at the side is the same text on most pages of
        a folder and is parsed once for each text.
        """
        outs = sorted(out for out in self.written if out.endswith(".html"))
        stale = [out for out in outs if self.cache.references.get(out, (None,))[0] != self.pages[out][0]]
        parsed = dict(zip(stale, workers.map_in_workers(self, parse_page, stale)))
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


def parse_page(out: str) -> tuple[set[str], list[str]]:
    """
    Returns:
        The anchors and the links of a generated page, without its navigation at the side.
    """
    text = (config.ROOT / out).read_text(encoding="utf-8")
    navigation = SIDE_NAVIGATION.search(text)
    collector = ReferenceCollector()
    collector.feed(text[: navigation.start()] + text[navigation.end() :])
    return collector.anchors, collector.references


def parse_navigation(navigation: str) -> list[str]:
    collector = ReferenceCollector()
    collector.feed(f"<nav>{navigation}</nav>")
    return collector.references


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
                existing[target] = not target.startswith("..") and (config.ROOT / target).exists()

            if not existing[target]:
                broken.append((out, reference))
            elif fragment and target in pages and unquote(fragment) not in pages[target].anchors:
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
class PageReferences:
    anchors: set[str]
    references: list[str]
