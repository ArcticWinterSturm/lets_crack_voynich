"""
Independent check of data_manifest.toml against the repo; every count it prints must be 0.

A different method from the generator: every string constant of the code (AST, docstrings out, f-string parts in)
and every literal glob of scripts/ and tests/, matched against the files the manifest sends to results/. The archive
(frozen, not meant to run) and the refactor tools themselves are not read.

Usage: python3 data_manifest_check.py <repo> <manifest>
"""

from __future__ import annotations

import ast
import sys
import fnmatch
import tomllib
from pathlib import Path

REPO = Path(sys.argv[1]).resolve()
MANIFEST = Path(sys.argv[2])
NOT_READ = ("scripts/archive/", "tests/archive/", "scripts/tools/refaktor/")
FIXTURE_ONLY = {"tests/test_move_pool_outputs.py"}
FIXTURE_PAIRS = set()
FAMILY_NAME_PAIRS = {("kostra_p3v2/", "tests/test_lamac_dashboard.py")}


def constants(path: Path) -> tuple[set[str], list[str]]:
    tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                docstrings.add(id(first.value))
    strings, globs = set(), []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings:
            strings.add(node.value)
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") in ("glob", "rglob") and node.args:
            arg = node.args[0]
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                globs.append(arg.value)
    return strings, globs


def main() -> None:
    manifest = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))
    files, folders = manifest["soubor"], manifest["slozka"]
    data = REPO / "data"
    on_disk = {p.name for p in data.iterdir() if p.is_file() and not p.is_symlink()}
    dirs_on_disk = {p.name + "/" for p in data.iterdir() if p.is_dir()}
    names = [f["jmeno"] for f in files]
    print(f"files missing from the manifest: {len(on_disk - set(names))}")
    print(f"files in the manifest not on disk: {len(set(names) - on_disk)}")
    print(f"files listed twice: {len(names) - len(set(names))}")
    print(f"folders missing / extra: {len(dirs_on_disk - {f['jmeno'] for f in folders})} / {len({f['jmeno'] for f in folders} - dirs_on_disk)}")

    moving = {f["jmeno"]: f for f in files if f["cil"].startswith("results/")}
    code = {}
    for path in sorted([*(REPO / "scripts").rglob("*.py"), *(REPO / "tests").rglob("*.py")]):
        if "__pycache__" in path.parts:
            continue
        rel = path.relative_to(REPO).as_posix()
        if rel in FIXTURE_ONLY or rel.startswith(NOT_READ):
            continue
        code[rel] = constants(path)

    readers = []
    for name, rec in moving.items():
        for rel, (strings, globs) in code.items():
            if rel == rec["skript"] or rel in rec["skript_zdroj"] or (name, rel) in FIXTURE_PAIRS:
                continue
            named = any(s == name or s.endswith("/" + name) for s in strings)
            globbed = [g for g in globs if "/" not in g and g.strip("*.") and fnmatch.fnmatch(name, g) and len(g.split("*")[0]) >= 4]
            if named or globbed:
                readers.append((name, rel, globbed))
    print(f"files bound for results/ that another script or test names in code (possible readers): {len(readers)}")
    for name, rel, globbed in readers[:40]:
        print(f"   {name}  <-  {rel}  {globbed or ''}")

    folder_hits = []
    for rec in folders:
        if not rec["cil"].startswith("results/"):
            continue
        name = rec["jmeno"].rstrip("/")
        for rel, (strings, _) in code.items():
            if rel == rec["skript"] or Path(rel).stem == name or (rec["jmeno"], rel) in FAMILY_NAME_PAIRS:
                continue
            if any(s == name or s.startswith(name + "/") or s.endswith("/" + name) or ("/" + name + "/") in s for s in strings):
                folder_hits.append((rec["jmeno"], rel))
    print(f"folders bound for results/ that another script names in code: {len(folder_hits)}")
    for name, rel in folder_hits[:20]:
        print(f"   {name}  <-  {rel}")
    print(f"input bound for results/: {sum(1 for f in files if f['druh'] == 'input' and f['cil'].startswith('results/'))}")
    print(f"input with readers not left in place: {sum(1 for f in files if f['druh'] == 'input' and f['ctenari'] and f['cil'] != 'zustava')}")
    print(f"cache without a producer: {sum(1 for f in files if f['druh'] == 'cache' and not f['skript'])}")
    print(f"pool folders (checkpoints/ pool/ try/ lamac_status/) not left in place: {sum(1 for f in folders if f['jmeno'] in ('checkpoints/', 'pool/', 'try/', 'lamac_status/') and f['cil'] != 'zustava')}")
    print(f"targets deeper than results/<day>_<family>/<day>_<name>/: {sum(1 for f in files if f['cil'].startswith('results/') and f['cil'].rstrip('/').count('/') > 2)}")


if __name__ == "__main__":
    main()
