"""
The site being built: every file of the project and what the generated pages need to know about it. The work is
split by subject into the classes `Site` is made of; they share the state set up here.
"""

from __future__ import annotations

import posixpath
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

from tools.site import config
from tools.site.links import Links
from tools.site.pages import Pages
from tools.site.scans import Scans
from tools.site.config import DATA_DIR
from tools.site.config import SITE_DIR
from tools.site.gallery import Gallery
from tools.site.paths import parent_of
from tools.site.paths import suffix_of
from tools.site.cache import BuildCache
from tools.site.markdown import Heading
from tools.site.pages import MenuFolder
from tools.site.pages import build_menu
from tools.site.paths import dir_anchor
from tools.site.config import CACHE_FILE
from tools.site.markdown import Document
from tools.site.markdown import ImageUse
from tools.site.paths import natural_key
from tools.site.previews import Previews
from tools.site.config import GITHUB_FILE
from tools.site.scans import LocatedLocus
from tools.site.documents import Documents
from tools.site.config import GITHUB_FOLDER
from tools.site.config import TEXT_SUFFIXES
from tools.site.link_check import LinkCheck
from tools.site.paths import image_out_path
from tools.site.config import IMAGE_SUFFIXES
from tools.site.paths import gallery_out_path
from tools.site.pages import document_sort_key
from tools.site.paths import document_out_path
from tools.site.paths import find_creation_time
from tools.site.paths import find_project_files
from tools.site.config import MAX_VIEWABLE_BYTES
from tools.site.markdown import RenderedDocument
from tools.site.paths import find_committed_files
from tools.site.paths import find_repository_files

GIT_WORKERS = 8


class Site(Documents, Links, LinkCheck, Scans, Gallery, Previews, Pages):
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
        self.github_targets: dict[str, str] = {}
        self.menu: list[MenuFolder] = []
        self.paths_by_name: dict[str, list[str]] = {}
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
        """
        Find every file of the project and what its link leads to: a document to its page, a picture to its page in
        the gallery, a small text file to its page, another file to itself. Files under `DATA_DIR` other than
        pictures, the files of `config.GIT_ONLY_FILES` and everything under `config.GIT_ONLY_DIRS` get no page;
        a link to them leads to GitHub.

        Raises:
            ValueError: `config.GIT_ONLY_FILES` names a file that does not exist.
        """
        sources = find_project_files()
        missing_git_only = sorted(set(config.GIT_ONLY_FILES) - set(sources))
        if missing_git_only:
            raise ValueError(f"config.GIT_ONLY_FILES names files that do not exist: {', '.join(missing_git_only)}")

        off_site = [path for path in sources if is_off_site(path)]
        if off_site:
            self.link_to_github(off_site)

        for path in sources:
            suffix = suffix_of(path)
            if is_off_site(path):
                continue

            self.paths_by_name.setdefault(posixpath.basename(path), []).append(path)
            self.targets[path] = path

            if suffix == ".md":
                self.documents.append(Document(source=path, out=document_out_path(path)))
                self.targets[path] = document_out_path(path)
                continue

            if suffix in IMAGE_SUFFIXES:
                self.images.append(path)
                self.targets[path] = image_out_path(path)
                continue

            self.listed_files.append(path)
            is_small = (config.ROOT / path).stat().st_size <= MAX_VIEWABLE_BYTES
            if suffix in TEXT_SUFFIXES and is_small:
                self.viewable_files.append(path)
                self.targets[path] = f"{SITE_DIR}/f/{path}.html"

        self.documents.sort(key=document_sort_key)
        self.menu = build_menu(self.documents, self.find_creation_times())
        missing_writers = sorted(
            {script for _, _, scripts in config.IMAGE_ORIGINS for script in scripts} - set(self.targets)
        )
        if missing_writers:
            raise ValueError(f"config.IMAGE_ORIGINS names scripts that do not exist: {', '.join(missing_writers)}")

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

    def find_creation_times(self) -> dict[str, datetime]:
        """
        When each document of `NEWEST_FIRST_FOLDERS` came into the project. Git answers in ~0.4 s a file, so a
        committed file is asked once (in parallel) and kept in the cache under its path; a file not committed yet is
        new now.
        """
        sources = [
            document.source for document in self.documents if parent_of(document.source) in config.NEWEST_FIRST_FOLDERS
        ]
        if not sources:
            return {}

        in_head = find_committed_files(sorted({parent_of(source) for source in sources}))
        committed = [source for source in sources if source in in_head]
        unknown = [source for source in committed if source not in self.cache.created]
        with ThreadPoolExecutor(max_workers=GIT_WORKERS) as pool:
            asked = dict(zip(unknown, pool.map(find_creation_time, unknown)))
        self.next_cache.created = {source: self.cache.created.get(source) or asked[source] for source in committed}

        now = datetime.now().astimezone()
        return {source: self.next_cache.created.get(source, now) for source in sources}

    def link_to_github(self, off_site: list[str]) -> None:
        """
        A file off the site that git would show on GitHub leads there, and so does every folder above it under
        `DATA_DIR`; a file git would not show (ignored, a cache or a big output) leads nowhere, so a link to it is
        a link to a missing target.
        """
        shown = find_repository_files(DATA_DIR, *config.GIT_ONLY_DIRS, *sorted(config.GIT_ONLY_FILES))
        for path in off_site:
            if path not in shown:
                continue

            self.github_targets[path] = GITHUB_FILE + path
            self.paths_by_name.setdefault(posixpath.basename(path), []).append(path)
            if not (is_data(path) or is_git_only_dir(path)):
                continue

            folder = parent_of(path)
            while folder != "." and folder not in self.github_targets:
                self.github_targets[folder] = GITHUB_FOLDER + folder
                folder = parent_of(folder)

    def file_dirs(self) -> list[str]:
        return sorted({parent_of(path) for path in self.listed_files}, key=natural_key)

    def save_cache(self) -> None:
        self.next_cache.save(config.ROOT / CACHE_FILE)


def is_off_site(path: str) -> bool:
    if path in config.GIT_ONLY_FILES or is_git_only_dir(path):
        return True
    return is_data(path) and suffix_of(path) not in IMAGE_SUFFIXES


def is_git_only_dir(path: str) -> bool:
    return any(path.startswith(folder + "/") for folder in config.GIT_ONLY_DIRS)


def is_data(path: str) -> bool:
    return path.startswith(DATA_DIR + "/")
