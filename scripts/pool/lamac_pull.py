"""
Pulls the breaker's run outputs (lamac_*_run.txt, lamac_*.err, runner logs) from the machines that run outside
this repository (rfoxstaging and rfoxplayground through shoggden, shoggden, bherzet) into data/pool/ here, every
quarter hour (from the machine's data/pool/ and, for a runner on code from before it, its data/); full outputs are
read here by the reports (kostra_inscription_report.py reads lamac_seamc_*_run.txt).
Only files newer there than here move (rsync --update). Checkpoints and results come through `lamac_api.py
collect-results`, logs also through `lamac_api.py logs`. A machine that does not answer is skipped this round.

Nothing goes the other way: until 17 Oct 2026 this also pushed ../scripts/ to the machines, so the uncommitted
working tree of the repository reached the runners past deploy (shoggden reported v6+dirty). Code reaches the
machines only through `lamac_api.py deploy` and the runner's catch-up with voynich/code/current at a fresh start.

Run from data/ (rpi5 ran it as the user unit voynich-lamac-pull until that machine went out of service on 21 Oct
2026; no machine runs it since, so the outputs here end that evening):
PYTHONPATH=../scripts python ../scripts/lamac_pull.py [--every 300] [--once]
"""

from __future__ import annotations

import os
import time
import argparse
from pathlib import Path
from dataclasses import dataclass

import sh
from pool import pool_outputs

OTHER_PATTERNS = ("wheel_table_rules_*",)


@dataclass(frozen=True)
class Machine:
    name: str
    host: str
    jump: str | None
    data: str


MACHINES = (
    Machine("rfoxstaging", "root@[2a03:3b40:fe:74c::1]", "bystrousak@shoggden.rfox.eu", "/root/voynich/data/"),
    Machine("shoggden", "bystrousak@shoggden.rfox.eu", None, "/home/bystrousak/voynich/data/"),
    Machine("rfoxplayground", "root@185.8.164.57", "bystrousak@shoggden.rfox.eu", "/root/voynich/data/"),
    Machine("bherzet", "bherzet", None, "/home/remotefox/voynich/data/"),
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
        excludes = [arg for name in put_aside_names() for suffix in (".json", ".lock*", ".txt") for arg in ("--exclude", f"{name}{suffix}")]
        pooled = [arg for pattern in pool_outputs.PATTERNS for arg in ("--include", f"/{pool_outputs.POOL}/{pattern}")]
        others = [arg for pattern in OTHER_PATTERNS for arg in ("--include", pattern)]
        rsync(*excludes, *pooled, *others, "--include", "*/", "--exclude", "*", f"{machine.host}:{machine.data}", "./")
        flat = [arg for pattern in pool_outputs.PATTERNS for arg in ("--include", pattern)]
        rsync(*excludes, *flat, "--exclude", "*", f"{machine.host}:{machine.data}", f"./{pool_outputs.POOL}/")
        removed = forget_put_aside()
        print(f"{time.strftime('%H:%M:%S')} {machine.name}: výpisy sem" + (f", smazáno odložených {removed}" if removed else ""), flush=True)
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
    """Jobs put aside by lamac_put_aside.py: never pulled back."""
    return sorted({p.stem for p in Path("checkpoints/zpracovano").glob("*.json")} | {p.stem for p in Path("checkpoints/stare").glob("*.json")})


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--every", type=int, default=900, help="seconds between rounds")
    p.add_argument("--once", action="store_true")
    return p.parse_args()


if __name__ == "__main__":
    main()
