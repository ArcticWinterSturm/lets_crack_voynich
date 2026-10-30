"""
The cache of the previous build: what is costly to compute again, each under a key of everything its result depends
on. The file holds two pickles, the version of the code first, so that a cache of another version is dropped without
loading records whose classes may have moved.
"""

from __future__ import annotations

import pickle
from pathlib import Path
from dataclasses import field
from datetime import datetime
from dataclasses import dataclass

from tools.site.paths import sha256_of
from tools.site.directives import RENDERERS
from tools.site.markdown import RenderedDocument

PACKAGE = Path(__file__).resolve().parent


def code_version() -> str:
    """
    sha256 of the code every page depends on: this package without its directive renderers (the key of a document
    carries the renderers it uses), its assets, label_pages.py, and the parser of the headers of results the
    renderer {results} imports.
    """
    renderers = {Path(renderer.__file__).resolve() for renderer in RENDERERS.values()}
    files = [
        file
        for file in sorted(PACKAGE.rglob("*"))
        if file.suffix in (".py", ".css", ".js") and "__pycache__" not in file.parts and file not in renderers
    ]
    files.append(PACKAGE.parents[1] / "figures" / "label_pages.py")
    files.append(PACKAGE.parent / "refaktor" / "results_readme.py")
    return sha256_of(
        b"".join(file.relative_to(file.parents[1]).as_posix().encode() + file.read_bytes() for file in files)
    )


@dataclass
class BuildCache:
    """
    What the previous build computed, each value under the key it was computed from (see the README of the
    package). A cache written by another version of the code is not used.
    """

    documents: dict[str, tuple[tuple[str, str, str], RenderedDocument]] = field(default_factory=dict)
    written: dict[str, str] = field(default_factory=dict)
    references: dict[str, tuple[str, set[str], list[str]]] = field(default_factory=dict)
    navigations: dict[str, list[str]] = field(default_factory=dict)
    images: dict[str, tuple[tuple[int, int], tuple[int, int]]] = field(default_factory=dict)
    created: dict[str, datetime] = field(default_factory=dict)

    @classmethod
    def load(cls, file: Path) -> BuildCache:
        if not file.exists():
            return cls()

        with file.open("rb") as stream:
            if pickle.load(stream) != code_version():
                return cls()

            return pickle.load(stream)

    def save(self, file: Path) -> None:
        file.parent.mkdir(parents=True, exist_ok=True)
        partial = file.with_suffix(".partial")
        with partial.open("wb") as stream:
            pickle.dump(code_version(), stream, protocol=pickle.HIGHEST_PROTOCOL)
            pickle.dump(self, stream, protocol=pickle.HIGHEST_PROTOCOL)

        partial.replace(file)
