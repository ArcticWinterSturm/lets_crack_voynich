"""
Deploy the breaker scripts to every machine the clean way: on every machine at once (one worker per machine)
the runner is drained (its jobs save their checkpoints and go back to the queue) and stopped and every breaker
process left is killed by PID; then scripts/ goes there by rsync and the md5 of every scripts/*.py is checked
against this tree; then the runner starts the way that machine starts it (user unit, system unit, or
lamac_restart.py) and the machine reports one runner. A machine whose copy failed stays stopped and the report
says so: nothing runs old code after a deploy.
Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_deploy.py [--only rfoxstaging,vps] [--copy-only]
"""

from __future__ import annotations

import os
import json
import time
import hashlib
import argparse
import subprocess
from pathlib import Path
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor

import sh

SCRIPTS = Path(__file__).resolve().parent
UNIT = "voynich-lamac-queue"
STEP_SECONDS = 400


@dataclass(frozen=True)
class Target:
    name: str
    host: str | None
    jump: str | None
    data: str
    python: str
    start: str
    slots: int
    all_cores: bool = False

    @property
    def scripts(self) -> str:
        return str(Path(self.data).parent / "scripts") + "/"


TARGETS = (
    Target("rpi5", None, None, str(SCRIPTS.parent / "data"), str(Path.home() / "voynich_venv/bin/python3"), "systemd-user", 3),
    Target("vps", "bystrousak@rfox.eu", None, "/home/bystrousak/syncthing_public/tmp/voynich/data", "/home/bystrousak/voynich_venv/bin/python3", "systemd-user", 7),
    Target("shoggden", "bystrousak@shoggden.rfox.eu", None, "/home/bystrousak/voynich/data", "/home/bystrousak/voynich/.venv/bin/python", "systemd-user", 2, True),
    Target("rfoxstaging", "root@[2a03:3b40:fe:74c::1]", "bystrousak@shoggden.rfox.eu", "/root/voynich/data", "/root/voynich/.venv/bin/python", "detached", 14, True),
    Target("rfoxplayground", "root@185.8.164.57", "bystrousak@shoggden.rfox.eu", "/root/voynich/data", "/root/voynich/.venv/bin/python", "systemd-system", 8, True),
    Target("bherzet", "bherzet", None, "/home/remotefox/voynich/data", "/home/remotefox/voynich/.venv/bin/python", "systemd-user", 2, True),
)

ON_MACHINE = r'''
import os, sys, json, time, signal, hashlib, subprocess
from pathlib import Path
phase, data, python, mode, unit, slots, all_cores = sys.argv[1:8]
os.chdir(data)
SYSTEMCTL = {"systemd-user": ["systemctl", "--user"], "systemd-system": ["systemctl"]}


def breakers():
    me, uid, found = os.getpid(), os.getuid(), {}
    for d in Path("/proc").iterdir():
        if not d.name.isdigit() or int(d.name) == me:
            continue
        try:
            if d.stat().st_uid != uid:
                continue
            cmd = (d / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
        except OSError:
            continue
        if "lamac_queue.py" in cmd or ("scripts/lamac_" in cmd and "--checkpoint" in cmd):
            found[int(d.name)] = cmd[:90]
    return found


report = {}
if phase == "stop":
    r = subprocess.run([python, "../scripts/lamac_queue.py", "--drain"], capture_output=True, text=True, timeout=300)
    report["drain"] = (r.stdout.strip() + r.stderr.strip())[-120:]
    if mode in SYSTEMCTL:
        subprocess.run(SYSTEMCTL[mode] + ["stop", unit], capture_output=True)
    left = breakers()
    for pid in left:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    for _ in range(20):
        if not any(Path(f"/proc/{pid}").exists() for pid in left):
            break
        time.sleep(1)
    for pid in left:
        if Path(f"/proc/{pid}").exists():
            os.kill(pid, signal.SIGKILL)
    report["killed"] = sorted(left.values())
    report["still_running"] = sorted(breakers().values())
elif phase == "start":
    if mode in SYSTEMCTL:
        r = subprocess.run(SYSTEMCTL[mode] + ["start", unit], capture_output=True, text=True)
        report["start"] = (r.stderr.strip() or "unit started")[-120:]
    else:
        r = subprocess.run([python, "../scripts/lamac_restart.py", "--slots", slots, "--python", python] + (["--all-cores"] if all_cores == "1" else []), capture_output=True, text=True, timeout=120)
        report["start"] = (r.stdout.strip() + r.stderr.strip())[-120:]
    time.sleep(6)
    report["runners"] = sorted(cmd for cmd in breakers().values() if "lamac_queue.py" in cmd)
    report["jobs"] = sum(1 for cmd in breakers().values() if "lamac_queue.py" not in cmd)
report["md5"] = {p.name: hashlib.md5(p.read_bytes()).hexdigest() for p in Path("../scripts").glob("*.py")}
print("REPORT " + json.dumps(report))
'''


def main() -> None:
    args = parse_args()
    targets = [t for t in TARGETS if not args.only or t.name in args.only]
    wanted = {path.name: hashlib.md5(path.read_bytes()).hexdigest() for path in SCRIPTS.glob("*.py")}
    with ThreadPoolExecutor(max_workers=len(targets)) as pool:
        if not args.copy_only:
            say("stopping", dict(zip((t.name for t in targets), pool.map(stop, targets))))
        copied = dict(zip((t.name for t in targets), pool.map(copy, targets)))
        say("copying", copied)
        if args.copy_only:
            return
        starting = [t for t in targets if copied[t.name] == "ok"]
        started = dict(zip((t.name for t in starting), pool.map(lambda t: start(t, wanted), starting)))
    for t in targets:
        if t.name not in started:
            started[t.name] = "STAYS STOPPED: the copy failed, fix it and run again"
    say("starting", started)


def say(step: str, verdicts: dict[str, str]) -> None:
    print(f"{time.strftime('%H:%M:%S')} {step}", flush=True)
    for name, verdict in verdicts.items():
        print(f"  {name:<15} {verdict}", flush=True)


def stop(target: Target) -> str:
    report = on_machine(target, "stop")
    if "error" in report:
        return report["error"]
    killed = f", killed by hand {len(report['killed'])}" if report["killed"] else ""
    left = f"; STILL RUNNING {report['still_running']}" if report["still_running"] else ""
    return f"{report['drain'] or 'drained'}{killed}{left}"


def copy(target: Target) -> str:
    if target.host is None:
        return "ok"
    for attempt in (1, 2):
        try:
            sh.rsync("-az", "--timeout=120", "-e", "ssh " + " ".join(ssh_options(target)), "--exclude", "__pycache__", "--exclude", "*.sync-conflict-*", str(SCRIPTS) + "/", f"{target.host}:{target.scripts}", _env=env(), _tty_out=False)
            return "ok"
        except sh.ErrorReturnCode as error:
            if attempt == 2:
                return f"FAILED: {error.stderr.decode(errors='replace').strip()[-160:]}"
    return "FAILED"


def start(target: Target, wanted: dict[str, str]) -> str:
    report = on_machine(target, "start")
    if "error" in report:
        return report["error"]
    there = report["md5"]
    stale = sorted(name for name in wanted if there.get(name) != wanted[name])
    extra = sorted(name for name in there if name not in wanted)
    runners = len(report["runners"])
    verdict = f"{report['start']}; runners {runners}{'' if runners == 1 else ' (!)'}, jobs {report['jobs']}"
    if stale:
        verdict += f"; NOT IN STEP: {', '.join(stale)}"
    if extra:
        verdict += f"; extra there: {', '.join(extra)}"
    return verdict


def on_machine(target: Target, phase: str) -> dict:
    """The step script run on the machine (over ssh, or here for this machine) and its report."""
    argv = [phase, target.data, target.python, target.start, UNIT, str(target.slots), "1" if target.all_cores else "0"]
    try:
        if target.host is None:
            out = subprocess.run([target.python, "-", *argv], input=ON_MACHINE, capture_output=True, text=True, timeout=STEP_SECONDS)
            text, err = out.stdout, out.stderr
        else:
            out = sh.ssh(*ssh_options(target), target.host.replace("[", "").replace("]", ""), f"{target.python} - {' '.join(argv)}", _in=ON_MACHINE, _env=env(), _tty_out=False, _timeout=STEP_SECONDS)
            text, err = str(out), ""
    except (sh.ErrorReturnCode, sh.TimeoutException, subprocess.TimeoutExpired) as error:
        detail = getattr(error, "stderr", b"")
        return {"error": f"FAILED: {(detail.decode(errors='replace') if isinstance(detail, bytes) else str(error)).strip()[-200:]}"}
    for line in text.splitlines():
        if line.startswith("REPORT "):
            return json.loads(line[7:])
    return {"error": f"FAILED: no report ({(text + err).strip()[-200:]})"}


def ssh_options(target: Target) -> list[str]:
    return ["-o", "BatchMode=yes", "-o", "ConnectTimeout=20"] + (["-J", target.jump] if target.jump else [])


def env() -> dict[str, str]:
    """Without the forwarded agent socket: a dead one makes every ssh hang."""
    return dict(os.environ, SSH_AUTH_SOCK="")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", default=None, help="comma-separated machine names; default all")
    p.add_argument("--copy-only", action="store_true", help="rsync the scripts, touch no runner (a change nothing running needs)")
    args = p.parse_args()
    args.only = set(args.only.split(",")) if args.only else None
    return args


if __name__ == "__main__":
    main()
