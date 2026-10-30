"""
Move top-level modules of scripts/ into package folders and rewrite every import of them (phase 3 of the refactor).

The map is a TSV `<file on the top level of scripts/>\t<target folder under scripts/>` (`analysis/lavice`, `pool` ...).
Every target folder becomes a package (an empty `__init__.py` where none is, up to scripts/). Imports are absolute
from the root of scripts/ (docs/distributed/refaktor/plan.md, Rozhodnutí): `import x` -> `from pkg import x`,
`import x as y` -> `from pkg import x as y`, `from x import a` -> `from pkg.x import a`. Every file of scripts/ and
tests/ but the archives is rewritten; a block of top-level imports a rewrite touched is sorted again (skill
python-style: `import` lines from the shortest, then `from` lines the same, `from __future__` first).

What it cannot rewrite it lists and leaves alone: `__import__` / `importlib.import_module` with a moved name, string
constants that start with a moved name and a dot (patch targets, sys.modules keys), and `Path(__file__)` in a moved
module (its folder is one or two levels deeper now).

Run from the root of the repo:
    PYTHONPATH=scripts python3 -m tools.refaktor.move_modules <map.tsv>            (dry run: moves and rewrites)
    PYTHONPATH=scripts python3 -m tools.refaktor.move_modules <map.tsv> --apply    (git mv, then the rewrites)
"""

from __future__ import annotations

import ast
import sys
import argparse
from pathlib import Path

import sh

SKIPPED = ("scripts/archive/", "tests/archive/")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("map", type=Path, help="TSV: file on the top level of scripts/, target folder")
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--apply", action="store_true", help="git mv and write the rewrites (default: print them)")
    args = parser.parse_args()

    repo = args.repo.resolve()
    moves = read_map(args.map, repo)
    packages = {name.removesuffix(".py"): folder.replace("/", ".") for name, folder in moves.items() if name.endswith(".py")}
    if args.apply:
        move_files(repo, moves)

    sources = live_sources(repo)
    rewritten = 0
    for path in sources:
        text = path.read_text()
        new = rewrite_imports(text, packages)
        if new != text:
            rewritten += 1
            print(f"rewrite {path.relative_to(repo)}")
            if args.apply:
                path.write_text(new)
    print(f"{len(moves)} files to move, {rewritten} files with rewritten imports")

    for line in leftovers(repo, sources, packages, set(moves)):
        print(f"by hand: {line}")


def read_map(path: Path, repo: Path) -> dict[str, str]:
    """
    Raises:
        ValueError: A file of the map not on the top level of scripts/, or a target that already holds its name.
    """
    moves = {}
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        name, folder = line.split("\t")
        if not (repo / "scripts" / name).is_file():
            raise ValueError(f"{name} is not a file on the top level of scripts/")
        if (repo / "scripts" / folder / name).exists():
            raise ValueError(f"scripts/{folder}/{name} exists already")
        moves[name] = folder
    return moves


def move_files(repo: Path, moves: dict[str, str]) -> None:
    git = sh.git.bake("--no-pager", "-C", repo, _tty_out=False)
    for folder in sorted(set(moves.values())):
        make_package(repo / "scripts", folder, git)
    for name, folder in sorted(moves.items()):
        git.mv(f"scripts/{name}", f"scripts/{folder}/{name}")


def make_package(scripts: Path, folder: str, git) -> None:
    """Every folder from scripts/ down to `folder` gets an `__init__.py` (a docstring naming the folder) if it has none."""
    path = scripts
    for part in folder.split("/"):
        path = path / part
        path.mkdir(exist_ok=True)
        init = path / "__init__.py"
        if not init.exists():
            init.write_text(f'"""{path.relative_to(scripts).as_posix()}/ (README.md beside this file)."""\n')
            git.add(init)


def live_sources(repo: Path) -> list[Path]:
    found = []
    for root in ("scripts", "tests"):
        for path in sorted((repo / root).rglob("*.py")):
            rel = path.relative_to(repo).as_posix()
            if "__pycache__" not in path.parts and not rel.startswith(SKIPPED):
                found.append(path)
    return found


def rewrite_imports(text: str, packages: dict[str, str]) -> str:
    """The text with every import of a moved module in the absolute form; the touched top-level blocks sorted again."""
    tree = ast.parse(text)
    lines = text.splitlines(keepends=True)
    edits = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        new = rewritten_statement(node, lines, packages)
        if new is not None:
            edits.append((node.lineno - 1, node.end_lineno, new, node.col_offset == 0))

    touched = []
    for start, end, new, top in sorted(edits, reverse=True):
        lines[start:end] = new
        if top:
            touched.append(start)
    for start in sorted(touched, reverse=True):
        sort_block(lines, start)
    return "".join(lines)


def rewritten_statement(node: ast.AST, lines: list[str], packages: dict[str, str]) -> list[str] | None:
    """The new lines of one import statement, or None when it names no moved module."""
    first = lines[node.lineno - 1]
    indent = first[: len(first) - len(first.lstrip())]
    tail = trailing_comment(lines[node.end_lineno - 1])
    if isinstance(node, ast.Import):
        if not any(alias.name.split(".")[0] in packages for alias in node.names):
            return None
        if any("." in alias.name and alias.name.split(".")[0] in packages for alias in node.names):
            raise ValueError(f"line {node.lineno}: a dotted import of a moved module, rewrite it by hand")
        out = []
        for alias in node.names:
            name = alias.name + (f" as {alias.asname}" if alias.asname else "")
            if alias.name in packages:
                out.append(f"{indent}from {packages[alias.name]} import {name}{tail}\n")
            else:
                out.append(f"{indent}import {name}{tail}\n")
        return out
    if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
        top = node.module.split(".")[0]
        if top not in packages:
            return None
        statement = lines[node.lineno - 1 : node.end_lineno]
        head = statement[0]
        at = head.index("from") + len("from")
        rest = head[at:].lstrip()
        statement[0] = head[:at] + " " + packages[top] + "." + rest
        return statement
    return None


def trailing_comment(line: str) -> str:
    """A `# noqa` and the like after the statement, kept on every line it becomes."""
    at = line.find("  #")
    return line[at:].rstrip("\n") if at >= 0 else ""


def sort_block(lines: list[str], at: int) -> None:
    """
    Sort the run of single-line top-level imports around line `at` (bounded by any other line): `from __future__`
    first, then `import` lines, then `from` lines, each by length and then text.
    """
    start = at
    while start > 0 and is_simple_import(lines[start - 1]):
        start -= 1
    end = at
    while end < len(lines) and is_simple_import(lines[end]):
        end += 1
    block = lines[start:end]
    future = [line for line in block if line.startswith("from __future__")]
    plain = sorted((line for line in block if line.startswith("import ")), key=lambda line: (len(line.rstrip()), line))
    froms = sorted((line for line in block if line.startswith("from ") and line not in future), key=lambda line: (len(line.rstrip()), line))
    lines[start:end] = future + plain + froms


def is_simple_import(line: str) -> bool:
    return line.startswith(("import ", "from ")) and "(" not in line and not line.rstrip().endswith("\\")


def leftovers(repo: Path, sources: list[Path], packages: dict[str, str], moved: set[str]) -> list[str]:
    """What the rewrite leaves: dynamic imports and dotted strings of moved names, Path(__file__) in a moved file."""
    found = []
    for path in sources:
        rel = path.relative_to(repo).as_posix()
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                head = node.value.split(".")[0]
                if head in packages and node.value != head and not node.value.endswith(".py"):
                    found.append(f"{rel}:{node.lineno}: string {node.value!r}")
            elif isinstance(node, ast.Call) and is_dynamic_import(node):
                arg = node.args[0] if node.args else None
                if isinstance(arg, ast.Constant) and str(arg.value).split(".")[0] in packages:
                    found.append(f"{rel}:{node.lineno}: dynamic import of {arg.value!r}")
        if path.name in moved:
            for number, line in enumerate(path.read_text().splitlines(), 1):
                if "Path(__file__)" in line or "sys.path" in line:
                    found.append(f"{rel}:{number}: {line.strip()[:120]}")
    return found


def is_dynamic_import(node: ast.Call) -> bool:
    func = node.func
    return getattr(func, "id", None) == "__import__" or getattr(func, "attr", None) == "import_module"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
