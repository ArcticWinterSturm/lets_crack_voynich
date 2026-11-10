"""
What a pool job (or a try) needs to live on the pool: a stop on SIGTERM (install_stop, stop_requested, exit
STOPPED), the store when the machine has credentials (remote_store), the checkpoint pulled before the start and pushed
at most once in PUSH_EVERY seconds (pull_checkpoint, push_due, push_checkpoint_bytes; an unfinished state never
overwrites a finished one, exit TAKEN_ELSEWHERE), the status at most once in STATUS_EVERY seconds (put_status), a data
file of the code bundle (bundle_file), the name a part or piece adds to the job (piece_suffix, as the runner's
part_suffix), exit NOT_YET when a lower floor is missing (not_yet), and whether a process lives (pid_alive).

Taken verbatim from lamac.py (13 Oct 2026, archived in phase 1b of the refactor); README.md beside this file.
"""

from __future__ import annotations

import os
import sys
import json
import time
import argparse
from pathlib import Path
from pool.lamac_api import machine_name
from pool.lamac_api import checkpoint_progress

TAKEN_ELSEWHERE = 3
STOPPED = 4
NOT_YET = 5
STOP_REQUESTED = False
PUSH_EVERY = 60
STATUS_EVERY = 20
PUSHED_AT: dict[str, float] = {}
STATUS_AT: dict[str, float] = {}


def install_stop() -> None:
    """SIGTERM asks the job to stop cleanly: the move loop saves its checkpoint at the next move and exits with
    STOPPED, so a machine can be taken out of the pool (the notebook) without losing anything.

    Only the process that installed it stops this way. A forked child (a worker of multiprocessing.Pool) inherits the
    handler; there SIGTERM kills as it does by default, or Pool.terminate() would wait for the worker for ever."""
    import signal

    owner = os.getpid()

    def request(signum, frame):
        global STOP_REQUESTED
        if os.getpid() != owner:
            signal.signal(signal.SIGTERM, signal.SIG_DFL)
            os.kill(os.getpid(), signal.SIGTERM)
            return

        STOP_REQUESTED = True

    signal.signal(signal.SIGTERM, request)


def stop_requested() -> bool:
    return STOP_REQUESTED


def remote_store():
    """The rfox_api client (lamac_api.Api) when this machine has credentials, else None; one per process."""
    global _REMOTE
    if _REMOTE is False:
        from pool.lamac_api import Api
        _REMOTE = Api.from_config_or_none()
    return _REMOTE


_REMOTE = False


def not_yet(why: str) -> None:
    """
    The job cannot start yet (a lower floor's checkpoint is missing): exit NOT_YET, which the runner answers by
    returning the message into the queue later, not into the DLQ.
    """
    print(f"not yet: {why}", file=sys.stderr)
    sys.exit(NOT_YET)


def pull_checkpoint(path: Path) -> None:
    """Before a job starts: the copy in the store replaces the local file when it got further (another machine
    ran the job last), or when there is no local file at all."""
    api = remote_store()
    if api is None:
        return
    try:
        remote = api.fetch_checkpoint(path.stem)
    except (OSError, ValueError) as error:
        print(f"   checkpoint ze store nejde stáhnout: {str(error)[:100]}", flush=True)
        return
    if remote is None:
        return
    remote_state = json.loads(remote)
    local_state = json.loads(path.read_text()) if path.exists() else None
    if local_state is None or checkpoint_progress(remote_state) > checkpoint_progress(local_state):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(remote)
        print(f"   checkpoint vzat ze store ({checkpoint_progress(remote_state)} proti {checkpoint_progress(local_state) if local_state else 'nic'} tady)", flush=True)


def piece_suffix(args: argparse.Namespace) -> str:
    """What a part or a piece of a run adds to the job's name: `_kontrola` for a part, `_rukopis-null1_s2` for a
    piece (one phase, one seed; the part is in the phase). The runner's part_suffix builds the same from the
    command line, so the checkpoint and the status of a job share one name."""
    phase, seed = getattr(args, "phase", None), getattr(args, "seed", None)
    if phase:
        return f"_{phase.replace(':', '-')}" + ("" if seed is None else f"_s{seed}")
    return "" if getattr(args, "part", "all") == "all" else f"_{args.part}"


def push_due(job: str, force: bool = False) -> bool:
    """Whether the store gets this job's checkpoint now: at most once in PUSH_EVERY seconds per job unless
    forced (a phase end, a stop). The sieve pushed after every program, eleven gzipped checkpoints a second
    across the machines (15 Oct 2026), and the API's server fell behind."""
    now = time.time()
    if not force and now - PUSHED_AT.get(job, 0.0) < PUSH_EVERY:
        return False
    PUSHED_AT[job] = now
    return True


def push_checkpoint_bytes(job: str, data: bytes, force: bool = False) -> None:
    api = remote_store()
    if api is None or not push_due(job, force):
        return
    try:
        if would_undo_finished(api, job, data):
            print("   the store checkpoint is finished (another machine finished the job), an unfinished state does not overwrite it, exiting", flush=True)
            sys.exit(TAKEN_ELSEWHERE)
        api.put_checkpoint_bytes(job, data)
    except (OSError, ValueError) as error:
        print(f"   checkpoint do store nejde uložit: {str(error)[:100]}", flush=True)


def would_undo_finished(api, job: str, data: bytes) -> bool:
    """
    Whether pushing this unfinished checkpoint would overwrite a finished one in the store. The process the
    in-flight record names (host and PID) holds the lease and writes without looking. Any other process may be an
    older holder whose job was put back and finished elsewhere while it ran on: yield_to_holder lets it write once
    the finisher has cleared the record. On 17 Oct 2026 t14 lost its heartbeat at 09:52, nine rosetta shards were
    finished elsewhere by 10:26 and the pause at 10:28 stopped t14's copies, whose stop-save overwrote all nine.
    """
    info = api.inflight_record(job)
    if info and info.get("host") == api.host and str(info.get("pid")) == str(os.getpid()):
        return False
    if json.loads(data).get("finished"):
        return False
    return api.checkpoint_finished(job)


def pid_alive(pid: str) -> bool:
    """Running, and not a zombie (a child nobody has reaped answers a signal but does nothing any more)."""
    try:
        os.kill(int(pid), 0)
        state = Path(f"/proc/{int(pid)}/stat").read_text().rsplit(")", 1)[1].split()[0]
    except (OSError, ValueError, IndexError):
        return False
    return state != "Z"


def bundle_file(name: str) -> Path:
    """
    A data file of the code bundle (scripts/*.json, lamac_api.code_files) beside the deployed scripts. Found by this
    module's place, never by the main script's: a try runs its script from a folder in /tmp, a pool job from data/.

    Raises:
        FileNotFoundError: When the file is not there (not in the bundle, or not deployed yet).
    """
    path = Path(__file__).resolve().parents[2] / name
    if not path.is_file():
        raise FileNotFoundError(f"{name} is not beside the deployed scripts in {path.parent}: is it a scripts/*.json of the code bundle, and deployed?")
    return path


def put_status(name: str, text: str, status_dir: Path, force: bool = False) -> None:
    """The status of a job: into the store; into data/lamac_status/<job>.txt only without the store. At most
    once in STATUS_EVERY seconds per job unless forced (the final status)."""
    now = time.time()
    if not force and now - STATUS_AT.get(name, 0.0) < STATUS_EVERY:
        return
    STATUS_AT[name] = now
    api = remote_store()
    if api is not None:
        try:
            api.put_status(name, text)
            return
        except (OSError, ValueError) as error:
            print(f"   stav do store nejde uložit: {str(error)[:100]}", flush=True)
    status_dir.mkdir(parents=True, exist_ok=True)
    (status_dir / f"{name}.txt").write_text(text)
