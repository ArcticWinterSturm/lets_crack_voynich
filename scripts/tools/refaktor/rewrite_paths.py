"""
Rewrite the paths of moved files in the documents of the project.

Takes a map old path -> new path (the renames git recorded between two commits, a TSV file of moves, or both) and
rewrites every occurrence in the tracked .md and .toml files outside the frozen places (`FROZEN`): targets of
markdown links and pictures, resolved the way the site build resolves them (from the project root first, then
relative to the document; a document that moved itself also from the folder it came from), and paths written as code (inline code spans, fenced blocks, strings of TOML files). A
folder that no longer exists and whose files all went to one new folder is mapped too. Paths in plain prose are
left alone and only counted. Without `--apply` the changes are only listed.

Run from the project root:
    python3 scripts/tools/refaktor/rewrite_paths.py --git-range main~2..main [--map moves.tsv] [--apply]
"""

from __future__ import annotations

import re
import sys
import logging
import argparse
import posixpath
from pathlib import Path
from collections import Counter
from urllib.parse import unquote
from dataclasses import dataclass

import sh

log = logging.getLogger("rewrite_paths")

ROOT = Path(__file__).resolve().parents[3]
FROZEN = ("site/", "docs/archiv/", "scripts/archive/", "tests/archive/", "docs/distributed/refaktor/data_manifest.toml")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")
LINK_TARGET = re.compile(r"(\]\(<?)([^)\s>]+)(>?(?:\s+\"[^\"]*\")?\))")
REFERENCE_DEFINITION = re.compile(r"^(\s{0,3}\[[^\]]+\]:\s*<?)([^\s>]+)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--git-range", help="take the renames between two commits, e.g. main~2..main")
    parser.add_argument("--map", type=Path, help="TSV file of moves: old path <tab> new path, one per line")
    parser.add_argument("--apply", action="store_true", help="write the changes (default: only list them)")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    logging.getLogger("sh").setLevel(logging.WARNING)

    moves: dict[str, str] = {}
    if arguments.git_range:
        moves |= read_git_renames(arguments.git_range)
    if arguments.map:
        moves |= read_moves_file(arguments.map)
    if not moves:
        raise ValueError("no moves: give --git-range or --map")

    moves |= find_folder_moves(moves)
    rewriter = PathRewriter(moves, find_moved_documents(moves))
    changes: list[PathChange] = []
    prose = Counter()
    for source in list_documents():
        text = (ROOT / source).read_text(encoding="utf-8")
        rewritten, found = rewriter.rewrite(source, text)
        changes += found
        prose[source] += rewriter.count_in_prose(rewritten) if source.endswith(".md") else 0
        if arguments.apply and rewritten != text:
            (ROOT / source).write_text(rewritten, encoding="utf-8")

    for change in changes:
        log.info("%s:%d  %s  %s -> %s", change.source, change.line, change.kind, change.old, change.new)

    report_summary(moves, changes, prose, applied=arguments.apply)


def read_git_renames(revision_range: str) -> dict[str, str]:
    first, _, last = revision_range.partition("..")
    git = sh.git.bake("--no-pager", "-C", str(ROOT), _tty_out=False)
    moves = {}
    for line in str(git.diff("--name-status", "-M", first, last or "HEAD")).splitlines():
        status, *paths = line.split("\t")
        if status.startswith("R"):
            moves[paths[0]] = paths[1]

    return moves


def read_moves_file(path: Path) -> dict[str, str]:
    moves = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue

        old, new = line.split("\t")
        moves[old] = new

    return moves


def find_folder_moves(moves: dict[str, str]) -> dict[str, str]:
    """
    Folders that are gone from the tree and whose moved files all landed in one new folder, the same for every file
    (scripts/wheels_decryption/ -> scripts/archive/wheels_decryption/).
    """
    targets: dict[str, set[str]] = {}
    for old, new in moves.items():
        old_folder, new_folder = posixpath.dirname(old), posixpath.dirname(new)
        while old_folder and posixpath.basename(old_folder) == posixpath.basename(new_folder):
            targets.setdefault(old_folder, set()).add(new_folder)
            old_folder, new_folder = posixpath.dirname(old_folder), posixpath.dirname(new_folder)

    return {old: new.pop() for old, new in targets.items() if len(new) == 1 and not (ROOT / old).exists()}


def find_moved_documents(moves: dict[str, str]) -> dict[str, str]:
    """
    New path -> old path of every document that moved itself; its relative links were written from the old folder.
    Of several documents merged into one, the first in the map counts.
    """
    moved: dict[str, str] = {}
    for old, new in moves.items():
        if new.endswith((".md", ".toml")) and (ROOT / new).is_file():
            moved.setdefault(new, old)

    return moved


def list_documents() -> list[str]:
    git = sh.git.bake("--no-pager", "-C", str(ROOT), _tty_out=False)
    tracked = str(git("ls-files", "*.md", "*.toml")).splitlines()
    return [path for path in tracked if not path.startswith(FROZEN) and (ROOT / path).is_file()]


def report_summary(moves: dict[str, str], changes: list[PathChange], prose: Counter, applied: bool) -> None:
    by_kind = Counter(change.kind for change in changes)
    by_folder = Counter(change.source.split("/")[0] if "/" in change.source else "." for change in changes)
    log.info("")
    log.info("moves in the map: %d", len(moves))
    log.info("paths rewritten: %d in %d files", len(changes), len({change.source for change in changes}))
    log.info("by kind: %s", ", ".join(f"{kind} {count}" for kind, count in sorted(by_kind.items())))
    log.info("by top folder: %s", ", ".join(f"{folder} {count}" for folder, count in sorted(by_folder.items())))
    log.info("old paths left in plain prose of markdown (not rewritten): %d", sum(prose.values()))
    log.info("applied" if applied else "dry run: nothing written (use --apply)")


class PathRewriter:
    def __init__(self, moves: dict[str, str], moved_documents: dict[str, str] | None = None) -> None:
        self.moves = moves
        self.moved_documents = moved_documents or {}
        files = sorted((old for old in moves if not self.is_folder(old)), key=len, reverse=True)
        folders = sorted((old for old in moves if self.is_folder(old)), key=len, reverse=True)
        file_pattern = "|".join(re.escape(old) for old in files) or "(?!)"
        folder_pattern = "|".join(re.escape(old) for old in folders) or "(?!)"
        start = r"(?:(?<![\w/.-])|(?<=\.\./))"
        self.file_in_code = re.compile(rf"{start}({file_pattern})(?![\w/-])(?!\.\w)")
        self.folder_in_code = re.compile(rf"{start}({folder_pattern})(?=/|(?![\w.-]))")

    def is_folder(self, old: str) -> bool:
        return not (ROOT / self.moves[old]).is_file()

    def rewrite(self, source: str, text: str) -> tuple[str, list[PathChange]]:
        changes: list[PathChange] = []
        lines = text.split("\n")
        if source.endswith(".toml"):
            lines = [self.rewrite_code(source, number, line, "toml", changes) for number, line in enumerate(lines, 1)]
            return "\n".join(lines), changes

        fence = ""
        for position, line in enumerate(lines):
            number = position + 1
            opening = FENCE.match(line)
            if fence and opening and opening.group(1).startswith(fence):
                fence = ""
            elif not fence and opening:
                fence = opening.group(1)
            elif fence:
                lines[position] = self.rewrite_code(source, number, line, "fenced", changes)
            else:
                lines[position] = self.rewrite_prose_line(source, number, line, changes)

        return "\n".join(lines), changes

    def rewrite_prose_line(self, source: str, number: int, line: str, changes: list[PathChange]) -> str:
        pieces, last = [], 0
        for span in CODE_SPAN.finditer(line):
            pieces.append(self.rewrite_links(source, number, line[last : span.start()], changes))
            pieces.append(
                span.group(1) + self.rewrite_code(source, number, span.group(2), "code", changes) + span.group(1)
            )
            last = span.end()

        pieces.append(self.rewrite_links(source, number, line[last:], changes))
        return "".join(pieces)

    def rewrite_links(self, source: str, number: int, text: str, changes: list[PathChange]) -> str:
        def rewritten(found: re.Match) -> str:
            return found.group(1) + self.rewrite_target(source, number, found.group(2), changes) + found.group(3)

        text = REFERENCE_DEFINITION.sub(
            lambda found: found.group(1) + self.rewrite_target(source, number, found.group(2), changes), text
        )
        return LINK_TARGET.sub(rewritten, text)

    def rewrite_target(self, source: str, number: int, target: str, changes: list[PathChange]) -> str:
        """
        A link target that resolves, as the site build resolves it, to a path that moved points to the new place,
        written the same way: from the project root or relative to the document. A link of a document that moved
        itself and resolves only from its old folder points to the same file from the new folder.
        """
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^#", target):
            return target

        path, hash_mark, fragment = target.partition("#")
        cleaned = unquote(path).rstrip("/")
        if not cleaned:
            return target

        folder = posixpath.dirname(source)
        from_root = posixpath.normpath(cleaned)
        from_document = posixpath.normpath(posixpath.join(folder, cleaned))
        for candidate, relative in ((from_root, False), (from_document, True)):
            if (ROOT / candidate).exists():
                return target

            new = self.new_place(candidate)
            if new is None:
                continue

            return self.rewritten_target(source, number, path, folder, new, relative, changes) + hash_mark + fragment

        if source not in self.moved_documents:
            return target

        from_old_folder = posixpath.normpath(posixpath.join(posixpath.dirname(self.moved_documents[source]), cleaned))
        new = from_old_folder if (ROOT / from_old_folder).exists() else self.new_place(from_old_folder)
        if new is None:
            return target

        return self.rewritten_target(source, number, path, folder, new, True, changes) + hash_mark + fragment

    def rewritten_target(
        self, source: str, number: int, path: str, folder: str, new: str, relative: bool, changes: list[PathChange]
    ) -> str:
        written = posixpath.relpath(new, folder or ".") if relative else new
        written += "/" if path.endswith("/") else ""
        changes.append(PathChange(source, number, "link", path, written))
        return written

    def new_place(self, path: str) -> str | None:
        if path in self.moves:
            return self.moves[path]

        for old in self.moves:
            if self.is_folder(old) and path.startswith(old + "/"):
                return self.moves[old] + path[len(old) :]

        return None

    def rewrite_code(self, source: str, number: int, text: str, kind: str, changes: list[PathChange]) -> str:
        def moved(found: re.Match) -> str:
            changes.append(PathChange(source, number, kind, found.group(1), self.moves[found.group(1)]))
            return self.moves[found.group(1)]

        return self.folder_in_code.sub(moved, self.file_in_code.sub(moved, text))

    def count_in_prose(self, text: str) -> int:
        prose = CODE_SPAN.sub("", re.sub(r"(?ms)^\s{0,3}(`{3,}|~{3,}).*?^\s{0,3}\1", "", text))
        return len(self.file_in_code.findall(prose)) + len(self.folder_in_code.findall(prose))


@dataclass
class PathChange:
    source: str
    line: int
    kind: str
    old: str
    new: str


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
