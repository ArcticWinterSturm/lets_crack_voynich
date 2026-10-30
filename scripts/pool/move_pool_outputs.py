"""
Moves the pool's outputs lying directly in a tree's data/ (pool_outputs.PATTERNS: lamac_*_run.txt, lamac_*.err,
lamac_*.log, collect_*.txt) into data/pool/, so that git names data/pool/ as one untracked entry and a worktree links
it with one symlink. Files git tracks stay where they are (the run outputs committed on purpose, which documents
cite); the scripts' own printouts (data/<script>_run.txt without the lamac_ prefix) match no pattern and stay too.

One os.rename a file and one `git ls-files` for the whole folder, no process a file. Idempotent: a second run finds
nothing left to move. Refuses before moving anything when a name is in data/pool/ already (a runner on code from
before data/pool/ wrote the file again after a move: put the two together by hand), when data/pool/ holds a tracked
file, and when the entries are symlinks (a worktree's data/ links into the main tree: run it there).

Dry run by default; --apply moves.

Run from the repository root:
    ~/voynich_venv/bin/python3 scripts/pool/move_pool_outputs.py [--data data] [--apply]
"""

from __future__ import annotations

import os
import sys
import fnmatch
import argparse
import subprocess
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pool import pool_outputs  # noqa: E402


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data", type=Path, default=Path("data"), help="the data/ folder of the tree (default: data)")
    p.add_argument("--apply", action="store_true", help="move the files; without it only print what would move")
    args = p.parse_args()

    moving, kept = plan_moves(args.data)
    print_plan(moving, kept)
    if args.apply:
        move_files(args.data, moving)
        print(f"moved {len(moving)} files into {args.data / pool_outputs.POOL}/")
    else:
        print(f"dry run: {len(moving)} files would move into {args.data / pool_outputs.POOL}/; --apply moves them")


def plan_moves(data: Path) -> tuple[list[str], list[str]]:
    """
    The names in `data` to move into data/pool/ and the tracked ones of the same patterns that stay.

    Raises:
        ValueError: When data/pool/ is a symlink or holds a tracked file, an entry to move is a symlink, or a name
            to move is in data/pool/ already.
    """
    pool = data / pool_outputs.POOL
    if pool.is_symlink():
        raise ValueError(f"{pool} is a symlink: this is a worktree, run it in the main tree")

    tracked = tracked_names(data)
    in_pool = sorted(name for name in tracked if name.startswith(f"{pool_outputs.POOL}/"))
    if in_pool:
        raise ValueError(f"{pool} holds {len(in_pool)} tracked files, it has to stay untracked: {in_pool[:10]}")

    matching = sorted(entry.name for entry in os.scandir(data) if is_pool_output(entry.name) and not entry.is_dir(follow_symlinks=False))
    links = [name for name in matching if (data / name).is_symlink()]
    if links:
        raise ValueError(f"{len(links)} entries of {data} are symlinks ({links[:3]}): this is a worktree, run it in the main tree")

    moving = [name for name in matching if name not in tracked]
    kept = [name for name in matching if name in tracked]
    clashes = [name for name in moving if (pool / name).exists()]
    if clashes:
        raise ValueError(f"{len(clashes)} names are in {pool} already, nothing moved; put them together by hand: {clashes[:10]}")
    return moving, kept


def tracked_names(data: Path) -> set[str]:
    """The paths git tracks under `data`, relative to it."""
    out = subprocess.run(["git", "-C", str(data), "ls-files", "-z", "--", "."], check=True, capture_output=True, text=True).stdout
    return {name for name in out.split("\0") if name}


def is_pool_output(name: str) -> bool:
    return any(fnmatch.fnmatchcase(name, pattern) for pattern in pool_outputs.PATTERNS)


def print_plan(moving: list[str], kept: list[str]) -> None:
    for pattern in pool_outputs.PATTERNS:
        move = sum(fnmatch.fnmatchcase(name, pattern) for name in moving)
        keep = sum(fnmatch.fnmatchcase(name, pattern) for name in kept)
        print(f"{pattern:18} move {move:6}  tracked, stays {keep:3}")
    print(f"{'total':18} move {len(moving):6}  tracked, stays {len(kept):3}")
    if kept:
        print("tracked, stay in data/: " + ", ".join(kept))


def move_files(data: Path, names: list[str]) -> None:
    pool = data / pool_outputs.POOL
    pool.mkdir(exist_ok=True)
    for name in names:
        os.rename(data / name, pool / name)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
