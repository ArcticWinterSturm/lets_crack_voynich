"""
Paths of the project and of the site, and the small formatting both share.
"""

from __future__ import annotations

import os
import re
import hashlib
import posixpath
import subprocess
import unicodedata
from datetime import datetime
from urllib.parse import quote

import sh

from tools.site import config
from tools.site.config import SITE_DIR
from tools.site.config import HOME_SOURCE
from tools.site.config import SKIPPED_DIRS
from tools.site.config import SKIPPED_FILES
from tools.site.config import IMAGE_SUFFIXES

URL_SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def find_project_files() -> list[str]:
    """
    Every file of the project, without the folders in `SKIPPED_DIRS` and the site itself (not entered at all)
    and the copies Syncthing leaves behind.
    """
    found = []
    for directory, subdirectories, files in os.walk(config.ROOT):
        subdirectories[:] = [
            name
            for name in subdirectories
            if name not in SKIPPED_DIRS and not (name == SITE_DIR and directory == str(config.ROOT))
        ]
        prefix = os.path.relpath(directory, config.ROOT).replace(os.sep, "/") + "/"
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


def find_repository_files(*paths: str) -> set[str]:
    """
    The files and the files under the folders given that GitHub shows once the work is committed: tracked, or new
    and not ignored. Fails when the project is not a git checkout.
    """
    git = sh.git.bake("--no-pager", "-C", str(config.ROOT), _tty_out=False)
    listed = str(git("ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *paths))
    return {path for path in listed.split("\0") if path}


def find_committed_files(folders: list[str]) -> set[str]:
    git = sh.git.bake("--no-pager", "-C", str(config.ROOT), _tty_out=False)
    listed = str(git("ls-tree", "-r", "-z", "--name-only", "HEAD", "--", *folders))
    return {path for path in listed.split("\0") if path}


def find_creation_time(path: str) -> datetime:
    """
    When the committed file came into the project: the author date of the oldest commit that added it, across moves.
    """
    # subprocess, not sh: this runs in threads, and sh forks in Python code, which may deadlock the child there.
    added = subprocess.run(
        ["git", "--no-pager", "-C", str(config.ROOT), "log", "--follow", "--diff-filter=A", "--format=%aI", "--", path],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.split()
    return datetime.fromisoformat(added[-1])


def group_by_folder(paths: list[str]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for path in paths:
        groups.setdefault(parent_of(path), []).append(path)

    return groups


def file_signature(path: str) -> tuple[int, int]:
    stats = (config.ROOT / path).stat()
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


def dir_anchor(directory: str) -> str:
    return "d-" + slugify(directory)


def is_image(path: str) -> bool:
    return suffix_of(path) in IMAGE_SUFFIXES


def relative_href(page_out: str, target_out: str, fragment: str = "") -> str:
    relative = posixpath.relpath(target_out, posixpath.dirname(page_out) or ".")
    return quote(relative) + (f"#{quote(fragment)}" if fragment else "")


def parent_of(path: str) -> str:
    return posixpath.dirname(path) or "."


def suffix_of(path: str) -> str:
    return posixpath.splitext(path)[1].lower()


def natural_key(path: str) -> list[str | int]:
    return [int(piece) if piece.isdigit() else piece.lower() for piece in re.split(r"(\d+)", path)]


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


def format_size(size: int) -> str:
    for limit, unit in ((1e9, "GB"), (1e6, "MB"), (1e3, "kB")):
        if size >= limit:
            return f"{size / limit:.1f} {unit}".replace(".", ",")

    return f"{size} B"


def format_time(timestamp: float) -> str:
    moment = datetime.fromtimestamp(timestamp)
    return f"{moment.day}. {moment.month}. {moment.year} {moment:%H:%M}"
