"""
Keeps the machines that are not in the Syncthing folder (the staging VPS rfoxstaging, reached through shoggden)
in step with data/ here, every few minutes: the checkpoints with their locks (so the machine can take over a job
another machine dropped) and the scripts go there,
the breaker's status files, checkpoints, locks and outputs come back. Only files newer on one side than on the
other move (rsync --update). The queue of jobs itself lives in rfox_api (lamac_api.py), not in files. A machine that does not answer is skipped this round (the notebook on the tunnel).

Run from data/ (the Pi runs it as the user unit voynich-lamac-pull):
PYTHONPATH=../scripts python ../scripts/lamac_pull.py [--every 300] [--once]
"""

from __future__ import annotations

import os
import time
import argparse
from pathlib import Path
from dataclasses import dataclass

import sh

PULL_PATTERNS = ("lamac_status/***", "checkpoints/***", "lamac_*_run.txt", "lamac_*.err", "lamac_queue_*.log", "wheel_table_rules_*")


@dataclass(frozen=True)
class Machine:
    name: str
    host: str
    jump: str | None
    data: str
    scripts: str


MACHINES = (
    Machine("rfoxstaging", "root@[2a03:3b40:fe:74c::1]", "bystrousak@shoggden.rfox.eu", "/root/voynich/data/", "/root/voynich/scripts/"),
    Machine("shoggden", "bystrousak@shoggden.rfox.eu", None, "/home/bystrousak/voynich/data/", "/home/bystrousak/voynich/scripts/"),
)


def main() -> None:
    args = parse_args()
    while True:
        for machine in MACHINES:
            sync(machine)
        if args.once:
            return
        time.sleep(args.every)


def sync(machine: Machine) -> None:
    env = dict(os.environ, SSH_AUTH_SOCK="")
    ssh = "ssh -o BatchMode=yes -o ConnectTimeout=20" + (f" -J {machine.jump}" if machine.jump else "")
    rsync = sh.rsync.bake("-az", "--update", "--timeout=120", "-e", ssh, _env=env, _tty_out=False)
    try:
        rsync("--exclude", "*.sync-conflict-*", "--exclude", "*.tmp", "checkpoints/", f"{machine.host}:{machine.data}checkpoints/")
        rsync("--exclude", "__pycache__", "--exclude", "*.sync-conflict-*", "../scripts/", f"{machine.host}:{machine.scripts}")
        includes = [arg for pattern in PULL_PATTERNS for arg in ("--include", pattern)]
        excludes = [arg for name in put_aside_names() for suffix in (".json", ".lock*", ".txt") for arg in ("--exclude", f"{name}{suffix}")]
        rsync(*excludes, *includes, "--include", "*/", "--exclude", "*", f"{machine.host}:{machine.data}", "./")
        removed = forget_put_aside()
        print(f"{time.strftime('%H:%M:%S')} {machine.name}: fond a scripty tam, výsledky sem" + (f", smazáno odložených {removed}" if removed else ""), flush=True)
    except sh.ErrorReturnCode as error:
        print(f"{time.strftime('%H:%M:%S')} {machine.name}: rsync selhal: {error.stderr.decode(errors='replace')[-300:]}", flush=True)


def forget_put_aside() -> int:
    """Copies of put-aside jobs that came back anyway are removed again."""
    removed = 0
    for name in put_aside_names():
        for path in (Path("checkpoints") / f"{name}.json", *Path("checkpoints").glob(f"{name}.lock*"), Path("lamac_status") / f"{name}.txt", Path("lamac_status/hotovo") / f"{name}.txt"):
            if path.exists():
                path.unlink()
                removed += 1
    return removed


def put_aside_names() -> list[str]:
    """Jobs put aside by lamac_prehled.py --odloz: never pulled back."""
    return sorted({p.stem for p in Path("checkpoints/zpracovano").glob("*.json")} | {p.stem for p in Path("checkpoints/stare").glob("*.json")})


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--every", type=int, default=300, help="seconds between rounds")
    p.add_argument("--once", action="store_true")
    return p.parse_args()


if __name__ == "__main__":
    main()
