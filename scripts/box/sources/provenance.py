"""
Where a piece of data came from: every word, item and text box.sources hands out carries its Source, and banner()
is the first line of every printout that reads the manuscript (skill voynich: say which source the text came from).
"""

from __future__ import annotations

import hashlib
import functools
from pathlib import Path
from dataclasses import dataclass

from box.sources import paths
from box.sources.alphabet import CANON
from box.sources.alphabet import Alphabet

SHA_SHOWN = 12
READING_MODULES = ("canon_alphabet.py", "corpus.py", "page_readings.py", "page_readings.json", "f57v_reading.py", "f57v_drawing.py")
BUNDLED_SUFFIXES = (".json", ".md", ".py", ".tsv")


@dataclass(frozen=True, slots=True)
class Source:
    """
    One raw source: its name in the repo, the sha256 of its content, the reading it stands for ("remotefox", "zl",
    "remotefox-paper", "transliteration", "period" ...) and a note (a template not filled yet, a bundle ...).
    """

    name: str
    sha256: str
    reading: str
    note: str = ""

    def describe(self) -> str:
        note = f"; {self.note}" if self.note else ""
        return f"{self.name} {self.sha256[:SHA_SHOWN]} ({self.reading}{note})"


def file_source(path: Path, reading: str, note: str = "") -> Source:
    stat = path.stat()
    return Source(paths.relative(path), file_sha256(path, stat.st_mtime_ns, stat.st_size), reading, note)


def text_source(name: str, text: str, reading: str, note: str = "") -> Source:
    return Source(name, hashlib.sha256(text.encode("utf-8")).hexdigest(), reading, note)


@functools.cache
def file_sha256(path: Path, mtime_ns: int, size: int) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def banner(*things) -> str:
    """
    The first line of a printout: every source of the things (a Text, a Word, a list of wheel items, a Source)
    with its hash, and the alphabet they are read in.

    Raises:
        ValueError: When a thing carries no source.
    """
    sources: dict[Source, None] = {}
    alphabets: dict[str, None] = {}
    for thing in things:
        for source in sources_of(thing):
            sources[source] = None
        alphabet = getattr(thing, "alphabet", None)
        if alphabet is not None:
            alphabets[alphabet.describe()] = None
    line = "box.sources: " + ", ".join(source.describe() for source in sources)
    return line + (f" | alphabet: {'; '.join(alphabets)}" if alphabets else "")


def fingerprint(alphabet: Alphabet = CANON) -> dict[str, object]:
    """
    What turns the raw sources into readings, for a registration (box.control): the alphabet, its profile (name and
    sha of its switches, Alphabet.profile) and one sha256 over the files of the reading layer, every module of
    box.sources and its bundled data, the modules it wraps (READING_MODULES: the canon, ZL's table, his readings
    with their bundle, the wheel). A change of the canon, of
    his reading of a page or of the wheel changes it; so does any edit of those files (a resumed job then starts
    afresh, which is the safe side). All of them travel in the code bundle, so the repo and the pool hash the same
    bytes. ZL itself and the period corpora are fixed files of data/ and are not hashed.
    """
    files = sorted(paths.SCRIPTS / name for name in READING_MODULES)
    files += sorted(Path(__file__).resolve().parent.glob("*.py"))
    files += sorted(p for p in paths.BUNDLED.iterdir() if p.suffix in BUNDLED_SUFFIXES)
    digest = hashlib.sha256()
    for path in files:
        stat = path.stat()
        digest.update(f"{paths.relative(path)} {file_sha256(path, stat.st_mtime_ns, stat.st_size)}\n".encode("utf-8"))
    return {"alphabet": alphabet.describe(), "profile": alphabet.profile(), "files": len(files), "sha256": digest.hexdigest()}


def sources_of(thing) -> tuple[Source, ...]:
    if isinstance(thing, Source):
        return (thing,)
    if hasattr(thing, "provenance"):
        return tuple(thing.provenance)
    if hasattr(thing, "source"):
        return (thing.source,)
    if isinstance(thing, (list, tuple)) and thing:
        return tuple(dict.fromkeys(source for item in thing for source in sources_of(item)))
    raise ValueError(f"{type(thing).__name__} carries no source")
