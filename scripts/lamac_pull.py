"""
Pulls the breaker's status files, outputs and checkpoints from a machine that is not in the Syncthing folder (the
staging VPS rfoxstaging, reached through shoggden) into data/ here, every few minutes, so that `watch cat
data/lamac_status/*.txt` shows that machine too. Only files newer there than here are taken (rsync --update);
the job names there do not overlap with the jobs of the VPS and the Pi.

Run from data/: nohup uv run --project .. python ../scripts/lamac_pull.py > lamac_pull.log 2>&1 &
"""

from __future__ import annotations

import os
import time
import argparse

import sh

HOST = "root@[2a03:3b40:fe:74c::1]"
JUMP = "bystrousak@shoggden.rfox.eu"
REMOTE = "/root/voynich/data/"
PATTERNS = ("lamac_status/***", "checkpoints/***", "lamac_*_run.txt", "lamac_*.err", "lamac_queue_*.log", "wheel_table_rules_*")


def main() -> None:
    args = parse_args()
    env = dict(os.environ, SSH_AUTH_SOCK="")
    rsync = sh.rsync.bake("-az", "--update", "--timeout=120", "-e", f"ssh -o BatchMode=yes -J {JUMP}", _env=env, _tty_out=False)
    while True:
        includes = [arg for pattern in PATTERNS for arg in ("--include", pattern)]
        excludes = [arg for name in put_aside_names() for suffix in (".json", ".lock", ".txt") for arg in ("--exclude", f"{name}{suffix}")]
        try:
            rsync(*excludes, *includes, "--include", "*/", "--exclude", "*", f"{HOST}:{REMOTE}", "./")
            removed = forget_put_aside()
            print(f"{time.strftime('%H:%M:%S')} staženo" + (f", smazáno odložených {removed}" if removed else ""), flush=True)
        except sh.ErrorReturnCode as error:
            print(f"{time.strftime('%H:%M:%S')} rsync selhal: {error.stderr.decode(errors='replace')[-300:]}", flush=True)
        if args.once:
            return
        time.sleep(args.every)


def forget_put_aside() -> int:
    """Copies of put-aside jobs that came back anyway are removed again."""
    from pathlib import Path
    removed = 0
    for name in put_aside_names():
        for path in (Path("checkpoints") / f"{name}.json", Path("checkpoints") / f"{name}.lock", Path("lamac_status") / f"{name}.txt", Path("lamac_status/hotovo") / f"{name}.txt"):
            if path.exists():
                path.unlink()
                removed += 1
    return removed


def put_aside_names() -> list[str]:
    """Jobs put aside by lamac_prehled.py --odloz: never pulled back."""
    from pathlib import Path
    return sorted({p.stem for p in Path("checkpoints/zpracovano").glob("*.json")} | {p.stem for p in Path("checkpoints/stare").glob("*.json")})


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--every", type=int, default=300, help="seconds between pulls")
    p.add_argument("--once", action="store_true")
    return p.parse_args()


if __name__ == "__main__":
    main()
