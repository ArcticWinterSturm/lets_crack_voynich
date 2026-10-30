"""
Check the refactor manifest against the code: does every top-level entry of scripts/ have exactly one record, and is
the sorting closed (no live file uses a name from an archived module that the manifest does not extract to a box, and
no live file uses a module of another target folder outside box/)?

Phase 1: a record is looked up on the top level of scripts/ or, once moved, in scripts/archive/ or
scripts/archive/analysis/ (the folder must be its cil); moved modules stay in the import graph, so a live file
importing one counts as a live -> archive edge. Phase 3: a record is looked up in its live cil first
(scripts/analysis/<topic>/, scripts/pool/ ...); imports of it through its package (`from pool.lamac_api import Api`,
`from bruteforcers.geo_readback import geo_readback2 as g2`) are edges like the flat ones were, and a flat import of
a module that left the top level is broken. A record with `vstup = true` keeps a thin entry of the same name on the
top level (a path cron, units or the machines call); that file is the record's, not a record of its own.

Usage: manifest_check.py <repo> [<manifest.toml>]   (default manifest: <repo>/docs/distributed/refaktor/manifest.toml)
Exit 1 when any count that must be 0 is not. Recomputes the import graph by AST (names actually used, aliases
followed), so it can be rerun after every step of phase 1.
"""

import ast
import sys
import tomllib
import collections
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
manifest = Path(sys.argv[2]) if len(sys.argv) > 2 else repo / "docs/distributed/refaktor/manifest.toml"
records = tomllib.loads(manifest.read_text())["skript"]
scripts = repo / "scripts"

ARCHIVES = ("archive", "archive/analysis")
by_name = collections.Counter(r["jmeno"] for r in records)
plan = {r["jmeno"]: r for r in records}


def located(name):
    """Where a record stands now: its live cil (phase 3), the top level of scripts/, or (phase 1) its archive folder."""
    cil = plan[name]["cil"]
    own = (cil + "/",) if live(cil) and cil != "toplevel" else ()
    for folder in (*own, "", *(a + "/" for a in ARCHIVES)):
        path = scripts / (folder + name.rstrip("/"))
        if path.exists():
            return folder
    return None


def live(cil):
    return cil is not None and not cil.startswith("archive") and cil != "smazat"


where = {n: located(n) for n in plan}
entries = {p.name for p in scripts.iterdir() if p.is_file()} | {n for n, folder in where.items() if folder is not None}
for folder in ARCHIVES:
    on_disk = {p.name + ("/" if p.is_dir() else "") for p in (scripts / folder).iterdir() if p.name != "__pycache__"}
    entries |= on_disk - {"analysis/", "README.md"}
entries = sorted(entries)
missing = [e for e in entries if e not in plan]
extra = [n for n, folder in where.items() if folder is None]
misplaced = [n for n, folder in where.items() if folder and folder.rstrip("/") != plan[n]["cil"]]
doubled = [n for n, c in by_name.items() if c > 1]
mods = {Path(n).stem for n, folder in where.items() if n.endswith(".py") and folder is not None}
packaged = {(folder.rstrip("/").replace("/", ".") + "." + Path(n).stem): Path(n).stem for n, folder in where.items() if n.endswith(".py") and folder and not folder.startswith("archive")}
left_top = {Path(n).stem for n, folder in where.items() if n.endswith(".py") and folder and not folder.startswith("archive") and not plan[n].get("vstup")}
entries_kept = sorted(n for n, folder in where.items() if plan[n].get("vstup") and folder and not (scripts / n).is_file())


def used_edges(path):
    """Top-level scripts modules this file imports, with the names it actually uses from each."""
    tree = ast.parse(path.read_text(errors="replace"))
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    alias_mod, name_from, edges = {}, {}, collections.defaultdict(set)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                top = a.name.split(".")[0]
                if top in mods:
                    alias_mod[a.asname or top] = top
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module in packaged:
            for a in node.names:
                name_from[a.asname or a.name] = (packaged[node.module], a.name)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module and any(f"{node.module}.{a.name}" in packaged for a in node.names):
            for a in node.names:
                if f"{node.module}.{a.name}" in packaged:
                    alias_mod[a.asname or a.name] = packaged[f"{node.module}.{a.name}"]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module and node.module.split(".")[0] in mods:
            for a in node.names:
                name_from[a.asname or a.name] = (node.module.split(".")[0], a.name)
        elif isinstance(node, ast.Call) and getattr(node.func, "id", None) == "__import__" and node.args:
            arg = node.args[0]
            if isinstance(arg, ast.Constant) and str(arg.value).split(".")[0] in mods:
                edges[str(arg.value).split(".")[0]].add("*module*")
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in alias_mod:
            edges[alias_mod[node.value.id]].add(node.attr)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            if node.id in name_from:
                edges[name_from[node.id][0]].add(name_from[node.id][1])
            elif node.id in alias_mod and not isinstance(parents.get(node), ast.Attribute):
                edges[alias_mod[node.id]].add("*module*")
    return edges


def target(rel):
    parts = rel.split("/")
    if parts[1] == "archive":
        return "archive"
    if parts[1] == "box":
        return "box/" + parts[2]
    if len(parts) == 2:
        return plan[parts[1]]["cil"] if parts[1] in plan else None
    if parts[1] in ("analysis", "bruteforcers") and len(parts) > 3:
        return "/".join(parts[1:3])
    if parts[1] in ("dev", "wheels_decryption"):
        return plan[parts[1] + "/"]["cil"]
    return parts[1]


def shared_ok(src, dst):
    # box/job takes the store client (lamac_api.Api, machine_name) from pool until phase 2 moves it into the box.
    store_client = src == "box/job" and dst == "pool"
    return dst == "wheel_vm" or dst.startswith("box/") or dst == "toplevel" or src == dst or {src, dst} <= {"toplevel", "pool"} or store_client


to_archive, cross, cut = [], [], 0
for path in sorted(scripts.rglob("*.py")):
    if "__pycache__" in path.parts:
        continue
    rel = path.relative_to(repo).as_posix()
    if rel.startswith("scripts/box/control/examples/"):
        continue
    src = target(rel)
    if not live(src):
        continue
    mine = plan.get(path.name)
    me = mine if mine and rel == f"scripts/{where[path.name] or ''}{path.name}" else None
    for module, names in used_edges(path).items():
        if me and module == path.stem:
            continue
        if me and module in me.get("rez", []):
            cut += 1
            continue
        rec = plan[module + ".py"]
        extracted = {n for ns in rec.get("vytahnout", {}).values() for n in ns}
        need = names - extracted - ({"*module*"} if extracted else set())
        if not need:
            continue
        if not live(rec["cil"]):
            to_archive.append((rel, module, sorted(need)))
        elif not shared_ok(src, rec["cil"]):
            cross.append((rel, module, sorted(need)))

archived = {Path(n).stem for n, folder in where.items() if n.endswith(".py") and folder and folder.startswith("archive")}


def imported_modules(path):
    """Every top-level module name an import statement in the file names, used or not (an import breaks on load)."""
    tree = ast.parse(path.read_text(errors="replace"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            yield from (a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            yield node.module.split(".")[0]


broken = []
for root in (scripts, repo / "tests"):
    for path in sorted(root.rglob("*.py")):
        rel = path.relative_to(repo).as_posix()
        if "__pycache__" in path.parts or rel.startswith(("scripts/archive/", "tests/archive/")):
            continue
        broken += [(rel, m) for m in sorted(set(imported_modules(path)) & (archived | left_top))]

print(
    f"records {len(records)}, entries on disk {len(entries)}; missing {len(missing)}, unknown {len(extra)}, "
    f"doubled {len(doubled)}, in archive but not archived by the manifest {len(misplaced)}"
)
print(f"  moved to archive: {sum(1 for f in where.values() if f and f.startswith('archive'))}, to their live folder (phase 3): {sum(1 for f in where.values() if f and not f.startswith('archive'))}")
for name in missing + extra + misplaced:
    print(f"  {name}")
print(f"live -> archive edges not covered by vytahnout: {len(to_archive)}")
for rel, module, need in to_archive:
    print(f"  {rel} -> {module}: {need[:10]}")
print(f"cross-folder edges outside box/: {len(cross)}")
for rel, module, need in cross:
    print(f"  {rel} -> {module}: {need[:10]}")
print(f"edges the manifest cuts (rez): {cut}")
print(f"thin entries (vstup) missing on the top level: {len(entries_kept)}")
for name in entries_kept:
    print(f"  {name}")
print(f"imports of a module in scripts/archive/, or flat ones of a module that left the top level, from outside the archive (scripts/, tests/): {len(broken)}")
for rel, module in broken:
    print(f"  {rel} -> {module}")
sys.exit(1 if missing or extra or doubled or misplaced or to_archive or cross or broken or entries_kept else 0)
