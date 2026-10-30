"""
The ssh fallback of a deploy: for bootstrapping a machine (no runner yet, or a runner too old to know the order
`deploy`) or when the control plane is down. The normal path is `lamac_api.py deploy`: the code goes through the
store and every runner installs it itself, verified against the manifest, with no ssh (see lamac_api.py).

Deploy the breaker scripts to every machine over ssh, all machines at once (one thread per machine). Every
machine runs exactly one runner, the unit voynich-lamac-queue (a user unit or a system unit), and the deploy
touches it only through systemctl (RemoteFox 15 Oct 2026: one runner, a restart is a stop of the service, never a
kill). The steps, one line per machine per step:

stop      `systemctl stop`: SIGTERM makes the runner drain (its jobs save their checkpoints and go back to the
          queue), KillMode=mixed ends whatever of the unit is left
copy      rsync of scripts/
md5       the md5 of every scripts/*.py there against this tree
start     `systemctl start`
check     the unit's MainPID is alive and is the only lamac_queue.py process on the machine

A machine whose copy or md5 failed stays stopped and the report says so: nothing runs old code after a deploy.
Nothing is killed by PID.
Run from data/:
PYTHONPATH=../scripts python ../scripts/pool/lamac_deploy.py [--only rfoxstaging,vps] [--copy-only]
"""

from __future__ import annotations

import os
import sys
import json
import time
import shlex
import hashlib
import argparse
import threading
import subprocess
from pathlib import Path
from functools import partial
from dataclasses import dataclass

import sh

SCRIPTS = Path(__file__).resolve().parents[1]
STEP_SECONDS = 400
PRINTING = threading.Lock()


@dataclass(frozen=True)
class Target:
    name: str
    host: str | None
    jump: str | None
    root: str
    unit_scope: str

    @property
    def scripts(self) -> str:
        return f"{self.root}/scripts"

    @property
    def rsync_host(self) -> str:
        """An IPv6 address goes into brackets for rsync's host:path."""
        user, _, address = self.host.rpartition("@")
        return f"{user}@[{address}]" if ":" in address else self.host


TARGETS = (
    Target("rpi5", None, None, str(SCRIPTS.parent), "user"),
    Target("vps", "bystrousak@rfox.eu", None, "/home/bystrousak/syncthing_public/tmp/voynich", "user"),
    Target("shoggden", "bystrousak@shoggden.rfox.eu", None, "/home/bystrousak/voynich", "user"),
    Target("rfoxstaging", "root@2a03:3b40:fe:74c::1", "bystrousak@shoggden.rfox.eu", "/root/voynich", "system"),
    Target("rfoxplayground", "root@185.8.164.57", "bystrousak@shoggden.rfox.eu", "/root/voynich", "system"),
    Target("bherzet", "bherzet", None, "/home/remotefox/voynich", "user"),
)

ON_MACHINE = r'''
import os, sys, json, time, hashlib, subprocess
from pathlib import Path

phase, scope, scripts = sys.argv[1:4]
systemctl = ["systemctl", "--user"] if scope == "user" else ["systemctl"]
unit = "voynich-lamac-queue"


def processes():
    runners, jobs = [], 0
    for d in Path("/proc").iterdir():
        if not d.name.isdigit() or int(d.name) == os.getpid():
            continue
        try:
            parts = (d / "cmdline").read_bytes().decode(errors="replace").split("\0")
        except OSError:
            continue
        if any(p.endswith("lamac_queue.py") for p in parts) and "--drain" not in parts:
            runners.append(int(d.name))
        elif any("scripts/lamac_" in p for p in parts) and "--checkpoint" in parts:
            jobs += 1
    return runners, jobs


def unit_state():
    out = subprocess.run(systemctl + ["show", unit, "-p", "ActiveState", "-p", "MainPID"], capture_output=True, text=True).stdout
    values = dict(line.split("=", 1) for line in out.splitlines() if "=" in line)
    return values.get("ActiveState", "?"), int(values.get("MainPID") or 0)


report = {}
if phase in ("stop", "start"):
    began = time.time()
    done = subprocess.run(systemctl + [phase, unit], capture_output=True, text=True, timeout=300)
    report["seconds"] = round(time.time() - began)
    report["systemctl"] = done.stderr.strip()[-160:] if done.returncode else ""
elif phase == "check":
    time.sleep(8)
elif phase == "md5":
    report["md5"] = {p.name: hashlib.md5(p.read_bytes()).hexdigest() for p in Path(scripts).glob("*.py")}
report["state"], report["main_pid"] = unit_state()
report["alive"] = report["main_pid"] > 0 and Path(f"/proc/{report['main_pid']}").exists()
report["runners"], report["jobs"] = processes()
print("REPORT " + json.dumps(report))
'''


def main() -> None:
    args = parse_args()
    unknown = (args.only or set()) - {t.name for t in TARGETS}
    if unknown:
        raise ValueError(f"unknown machines: {', '.join(sorted(unknown))}")

    targets = [t for t in TARGETS if args.only is None or t.name in args.only]
    wanted = {path.name: hashlib.md5(path.read_bytes()).hexdigest() for path in SCRIPTS.glob("*.py")}
    threads = [threading.Thread(target=deploy, args=(t, wanted, args.copy_only), name=t.name) for t in targets]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


def deploy(target: Target, wanted: dict[str, str], copy_only: bool) -> None:
    """The steps of one machine in order; the first that fails ends the machine's deploy."""
    steps = [("copy", copy), ("md5", partial(compare_md5, wanted=wanted))]
    if not copy_only:
        steps = [("stop", stop), *steps, ("start", start), ("check", check_single_runner)]
    for step, run in steps:
        ok, verdict = run(target)
        say(target, step, verdict)
        if ok:
            continue

        if not copy_only and step in ("copy", "md5"):
            say(target, "result", "STAYS STOPPED: fix the copy and run again")
        return


def say(target: Target, step: str, verdict: str) -> None:
    with PRINTING:
        print(f"{time.strftime('%H:%M:%S')} {target.name:<15} {step:<6} {verdict}", flush=True)


def stop(target: Target) -> tuple[bool, str]:
    report = on_machine(target, "stop")
    if "error" in report:
        return False, report["error"]

    verdict = f"{report['systemctl'] or 'stopped'} in {report['seconds']} s, unit {report['state']}, runners left {len(report['runners'])}, jobs left {report['jobs']}"
    if report["state"] not in ("inactive", "failed") or report["runners"]:
        return False, f"FAILED: {verdict}; nothing copied"
    return True, verdict


def copy(target: Target) -> tuple[bool, str]:
    if target.host is None:
        return True, "this tree"

    error = None
    for _ in range(2):
        try:
            sh.rsync("-az", "--timeout=120", "-e", shlex.join(["ssh", *ssh_options(target)]), "--exclude", "__pycache__", "--exclude", "*.sync-conflict-*", f"{SCRIPTS}/", f"{target.rsync_host}:{target.scripts}/", _env=env(), _tty_out=False)
            return True, "ok"
        except sh.ErrorReturnCode as failure:
            error = failure
    return False, f"FAILED: {error.stderr.decode(errors='replace').strip()[-160:]}"


def compare_md5(target: Target, wanted: dict[str, str]) -> tuple[bool, str]:
    report = on_machine(target, "md5")
    if "error" in report:
        return False, report["error"]

    there = report["md5"]
    stale = sorted(name for name in wanted if there.get(name) != wanted[name])
    extra = sorted(name for name in there if name not in wanted)
    verdict = f"NOT IN STEP: {', '.join(stale)}" if stale else f"all {len(wanted)} scripts match"
    if extra:
        verdict += f"; extra there: {', '.join(extra)}"
    return not stale, verdict


def start(target: Target) -> tuple[bool, str]:
    report = on_machine(target, "start")
    if "error" in report:
        return False, report["error"]

    if report["systemctl"]:
        return False, f"FAILED: {report['systemctl']}"
    return True, f"started, unit {report['state']}, MainPID {report['main_pid']}"


def check_single_runner(target: Target) -> tuple[bool, str]:
    report = on_machine(target, "check")
    if "error" in report:
        return False, report["error"]

    verdict = f"unit {report['state']}, MainPID {report['main_pid']}, runners {report['runners']}, jobs {report['jobs']}"
    if not report["alive"] or report["runners"] != [report["main_pid"]]:
        return False, f"FAILED: {verdict}"
    return True, f"one runner = MainPID; {verdict}"


def on_machine(target: Target, phase: str) -> dict:
    """The step script run on the machine (over ssh, or here for this machine) and its report."""
    argv = ["python3", "-", phase, target.unit_scope, target.scripts]
    try:
        if target.host is None:
            text = subprocess.run(argv, input=ON_MACHINE, capture_output=True, text=True, timeout=STEP_SECONDS, check=True).stdout
        else:
            text = str(sh.ssh(*ssh_options(target), target.host, shlex.join(argv), _in=ON_MACHINE, _env=env(), _tty_out=False, _timeout=STEP_SECONDS))
    except (sh.ErrorReturnCode, subprocess.CalledProcessError) as error:
        detail = error.stderr.decode(errors="replace") if isinstance(error.stderr, bytes) else error.stderr
        return {"error": f"FAILED: {detail.strip()[-200:]}"}
    except (sh.TimeoutException, subprocess.TimeoutExpired):
        return {"error": f"FAILED: no answer within {STEP_SECONDS} s"}

    for line in text.splitlines():
        if line.startswith("REPORT "):
            return json.loads(line[7:])
    return {"error": f"FAILED: no report ({text.strip()[-200:]})"}


def ssh_options(target: Target) -> list[str]:
    return ["-o", "BatchMode=yes", "-o", "ConnectTimeout=20"] + (["-J", target.jump] if target.jump else [])


def env() -> dict[str, str]:
    """Without the forwarded agent socket: a dead one makes every ssh hang."""
    return dict(os.environ, SSH_AUTH_SOCK="")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", default=None, help="comma-separated machine names; default all")
    p.add_argument("--copy-only", action="store_true", help="rsync the scripts and check their md5, touch no runner (a change nothing running needs)")
    args = p.parse_args()
    args.only = set(args.only.split(",")) if args.only else None
    return args


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
