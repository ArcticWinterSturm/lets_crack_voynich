"""
Restart the breaker queue on one machine safely: kill the runner and, when asked, the jobs of a family by PID (found
from Python, so no shell command line carries the pattern it is looking for), delete the family's checkpoints,
locks, status and run files, and start the runner detached in its own session.

Run from data/:
python ../scripts/lamac_restart.py --slots 14 --all-cores --python /root/voynich/.venv/bin/python [--clean hruba_] [--pid-file ~/.voynich_pids/lamac_queue.pid]
On the Pi the runner is the user unit voynich-lamac-queue: `systemctl --user restart voynich-lamac-queue` instead.
"""

from __future__ import annotations

import os
import sys
import time
import signal
import argparse
import subprocess
from pathlib import Path


def main() -> None:
    args = parse_args()
    here = Path(__file__).resolve().parent
    killed = kill_matching("lamac_queue.py")
    if args.clean:
        killed += kill_matching(f"checkpoints/{args.clean}")
        removed = 0
        for pattern in (f"checkpoints/{args.clean}*.json", f"checkpoints/{args.clean}*.lock*", f"lamac_status/{args.clean}*.txt", f"lamac_{args.clean}*_run.txt", f"lamac_{args.clean}*.err"):
            for path in Path(".").glob(pattern):
                path.unlink()
                removed += 1
        print(f"smazáno {removed} souborů rodiny {args.clean}")
    time.sleep(2)
    env = dict(os.environ, PYTHONPATH=str(here))
    log = open(args.log, "a")
    extra = ["--all-cores"] if args.all_cores else []
    proc = subprocess.Popen([args.python, str(here / "lamac_queue.py"), "--slots", str(args.slots), "--python", args.python, *extra], stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=env, start_new_session=True)
    if args.pid_file:
        Path(args.pid_file).expanduser().parent.mkdir(parents=True, exist_ok=True)
        Path(args.pid_file).expanduser().write_text(str(proc.pid))
    print(f"zabito {killed} procesů, runner PID {proc.pid}")


def kill_matching(needle: str) -> int:
    """SIGTERM to every process whose command line holds `needle` (never this process)."""
    me = os.getpid()
    n = 0
    for pid_dir in Path("/proc").iterdir():
        if not pid_dir.name.isdigit() or int(pid_dir.name) == me:
            continue
        try:
            cmd = (pid_dir / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
        except OSError:
            continue
        if needle in cmd and "lamac_restart.py" not in cmd:
            try:
                os.kill(int(pid_dir.name), signal.SIGTERM)
                n += 1
            except OSError:
                pass
    return n


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--slots", type=int, required=True)
    p.add_argument("--all-cores", action="store_true")
    p.add_argument("--python", default=sys.executable)
    p.add_argument("--clean", default=None, help="family prefix whose jobs are killed and whose files are deleted, e.g. hruba_")
    p.add_argument("--log", default="lamac_queue.log")
    p.add_argument("--pid-file", default=None)
    return p.parse_args()


if __name__ == "__main__":
    main()
