"""
Independent check of data_manifest.toml against the repo; every count it prints must be 0.

A different method from the generator: every string constant of the code (AST, docstrings out, f-string parts in),
every literal glob, every f-string inside a reading call ({…} any name part) and every module constant another
file uses (module.CONSTANT, from module import CONSTANT) of scripts/ and tests/, matched against the files the
manifest sends to results/. The archive
(frozen, not meant to run) and the refactor tools themselves are not read.

Usage: python3 data_manifest_check.py <repo> <manifest>
"""

from __future__ import annotations

import re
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


READS = {"read_text", "read_bytes", "open", "load", "loads", "loadtxt", "read_csv", "readlines"}


def read_fstrings(tree: ast.AST) -> list[re.Pattern]:
    """F-strings inside a call that reads (or on the path a reading method is called on), {…} as a name part."""
    found = []
    for call in ast.walk(tree):
        if not isinstance(call, ast.Call):
            continue
        name = getattr(call.func, "attr", getattr(call.func, "id", ""))
        if name not in READS:
            continue
        if any(isinstance(arg, ast.Constant) and arg.value in ("w", "a", "wb", "ab") for arg in call.args[1:]):
            continue
        for node in ast.walk(call):
            if isinstance(node, ast.JoinedStr):
                literal = "".join(v.value for v in node.values if isinstance(v, ast.Constant))
                if len(re.sub(r"\W", "", literal)) >= 6:
                    parts = [re.escape(v.value) if isinstance(v, ast.Constant) else "[^/]*" for v in node.values]
                    found.append(re.compile(r"(?:.*/)?" + "".join(parts) + "$"))
    return found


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
    print(
        f"folders missing / extra: {len(dirs_on_disk - {f['jmeno'] for f in folders})} / {len({f['jmeno'] for f in folders} - dirs_on_disk)}"
    )

    moving = {f["jmeno"]: f for f in files if f["cil"].startswith("results/")}
    code, sources = {}, {}
    for path in sorted([*(REPO / "scripts").rglob("*.py"), *(REPO / "tests").rglob("*.py")]):
        if "__pycache__" in path.parts:
            continue
        rel = path.relative_to(REPO).as_posix()
        if rel in FIXTURE_ONLY or rel.startswith(NOT_READ):
            continue
        code[rel] = constants(path)
        sources[rel] = path

    fstring_hits = []
    for rel, path in sorted(sources.items()):
        patterns = read_fstrings(ast.parse(path.read_text(encoding="utf-8", errors="replace")))
        for name, rec in moving.items():
            if rel != rec["skript"] and rel not in rec["skript_zdroj"] and any(p.match(name) for p in patterns):
                fstring_hits.append((name, rel))

    constant_hits = []
    module_strings = {}
    for rel, path in sources.items():
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        for node in tree.body:
            if isinstance(node, ast.Assign) and all(isinstance(target, ast.Name) for target in node.targets):
                for target in node.targets:
                    strings = {
                        n.value
                        for n in ast.walk(node.value)
                        if isinstance(n, ast.Constant) and isinstance(n.value, str)
                    }
                    module_strings[(Path(rel).stem, target.id)] = (rel, strings)
    for rel, path in sources.items():
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        aliases = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                aliases |= {(a.asname or a.name).split(".")[0]: a.name.split(".")[-1] for a in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module:
                for a in node.names:
                    key = (node.module.split(".")[-1], a.name)
                    if key in module_strings:
                        constant_hits += [
                            (name, rel)
                            for name in moving
                            if name in module_strings[key][1] and module_strings[key][0] != rel
                        ]
            elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in aliases:
                key = (aliases[node.value.id], node.attr)
                if key in module_strings and module_strings[key][0] != rel:
                    constant_hits += [(name, rel) for name in moving if name in module_strings[key][1]]
    constant_hits = sorted(set(constant_hits))

    readers = []
    for name, rec in moving.items():
        for rel, (strings, globs) in code.items():
            if rel == rec["skript"] or rel in rec["skript_zdroj"] or (name, rel) in FIXTURE_PAIRS:
                continue
            named = any(s == name or s.endswith("/" + name) for s in strings)
            globbed = [
                g
                for g in globs
                if "/" not in g and g.strip("*.") and fnmatch.fnmatch(name, g) and len(g.split("*")[0]) >= 4
            ]
            if named or globbed:
                readers.append((name, rel, globbed))
    print(f"files bound for results/ that another script or test names in code (possible readers): {len(readers)}")
    for name, rel, globbed in readers[:40]:
        print(f"   {name}  <-  {rel}  {globbed or ''}")

    print(f"files bound for results/ that an f-string of a reading call matches: {len(fstring_hits)}")
    for name, rel in fstring_hits[:20]:
        print(f"   {name}  <-  {rel}")

    print(f"files bound for results/ named in a module constant another file uses: {len(constant_hits)}")
    for name, rel in constant_hits[:20]:
        print(f"   {name}  <-  {rel}")

    folder_hits = []
    for rec in folders:
        if not rec["cil"].startswith("results/"):
            continue
        name = rec["jmeno"].rstrip("/")
        for rel, (strings, _) in code.items():
            if rel == rec["skript"] or Path(rel).stem == name or (rec["jmeno"], rel) in FAMILY_NAME_PAIRS:
                continue
            if any(
                s == name or s.startswith(name + "/") or s.endswith("/" + name) or ("/" + name + "/") in s
                for s in strings
            ):
                folder_hits.append((rec["jmeno"], rel))
    print(f"folders bound for results/ that another script names in code: {len(folder_hits)}")
    for name, rel in folder_hits[:20]:
        print(f"   {name}  <-  {rel}")
    print(
        f"input bound for results/: {sum(1 for f in files if f['druh'] == 'input' and f['cil'].startswith('results/'))}"
    )
    print(
        f"input with readers not left in place: {sum(1 for f in files if f['druh'] == 'input' and f['ctenari'] and f['cil'] != 'zustava')}"
    )
    print(f"cache without a producer: {sum(1 for f in files if f['druh'] == 'cache' and not f['skript'])}")
    print(
        f"pool folders (checkpoints/ pool/ try/ lamac_status/) not left in place: {sum(1 for f in folders if f['jmeno'] in ('checkpoints/', 'pool/', 'try/', 'lamac_status/') and f['cil'] != 'zustava')}"
    )
    print(
        f"targets deeper than results/<day>_<family>/<day>_<name>/: {sum(1 for f in files if f['cil'].startswith('results/') and f['cil'].rstrip('/').count('/') > 2)}"
    )


if __name__ == "__main__":
    main()
