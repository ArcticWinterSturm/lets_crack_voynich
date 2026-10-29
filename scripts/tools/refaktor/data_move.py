"""
Move data/ by the data manifest (phase D1): results into data/results/, files leaving git out of the index, junk
deleted. Inputs, job lists with readers, caches and the pool's folders stay where they are.

The move is done twice, because an agent's worktree has the untracked files of the main checkout only as links:

plan:    from docs/distributed/refaktor/data_manifest.toml and the main checkout's data/, writes
         docs/distributed/refaktor/data_moves.tsv: old path <tab> new path for every moved file and every moved folder
         as a whole (the map for rewrite_paths.py).
branch:  in the worktree: tracked files `git mv`; an untracked file that goes into git is copied from the main
         checkout and added; any other untracked file gets a link at its new place to the main checkout's file; the
         old links and the links of the junk go.
replan:  in the worktree after `branch`, when the manifest was computed again: the map in HEAD against a new plan;
         every file whose place changes goes there (`git mv`, a link moved), a folder of results/ left with nothing
         but its README goes; writes the new map and the transitions (current path <tab> new path) for
         rewrite_paths.py. Then rewrite_paths.py --map <transitions> --apply, untrack, results_readme.py fill.
untrack: in the worktree: files the manifest takes out of git (git = "ne") leave the index, files it puts in come
         in (a link replaced by a copy); every folder of results/ with files out of git gets a .gitignore naming
         them (`*` when nothing but the README stays); can run again, it writes the .gitignore files anew.
main:    in the main checkout after the merge (--before = main before the merge): an untracked file goes to its new
         place, an old copy of a file the merge already brought is deleted when it is the same, a file the merge
         took out of git (and so off the disk) is written back from --before, at its new place or, when it stays
         (a cache), at its old one; then the junk is deleted. Without
         --apply it only lists what it would do.

Run from the project root:
    PYTHONPATH=scripts python3 -m tools.refaktor.data_move plan --main <main checkout>
    PYTHONPATH=scripts python3 -m tools.refaktor.data_move branch --main <main checkout>
    PYTHONPATH=scripts python3 -m tools.refaktor.data_move replan --main <main checkout> --transitions <file>
    PYTHONPATH=scripts python3 -m tools.refaktor.data_move untrack --main <main checkout>
    PYTHONPATH=scripts python3 -m tools.refaktor.data_move main --before <commit> [--apply]
"""

from __future__ import annotations

import os
import sys
import shutil
import filecmp
import logging
import tomllib
import argparse
import posixpath
from pathlib import Path
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass

import sh

from tools.refaktor.data_manifest import INFRA

log = logging.getLogger("data_move")

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "docs/distributed/refaktor/data_manifest.toml"
MOVES = ROOT / "docs/distributed/refaktor/data_moves.tsv"
NOT_MOVED = {"__pycache__"}
GIT_MV_CHUNK = 200


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "branch"):
        commands.add_parser(name).add_argument("--main", type=Path, required=True, help="the main checkout")
    replan = commands.add_parser("replan")
    replan.add_argument("--main", type=Path, required=True, help="the main checkout")
    replan.add_argument("--transitions", type=Path, required=True, help="where to write current -> new paths")
    commands.add_parser("untrack").add_argument("--main", type=Path, required=True, help="the main checkout")
    main_step = commands.add_parser("main")
    main_step.add_argument("--before", required=True, help="main before the merge")
    main_step.add_argument("--apply", action="store_true", help="do it (default: only list)")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    logging.getLogger("sh").setLevel(logging.WARNING)

    manifest = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))
    if arguments.command == "plan":
        write_plan(plan_moves(manifest, arguments.main.resolve()), list_junk(manifest))
    elif arguments.command == "branch":
        move_in_branch(plan_moves(manifest, arguments.main.resolve()), list_junk(manifest), arguments.main.resolve())
    elif arguments.command == "replan":
        moves = plan_moves(manifest, arguments.main.resolve())
        replan_in_branch(previous_plan(), moves, arguments.transitions)
        write_plan(moves, list_junk(manifest))
    elif arguments.command == "untrack":
        take_out_of_git(manifest, arguments.main.resolve())
    else:
        move_in_main(read_plan(), folders_moved(manifest), list_junk(manifest), arguments.before, arguments.apply)


@dataclass
class Move:
    old: str
    new: str
    in_git: bool
    folder: bool = False


def plan_moves(manifest: dict, main_checkout: Path) -> list[Move]:
    """
    Every file the manifest sends to results/, the files of a moved folder one by one (read from the main
    checkout, untracked ones included), and the folder itself as a row of the map.
    """
    moves = [
        Move(f"data/{record['jmeno']}", f"data/{record['cil']}{record['jmeno']}", record["git"] == "ano")
        for record in manifest["soubor"]
        if record["cil"].startswith("results/")
    ]
    for record in manifest["slozka"]:
        if not record["cil"].startswith("results/"):
            continue

        name, target = record["jmeno"].rstrip("/"), record["cil"].rstrip("/")
        moves.append(Move(f"data/{name}", f"data/{target}", record["git"] == "ano", folder=True))
        for relative in list_files(main_checkout / "data" / name):
            moves.append(Move(f"data/{name}/{relative}", f"data/{target}/{relative}", record["git"] == "ano"))

    targets = Counter(move.new for move in moves)
    clashes = sorted(new for new, count in targets.items() if count > 1)
    if clashes:
        raise ValueError(f"two files would land on one path: {', '.join(clashes)}")

    return moves


def list_files(folder: Path) -> list[str]:
    found = []
    for directory, subdirectories, files in os.walk(folder):
        subdirectories[:] = [name for name in subdirectories if name not in NOT_MOVED]
        found += [Path(directory, name).relative_to(folder).as_posix() for name in files]

    return sorted(found)


def list_junk(manifest: dict) -> list[str]:
    files = [f"data/{record['jmeno']}" for record in manifest["soubor"] if record["cil"] == "zahodit"]
    folders = [f"data/{record['jmeno'].rstrip('/')}" for record in manifest["slozka"] if record["cil"] == "zahodit"]
    return sorted(files + folders)


def folders_moved(manifest: dict) -> list[str]:
    return [
        f"data/{record['jmeno'].rstrip('/')}" for record in manifest["slozka"] if record["cil"].startswith("results/")
    ]


def write_plan(moves: list[Move], junk: list[str]) -> None:
    lines = ["# old path\tnew path (data_move.py plan; folders moved as a whole have a row too)"]
    lines += [f"{move.old}\t{move.new}" for move in moves]
    MOVES.write_text("\n".join(lines) + "\n", encoding="utf-8")
    files = [move for move in moves if not move.folder]
    log.info("%s: %d files, %d folders", MOVES.relative_to(ROOT), len(files), len(moves) - len(files))
    log.info("folders with files under results/: %d", len({posixpath.dirname(move.new) for move in files}))
    log.info("junk (%d): %s", len(junk), " ".join(junk))


def read_plan() -> list[tuple[str, str]]:
    rows = []
    for line in MOVES.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            old, new = line.split("\t")
            rows.append((old, new))

    return rows


def move_in_branch(moves: list[Move], junk: list[str], main_checkout: Path) -> None:
    git = sh.git.bake("--no-pager", "-C", ROOT, _tty_out=False)
    tracked = set(git("ls-files", "data/").splitlines())
    files = [move for move in moves if not move.folder]

    by_target_folder = defaultdict(list)
    for move in files:
        if move.old in tracked:
            by_target_folder[posixpath.dirname(move.new)].append(move.old)
    for folder, olds in sorted(by_target_folder.items()):
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
        for start in range(0, len(olds), GIT_MV_CHUNK):
            git.mv(*olds[start : start + GIT_MV_CHUNK], folder + "/")

    copied, linked = [], 0
    for move in files:
        if move.old in tracked:
            continue

        source, target = main_checkout / move.old, ROOT / move.new
        target.parent.mkdir(parents=True, exist_ok=True)
        if move.in_git and not INFRA.search(source.read_text(errors="replace")):
            shutil.copy2(source, target)
            copied.append(move.new)
        else:
            os.symlink(source, target)
            linked += 1
    for start in range(0, len(copied), GIT_MV_CHUNK):
        git.add(*copied[start : start + GIT_MV_CHUNK])

    old_links = delete_old_links([move.old for move in moves], junk)
    log.info(
        "git mv: %d, copied into git: %d, linked: %d", sum(map(len, by_target_folder.values())), len(copied), linked
    )
    log.info("old links and junk links deleted: %d", old_links)


def delete_old_links(olds: list[str], junk: list[str]) -> int:
    """
    The worktree's links at the old places and at the junk; a moved folder must be left with links only.
    """
    deleted = 0
    for old in sorted(set(olds) | set(junk), key=len, reverse=True):
        path = ROOT / old
        if path.is_symlink():
            path.unlink()
            deleted += 1
        elif path.is_dir():
            deleted += delete_links_and_empty_folders(path)

    return deleted


def delete_links_and_empty_folders(folder: Path) -> int:
    deleted = 0
    for directory, subdirectories, files in os.walk(folder, topdown=False):
        for name in files + subdirectories:
            if Path(directory, name).is_symlink():
                Path(directory, name).unlink()
                deleted += 1
        if Path(directory).name in NOT_MOVED:
            shutil.rmtree(directory)
            continue

        Path(directory).rmdir()

    return deleted


def previous_plan() -> dict[str, str]:
    """The map as HEAD has it."""
    git = sh.git.bake("--no-pager", "-C", ROOT, _tty_out=False)
    text = git("show", f"HEAD:{MOVES.relative_to(ROOT).as_posix()}")
    return dict(line.split("\t") for line in text.splitlines() if line and not line.startswith("#"))


def replan_in_branch(previous: dict[str, str], moves: list[Move], transitions_file: Path) -> None:
    """
    Every file goes from where the previous map put it (or its old place, when the map did not move it) to where
    the new plan puts it (or its old place); folder rows are not files. Folders of results/ left with nothing but
    README.md and .gitignore are removed.
    """
    git = sh.git.bake("--no-pager", "-C", ROOT, _tty_out=False)
    tracked = set(git("ls-files", "data/").splitlines())
    previous_files = {old: new for old, new in previous.items() if not (ROOT / new).is_dir()}
    planned = {move.old: move.new for move in moves if not move.folder}
    transitions = {}
    for old in sorted(previous_files.keys() | planned.keys()):
        current, wanted = previous_files.get(old, old), planned.get(old, old)
        if current != wanted:
            transitions[current] = wanted

    for current, wanted in sorted(transitions.items()):
        (ROOT / wanted).parent.mkdir(parents=True, exist_ok=True)
        if current in tracked:
            git.mv(current, wanted)
        else:
            os.rename(ROOT / current, ROOT / wanted)

    emptied = []
    for directory, _, _ in os.walk(ROOT / "data/results", topdown=False):
        entries = set(os.listdir(directory))
        if entries <= {"README.md", ".gitignore"} and Path(directory) != ROOT / "data/results":
            relative = Path(directory).relative_to(ROOT).as_posix()
            kept = [f"{relative}/{name}" for name in entries if f"{relative}/{name}" in tracked]
            if kept:
                git.rm("-q", "-f", *kept)
            shutil.rmtree(directory, ignore_errors=True)
            emptied.append(relative)

    transitions_file.write_text("".join(f"{current}\t{wanted}\n" for current, wanted in transitions.items()))
    log.info("moved again: %d files; folders of results/ removed: %d", len(transitions), len(emptied))
    for relative in emptied:
        log.info("   %s", relative)


def take_out_of_git(manifest: dict, main_checkout: Path) -> None:
    """
    Files of data/results/ not meant for git (links: untracked; tracked ones the manifest marks git = "ne") are
    named in the .gitignore of their leaf folder, `*` when nothing but the README stays (never in a family's
    folder: it would hide its leaves); the tracked ones leave the index, as do the tracked files staying in place
    with git = "ne" (caches).
    """
    git = sh.git.bake("--no-pager", "-C", ROOT, _tty_out=False)
    old_ignores = [path for path in git("ls-files", "data/results").splitlines() if path.endswith("/.gitignore")]
    if old_ignores:
        git.rm("-q", "-f", *old_ignores)
    tracked = set(git("ls-files", "data/").splitlines())
    leaves = leaves_of_new_paths(manifest)
    families = {posixpath.dirname(leaf) for leaf in leaves.values() if leaf.count("/") == 3}
    old_of = {new: old for old, new in read_plan()}

    ignored, everything, out, back = defaultdict(set), defaultdict(set), [], []
    for path, (leaf, in_git) in leaves.items():
        relative = path[len(leaf) + 1 :]
        everything[leaf].add(relative)
        source = ROOT / path
        if in_git and path not in tracked:
            if source.is_symlink():
                source.unlink()
                shutil.copy2(main_checkout / old_of[path], source)
            if not INFRA.search(source.read_text(errors="replace")):
                back.append(path)
                continue
            source.unlink()
            os.symlink(main_checkout / old_of[path], source)
        if source.is_symlink() or not in_git:
            ignored[leaf].add(relative)
        if path in tracked and not in_git:
            out.append(path)
    out += [
        f"data/{record['jmeno']}"
        for record in manifest["soubor"]
        if record["git"] == "ne" and record["cil"] == "zustava" and f"data/{record['jmeno']}" in tracked
    ]

    ignore_files = []
    for leaf, names in sorted(ignored.items()):
        whole = names == everything[leaf] and leaf not in families
        lines = ["*", "!README.md", "!.gitignore"] if whole else sorted(f"/{name}" for name in names)
        (ROOT / leaf / ".gitignore").write_text("\n".join(lines) + "\n", encoding="utf-8")
        ignore_files.append(f"{leaf}/.gitignore")

    for start in range(0, len(out), GIT_MV_CHUNK):
        git.rm("--cached", "-q", *out[start : start + GIT_MV_CHUNK])
    for start in range(0, len(back), GIT_MV_CHUNK):
        git.add(*back[start : start + GIT_MV_CHUNK])
    git.add(*ignore_files)
    log.info("into the index (meant for git, not tracked): %d", len(back))
    size = sum((ROOT / path).stat().st_size for path in out)
    log.info("out of the index: %d files, %.1f MB; .gitignore in %d folders", len(out), size / 1e6, len(ignore_files))
    for path in sorted(out):
        log.info("   %s", path)


def leaves_of_new_paths(manifest: dict) -> dict[str, tuple[str, bool]]:
    """
    New path -> (its leaf folder, the manifest's git field); a file of a moved folder has the folder's target as
    its leaf and takes the folder's field.
    """
    of_file = {f"data/{record['jmeno']}": record["git"] == "ano" for record in manifest["soubor"]}
    of_folder = {f"data/{record['jmeno'].rstrip('/')}": record["git"] == "ano" for record in manifest["slozka"]}
    folder_targets = dict(row for row in read_plan() if row[0] in of_folder)
    leaves = {}
    for old, new in read_plan():
        if old in of_file:
            leaves[new] = (posixpath.dirname(new), of_file[old])
        elif old not in of_folder:
            folder = "/".join(old.split("/")[:2])
            leaves[new] = (folder_targets[folder], of_folder[folder])

    return leaves


def move_in_main(rows: list[tuple[str, str]], folders: list[str], junk: list[str], before: str, apply: bool) -> None:
    git = sh.git.bake("--no-pager", "-C", ROOT, _tty_out=False)
    done = Counter()
    for old, new in rows:
        if old in folders:
            continue

        source, target = ROOT / old, ROOT / new
        if target.exists() and source.exists():
            if not filecmp.cmp(source, target, shallow=False):
                done["conflict"] += 1
                log.info("conflict, both differ: %s  %s", old, new)
                continue

            done["old copy deleted"] += 1
            if apply:
                source.unlink()
        elif target.exists():
            done["already there"] += 1
        elif source.exists():
            done["moved"] += 1
            if apply:
                target.parent.mkdir(parents=True, exist_ok=True)
                source.rename(target)
        elif git("cat-file", "-t", f"{before}:{old}", _ok_code=[0, 128]).strip() == "blob":
            done["restored from git"] += 1
            if apply:
                restore_from_git(git, before, old, target)
        else:
            done["missing"] += 1
            log.info("missing: %s", old)

    moved = {old for old, _ in rows}
    deleted = git("diff", "--no-renames", "--name-only", "--diff-filter=D", before, "HEAD", "--", "data/").splitlines()
    for path in deleted:
        if path in moved or any(path == item or path.startswith(item + "/") for item in junk):
            continue

        if not (ROOT / path).exists():
            done["restored in place (left git)"] += 1
            if apply:
                restore_from_git(git, before, path, ROOT / path)

    for folder in folders:
        left = [path for path in list_files(ROOT / folder)] if (ROOT / folder).exists() else []
        if left:
            log.info("folder not empty after the move: %s (%d files)", folder, len(left))
        elif (ROOT / folder).exists():
            done["folder removed"] += 1
            if apply:
                shutil.rmtree(ROOT / folder)

    for path in junk:
        if (ROOT / path).is_dir():
            done["junk folder"] += 1
            if apply:
                shutil.rmtree(ROOT / path)
        elif (ROOT / path).exists():
            done["junk file"] += 1
            if apply:
                (ROOT / path).unlink()

    log.info("%s", ", ".join(f"{what} {count}" for what, count in sorted(done.items())))
    log.info("applied" if apply else "dry run: nothing changed (use --apply)")


def restore_from_git(git: sh.Command, before: str, path: str, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "wb") as handle:
        git("cat-file", "blob", f"{before}:{path}", _out=handle)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
