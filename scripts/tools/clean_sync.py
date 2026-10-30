"""
Remove the conflict copies Syncthing leaves in the project, when they hold nothing the project does not have (RemoteFox, 4 Oct 2026)

The project lies in two Syncthing folders at once, so a file that is rewritten every few seconds meets an echo
of its own older state and Syncthing keeps that state as name.sync-conflict-<date>-<time>-<device>.ext. A copy
is removed only when its content is kept elsewhere:

identical   it has the same bytes as the live file,
in git      the same content is in the object store of the repository (a state that was committed or staged),
contained   it is not newer than the live file and every line of it is in the live file (an output that grows).

Any other copy stays and is listed, and so does a copy whose live file is gone. The .git directory and the
temporary files of Syncthing (.syncthing.*.tmp, which Syncthing removes itself after a day) are not touched.

Run from the root: uv run python scripts/tools/clean_sync.py [--dry-run]
"""

from __future__ import annotations

import re
import sh
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFLICT = re.compile(r"\.sync-conflict-\d{8}-\d{6}-[A-Z0-9]{7}")
SKIPPED = {".git", ".venv", "site"}

dry_run = False


def main() -> None:
    global dry_run
    parser = argparse.ArgumentParser(description="Remove Syncthing conflict copies that hold nothing new.")
    parser.add_argument("--dry-run", action="store_true", help="only say what would be removed")
    dry_run = parser.parse_args().dry_run

    kept = 0
    for copy in find_conflict_copies():
        live = copy.with_name(CONFLICT.sub("", copy.name))
        reason = why_it_holds_nothing_new(copy, live)
        if reason is None:
            kept += 1
            print(f"kept     {copy.relative_to(ROOT)}  (differs from {live.name}, look at it)")
            continue

        print(f"{'would remove' if dry_run else 'removed'}  {copy.relative_to(ROOT)}  ({reason})")
        if not dry_run:
            copy.unlink()

    if kept:
        print(f"{kept} conflict copies kept; each holds something the live file and git do not")


def find_conflict_copies() -> list[Path]:
    found = []
    for path in ROOT.rglob("*sync-conflict-*"):
        inside = path.relative_to(ROOT).parts
        if inside[0] in SKIPPED or path.name.startswith(".syncthing.") or not path.is_file():
            continue

        if CONFLICT.search(path.name):
            found.append(path)
    return sorted(found)


def why_it_holds_nothing_new(copy: Path, live: Path) -> str | None:
    if not live.is_file():
        return None

    old, new = copy.read_bytes(), live.read_bytes()
    if old == new:
        return "identical to the live file"

    if is_in_git(copy):
        return "the same content is in git"

    if copy.stat().st_mtime <= live.stat().st_mtime and set(old.splitlines()) <= set(new.splitlines()):
        return "every line is in the live file"
    return None


def is_in_git(copy: Path) -> bool:
    git = sh.git.bake("--no-pager", "-C", str(ROOT), _tty_out=False)
    blob = str(git("hash-object", str(copy))).strip()
    try:
        git("cat-file", "-e", blob)
    except sh.ErrorReturnCode:
        return False
    return True


if __name__ == "__main__":
    main()
