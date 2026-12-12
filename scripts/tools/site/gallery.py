"""
The gallery: a page for every folder of pictures and for every picture, what a picture is and where it comes from,
and the captions under pictures in documents.
"""

from __future__ import annotations

import re
import html
import fnmatch
import posixpath

from tools.site import config
from tools.site.config import SITE_DIR
from tools.site.paths import parent_of
from tools.site.paths import suffix_of
from tools.site.markdown import Heading
from tools.site.markdown import Document
from tools.site.markdown import ImageUse
from tools.site.paths import format_size
from tools.site.paths import natural_key
from tools.site.markdown import PATH_LIKE
from tools.site.config import DERIVED_FROM
from tools.site.config import MAX_ANALYSES
from tools.site.paths import relative_href
from tools.site.scans import SCAN_DIRECTORY
from tools.site.paths import group_by_folder
from tools.site.config import OPEN_GROUP_SIZE
from tools.site.paths import gallery_out_path
from tools.site.config import EXPERIMENTS_SOURCE

FILE_FOLIO = re.compile(r"(f\d{1,3}[rv])(\d*)|fRos")


class Gallery:
    """
    The part of the site that writes the gallery and tells what pictures are.
    """

    def image_dirs(self) -> list[str]:
        return sorted({parent_of(path) for path in self.images}, key=natural_key)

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
        labels = ["folder overview", "page about the folio"]
        for label, group in zip(labels, self.groups_of(image)):
            if group in self.home_pages:
                return label, self.home_pages[group]

        return None

    def render_caption(self, document: Document, image: str, caption: str) -> str:
        parts = [html.escape(caption)] if caption else []
        parts.append(f'<a href="{relative_href(document.out, self.targets[image])}">image in the gallery</a>')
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
                f'<a href="{relative_href(page_out, self.targets[script])}"><code>{posixpath.basename(script)}</code></a>'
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
            parts.append(f"analysis: {links}")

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
        shown_in = {use.anchor for use in self.image_uses.get(image, []) if use.document.source == EXPERIMENTS_SOURCE}
        entries = [heading for heading, _ in self.experiments if heading.anchor in shown_in]
        if not entries:
            names = [*origin_of(image)[1], parent_of(image)]
            key = " ".join(names)
            if key not in self.analyses:
                named = re.compile("|".join(rf"(?<![\w/]){re.escape(name)}/?(?![\w/])" for name in names))
                self.analyses[key] = [heading for heading, text in self.experiments if named.search(text)]
            entries = self.analyses[key]

        return entries if len(entries) <= MAX_ANALYSES else []

    def write_gallery(self) -> None:
        index_out = f"{SITE_DIR}/g/index.html"
        groups = []
        by_directory = group_by_folder(self.images)
        for directory in self.image_dirs():
            paths = sorted(by_directory[directory], key=natural_key)
            out = gallery_out_path(directory)
            self.write_image_pages(paths)
            figures = "".join(self.render_thumbnail(out, path) for path in paths)
            total = sum((config.ROOT / path).stat().st_size for path in paths)
            summary = f"{count_images(len(paths))} · {format_size(total)}"
            body = (
                f'<p class="crumbs"><a href="{relative_href(out, index_out)}">Gallery</a></p>'
                f"<h1>{html.escape(directory)}/</h1>"
                f'<p class="meta">{summary}</p>'
                f"{self.render_folder_origin(out, paths)}"
                f'<div class="gallery">{figures}</div>'
            )
            self.write_page(out, f"Gallery: {directory}", body, wide=True)

            previews = "".join(self.render_thumbnail(index_out, path, with_caption=False) for path in paths[:5])
            groups.append(
                f'<section class="group"><h2><a href="{relative_href(index_out, out)}">{html.escape(directory)}/</a></h2>'
                f'<p class="meta">{summary}</p><div class="gallery preview">{previews}</div></section>'
            )

        intro = f'<h1>Gallery</h1><p class="meta">{len(self.images)} images, grouped by folders.</p>'
        self.write_page(index_out, "Gallery", intro + "".join(groups), wide=True)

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
            f'<p class="crumbs"><a href="{relative_href(out, SITE_DIR + "/g/index.html")}">Gallery</a>'
            f' / <a href="{relative_href(out, gallery_out_path(directory))}">{html.escape(directory)}/</a></p>'
            f"<h1>{name}</h1>"
            f'<p class="meta">{html.escape(path)} · {self.describe_image(path)}'
            f' · <a href="{relative_href(out, path)}">original file</a></p>'
            f'<div class="about">{self.render_descriptions(out, path)}{self.render_origin_section(out, path)}</div>'
            f'<p class="steps">{steps}</p>'
            + self.render_shown_image(out, path, name)
            + self.render_transliteration(out, path)
            + '<div class="about">'
            + self.render_backlinks(out, "Used in", self.image_uses.get(path, []), "No document uses the image.")
            + self.render_backlinks(out, "Mentioned in", self.scan_mentions.get(path, []), "")
            + "</div>"
            + self.render_derived_images(out, path)
        )
        self.write_page(out, path, body, wide=True)

    def describe_image(self, path: str) -> str:
        size = format_size((config.ROOT / path).stat().st_size)
        if suffix_of(path) == ".svg":
            return size

        width, height = self.image_size(path)
        return f"{size} · {width} × {height} px"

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
            return "<h2>What it is</h2><p>No document describes the image.</p>"

        return f'<h2>What it is</h2><ul>{"".join(rows)}</ul>'

    def render_origin_section(self, page_out: str, image: str) -> str:
        parts = self.render_origin(page_out, image)
        if origin_of(image) == ("", []):
            parts.insert(0, "the origin is not written down in the project")

        scans = self.scans_behind.get(image, [])
        if scans:
            links = ", ".join(
                f'<a href="{relative_href(page_out, self.targets[scan])}">{html.escape(posixpath.basename(scan))}</a>'
                for scan in scans
            )
            parts.append(f"{describe_relation_to_scans(image, len(scans))}: {links}")

        rows = "".join(f"<li>{part[0].upper()}{part[1:]}</li>" for part in parts)
        return f"<h2>How it was made</h2><ul>{rows}</ul>"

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
        return f"<h2>Derived images</h2>{groups}"

    def render_folder_origin(self, page_out: str, paths: list[str]) -> str:
        scripts: list[str] = []
        unknown = 0
        for path in paths:
            written_by = origin_of(path)[1]
            unknown += not written_by
            scripts += [script for script in written_by if script not in scripts]

        home = self.home_pages.get(parent_of(paths[0]))
        overview = (
            f' Folder overview: <a href="{relative_href(page_out, home.out)}">{html.escape(home.title)}</a>.'
            if home is not None
            else ""
        )
        if not scripts:
            return f'<p class="meta">The origin of the images of this folder is not written down in the project.{overview}</p>'

        links = ", ".join(
            f'<a href="{relative_href(page_out, self.targets[script])}"><code>{posixpath.basename(script)}</code></a>'
            for script in scripts
        )
        writers = f"The images are written by the script {links}" if len(scripts) == 1 else f"The images are written by the scripts {links}"
        rest = f"; for {unknown} of {len(paths)} images the origin is not written down in the project" if unknown else ""
        return f'<p class="meta">{writers}{rest}.{overview}</p>'

    def render_thumbnail(self, page_out: str, path: str, with_caption: bool = True) -> str:
        thumbnail, width, height = self.make_thumbnail(path)
        name = html.escape(posixpath.basename(path))
        caption = f"<span>{name}</span>" if with_caption else ""
        return (
            f'<a class="thumb" href="{relative_href(page_out, self.targets[path])}" title="{html.escape(path)}">'
            f'<img loading="lazy" src="{relative_href(page_out, thumbnail)}" width="{width}" height="{height}" '
            f'alt="{name}">{caption}</a>'
        )


def origin_of(image: str) -> tuple[str, list[str]]:
    """
    Returns:
        What the picture is when no script of ours drew it, and the scripts that write it; both empty when
        the project does not say.
    """
    for pattern, note, scripts in config.IMAGE_ORIGINS:
        if fnmatch.fnmatchcase(image, pattern):
            return note, scripts

    return "", []


def describe_relation_to_scans(image: str, scan_count: int) -> str:
    scans = "scan" if scan_count == 1 else "scans"
    if image.startswith(SCAN_DIRECTORY + "/"):
        return f"another copy of the {scans}"
    if suffix_of(image) == ".svg":
        return f"a drawing for the {scans}"

    return f"a crop or an edit of the {scans}"


def count_images(count: int) -> str:
    noun = "image" if count == 1 else "images"
    return f"{count} {noun}"


def render_use_link(page_out: str, use: ImageUse) -> str:
    section = f" → {use.heading}" if use.heading and use.heading != use.document.title else ""
    return (
        f'<a href="{relative_href(page_out, use.document.out, use.anchor)}">'
        f"{html.escape(use.document.title + section)}</a>"
    )
