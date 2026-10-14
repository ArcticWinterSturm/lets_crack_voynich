"""
A queue of breaker jobs for one machine: keeps up to --slots jobs of scripts/lamac.py running, takes the next
one from the jobs file whenever a slot frees, skips jobs whose checkpoint says finished, and re-reads the jobs
file every round, so that jobs appended later are picked up (RemoteFox, 13 Oct 2026: run everything at once,
the only limit is the memory of the VPS).

Jobs file  one job per line, the arguments of lamac.py after the script name, for example
           --variant states64 --lang ofr --part rukopis
           A line starting with `kolo:` is a job of lamac_kolo.py (the breaker through the wheel), for example
           kolo: --mode shift --step 0 --lang ofr
           and `slovo:` one of lamac_slovo.py (the word as a letter).
           A line starting with # is skipped. The job's name (for the checkpoint and the output) is the variant,
           the language and the extras that lamac.py puts in its own name; --checkpoint and the output are added
           here: data/checkpoints/<name>.json and data/lamac_<name>_run.txt (appended).
Lock       lamac.py keeps checkpoints/<name>.lock fresh with every checkpoint; a job whose lock is younger than
           LOCK_MINUTES is running (here or on another machine) and is skipped, so the queue can be restarted.
Stop       kill the queue by its PID file; the running jobs go on. Kill a job by its own PID (printed here).

Run from data/: PYTHONPATH=../scripts nohup uv run --project .. python ../scripts/lamac_queue.py --jobs lamac_jobs_<host>.txt --slots 6 > lamac_queue.log 2>&1 &
"""

from __future__ import annotations

import os
import sys
import json
import time
import shlex
import argparse
import subprocess
from pathlib import Path

POLL_SECONDS = 20
LOCK_MINUTES = 15


def main() -> None:
    args = parse_args()
    free = max(1, (os.cpu_count() or 2) - 1)
    if args.slots > free:
        print(f"{time.strftime('%H:%M:%S')} míst {args.slots} -> {free}: jedno jádro zůstává volné (RemoteFox 14. 10.)", flush=True)
        args.slots = free
    running: dict[str, subprocess.Popen] = {}
    started: set[str] = set()
    idle = False
    while True:
        for name, proc in list(running.items()):
            if proc.poll() is not None:
                print(f"{time.strftime('%H:%M:%S')} doběhla {name} (návratový kód {proc.returncode})", flush=True)
                del running[name]
        while len(running) + locked_elsewhere(args.jobs, running) < args.slots:
            job = next_job(args.jobs, started)
            if job is None:
                break
            name = job_name(job)
            started.add(name)
            if finished(Path("checkpoints") / f"{name}.json"):
                print(f"{time.strftime('%H:%M:%S')} {name}: checkpoint říká hotovo, přeskočeno", flush=True)
                continue
            if locked(Path("checkpoints") / f"{name}.lock"):
                print(f"{time.strftime('%H:%M:%S')} {name}: běží jinde (čerstvý zámek), přeskočeno", flush=True)
                continue
            running[name] = launch(job, name, args.python)
            print(f"{time.strftime('%H:%M:%S')} spuštěna {name}, PID {running[name].pid}", flush=True)
        if not running and next_job(args.jobs, started) is None and not idle:
            print(f"{time.strftime('%H:%M:%S')} fronta prázdná, čekám na nové řádky", flush=True)
        idle = not running and next_job(args.jobs, started) is None
        time.sleep(POLL_SECONDS)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--jobs", type=Path, required=True)
    p.add_argument("--slots", type=int, default=3)
    p.add_argument("--python", default=sys.executable, help="the interpreter to run lamac.py with (the uv one by default)")
    return p.parse_args()


def next_job(path: Path, started: set[str]) -> list[str] | None:
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        job = shlex.split(line)
        if job_name(job) not in started:
            return job
    return None


def job_name(job: list[str]) -> str:
    values = {job[i]: job[i + 1] for i in range(len(job) - 1) if job[i].startswith("--")}
    if job and job[0] == "prstenec3:":
        return f"prstenec{values.get('--ring', '3')}" + ("_pageline" if values.get("--state", "line") == "pageline" else "") + f"_{values.get('--lang', 'ofr')}" + ("" if values.get("--part", "all") == "all" else f"_{values['--part']}")
    if job and job[0] == "teorie:":
        walk = values.get("--walk", "word")
        return f"teorie_o{values.get('--open', '2')}_v{values.get('--out', '3')}_{values.get('--state', 'page')}" + ("" if values.get("--pieces", "items") == "items" else "_proj") + ("" if values.get("--click", "row") == "row" else f"_{values['--click']}") + ("" if walk == "word" else f"_{walk}") + ("" if "--sample" not in values else f"_s{values['--sample']}") + f"_{values.get('--lang', 'ofr')}" + ("" if values.get("--part", "all") == "all" else f"_{values['--part']}")
    if job and job[0] == "hruba:":
        return f"hruba_{values.get('--shard', '0')}of{values.get('--shards', '1')}_{values.get('--lang', 'ofr')}"
    if job and job[0] == "jadro:":
        return f"jadro_{values.get('--unit', 'letter')}_{values.get('--lang', 'latin')}" + ("" if values.get("--part", "all") == "all" else f"_{values['--part']}")
    if job and job[0] == "jednotky:":
        return f"jednotky_{values.get('--lang', 'ofr')}" + ("" if values.get("--part", "all") == "all" else f"_{values['--part']}")
    if job and job[0] == "slovo:":
        return f"slovo_{values.get('--lang', 'latin')}" + ("" if values.get("--part", "all") == "all" else f"_{values['--part']}")
    if job and job[0] == "kolo:":
        step = values.get("--step", "-1")
        name = f"kolo_{values.get('--mode', 'shift')}_step{'x' if step == '-1' else step}" + ("" if values.get("--row12", "r") == "r" else f"_row12{values['--row12']}") + ("" if values.get("--state", "states64") == "states64" else f"_{values['--state']}") + f"_{values.get('--lang', 'ofr')}"
        if values.get("--part", "all") != "all":
            name += f"_{values['--part']}"
        return name
    name = f"{values.get('--variant', 'states64')}_{values.get('--lang', 'ofr')}"
    if values.get("--control-text"):
        name += f"_ctext_{values['--control-text'].split('_')[1]}"
    if values.get("--bench", "sign") != "sign":
        name += "_ee"
    if values.get("--cap", "2") != "2":
        name += f"_cap{values['--cap']}"
    if values.get("--tie-cost", "0.5") != "0.5":
        name += f"_tie{float(values['--tie-cost']):g}"
    if values.get("--null", "random") != "random":
        name += f"_null{values['--null']}"
    if values.get("--part", "all") != "all":
        name += f"_{values['--part']}"
    return name


def finished(checkpoint: Path) -> bool:
    """Finished, or put aside after being written up (checkpoints/zpracovano, checkpoints/stare)."""
    for folder in ("zpracovano", "stare"):
        if (checkpoint.parent / folder / checkpoint.name).exists():
            return True
    if not checkpoint.exists():
        return False
    return bool(json.loads(checkpoint.read_text()).get("finished"))


def locked_elsewhere(path: Path, running: dict) -> int:
    """Jobs of the file with a fresh lock that this queue did not start: they take slots too."""
    count = 0
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name = job_name(shlex.split(line))
        if name not in running and locked(Path("checkpoints") / f"{name}.lock"):
            count += 1
    return count


def locked(lock: Path) -> bool:
    return lock.exists() and time.time() - lock.stat().st_mtime < LOCK_MINUTES * 60


def launch(job: list[str], name: str, python: str) -> subprocess.Popen:
    out = open(f"lamac_{name}_run.txt", "a")
    err = open(f"lamac_{name}.err", "w")
    env = dict(os.environ, PYTHONPATH="../scripts")
    scripts = {"kolo:": "../scripts/lamac_kolo.py", "slovo:": "../scripts/lamac_slovo.py", "prstenec3:": "../scripts/lamac_prstenec3.py", "teorie:": "../scripts/lamac_teorie.py", "jednotky:": "../scripts/lamac_jednotky.py", "jadro:": "../scripts/lamac_jadro.py", "hruba:": "../scripts/lamac_hruba.py"}
    script = scripts.get(job[0], "../scripts/lamac.py") if job else "../scripts/lamac.py"
    args = job[1:] if job and job[0] in scripts else job
    return subprocess.Popen([python, script, *args, "--checkpoint", f"checkpoints/{name}.json"], stdout=out, stderr=err, env=env)


if __name__ == "__main__":
    main()
