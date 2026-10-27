"""
Where the pool's outputs lie in a tree's data/: the breakers' run outputs (lamac_<job>_run.txt, lamac_<job>.err),
the runner and puller logs (lamac_*.log) and the saved collect-results printouts (collect_*.txt) go to data/pool/.
Git tracks nothing there, so `git ls-files --others --directory data/` names the folder as one entry and a worktree
links it with one symlink instead of one a file (27 Oct 2026). The run outputs committed on purpose (the tracked
data/lamac_*_run.txt) stay in data/; move_pool_outputs.py moves the rest.

Paths are relative to data/, where the runner, the jobs and the controller's scripts run. A runner on code from
before data/pool/ writes into data/ itself until it gets a deploy, so the readers look in pool/ first, then there.
"""

from __future__ import annotations

from pathlib import Path

POOL = Path("pool")
PATTERNS = ("lamac_*_run.txt", "lamac_*.err", "lamac_*.log", "collect_*.txt")


def run_file(name: str) -> Path:
    return POOL / f"lamac_{name}_run.txt"


def err_file(name: str) -> Path:
    return POOL / f"lamac_{name}.err"


def find(name: str, data: Path = Path(".")) -> Path:
    """
    The file `name` of the pool: data/pool/<name> when it is there, data/<name> when only an older runner's copy
    is, data/pool/<name> (missing) when neither.
    """
    pooled = data / POOL / name
    if pooled.exists() or not (data / name).exists():
        return pooled
    return data / name


def glob(pattern: str, data: Path = Path(".")) -> list[Path]:
    """The files matching `pattern` in data/pool/ and in data/, one a name (the pool's copy wins), sorted by name."""
    found = {p.name: p for p in data.glob(pattern)}
    found |= {p.name: p for p in (data / POOL).glob(pattern)}
    return [found[name] for name in sorted(found)]
