"""
The queue runner of the breaker jobs on one machine, fed by the shared queue in rfox_api (lamac_api.py). It keeps
up to --slots jobs running (never more than the cores minus one: RemoteFox, 14 Oct 2026, "vždy ať zůstane aspoň
jedno jádro volný"), takes the next job from the queue whenever a slot frees, and needs no synced folder for the
queue itself: RemoteFox adds jobs with `lamac_api.py add`, every machine's runner asks the same queue.

Round      every POLL_SECONDS: (1) children that ended: a finished checkpoint in the store is acked (the message
           leaves the queue; a finished copy only on this disk is pushed into the store first, put back when the
           push fails), a traceback (exit code above 0) goes to the dead-letter queue with the tail of its .err and
           leaves the main queue, a kill (signal: by hand, OOM) is put back for the next free machine (a job SIGKILLed
           KILL_LIMIT times goes to the dead-letter queue); (2) a heartbeat
           into the store for every running job, and its status file into the store for the overview;
           (3) the reaper: a job marked in flight whose heartbeat is gone (the machine died) is put back by
           whoever notices; (4) free slots are filled from the queue in the order of topics the store's `voynich/priorita` gives
           (lamac_api.py priority), topics `hruba` and `sito` only on a machine with the programs list
           (VOYNICH_PROGRAMS), `hruba_<tag>` only with that round's tables file, `test` (a small end-to-end check, `lamac_api.py add --topic test`,
           taken first when the priority puts it first) everywhere, `pomalu` last; a job of a family the priority calls slow is
           requeued under `pomalu` when taken; and only while MemAvailable stays above --mem-floor
           (a theory job takes about 1 GB; the VPS died of OOM on 12 Oct) and only a job whose family's memory
           fits above it (Memory below); a launched job gets a few seconds to
           settle before the memory is read again. A job this runner stopped itself (make_room, the order
           `stop`, the memory pressure watch) or that died unasked (SIGKILL: the OOM killer) is left to the other machines for an hour
           (FAIL_COOLDOWN), so it does not loop every round; one stopped by SIGTERM from outside (drain, pause)
           or found gone at adoption is taken again at once (15 Oct 2026: every deploy cost the brute force
           an hour on the machines with the tables).
Store      the job's status and checkpoint go into the store, not onto the disk (RemoteFox 14 Oct); a job of this
           machine the store lists with a live pid takes a slot even outside this runner, and a job that finds
           another live holder named in the store's in-flight record gives up (exit 3). The job's name (checkpoint,
           output) is derived from its arguments (job_name, as the job's own piece_suffix in box.job).
Scripts    a job line starts with a prefix of SCRIPTS (`geo_readback3: …`), which names the script under scripts/; a
           line with no known prefix is no job: into the DLQ at once, never run (no default script since phase 1b
           of the refactor, 30 Oct 2026: the old default lamac.py and the families of the other prefixes are archived).
Stop       every machine runs exactly one runner, the unit voynich-lamac-queue, and the unit stays running: the
           pool is operated through the control plane below, ssh is for debugging and bootstrapping (RemoteFox
           15 Oct 2026: "systemd service zůstane běžet, akorát při stopu prostě nic nedělá"). `systemctl stop`
           (SIGTERM to the runner) is a drain: every job is asked to stop (SIGTERM: it saves its checkpoint, exit
           STOPPED), a job still alive after DRAIN_SECONDS gets SIGKILL (its store checkpoint is from its last
           save), the messages go back into the queue and the runner ends. `lamac_queue.py --drain` (SIGUSR1)
           does the same by hand. Neither leaves a mark in the store: systemd sends SIGTERM at every shutdown,
           `systemctl restart` and every ssh deploy (lamac_deploy: stop, copy, start), and the owner's
           voynich-start.sh promises the jobs go on; the network is often gone by then too. Only the order `drain`
           keeps the machine out after the runner's next start (Orders). Kill a single job by its own PID: its
           message is put back when the runner sees it end.
Failure    a round that fails on the store (API_ERRORS; Api.request turns http.client's errors into ConnectionError)
           is logged and retried next round. Anything else is logged with its traceback and the runner re-executes
           itself, so its jobs go on as its children: the runner's own end would let systemd (KillMode=mixed) SIGKILL
           every job (24 Oct 2026: most likely a broken exchange with the store ended the runners of all machines). A taken
           message whose start fails before its in-flight record goes back at once. Before every re-exec the log's
           tail goes to the store and the new process starts from it. A start whose store does not answer waits
           for it (wait_for_pause_flag) before it adopts or takes anything; the pause flag, the cap and the slots
           are read before the first round, and a store that fails between them fails the start into a re-exec,
           so no runner takes a job on --slots without having read what the store holds.
Orders     every round the runner reads `voynich/command/<host>` in the store (`lamac_api.py command <host>|all …`)
           and answers in `voynich/command_ack/<host>`:
             pause          the jobs stopped as in a drain, then the runner idles: it beats (state "paused"),
                            obeys orders, reaps, takes no job. `voynich/paused/<host>` keeps it paused across
                            a re-exec and a restart.
             resume         takes jobs again (clears the flag, set by `pause` or `drain`).
             restart        re-executes the runner with the same arguments and the code on its disk; running
                            jobs go on and are adopted.
             deploy <ver>   installs the bundle <ver> from the store (install_bundle: sha256 of every file
                            against the manifest before, during and after the swap of scripts/), then the
                            restart path. Running jobs go on as children on the code they started with: a fix
                            of a measurement needs pause -> deploy -> resume. The installed manifest is kept
                            beside the tree (`<scripts>.deployed.json`); at start (a re-exec is one) the
                            runner reads its release v<seq> and beats it with the machine, `+dirty` when the
                            tree no longer matches it (the Pi runs from its synced git tree) and then the git
                            revision as the version; the overview marks a machine not on the latest bundle.
                            A fresh start (systemd, not a re-exec: REEXEC_ENV marks those, so no loop) also
                            catches up: when `voynich/code/current` names another version than the record (or
                            there is none), that bundle is installed the same way and the runner re-executes;
                            only the last order waits for a machine, and one offline across several deploys
                            could obey it on code that writes no record (bherzet, 17 Oct 2026). A runner that
                            lives on (a suspended notebook, a pause) checks the same once in CODE_CHECK_EVERY and in
                            the first round after a longer gap, before it reads its order (check_code). A tree in a git
                            working copy is left alone; a store that does not answer leaves the old code running.
             stop <job>     SIGTERM to one job here; its message returns, not taken here for an hour.
             drain          as `systemctl stop`, the runner ends (maintenance), but it first sets the pause flag
                            (`by` "drain"): whatever starts the runner next (a reboot, a unit start, a re-exec)
                            finds the machine paused until `resume` (5 Nov 2026: t14, drained at 9:19, booted at
                            13:08, read its stored cap and slots and took eleven jobs).
             nice <n>       niceness 0..19 for the runner (os.setpriority) and every running job; new jobs
                            inherit the runner's. Lowering it is refused by the kernel for an unprivileged
                            runner (units with Nice=19): the answer says so and gives the value in effect.
             slots <n>      the slots at once, capped as --slots is. Below the running jobs, the surplus is
                            stopped one a round, lowest topic first, without the hour's cooldown (as a pause);
                            raised, the next round fills.
             slots all      the cap becomes every core (as --all-cores), the slots that many.
             slots spare    the cap goes back to one core free (as without --all-cores), the slots that many.
           `voynich/nice/<host>`, `voynich/slots/<host>` and `voynich/cores/<host>` ("all" or "spare") keep the
           last of them across a re-exec; at start the stored cap overrides --all-cores either way, the stored
           slots override --slots and the stored niceness is applied to the adopted jobs.
Memory     every round the memory of every running job is read from /proc/<pid>/status of its process and its
           descendants: VmHWM (the process's own high-water mark, so a short peak while loading between two rounds
           is not missed) into the peak kept per family, VmRSS as what stopping the job would free now. The peak is
           kept per family (box.memory.family: the shard, a piece's phase and seed starred, `*` written `N`:
           `sito_Nof600_ofr_c23_m3`, `geo_readback3d_3aq_power_qq_N`). The peak is shared in the store as
           `voynich/mem/<family>` = {peak_mb, samples, jobs, time, host}, written at most once in MEM_PUSH_EVERY per
           family while it grows and once in MEM_REFRESH_EVERY otherwise, read at most once in MEM_READ_EVERY, so a
           new machine starts from what the pool learnt. A skeleton job's family is its floor (`kostra_p2v2`), its
           shards have no NofM. A family is trusted after MEM_MIN_SAMPLES samples or MEM_MIN_JOBS measured jobs
           that ended well (short shards never reach the samples); one not trusted counts its relatives' peak times
           RELATIVE_MARGIN (the same role of the same program in another wave, read from the store once in
           MEM_READ_EVERY per program), else its entry in MEM_UNTRUSTED_FAMILY_MB (by name prefix), else
           MEM_DEFAULT_MB, never less than it has shown so far, and never the peak of a family that is not its
           relative (20 Oct 2026: the brute force's memory follows its language's corpus, 155 MB latin to 1150 MB
           castilian, and the one peak of the program made every unseen family count castilian's). The estimate
           and its constants are box.memory's.
           The room for a job is MemAvailable minus --mem-floor, a small reserve for the system; what the running
           jobs may still grow is not reserved (RemoteFox 20 Oct 2026: "když to chcípne, tak to chcípne, ne že tam
           rezervuješ 708 MB pro úlohy, co tu paměť nikdy nežerou"); a job that outgrows its room is stopped by
           the pressure watch (Pressure below). Every job runs with oom_score_adj 1000, so the
           OOM killer takes a job, never the runner or the API beside it; a job SIGKILLed unasked is put back (flagged
           as under Pressure, not deferred) and goes to the DLQ at its KILL_LIMIT-th kill (`voynich/killed/<job>`).
           A job that does not fit (a flagged one included) is held to the end of the round and put back
           (no cooldown) and its topic is left alone for the round, so the next look goes to a lower topic (one heavy
           family on top must not use up the round's MEM_SKIPS_PER_ROUND looks on its own pieces), and
           a round that found nothing to fit waits MEM_RETRY_SECONDS before it asks again unless the room grew
           enough for the smallest of them (each look is a take and a put back on the API). make_room stops a lower
           job only for a waiting one that fits once it is gone. The skips are logged once a round (the same
           families again only after MEM_LOG_EVERY) and the beat carries their count (`mem_skipped`).
Pressure   the runner stops a job that outgrows its room before the kernel's OOM killer does, so a machine does not
           mail about OOM (RemoteFox 27 Oct 2026, after a night of such mails from the vps: "nějaký pozadový thread,
           co si všimne a nějak tomu nastaví příznak, že chce víc paměti"; the controller's design, "souhlasím s
           návrhem"). A thread of its own reads MemAvailable every PRESSURE_CHECK_EVERY seconds, /proc only and
           never the store: wheel_vm_power_C_08_7of8 on the vps (launched 07:24:42, OOM-killed 07:26:07, its family
           peaks at ~880 MB) grew ~10 MB/s, so the 300 MB floor is half a minute of growth, more than ten looks, while
           a round (20 s, plus 8 s for each launch) saw it only once the kernel had acted. Below --mem-floor the job
           holding the most RSS above the estimate it was admitted with (need_mb at launch, kept in its in-flight
           record across a re-exec) gets SIGTERM (it saves its checkpoint and exits STOPPED) and SIGKILL after
           PRESSURE_GRACE_SECONDS, or at once when the free memory falls below half the floor (its checkpoint is then
           the last save, at most lamac.PUSH_EVERY old). The most over its estimate, not the biggest: the biggest may be
           a heavy job admitted with its room counted, while the one over its estimate is what broke the count, its
           family's peak is the one that was wrong, and stopping it frees at least its excess. Nothing is reserved
           for growth still (20 Oct stands); only who stops the job changed. One job at a time: the next only once
           the last has been SIGKILLed or has ended and PRESSURE_SETTLE_SECONDS have passed. No job above its
           estimate (the API or another service beside the pool takes the memory, or every job stays within its
           estimate): none is stopped, said once, and the kernel decides as before. A job adopted from a runner
           before its in-flight record carried the estimate counts its family's need_mb at adoption, which already
           holds its own growth, so it is in practice never stopped. A try is never stopped (no checkpoint, its own
           timeout). The stopped job's flag `voynich/memneed/<job>` = {mb: its high-water mark, at least; host, time,
           stops, family} (MEMNEED_TTL) raises its family's peak to mb too, its line goes under `later` for
           MEMNEED_READ_EVERY so that every runner has read the flag before any can take it, and this machine leaves
           it for an hour. Every runner reads all flags in one request at most once in MEMNEED_READ_EVERY, and raises
           the flagged families' peaks locally ahead of the store's MEM_READ_EVERY; a flagged job needs
           MEMNEED_GROWTH times its mb (it was still growing when stopped). Room never exceeds MemTotal minus the
           floor, so a job that can never fit a machine needs no case of its own: it is held as any job too big for
           the room, and a 4 GB machine passes it on to rfoxstaging (30 GB), forpsi (32 GB) or t14. A pressure stop
           is not a kill unasked (`voynich/killed` stays); the PRESSURE_STOP_LIMIT-th stop of a job, counted in its
           flag on any machine, sends it to the DLQ: it outgrew every machine that took it.
Skip       a job whose name starts with a prefix of the priority's `skip` list is parked under the topic
           `skipped`, which no runner asks ("tohle neprocesuj"); `lamac_api.py priority --skip …` moves the
           parked messages that no longer match back.
Settle     a message keeps one receipt for its whole life (a re-take after the visibility timeout does not change
           it), so before the runner acks, puts back or posts the result of a job it re-reads the job's in-flight
           record and acts only while the record still names this machine and the job's PID; otherwise another
           machine runs that message now, and the job is dropped here without touching the queue. The reaper
           acts only while the record still names the holder whose heartbeat it found gone.
Metrics    every METRIC_EVERY seconds (the first one METRIC_EVERY after the start) the jobs alive at that
           moment go to rfox_api's metrics as core-ten-minutes: `voynich_core_10min` with the tag host and
           `voynich_core_10min_total` for the pool, each incremented by that count (RemoteFox 15 Oct 2026:
           "každé jádro jednou za deset minut inc by 1"); nothing when no job runs. A failure is logged once an
           hour and never stops the round; a token without METRICS_ALL is said once. The machine's beat carries
           the time and the count of the last report (`metric_at`, `metric_cores`).
Try        a line `try: <sha256> <name> <timeout> <hosts> args…` (`lamac_api.py try`, topic `urgent`, asked before
           every other topic, never on NO_TRY_HOSTS) runs a script from the store, not from scripts/: fetched from
           `voynich/scratch/<sha256>`, refused unless its sha256 matches, written into a temporary folder and run
           from data/ with the deployed scripts/ on PYTHONPATH under `timeout`. Whatever way it ends (but SIGTERM:
           a pause or drain puts it back), its stdout and stderr go to the results queue and the folder is removed.
           A try for other hosts (`<hosts>` not `any`) is put back and the topic left alone for the round.
Not yet    a job that exits NOT_YET (lamac.not_yet: a lower floor's checkpoint is missing) is neither crashed nor
           done: its line goes under the topic `later` out of sight for DEFER_SECONDS (lamac_api.Api.defer: the
           queue's visibility timeout returns it) and every round any runner moves the due ones back to their
           topic (Api.take_due). `voynich/deferred/<job>` counts the deferrals; past DEFER_LIMIT (12 hours) the
           job goes to the DLQ saying the lower floor never came.
Log        the last LOG_LINES lines of this runner's log go to `voynich/log/<host>` at most once a minute
           (`lamac_api.py logs <host>`); a job's traceback goes to the DLQ.

Run from data/ (user unit voynich-lamac-queue on rpi5, vps, shoggden, bherzet; system unit on rfoxplayground
and rfoxstaging):
PYTHONPATH=../scripts python ../scripts/lamac_queue.py [--slots 3] [--python ~/voynich_venv/bin/python3]
"""

from __future__ import annotations

import io
import os
import re
import sys
import json
import time
import zlib
import shlex
import shutil
import signal
import hashlib
import tarfile
import argparse
import tempfile
import threading
import traceback
import subprocess
import urllib.error
from pathlib import Path
from collections import deque
from dataclasses import field
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from box import memory  # noqa: E402
from box.job import pid_alive  # noqa: E402
from pool import pool_outputs  # noqa: E402
from pool.lamac_api import Api  # noqa: E402
from pool.lamac_api import topic_of  # noqa: E402
from pool.lamac_api import SLOT_CAPS  # noqa: E402
from pool.lamac_api import TRY_TOPIC  # noqa: E402
from pool.lamac_api import NICE_RANGE  # noqa: E402
from pool.lamac_api import TRY_PREFIX  # noqa: E402
from pool.lamac_api import METRIC_CORES  # noqa: E402
from pool.lamac_api import METRIC_EVERY  # noqa: E402
from pool.lamac_api import TRY_ANY_HOST  # noqa: E402
from pool.lamac_api import git_revision  # noqa: E402
from pool.lamac_api import SKIPPED_TOPIC  # noqa: E402
from pool.lamac_bootstrap import code_files  # noqa: E402
from pool.lamac_bootstrap import bundle_name  # noqa: E402
from pool.lamac_api import METRIC_CORES_TOTAL  # noqa: E402
from pool.lamac_bootstrap import BUNDLE_SUBDIRS  # noqa: E402
from pool.lamac_bootstrap import is_bundle_path  # noqa: E402
from pool.lamac_bootstrap import deployed_record  # noqa: E402
from pool.lamac_bootstrap import record_deployed  # noqa: E402
from pool.lamac_bootstrap import remove_empty_dirs  # noqa: E402

POLL_SECONDS = 20
REAP_EVERY = 300
HEARTBEAT_EVERY = 60
LAUNCH_SETTLE_SECONDS = 8
LOCK_MINUTES = 15
FAIL_COOLDOWN = 3600
VANISHED = -1000
TAKEN_ELSEWHERE = 3
STOPPED = 4
NOT_YET = 5
UNRUNNABLE = -1001
DEFER_SECONDS = 900
DEFER_LIMIT = 48
DEFER_TTL = 3 * 86400
KILL_LIMIT = 3
KILL_TTL = 3 * 86400
DRAIN_SECONDS = 120
LOG_LINES = 200
LOG_EVERY = 60
METRIC_FAILURE_EVERY = 3600
CODE_CHECK_EVERY = 3600
LOG_TAIL: deque[str] = deque(maxlen=LOG_LINES)
CODE_DIR = Path(__file__).resolve().parent
REEXEC_ENV = "VOYNICH_RUNNER_REEXEC"
# What a call to the store raises when the store or the way to it fails (lamac_api.Api.request turns http.client's errors into ConnectionError).
API_ERRORS = (urllib.error.URLError, OSError, ValueError)
SCRIPTS = {
    "geo_readback:": "bruteforcers/geo_readback/geo_readback.py",
    "geo_readback2:": "bruteforcers/geo_readback/geo_readback2.py",
    "geo_readback3:": "bruteforcers/geo_readback/geo_readback3.py",
    "label_readback:": "bruteforcers/label_readback/label_readback.py",
    "wheel_vm_power:": "wheel_vm_power.py",
    "f58r_blind:": "bruteforcers/f58r_blind/f58r_blind.py",
    "short_programs:": "bruteforcers/short_programs/short_programs.py",
    "short_programs_ei:": "bruteforcers/short_programs/short_programs_ei.py",
    "short_programs_eiclock:": "bruteforcers/short_programs/short_programs_eiclock.py",
    "short_programs_statecut:": "bruteforcers/short_programs/short_programs_statecut.py",
    "short_programs_f66rcol:": "bruteforcers/short_programs/short_programs_f66rcol.py",
    "short_programs_tworot:": "bruteforcers/short_programs/short_programs_tworot.py",
    "short_programs_wordgrammar:": "bruteforcers/short_programs/short_programs_wordgrammar.py",
    "thread_envelope:": "bruteforcers/thread_envelope/thread_envelope.py",
    "dial_sieve:": "analysis/kolo/dial_sieve.py",
    "dial_sweep:": "analysis/kolo/dial_sweep.py",
    "bench_sieve:": "bruteforcers/short_programs/bench_sieve.py",
    "reader_sweep:": "analysis/slovo/reader_sweep.py",
    "state_sweep:": "analysis/slovo/state_sweep.py",
    "state_more:": "analysis/slovo/state_more.py",
    "untwist_sweep:": "analysis/slovo/untwist_sweep.py",
    "untwist_tongues:": "analysis/slovo/untwist_tongues.py",
    "autokey_orders:": "analysis/slovo/autokey_orders.py",
    "last_orders:": "analysis/slovo/last_orders.py",
    "round_trip:": "bruteforcers/short_programs/round_trip.py",
    "round_trip_prefix:": "bruteforcers/short_programs/round_trip_prefix.py",
}
PROGRAMS = tuple(prefix.removesuffix(":") for prefix in SCRIPTS)
PROGRAMS_FILE = Path(os.environ.get("VOYNICH_PROGRAMS", "wheel_programs_list.jsonl"))
# lamac_sito.MEASURE_MARK, not imported: the sieve pulls in every measure module (test_lamac_sito checks they agree)
SIEVE_MEASURE_MARK = "_m3"
NO_TRY_HOSTS = ("rpi5",)
TRY_OUTPUT_LIMIT = 40_000
TRY_KILL_AFTER = 30
TIMED_OUT = 124
MEM_PREFIX = "voynich/mem/"
MEM_FLOOR_MB = 300
MEM_READ_EVERY = 1800
MEM_PUSH_EVERY = 300
MEM_REFRESH_EVERY = 3600
MEM_TTL = 30 * 86400
MEM_SKIPS_PER_ROUND = 4
MEM_RETRY_SECONDS = 120
MEM_LOG_EVERY = 600
PRESSURE_CHECK_EVERY = 2
PRESSURE_GRACE_SECONDS = 10
PRESSURE_SETTLE_SECONDS = 10
PRESSURE_STOP_LIMIT = 3
MEMNEED_PREFIX = "voynich/memneed/"
MEMNEED_READ_EVERY = 300
MEMNEED_TTL = 3 * 86400
# A slot is one core: numpy's BLAS and friends otherwise open a thread per core (26 Oct 2026, staging: 27 threads and
# 1.2 to 1.5 cores per geo_readback2 job, load 40 on 14 cores). The native kernels are freestanding C, no threads of their own.
JOB_THREAD_CAPS = {name: "1" for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS")}


def table_topics() -> list[str]:
    """`hruba` and `sito` when the list of programs (VOYNICH_PROGRAMS) is here (the brute force builds its tables
    from it, 15 Oct 2026), `hruba_<tag>` for every VOYNICH_TABLES_<TAG> that exists."""
    topics = ["hruba", "sito"] if PROGRAMS_FILE.exists() else []
    for key, value in os.environ.items():
        if key.startswith("VOYNICH_TABLES_") and Path(value).exists():
            topics.append(f"hruba_{key[len('VOYNICH_TABLES_'):].lower()}")
    return topics


def main() -> None:
    args = parse_args()
    if args.drain:
        drain_running_runner()
        for name in stop_orphans(set(), "machine leaving the pool"):
            print(f"orphan process {name} got SIGTERM", flush=True)
        return
    free = slot_cap(args.all_cores)
    if args.slots > free:
        log(f"slots {args.slots} -> {free}: " + ("that many cores" if args.all_cores else "one core stays free (RemoteFox 14 Oct)"))
        args.slots = free
    runner = Runner(Api.from_config(), args.slots, args.python, table_topics(), mem_floor_mb=args.mem_floor, all_cores=args.all_cores)
    runner.resume_log()
    if os.environ.pop(REEXEC_ENV, None) is None:
        try:
            text = catch_up_code(runner.api, CODE_DIR)
        except (urllib.error.URLError, OSError, ValueError, EOFError, tarfile.TarError, zlib.error) as error:
            log(f"code check at start failed, running the code on disk: {type(error).__name__}: {str(error)[:120]}")
            text = None
        if text is not None:
            log(f"{text} at start")
            reexec(runner)
    try:
        serve(runner, args)
    except Exception:
        log(f"runner failed, re-executing it so its jobs go on (a crash would leave them to systemd's SIGKILL):\n{traceback.format_exc().rstrip()}")
        time.sleep(POLL_SECONDS)
        reexec(runner)


def serve(runner: Runner, args: argparse.Namespace) -> None:
    """The runner from its start's settings and adoptions through its rounds, until a drain or an `exit`."""
    draining = []
    signal.signal(signal.SIGUSR1, lambda signum, frame: draining.append(signum))
    signal.signal(signal.SIGTERM, lambda signum, frame: draining.append(signum))
    paused = wait_for_pause_flag(runner.api, draining)
    if paused is None:
        log(f"{signal.Signals(draining[0]).name} before the store answered: leaving, no job taken")
        return

    runner.paused = paused
    runner.version, runner.release = running_version(CODE_DIR)
    log(f"queue {runner.api.url}, machine {runner.api.host}, code {runner.release or '?'} ({runner.version}), slots {args.slots}, tables {', '.join(runner.tables) or 'none'}, memory now {memory.available_mb()} MB, floor {args.mem_floor} MB" + (", PAUSED (resume with `lamac_api.py command <host> resume`)" if runner.paused else ""))
    runner.adopt_running()
    runner.restore_settings()
    runner.start_heartbeats(Api.from_config())
    runner.start_pressure_watch()
    while True:
        if draining:
            log(f"{signal.Signals(draining[0]).name}: draining")
            runner.drain()
            return
        try:
            order = runner.check_code() or runner.obey()
            if order == "exit":
                return
            if order == "exec":
                reexec(runner)
            runner.round()
        except API_ERRORS as error:
            log(f"round failed, retrying shortly: {type(error).__name__}: {str(error)[:120]}")
        time.sleep(POLL_SECONDS)


def wait_for_pause_flag(api: Api, draining: list[int]) -> bool | None:
    """
    The pause flag, the first thing a start reads from the store, asked again every POLL_SECONDS until the store
    answers; said once when it does not, once when it does. Nothing is adopted or taken before it, and the stored
    slots and cap are read right after, so no start runs on --slots alone (5 Nov 2026: t14 started without
    network, re-executed on the failed read every round, traceback included).

    Returns:
        The flag, or None when a drain signal came while the store was silent.
    """
    silent = False
    while True:
        try:
            paused = api.is_paused()
            if silent:
                log("the store answers, starting")
            return paused
        except API_ERRORS as error:
            if not silent:
                log(f"the store does not answer at start, taking no job until it does: {type(error).__name__}: {str(error)[:120]}")
            silent = True

        if draining:
            return None
        time.sleep(POLL_SECONDS)


def reexec(runner: Runner) -> None:
    """
    The runner again with the same arguments and the code on its disk, marked so it skips the start's catch-up.
    The log's tail goes to the store first: the new process starts from it (Runner.resume_log), so the lines that
    led here stay readable with `lamac_api.py logs`.
    """
    log(f"restarting: {sys.executable} {' '.join(sys.argv)}")
    try:
        runner.send_log(force=True)
    except API_ERRORS as error:
        print(f"log tail not sent before the re-exec: {type(error).__name__}: {str(error)[:120]}", flush=True)
    os.environ[REEXEC_ENV] = "1"
    os.execv(sys.executable, [sys.executable, *sys.argv])


def catch_up_code(api: Api, scripts: Path) -> str | None:
    """
    The bundle `voynich/code/current` installed into `scripts` (install_bundle) when the deployed record beside
    it names another version or is missing. Nothing for a tree in a git working copy or before the first deploy.

    Returns:
        The install's answer when it ran (the caller re-executes), None when nothing was to do.
    """
    if (scripts.parent / ".git").exists():
        return None
    release = api.current_release()
    if release is None:
        return None
    try:
        record = json.loads(deployed_record(scripts).read_text())
    except (OSError, ValueError):
        record = None
    if isinstance(record, dict) and record.get("version") == release["version"]:
        return None
    return install_bundle(api, release["version"], scripts)


def slot_cap(all_cores: bool) -> int:
    """The most slots this machine may run: every core with --all-cores or `slots all`, else one stays free (RemoteFox 14 Oct)."""
    cores = os.cpu_count() or 2
    return cores if all_cores else max(1, cores - 1)


def drain_running_runner() -> None:
    """`--drain`: SIGUSR1 to the runner of this machine and wait until it has left."""
    me = os.getpid()
    pids = []
    for d in Path("/proc").iterdir():
        if not d.name.isdigit() or int(d.name) == me:
            continue
        try:
            cmd = (d / "cmdline").read_bytes().replace(b"\0", b" ")
        except OSError:
            continue
        if b"lamac_queue.py" in cmd and b"--drain" not in cmd:
            pids.append(int(d.name))
    if not pids:
        print("no runner running here", flush=True)
        return
    for pid in pids:
        os.kill(pid, signal.SIGUSR1)
    waited = 0
    while any(pid_alive(str(pid)) for pid in pids) and waited < DRAIN_SECONDS + 30:
        time.sleep(2)
        waited += 2
    print("machine left the pool" if not any(pid_alive(str(pid)) for pid in pids) else "the runner did not stop in time", flush=True)


@dataclass
class Running:
    job: Job
    proc: subprocess.Popen | Adopted
    receipt: str
    topic: str = ""
    stopping: bool = False
    peak_mb: int = 0
    samples: int = 0
    expected_mb: int = 0


@dataclass
class PressureStop:
    """A job the memory pressure watch stopped: the memory it is flagged with, when SIGKILL follows, whether it did."""

    mb: int
    deadline: float
    killed: bool = False


@dataclass
class Peak:
    """The memory of one family as this runner knows it: its own samples merged with the store's."""

    peak_mb: int = 0
    samples: int = 0
    jobs: int = 0
    new_samples: int = 0
    grew: bool = False
    urgent: bool = False
    read_at: float = 0.0
    pushed_at: float = 0.0


class Adopted:
    """A job this machine was already running when the runner started (the runner before it launched it): watched
    by pid, so it keeps its heartbeat; its exit code is unknown, so when it ends it counts as finished when its
    checkpoint says so and as killed otherwise."""

    def __init__(self, pid: int, name: str, is_finished):
        self.pid = pid
        self.name = name
        self.is_finished = is_finished
        self.returncode: int | None = None

    def poll(self) -> int | None:
        """Our own child (the runner re-executed itself, so the jobs it launched before are still its children):
        waitpid reaps it and gives the real exit code, else it would stay a zombie that /proc calls alive and
        the slot would never free (15 Oct 2026). Somebody else's process: watched by pid only."""
        if self.returncode is not None:
            return self.returncode
        try:
            pid, status = os.waitpid(self.pid, os.WNOHANG)
        except ChildProcessError:
            if not pid_alive(str(self.pid)):
                self.returncode = 0 if self.is_finished(self.name) else VANISHED
            return self.returncode
        if pid == self.pid:
            self.returncode = os.waitstatus_to_exitcode(status)
        return self.returncode


@dataclass
class Runner:
    api: Api
    slots: int
    python: str
    tables: list[str]
    launch: object = None
    mem_floor_mb: int = MEM_FLOOR_MB
    free_mb: object = None
    all_cores: bool = False
    kill: object = None
    processes: object = None
    running: dict[str, Running] = field(default_factory=dict)
    failed_at: dict[str, float] = field(default_factory=dict)
    noted: set[str] = field(default_factory=set)
    idle: bool = False
    reap_every: float = REAP_EVERY
    swept_at: float = 0.0
    held: dict[str, dict] = field(default_factory=dict)
    beating: bool = False
    paused: bool = False
    log_sent_at: float = 0.0
    log_sent: str = ""
    metric_due: float = field(default_factory=lambda: time.time() + METRIC_EVERY)
    metric_failed_at: float = 0.0
    metric_at: float | None = None
    metric_cores: int | None = None
    version: str | None = None
    release: str | None = None
    rss: object = None
    peaks: dict[str, Peak] = field(default_factory=dict)
    rss_now: dict[str, int] = field(default_factory=dict)
    mem_skipped: int = 0
    mem_blocked: tuple[float, int] | None = None
    mem_logged: str = ""
    mem_logged_at: float = 0.0
    pressure_stops: dict[str, PressureStop] = field(default_factory=dict)
    pressure_quiet_until: float = 0.0
    memneed: dict[str, dict] = field(default_factory=dict)
    memneed_read_at: float = 0.0
    relatives: dict[str, tuple[float, dict]] = field(default_factory=dict)
    code_checked_at: float = field(default_factory=lambda: time.time())  # looked up per call, so a test's clock reaches it

    def adopt_running(self) -> None:
        """Every job the store says this machine holds: alive, it is watched on; ended meanwhile (a child that
        ended while the runner was being re-executed, left a zombie), it is reaped now and settled in the first
        round, so its message and its slot are not stuck for the reaper's quarter of an hour. Its line and topic
        come from the in-flight record: until 26 Oct 2026 an adopted job had neither, ran as `cpu` and yielded to
        the first job of `test` (label_readback_4_plant_00 on rpi5-8, killed without a checkpoint), and its result
        went out with an empty line. A record of a runner before that has neither; the topic is then guessed
        from the name."""
        self.held = self.api.inflight()
        self.swept_at = time.time()
        slow = tuple(self.api.priority().get("pomalu", []))
        for name, info in self.held.items():
            if info.get("host") != self.api.host or not str(info.get("pid", "")).isdigit():
                continue
            proc = Adopted(int(info["pid"]), name, self.is_finished)
            ended = proc.poll()
            job = parsed_job(info.get("line", "")) or Job([])
            expected = info.get("expected_mb")
            self.running[name] = Running(job, proc, info["receipt"], info.get("topic") or topic_of_name(name, slow), expected_mb=expected if isinstance(expected, int) else self.need_mb(name))
            log(f"{name}: running here from before (PID {info['pid']}), watching it" if ended is None else f"{name}: ended here meanwhile (PID {info['pid']}, code {ended}), settling it")
        stop_orphans({r.proc.pid for r in self.running.values()}, "runner start", self.kill or os.kill, self.processes or breaker_processes)

    def restore_settings(self) -> None:
        """The cap, `slots` and `nice` last ordered to this machine, from the store: they outlive a re-exec."""
        cap = self.api.runner_setting("cores")
        if cap in SLOT_CAPS:
            self.all_cores = cap == "all"
            log(f"cap {cap} ({slot_cap(self.all_cores)} slots at most), from the store (order `slots {cap}`), overrides --all-cores")
        slots = self.api.runner_setting("slots")
        if slots is not None:
            log(f"{self.set_slots(slots)}, from the store (order `slots`), overrides --slots")
        elif cap in SLOT_CAPS:
            self.set_slots(self.slots)
        nice = self.api.runner_setting("nice")
        if nice is not None:
            log(f"{self.apply_nice(nice)}, from the store (order `nice`)")

    def set_slots(self, wanted: int) -> str:
        """The slots at once, capped as main() caps --slots; the surplus of running jobs is stopped by fill_slots."""
        cap = slot_cap(self.all_cores)
        self.slots = min(wanted, cap)
        if wanted <= cap:
            return f"slots {self.slots}"
        return f"slots {self.slots} (asked {wanted}: " + ("that many cores)" if self.all_cores else "one core stays free)")

    def apply_nice(self, nice: int) -> str:
        """
        The niceness of the runner and of every running job; jobs launched later inherit the runner's. An
        unprivileged process may raise its niceness but not lower it (the kernel's PermissionError), so a lower
        value is refused for whatever already sits higher.

        Returns:
            The answer: what was set, what was refused, the runner's niceness in effect.
        """
        try:
            os.setpriority(os.PRIO_PROCESS, 0, nice)
            runner = "runner set"
        except PermissionError:
            runner = "refused for the runner (unprivileged)"
        jobs_set, jobs_refused = 0, 0
        for r in self.running.values():
            try:
                os.setpriority(os.PRIO_PROCESS, r.proc.pid, nice)
                jobs_set += 1
            except PermissionError:
                jobs_refused += 1
            except ProcessLookupError:
                continue

        refused = f", {jobs_refused} refused (unprivileged)" if jobs_refused else ""
        return f"nice {nice} {runner}, {jobs_set} jobs set{refused}; in effect {os.getpriority(os.PRIO_PROCESS, 0)}"

    def drain(self) -> None:
        """Every running job is stopped and its message goes back, then the runner ends (the caller returns):
        the machine leaves the pool with nothing lost. The log tail goes into the store at once, else `logs`
        would show the last minute's send without the drain (29 Oct 2026)."""
        log(f"leaving the pool: stopping {len(self.running)} jobs")
        self.stop_jobs("machine leaving the pool")
        log("left the pool")
        try:
            self.send_log(force=True)
        except API_ERRORS as error:
            log(f"log tail not sent on leaving: {type(error).__name__}: {str(error)[:120]}")

    def stop_jobs(self, why: str) -> None:
        """
        Every running job (and every orphan breaker process) is asked to stop (SIGTERM: it saves its checkpoint
        and exits STOPPED) and settled; one still alive after DRAIN_SECONDS gets SIGKILL and its message goes
        back with the checkpoint of its last save. Without the SIGKILL it would run on beside the copy another
        machine takes, and as the older holder it would throw that copy out.
        """
        kill = self.kill or os.kill
        for r in self.running.values():
            try:
                kill(r.proc.pid, signal.SIGTERM)
            except OSError:
                pass
        stop_orphans({r.proc.pid for r in self.running.values()}, why, kill, self.processes or breaker_processes)
        waited = 0
        while any(r.proc.poll() is None for r in self.running.values()) and waited < DRAIN_SECONDS:
            time.sleep(2)
            waited += 2
        self.settle_ended()
        for name, r in list(self.running.items()):
            try:
                kill(r.proc.pid, signal.SIGKILL)
            except OSError:
                pass
            if not self.still_holds(name, self.api.host, r.proc.pid):
                self.drop_copy(name, r)
                continue
            self.api.put_back(r.receipt)
            self.api.clear_inflight(name)
            log(f"{name}: did not stop in {DRAIN_SECONDS} s, SIGKILL, message put back into the queue (checkpoint from the last save)")
        self.running.clear()

    def obey(self) -> str | None:
        """The order pending for this machine in the store, answered: "exit" after a drain, "exec" for a restart
        or an installed deploy (the caller re-executes the runner), None otherwise."""
        order = self.api.command()
        if order is None:
            return None
        command, job = order.get("command"), order.get("job")
        if command == "pause":
            if self.paused:
                self.api.ack_command(order, "already paused")
                return None
            self.api.set_paused(True)
            self.paused = True
            count = len(self.running)
            log(f"pausing: stopping {count} jobs, then taking no job until resume")
            self.stop_jobs("runner paused")
            self.api.ack_command(order, f"paused: {count} jobs stopped and put back, no job taken until resume")
            return None
        if command == "resume":
            self.api.set_paused(False)
            self.noted.discard("paused")
            self.api.ack_command(order, "resumed, taking jobs" if self.paused else "was not paused, taking jobs")
            self.paused = False
            log("resumed, taking jobs")
            return None
        if command == "deploy":
            version = order.get("version")
            try:
                text = install_bundle(self.api, version, CODE_DIR)
            except (ValueError, OSError, EOFError, tarfile.TarError, zlib.error) as error:
                self.api.ack_command(order, f"deploy failed: {type(error).__name__}: {error}")
                log(f"deploy {version} failed, the code stays as it was: {type(error).__name__}: {error}")
                return None
            self.api.ack_command(order, f"{text}; re-executing the runner, {len(self.running)} jobs go on with the code they started with")
            log(text)
            return "exec"
        if command == "drain":
            self.api.set_paused(True, by="drain")
            self.paused = True
            self.api.ack_command(order, f"draining {len(self.running)} jobs, leaving the pool; paused until resume")
            self.drain()
            return "exit"
        if command == "restart":
            self.api.ack_command(order, f"re-executing the runner, {len(self.running)} jobs go on")
            return "exec"
        if command == "stop":
            if job not in self.running:
                self.api.ack_command(order, f"{job} is not running here")
                return None
            (self.kill or os.kill)(self.running[job].proc.pid, signal.SIGTERM)
            self.failed_at[job] = time.time()
            self.api.ack_command(order, f"SIGTERM sent to {job}, its message returns when it has saved; not taken here for an hour")
            log(f"{job}: stopped on request, SIGTERM sent")
            return None
        if command == "nice":
            value = order.get("value")
            if not isinstance(value, int) or not NICE_RANGE[0] <= value <= NICE_RANGE[1]:
                self.api.ack_command(order, f"nice {value!r} refused: the niceness is {NICE_RANGE[0]}..{NICE_RANGE[1]}")
                return None
            text = self.apply_nice(value)
            self.api.set_runner_setting("nice", value)
            self.api.ack_command(order, text)
            log(text)
            return None
        if command == "slots":
            value = order.get("value")
            if value in SLOT_CAPS:
                self.all_cores = value == "all"
                self.api.set_runner_setting("cores", value)
                text = f"{self.set_slots(slot_cap(self.all_cores))}, " + ("every core (all_cores true)" if self.all_cores else "one core stays free (all_cores false)")
            elif not isinstance(value, int) or value < 1:
                self.api.ack_command(order, f"slots {value!r} refused: at least 1, or {' or '.join(SLOT_CAPS)}")
                return None
            else:
                text = self.set_slots(value)
            self.api.set_runner_setting("slots", self.slots)
            surplus = len(self.running) - self.slots
            text += f"; {surplus} of {len(self.running)} running jobs stop one a round, lowest topic first" if surplus > 0 else ""
            self.api.ack_command(order, text)
            log(text)
            return None
        self.api.ack_command(order, f"unknown command {command!r}")
        return None

    def check_code(self) -> str | None:
        """
        The start's catch-up (catch_up_code) again once in CODE_CHECK_EVERY, paused too. The clock is the wall's,
        so the first round after a suspend longer than that checks at once, before the order is read: a notebook
        that slept through a deploy whose order a later one (`drain`) replaced installs the bundle first and then
        obeys on the new code. A store that does not answer leaves the old code running, said once until it does.

        Returns:
            "exec" after an install (the caller re-executes as for `deploy`), None otherwise.
        """
        now = time.time()
        if now - self.code_checked_at < CODE_CHECK_EVERY:
            return None
        self.code_checked_at = now
        try:
            text = catch_up_code(self.api, CODE_DIR)
        except (urllib.error.URLError, OSError, ValueError, EOFError, tarfile.TarError, zlib.error) as error:
            self.note("code check", f"failed, running the code on disk, next try in {CODE_CHECK_EVERY} s: {type(error).__name__}: {str(error)[:120]}")
            return None

        self.noted.discard("code check")
        if text is None:
            return None
        log(f"{text} by the hourly check; re-executing the runner, {len(self.running)} jobs go on with the code they started with")
        return "exec"

    def round(self) -> None:
        """
        Every POLL_SECONDS: ended jobs settled, the machine's beat, free slots filled. The jobs' heartbeats go
        from their own thread (a round slower than the heartbeat's life once lost every job of the notebook to
        the other machines), and the store's in-flight records are read once in REAP_EVERY, not three times a
        round: that reading was half of the API's load.
        """
        self.settle_ended()
        self.measure_memory()
        for line in self.api.take_due():
            log(f"deferred job due, back into its topic: {line}")
        self.report_cores()
        self.api.machine_beat(self.slots, len(self.running), (self.free_mb or memory.available_mb)(), self.all_cores, "paused" if self.paused else "running", os.getpriority(os.PRIO_PROCESS, 0), self.metric_at, self.metric_cores, cores=os.cpu_count(), version=self.version, release=self.release, mem_skipped=self.mem_skipped)
        if not self.beating:
            self.heartbeats()
        if time.time() - self.swept_at >= self.reap_every:
            self.held = self.api.inflight()
            self.swept_at = time.time()
            self.reap_dead(self.held)
        if self.paused:
            self.note("paused", "paused on order, taking no job until resume")
        else:
            self.fill_slots()
        self.send_log()

    def report_cores(self) -> None:
        """
        Once every METRIC_EVERY seconds: the jobs alive right now, as core-ten-minutes, into the host's metric and
        the pool's. The ticks keep their cadence; ticks missed while the machine stood (a suspended notebook) are
        skipped, not caught up, since its jobs stood too. Nothing is sent with no job running. A failure does not
        reach the round: a token without METRICS_ALL is said once, anything else once an hour.
        """
        now = time.time()
        if now < self.metric_due:
            return
        self.metric_due += METRIC_EVERY
        if self.metric_due <= now:
            self.metric_due = now + METRIC_EVERY

        cores = sum(1 for r in self.running.values() if r.proc.poll() is None)
        if not cores:
            return
        try:
            self.api.increment_metric(METRIC_CORES, cores, {"host": self.api.host})
            self.api.increment_metric(METRIC_CORES_TOTAL, cores)
            self.metric_at, self.metric_cores = now, cores
        except (OSError, ValueError) as error:
            if isinstance(error, urllib.error.HTTPError) and error.code == 403:
                self.note("metrics", "token lacks METRICS_ALL, see lamac_api_setup.py claims")
                return
            if now - self.metric_failed_at >= METRIC_FAILURE_EVERY:
                self.metric_failed_at = now
                log(f"metrics: reporting {cores} cores failed, next report in {METRIC_EVERY} s: {type(error).__name__}: {str(error)[:120]}")

    def measure_memory(self) -> None:
        """The memory of every running job: its high-water mark into its family's peak, the changed peaks to the store."""
        self.rss_now = {}
        for name, r in self.running.items():
            measured = (self.rss or memory.tree_memory_mb)(r.proc.pid)
            if measured is None:
                continue
            self.rss_now[name], mb = measured
            r.peak_mb, r.samples = max(r.peak_mb, mb), r.samples + 1
            peak = self.peak(memory.family(name))
            peak.samples += 1
            peak.new_samples += 1
            if mb > peak.peak_mb:
                peak.peak_mb, peak.grew = mb, True
        self.push_peaks()

    def count_finished(self, name: str, r: Running) -> None:
        """
        A job that ended well and was measured at least once is one more job behind its family's peak: a family
        of short jobs (a p2v2 shard ends within a minute) is trusted after MEM_MIN_JOBS of them, not only after
        MEM_MIN_SAMPLES samples it would never reach.
        """
        if not r.samples:
            return
        peak = self.peak(memory.family(name))
        peak.jobs += 1
        peak.new_samples += 1
        peak.urgent = peak.urgent or peak.jobs <= memory.MEM_MIN_JOBS

    def peak(self, family: str) -> Peak:
        """The family's peak, merged with the store's value when that was last read MEM_READ_EVERY ago or never."""
        peak = self.peaks.setdefault(family, Peak())
        if time.time() - peak.read_at < MEM_READ_EVERY:
            return peak
        peak.read_at = time.time()
        stored = self.api.kv_get(MEM_PREFIX + family)
        if isinstance(stored, dict):
            peak.peak_mb = max(peak.peak_mb, int(stored.get("peak_mb", 0)))
            peak.samples = max(peak.samples, int(stored.get("samples", 0)))
            peak.jobs = max(peak.jobs, int(stored.get("jobs", 0)))
        return peak

    def push_peaks(self) -> None:
        """
        Only families measured here since the last write: a peak that grew at most once in MEM_PUSH_EVERY, an
        unchanged one once in MEM_REFRESH_EVERY (it keeps the key alive within its TTL), one of the first
        MEM_MIN_JOBS finished jobs at once. The value written is the
        maximum of this runner's samples and the store's as last read.
        """
        now = time.time()
        for family, peak in self.peaks.items():
            if not peak.new_samples or (not peak.urgent and now - peak.pushed_at < (MEM_PUSH_EVERY if peak.grew else MEM_REFRESH_EVERY)):
                continue
            self.api.kv_put(MEM_PREFIX + family, {"peak_mb": peak.peak_mb, "samples": peak.samples, "jobs": peak.jobs, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "host": self.api.host}, MEM_TTL)
            peak.pushed_at, peak.new_samples, peak.grew, peak.urgent = now, 0, False, False

    def need_mb(self, name: str) -> int:
        """
        The memory a job is expected to take at its peak (box.memory.estimate): its family's once that is trusted,
        else its relatives' peak times RELATIVE_MARGIN, else its MEM_UNTRUSTED_FAMILY_MB entry or MEM_DEFAULT_MB,
        never below what the family has shown so far; and for a job flagged in `voynich/memneed/` MEMNEED_GROWTH
        times what it held when it was stopped (it was still growing).
        """
        self.read_memneed()
        family = memory.family(name)
        peak = self.peak(family)
        is_trusted = memory.trusted(peak.samples, peak.jobs)
        inherited = 0 if is_trusted else self.relatives_mb(family)
        return memory.estimate(name, peak.peak_mb, is_trusted, inherited, int(self.memneed.get(name, {}).get("mb", 0)))

    def relatives_mb(self, family: str) -> int:
        """
        The largest stored peak of the family's relatives (box.memory.inherited_mb): the store's families of its
        program read in one request, at most once in MEM_READ_EVERY per program; 0 for a family of no program.
        """
        parts = memory.program_of(family, PROGRAMS)
        if parts is None:
            return 0
        program = parts[0]
        read_at, stored = self.relatives.get(program, (0.0, {}))
        if time.time() - read_at >= MEM_READ_EVERY:
            stored = {program + name: value for name, value in self.api.kv_values_by_name(MEM_PREFIX + program).items()}
            self.relatives[program] = (time.time(), stored)
        return memory.inherited_mb(family, stored, PROGRAMS)

    def read_memneed(self) -> None:
        """
        Every flag `voynich/memneed/<job>` in one request, at most once in MEMNEED_READ_EVERY: never a request per
        job. A flag raises its family's peak here as well, so the family's other jobs need not wait for the store's
        peak (read once in MEM_READ_EVERY) before a small machine leaves them alone.
        """
        if time.time() - self.memneed_read_at < MEMNEED_READ_EVERY:
            return
        flags = self.api.kv_values_by_name(MEMNEED_PREFIX)
        self.memneed = {job: flag for job, flag in flags.items() if isinstance(flag, dict)}
        self.memneed_read_at = time.time()
        for job, flag in self.memneed.items():
            peak = self.peaks.setdefault(memory.family(job), Peak())
            peak.peak_mb = max(peak.peak_mb, int(flag.get("mb", 0)))

    def raise_memneed(self, name: str, mb: int, counts_stop: bool) -> dict:
        """
        The job's flag `voynich/memneed/<job>` raised to at least `mb`, and its family's peak with it (pushed in this
        round's push_peaks). The stored flag is read first: its count of pressure stops is the pool's, not this
        machine's. Called only when a job ends stopped for memory, so a write per such end and never per round.

        Returns:
            The flag as written: {mb, host, time, stops, family}.
        """
        key = MEMNEED_PREFIX + name
        stored = self.api.kv_get(key)
        stored = stored if isinstance(stored, dict) else {}
        family = memory.family(name)
        flag = {"mb": max(mb, int(stored.get("mb", 0))), "host": self.api.host, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "stops": int(stored.get("stops", 0)) + int(counts_stop), "family": family}
        self.api.kv_put(key, flag, MEMNEED_TTL)
        self.memneed[name] = flag
        peak = self.peak(family)
        if flag["mb"] > peak.peak_mb:
            peak.peak_mb, peak.grew, peak.urgent = flag["mb"], True, True
            peak.new_samples += 1
        return flag

    def room_mb(self, skip: str | None = None) -> tuple[int, int]:
        """(room, free): MemAvailable minus the floor; with `skip`, as if that job had stopped."""
        free = (self.free_mb or memory.available_mb)()
        return free - self.mem_floor_mb + self.rss_now.get(skip, 0), free

    def send_log(self, force: bool = False) -> None:
        """The tail of this runner's log into the store, at most once in LOG_EVERY seconds (unless `force`) and only when it changed."""
        if not force and time.time() - self.log_sent_at < LOG_EVERY:
            return
        text = "\n".join(LOG_TAIL)
        if text == self.log_sent:
            return
        self.api.put_log(text)
        self.log_sent, self.log_sent_at = text, time.time()

    def resume_log(self) -> None:
        """
        The tail the store keeps for this machine (the process before a re-exec or a restart sent it) ahead of this
        process's own lines, so `lamac_api.py logs` reads across the restart. A store that does not answer: the
        tail starts empty.
        """
        try:
            before = self.api.runner_log(self.api.host)
        except API_ERRORS as error:
            log(f"log tail of the previous run not read: {type(error).__name__}: {str(error)[:120]}")
            return
        if not before:
            return
        own = list(LOG_TAIL)
        LOG_TAIL.clear()
        LOG_TAIL.extend(before.splitlines()[-LOG_LINES:])
        LOG_TAIL.extend(own)

    def start_heartbeats(self, api: Api) -> None:
        """A daemon thread with its own connection beats every running job each HEARTBEAT_EVERY seconds; the first
        beat goes with the in-flight record at launch (Api.mark_inflight), so a job shorter than that is seen too."""
        def loop() -> None:
            while True:
                time.sleep(HEARTBEAT_EVERY)
                for name in list(self.running):
                    try:
                        api.beat(name)
                    except API_ERRORS as error:
                        log(f"heartbeat of {name} failed: {type(error).__name__}: {str(error)[:80]}")
                        break
        self.beating = True
        threading.Thread(target=loop, name="heartbeats", daemon=True).start()

    def start_pressure_watch(self) -> None:
        """
        A daemon thread looks at the memory every PRESSURE_CHECK_EVERY seconds (immediately_relieve_memory_pressure):
        the round, 20 s plus 8 s for every launch, sees a job growing ~10 MB/s only after the kernel has killed it.
        A failure is said once and the watch goes on.
        """
        def loop() -> None:
            while True:
                time.sleep(PRESSURE_CHECK_EVERY)
                try:
                    self.immediately_relieve_memory_pressure()
                except Exception:
                    self.note("memory pressure watch", f"failed, going on:\n{traceback.format_exc().rstrip()}")

        threading.Thread(target=loop, name="memory-pressure", daemon=True).start()

    def immediately_relieve_memory_pressure(self) -> None:
        """
        One look of the pressure watch, local /proc reads only (never the store; the settling round writes the flag).
        A stopped job still alive after PRESSURE_GRACE_SECONDS, or at once when the free memory falls below half the
        floor, gets SIGKILL. Below the floor, with no stop pending and PRESSURE_SETTLE_SECONDS after the last, the job
        holding the most above the estimate it was admitted with gets SIGTERM; no job above its estimate, none.
        """
        free = (self.free_mb or memory.available_mb)()
        now = time.time()
        kill = self.kill or os.kill
        for name, stop in list(self.pressure_stops.items()):
            r = self.running.get(name)
            if stop.killed or r is None or r.proc.returncode is not None:
                continue
            if now < stop.deadline and free >= self.mem_floor_mb // 2:
                continue
            try:
                kill(r.proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                continue
            stop.killed = True
            self.pressure_quiet_until = now + PRESSURE_SETTLE_SECONDS
            log(f"{name}: memory pressure, free {free} MB, not stopped " + ("in time" if now >= stop.deadline else f"before the free memory fell below half the floor ({self.mem_floor_mb // 2} MB)") + ": SIGKILL")

        if free >= self.mem_floor_mb:
            self.noted.discard("memory pressure")
            return
        if now < self.pressure_quiet_until or any(not stop.killed for stop in list(self.pressure_stops.values())):
            return

        over = []
        for name, r in list(self.running.items()):
            if r.stopping or r.job.is_try or name in self.pressure_stops:
                continue
            measured = (self.rss or memory.tree_memory_mb)(r.proc.pid)
            if measured is not None and measured[0] > r.expected_mb:
                over.append((measured[0] - r.expected_mb, name, r, *measured))
        if not over:
            self.note("memory pressure", f"free {free} MB below the floor {self.mem_floor_mb} MB and no job above its estimate: none stopped, the pressure is not the jobs' growth")
            return

        _, name, r, rss, hwm = max(over, key=lambda item: item[:2])
        try:
            kill(r.proc.pid, signal.SIGTERM)
        except ProcessLookupError:
            return
        r.stopping = True
        stop = PressureStop(max(hwm, r.peak_mb), now + PRESSURE_GRACE_SECONDS)
        self.pressure_stops[name] = stop
        self.pressure_quiet_until = now + PRESSURE_SETTLE_SECONDS
        log(f"{name}: memory pressure, free {free} MB below the floor {self.mem_floor_mb} MB, the job holds {rss} MB against its estimate {r.expected_mb} MB: SIGTERM (SIGKILL in {PRESSURE_GRACE_SECONDS} s), flagged to want {stop.mb} MB")

    def settle_ended(self) -> None:
        for name, r in list(self.running.items()):
            if r.proc.poll() is None:
                continue
            del self.running[name]
            stop = self.pressure_stops.pop(name, None)
            if r.proc.returncode == 0:
                self.count_finished(name, r)
            if not self.still_holds(name, self.api.host, r.proc.pid):
                if name.startswith(TRY_PREFIX):
                    remove_try_folder(name)
                self.drop_copy(name, r)
                continue
            if name.startswith(TRY_PREFIX):
                self.settle_try(name, r)
            elif stop is not None and r.proc.returncode in (STOPPED, VANISHED, -signal.SIGTERM, -signal.SIGKILL):
                self.settle_pressure_stop(name, r, stop)
            elif r.proc.returncode == 0 and self.is_finished(name):
                self.api.post_result(name, shlex.join(r.job.args), status_text(self.api, name))
                self.api.ack(r.receipt)
                self.api.clear_inflight(name)
                log(f"finished {name}, acked in the queue, the result waits to be written up")
            elif r.proc.returncode == 0:
                self.api.put_back(r.receipt)
                self.api.clear_inflight(name)
                self.failed_at[name] = time.time()
                log(f"{name} ended without a finished checkpoint in the store, put back into the queue; not taken here for an hour")
            elif r.proc.returncode == TAKEN_ELSEWHERE:
                self.api.ack(r.receipt)
                log(f"{name}: another machine took it, leaving it there")
            elif r.proc.returncode == STOPPED:
                self.api.put_back(r.receipt)
                self.api.clear_inflight(name)
                log(f"{name} stopped on request, checkpoint saved, put back into the queue")
            elif r.proc.returncode == NOT_YET:
                self.defer(name, r)
            elif r.proc.returncode > 0:
                err = pool_outputs.find(f"lamac_{name}.err")
                receipt = self.api.dead_letter(name, shlex.join(r.job.args), r.proc.returncode, err.read_text(errors="replace") if err.exists() else "")
                self.api.ack(r.receipt)
                self.api.clear_inflight(name)
                log(f"{name} crashed (exit code {r.proc.returncode}), stored in the DLQ as {receipt}; waits for a fix")
            elif r.proc.returncode == VANISHED:
                self.api.put_back(r.receipt)
                self.api.clear_inflight(name)
                log(f"{name} no longer runs here (adopted, no exit code), put back into the queue")
            elif r.proc.returncode == -signal.SIGKILL:
                self.settle_killed(name, r)
            else:
                self.api.put_back(r.receipt)
                self.api.clear_inflight(name)
                asked = -r.proc.returncode == signal.SIGTERM
                if not asked:
                    self.failed_at[name] = time.time()
                log(f"{name} killed (signal {-r.proc.returncode}), put back into the queue" + ("" if asked else "; not taken here for an hour"))

    def settle_pressure_stop(self, name: str, r: Running, stop: PressureStop) -> None:
        """
        A job the memory pressure watch stopped (whether it saved and exited STOPPED or took the SIGKILL): flagged to
        want the memory it held, its line out of sight under `later` for MEMNEED_READ_EVERY so that every runner has
        read the flag before any can take it, and left by this machine for an hour as make_room's. Not a kill unasked
        (`voynich/killed` stays as it is); its PRESSURE_STOP_LIMIT-th stop on any machine sends it to the DLQ.
        """
        line = shlex.join(r.job.args)
        flag = self.raise_memneed(name, stop.mb, counts_stop=True)
        if flag["stops"] >= PRESSURE_STOP_LIMIT:
            receipt = self.api.dead_letter(name, line, r.proc.returncode, f"stopped {flag['stops']} times by the memory pressure watch, the last on {self.api.host} holding {flag['mb']} MB: it outgrew every machine that took it")
            self.api.ack(r.receipt)
            self.api.clear_inflight(name)
            self.api.kv_delete(MEMNEED_PREFIX + name)
            self.memneed.pop(name, None)
            log(f"{name} stopped by the memory pressure watch {flag['stops']} times, stored in the DLQ as {receipt}")
            return

        topic = r.topic or topic_of(line)
        self.api.defer(line, topic, MEMNEED_READ_EVERY)
        self.api.ack(r.receipt)
        self.api.clear_inflight(name)
        self.failed_at[name] = time.time()
        log(f"{name} stopped by the memory pressure watch ({flag['stops']} of {PRESSURE_STOP_LIMIT}), wants {flag['mb']} MB: back into {topic} in {MEMNEED_READ_EVERY // 60} min, once every runner has read its flag; not taken here for an hour")

    def settle_killed(self, name: str, r: Running) -> None:
        """
        A job SIGKILLed unasked (the OOM killer: its oom_score_adj puts it first) goes back into the queue and is
        left to the other machines for an hour, flagged to want at least the peak measured here; at its
        KILL_LIMIT-th kill (`voynich/killed/<job>`, any machine) it goes to the DLQ instead of looping through the pool.
        """
        key = f"voynich/killed/{name}"
        count = (self.api.kv_get(key) or {}).get("count", 0) + 1
        if count >= KILL_LIMIT:
            receipt = self.api.dead_letter(name, shlex.join(r.job.args), -signal.SIGKILL, f"SIGKILL {count} times (the OOM killer?), the last on {self.api.host}")
            self.api.ack(r.receipt)
            self.api.clear_inflight(name)
            self.api.kv_delete(key)
            log(f"{name} killed (SIGKILL) {count} times, stored in the DLQ as {receipt}")
            return

        self.api.kv_put(key, {"count": count, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}, KILL_TTL)
        if r.peak_mb:
            self.raise_memneed(name, r.peak_mb, counts_stop=False)
        self.api.put_back(r.receipt)
        self.api.clear_inflight(name)
        self.failed_at[name] = time.time()
        log(f"{name} killed (SIGKILL, {count} of {KILL_LIMIT}), put back into the queue; not taken here for an hour")

    def reject(self, receipt: str, line: str, why: str = "no job in the message") -> None:
        """
        A message no job can be launched from (no words, quoting shlex cannot split, no known prefix) into the DLQ,
        not taken again: on 24 Oct 2026 seventeen such messages in `cpu` took down every runner that reached them.
        """
        stored = self.api.dead_letter("unrunnable", line, UNRUNNABLE, f"{why}: {line[:200]!r}")
        self.api.ack(receipt)
        log(f"a message with no job in it ({why}; {line[:80]!r}), stored in the DLQ as {stored}")

    def defer(self, name: str, r: Running) -> None:
        """A job whose lower floor is missing: back into the queue after DEFER_SECONDS, into the DLQ after DEFER_LIMIT deferrals."""
        line = shlex.join(r.job.args)
        key = f"voynich/deferred/{name}"
        count = (self.api.kv_get(key) or {}).get("count", 0) + 1
        err = pool_outputs.find(f"lamac_{name}.err")
        why = err.read_text(errors="replace").strip().splitlines()[-1:] if err.exists() else []
        if count > DEFER_LIMIT:
            text = f"not ready after {DEFER_LIMIT} deferrals of {DEFER_SECONDS // 60} min: the lower floor never came\n" + "\n".join(why)
            receipt = self.api.dead_letter(name, line, NOT_YET, text)
            self.api.ack(r.receipt)
            self.api.clear_inflight(name)
            self.api.kv_delete(key)
            log(f"{name}: not ready after {DEFER_LIMIT} deferrals, stored in the DLQ as {receipt}")
            return
        self.api.kv_put(key, {"count": count, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}, DEFER_TTL)
        topic = r.topic or topic_of(line)
        self.api.defer(line, topic, DEFER_SECONDS)
        self.api.ack(r.receipt)
        self.api.clear_inflight(name)
        log(f"{name}: not yet ({' '.join(why) or 'exit NOT_YET'}), back into {topic} in {DEFER_SECONDS // 60} min (deferral {count} of {DEFER_LIMIT})")

    def settle_try(self, name: str, r: Running) -> None:
        """
        A try that ended: stopped by SIGTERM (pause, drain, make_room) or gone while no runner watched it (an
        adopted try without an exit code: the runner before was killed and its unit took the try along) it is put
        back and starts afresh elsewhere; any other end, a crash and the timeout included, is its result. The
        temporary folder goes either way. Until 24 Oct 2026 a gone try posted its cut output as the result
        ("exit code -1000 … 0 done").
        """
        code = r.proc.returncode
        if code in (-signal.SIGTERM, VANISHED):
            self.api.put_back(r.receipt)
            self.api.clear_inflight(name)
            remove_try_folder(name)
            log(f"{name} " + ("stopped" if code == -signal.SIGTERM else "gone while no runner watched it (adopted, no exit code)") + ", put back into the queue (a try keeps no checkpoint)")
            return

        folder = try_folder(name)
        output = (folder / "output.txt").read_text(errors="replace") if folder is not None and (folder / "output.txt").exists() else ""
        how = f"timed out after {r.job.args[3]} s" if code == TIMED_OUT and r.job.args else f"exit code {code}"
        self.api.post_result(name, shlex.join(r.job.args), f"{how} on {self.api.host}\n{shorten(output, TRY_OUTPUT_LIMIT)}", TRY_OUTPUT_LIMIT)
        self.api.ack(r.receipt)
        self.api.clear_inflight(name)
        remove_try_folder(name)
        log(f"try {name} ended ({how}), output posted as its result")

    def heartbeats(self) -> None:
        for name in self.running:
            self.api.beat(name)

    def still_holds(self, name: str, host: str, pid: int | str) -> bool:
        """
        The job's in-flight record, read again now, still names `host` and `pid`. The receipt is the message's
        for life, so a holder whose record was taken over would otherwise ack or put back the message another
        machine runs.
        """
        info = self.api.inflight_record(name)
        if info is not None and info.get("host") == host and str(info.get("pid")) == str(pid):
            return True

        holder = f"now {info.get('host', '?')} PID {info.get('pid', '?')}" if info is not None else "its record is gone"
        whose = "mine" if host == self.api.host else f"held by {host} PID {pid}"
        log(f"{name}: no longer {whose} ({holder}), leaving the message alone")
        return False

    def drop_copy(self, name: str, r: Running) -> None:
        """
        A job whose in-flight record, read after still_holds said it is no longer ours, names another receipt: a
        second message of the same job (29 Oct 2026: a line deferred by the memory pressure watch came back as a new
        message while the controller, not seeing it, added the job again) was taken elsewhere and its holder wrote the
        record over ours. That message carries the job on, its holder or the reaper settles it, so ours is a copy and
        is acked, finished or not; left alone it sat in flight 48 h, put back it would be taken again, its holder
        would write the record over the live one and the two copies would take the lease from each other until the
        job finished. A record naming our receipt (the lease went to another machine under the same message) or no
        record at all: left alone as before.
        """
        info = self.api.inflight_record(name)
        if info is None or info.get("receipt") in (None, r.receipt):
            return
        acked = self.api.ack(r.receipt)
        log(f"{name}: a copy, {info.get('host', '?')} holds the job under another message ({info.get('receipt')}); ours ({r.receipt}) " + ("acked" if acked else "was settled already"))

    def reap_dead(self, inflight: dict[str, dict]) -> None:
        """A job in flight without a heartbeat: its machine died (or its runner did). Back into the queue; a
        receipt the queue no longer holds was settled already, its record just goes."""
        beats = self.api.heartbeats() if inflight else {}
        for name, info in inflight.items():
            if name in self.running or name in beats:
                continue
            if info.get("host") == self.api.host and pid_alive(str(info.get("pid", ""))):
                self.api.beat(name)
                continue
            if not self.still_holds(name, info.get("host"), info.get("pid")):
                continue
            returned = self.api.put_back(info["receipt"])
            self.api.clear_inflight(name)
            log(f"{name}: no heartbeat (last on {info.get('host', '?')}), " + ("put back into the queue" if returned else "message already settled, record deleted"))

    def is_finished(self, name: str) -> bool:
        """
        A job that ended here: finished in the store, which collect-results reads. A finished copy on this disk
        alone is pushed into the store first and counts once the store reads back finished; until 18 Oct 2026
        the local copy was enough, seam_constraints wrote only the disk and 28 result messages hung in collect.
        """
        if self.api.checkpoint_finished(name):
            return True
        local = Path("checkpoints") / f"{name}.json"
        if not local.exists():
            return False
        data = local.read_bytes()
        if not json.loads(data).get("finished"):
            return False
        try:
            self.api.put_checkpoint_bytes(name, data)
            if self.api.checkpoint_finished(name):
                log(f"{name}: finished only on this disk, pushed into the store")
                return True
            why = "the store does not read back finished"
        except (OSError, ValueError) as error:
            why = f"{type(error).__name__}: {str(error)[:100]}"
        log(f"{name}: finished only on this disk and the push into the store failed ({why}); not acked")
        return False

    def finished_before_start(self, name: str) -> bool:
        """A job just taken from the queue: the store decides. A local copy of a job the store does not know is
        stale (the job was put aside and queued again under the same name; 15 Oct 2026: 43 theory pieces were
        acked as done from the morning's copies left on other machines) and is removed, so the job starts afresh."""
        state = self.api.checkpoint_state(name)
        local = Path("checkpoints") / f"{name}.json"
        if state is None and local.exists():
            local.unlink()
            log(f"{name}: stale local checkpoint removed, the store knows no such job")
        return bool(state and state.get("finished"))

    def fill_slots(self) -> None:
        held_here = [name for name, info in self.held.items() if name not in self.running and info.get("host") == self.api.host and pid_alive(str(info.get("pid", "")))]
        busy = len(self.running) + len(held_here)
        priority = self.api.priority()
        offered = {"cpu", "pomalu", "test", *self.tables}
        topics = [t for t in priority["topics"] if t in offered] + [t for t in ("cpu", *self.tables, "pomalu") if t not in priority["topics"]]
        if self.api.host not in NO_TRY_HOSTS:
            topics.insert(0, TRY_TOPIC)
        left_alone: set[str] = set()
        slow = tuple(priority.get("pomalu", []))
        skip = tuple(priority.get("skip", []))
        cooled: list[str] = []
        active = [name for name, r in self.running.items() if not r.stopping]
        if len(active) + len(held_here) > self.slots:
            self.stop_surplus(topics)
        elif busy >= self.slots:
            self.make_room(topics, skip)
        too_big: list[str] = []
        unfit: dict[str, int] = {}
        try:
            busy, took_any, waited = self.take_jobs(topics, skip, slow, held_here, busy, cooled, too_big, unfit, left_alone)
        finally:
            for receipt in cooled + too_big:
                self.api.put_back(receipt)
        if unfit:
            self.mem_blocked = None if busy >= self.slots else (time.time(), min(unfit.values()))
            self.note_memory_skips(unfit, len(too_big), self.room_mb()[0])
        elif not waited:
            self.mem_blocked, self.mem_skipped = None, 0
        empty = busy < self.slots and not took_any
        if empty and not self.idle:
            log("queue empty, waiting for new jobs")
        self.idle = empty

    def take_jobs(self, topics: list[str], skip: tuple[str, ...], slow: tuple[str, ...], held_here: list[str], busy: int, cooled: list[str], too_big: list[str], unfit: dict[str, int], left_alone: set[str]) -> tuple[int, bool]:
        """
        The free slots filled from the topics in order. Receipts to put back at the end of the round go into
        `cooled` (cooldown) and `too_big` (no room for the family's memory, family -> MB into `unfit`); the
        caller puts them back whatever happens here.

        Returns:
            (busy slots, whether any message was taken, whether it stopped for want of memory).
        """
        took_any = False
        try:
            while busy < self.slots:
                unsettled = None
                room, available = self.room_mb()
                if available < self.mem_floor_mb:
                    self.note("memory", f"free {available} MB, floor {self.mem_floor_mb} MB: no further job launched, so the machine does not hit OOM")
                    self.make_room(topics, skip)
                    return busy, took_any, True
                if room <= 0 or (self.mem_blocked and room < self.mem_blocked[1] and time.time() - self.mem_blocked[0] < MEM_RETRY_SECONDS):
                    self.note("memory room", f"free {available} MB, floor {self.mem_floor_mb} MB: no room for the waiting jobs now")
                    self.make_room(topics, skip)
                    return busy, took_any, True
                if len(too_big) >= MEM_SKIPS_PER_ROUND:
                    break
                taken, taken_topic = None, None
                for topic in topics:
                    if topic in left_alone:
                        continue
                    taken = self.api.take_job(topic)
                    if taken:
                        taken_topic = topic
                        break
                if taken is None:
                    break
                receipt, line = taken
                unsettled = receipt
                job = parsed_job(line)
                took_any = True
                if job is None:
                    self.reject(receipt, line)
                    unsettled = None
                    continue
                if not job.is_try and job.args[0] not in SCRIPTS:
                    self.reject(receipt, line, f"no script for {job.args[0]!r}: a job line starts with one of {', '.join(SCRIPTS)}")
                    unsettled = None
                    continue
                if job.is_try and not job.may_run_on(self.api.host):
                    self.api.put_back(receipt)
                    left_alone.add(taken_topic)
                    self.note(job.name, f"a try for {job.args[4]}, not this machine: put back")
                    continue
                if skip and job.name.startswith(skip):
                    self.park(receipt, line, job.name)
                    continue
                if slow and job.name.startswith(slow) and taken_topic != "pomalu":
                    self.api.requeue_as(receipt, line, "pomalu")
                    self.note(job.name, "the priority calls this family slow, message requeued under pomalu")
                    continue
                if self.finished_before_start(job.name):
                    self.api.post_result(job.name, line, status_text(self.api, job.name))
                    self.api.ack(receipt)
                    self.api.clear_inflight(job.name)
                    log(f"{job.name}: checkpoint says finished, acked, the result waits to be written up")
                    continue
                if job.name in self.running or job.name in held_here:
                    self.api.put_back(receipt)
                    self.note(job.name, "already running here, message put back")
                    break
                if time.time() - self.failed_at.get(job.name, 0) < FAIL_COOLDOWN:
                    cooled.append(receipt)
                    self.note(job.name, "stopped or killed here recently, not taken here for an hour; message put back at the end of the round")
                    continue
                need = self.need_mb(job.name)
                if need > room:
                    too_big.append(receipt)
                    left_alone.add(taken_topic)
                    unfit[f"{job.name} (memory flag)" if job.name in self.memneed else memory.family(job.name)] = need
                    continue
                if job.is_try:
                    try:
                        proc = launch_try(self.api, job, self.python)
                    except ValueError as error:
                        self.api.post_result(job.name, line, f"REFUSED on {self.api.host}: {error}", TRY_OUTPUT_LIMIT)
                        self.api.ack(receipt)
                        log(f"{job.name}: refused, {error}")
                        continue
                else:
                    proc = (self.launch or launch)(job, self.python)
                self.running[job.name] = Running(job, proc, receipt, taken_topic, expected_mb=need)
                self.api.mark_inflight(job.name, receipt, proc.pid, time.strftime("%Y-%m-%dT%H:%M:%S"), line, taken_topic, need)
                unsettled = None
                busy += 1
                self.noted.discard("memory")
                self.noted.discard("memory room")
                log(f"launched {job.name}, PID {proc.pid}")
                time.sleep(LAUNCH_SETTLE_SECONDS)
        except Exception:
            if unsettled is not None and unsettled not in cooled + too_big:
                self.give_back(unsettled)
            raise
        return busy, took_any, False

    def give_back(self, receipt: str) -> None:
        """
        A message taken this round whose start failed half-way (no record names it yet, so no runner and no reaper
        would ever return it; 24 Oct 2026), back into the queue before the error goes on. A store that does not
        answer leaves it to `lamac_api.py in-flight --put-back`.
        """
        try:
            self.api.put_back(receipt)
        except API_ERRORS as error:
            log(f"message {receipt} not put back after a failed start, it waits for `in-flight --put-back`: {type(error).__name__}: {str(error)[:120]}")

    def note_memory_skips(self, unfit: dict[str, int], count: int, room: int) -> None:
        """One line a round for the jobs put back for memory; the same families again only after MEM_LOG_EVERY."""
        self.mem_skipped = count
        families = ", ".join(f"{family} ~{mb} MB" for family, mb in unfit.items())
        if families == self.mem_logged and time.time() - self.mem_logged_at < MEM_LOG_EVERY:
            return
        self.mem_logged, self.mem_logged_at = families, time.time()
        log(f"memory: {count} waiting jobs put back, room {room} MB above the floor: {families}")

    def make_room(self, topics: list[str], skip: tuple[str, ...] = ()) -> None:
        """
        Every slot busy: when a job of a higher topic waits than the lowest topic running here, the lowest job is
        stopped (SIGTERM: it saves its checkpoint, its message returns, this machine leaves it alone for an hour)
        and the freed slot takes the higher job next round (RemoteFox 15 Oct 2026: "pokud se objeví věci s větší
        prioritou, ty runnery by měly odložit věci s menší prioritou ... mělo by se to dít samo"). The waiting
        job is only looked at, taken and put straight back, so any machine may end up running it. One job a round;
        none for a waiting job whose memory would not fit even with the lowest job gone.
        """
        candidates = [(name, r) for name, r in self.running.items() if r.topic in topics and not r.stopping]
        if not candidates:
            return
        name, lowest = max(candidates, key=lambda item: topics.index(item[1].topic))
        for topic in topics[:topics.index(lowest.topic)]:
            taken = self.api.take_job(topic)
            if taken is None:
                continue
            waiting_job = parsed_job(taken[1])
            if waiting_job is None:
                self.reject(*taken)
                continue
            waiting = waiting_job.name
            if skip and waiting.startswith(skip):
                self.park(taken[0], taken[1], waiting)
                continue
            if waiting_job.is_try and not waiting_job.may_run_on(self.api.host):
                self.api.put_back(taken[0])
                continue
            self.api.put_back(taken[0])
            need, room = self.need_mb(waiting), self.room_mb(name)[0]
            if need > room:
                self.note(f"no room for {waiting}", f"needs ~{need} MB, {room} MB even once {name} stopped: {name} goes on")
                continue
            (self.kill or os.kill)(lowest.proc.pid, signal.SIGTERM)
            lowest.stopping = True
            self.failed_at[name] = time.time()
            log(f"{name} ({lowest.topic}) yields to the waiting job {waiting} ({topic}): SIGTERM, its message returns after the save")
            return

    def stop_surplus(self, topics: list[str]) -> None:
        """
        More jobs run than the order `slots` allows: the job of the lowest topic gets SIGTERM (it saves its
        checkpoint, its message returns). No cooldown, as with a pause: the job is not at fault, any machine
        (this one too, once a slot frees) may take it again. One job a round.
        """
        candidates = [(name, r) for name, r in self.running.items() if not r.stopping]
        if not candidates:
            return
        name, lowest = max(candidates, key=lambda item: topics.index(item[1].topic) if item[1].topic in topics else len(topics))
        (self.kill or os.kill)(lowest.proc.pid, signal.SIGTERM)
        lowest.stopping = True
        log(f"{name} ({lowest.topic}): above the {self.slots} slots, SIGTERM, its message returns after the save")

    def park(self, receipt: str, line: str, name: str) -> None:
        """A job the priority's skip list names: its message moves to SKIPPED_TOPIC, which no runner asks."""
        self.api.requeue_as(receipt, line, SKIPPED_TOPIC)
        log(f"{name}: the priority skips it, message parked under the topic {SKIPPED_TOPIC}")

    def note(self, key: str, text: str) -> None:
        """A remark once, not every round."""
        if key not in self.noted:
            self.noted.add(key)
            log(f"{key}: {text}")


def launch_try(api: Api, job: Job, python: str) -> subprocess.Popen:
    """
    The try's script from the store, checked against its sha256, into a temporary folder of its own, run from
    here (data/) with the deployed scripts/ on PYTHONPATH and killed after its timeout. ValueError when the
    script is gone from the store or its hash differs: nothing is run.
    """
    sha, name, timeout = job.args[1], job.name, int(job.args[3])
    script = api.fetch_scratch(sha)
    if script is None:
        raise ValueError(f"script {sha} is not in the store (its TTL ran out?)")
    if hashlib.sha256(script).hexdigest() != sha:
        raise ValueError(f"sha256 of the stored script is {hashlib.sha256(script).hexdigest()}, the line says {sha}")

    folder = Path(tempfile.mkdtemp(prefix=f"{name}.", dir=tempfile.gettempdir()))
    path = folder / f"{name}.py"
    path.write_bytes(script)
    env = job_env(str(CODE_DIR))
    with open(folder / "output.txt", "w") as output:
        return subprocess.Popen(["timeout", f"--kill-after={TRY_KILL_AFTER}", str(timeout), python, str(path), *job.args[5:]], stdout=output, stderr=subprocess.STDOUT, env=env, preexec_fn=prefer_for_oom_kill)


def try_folder(name: str) -> Path | None:
    """The temporary folder of a try; found by its name, so an adopted try (no Popen kept) finds it too."""
    found = sorted(Path(tempfile.gettempdir()).glob(f"{name}.*"))
    return found[0] if found else None


def remove_try_folder(name: str) -> None:
    folder = try_folder(name)
    if folder is not None:
        shutil.rmtree(folder)


def shorten(text: str, limit: int) -> str:
    """The text as it is up to `limit` characters, else its head and tail with the count of what was cut."""
    if len(text) <= limit:
        return text
    half = limit // 2
    return f"{text[:half]}\n… {len(text) - 2 * half} characters cut …\n{text[-half:]}"


def log(text: str) -> None:
    line = f"{time.strftime('%H:%M:%S')} {text}"
    LOG_TAIL.append(line)
    print(line, flush=True)


def install_bundle(api: Api, version: str | None, scripts: Path) -> str:
    """
    The code bundle `version` from the store installed as `scripts`. Its files are checked against the
    manifest's sha256 three times: in the tarball, in `<scripts>.new` (the current tree without the files a
    bundle carries, code_files: top-level .py and .json, the package folders of BUNDLE_SUBDIRS; plus the bundle's), and once
    swapped in (`scripts` -> `<scripts>.old`, `<scripts>.new` -> `scripts`); a mismatch after the swap swaps
    the old tree back. A tree already equal to the manifest is left alone (the machine the bundle comes from,
    a synced copy of it). Any failure raises and leaves the old tree in place.

    Returns:
        The answer for the order, `deployed <version> …`.
    """
    if not version:
        raise ValueError("the order carries no version")
    tarball, manifest = api.fetch_bundle(version)
    if tarball is None or not isinstance(manifest, dict) or "sha256" not in manifest:
        raise ValueError(f"bundle {version} or its manifest is not in the store")

    wanted = manifest["sha256"]
    files = unpack_bundle(tarball)
    check_hashes({name: hashlib.sha256(data).hexdigest() for name, (data, _) in files.items()}, wanted, "the tarball")
    if installed_hashes(scripts) == wanted:
        record_deployed(scripts, manifest)
        return f"deployed {version}: all {len(wanted)} scripts were already in place"

    new = scripts.with_name(scripts.name + ".new")
    old = scripts.with_name(scripts.name + ".old")
    for leftover in (new, old):
        if leftover.exists():
            shutil.rmtree(leftover)
    shutil.copytree(scripts, new, ignore=shutil.ignore_patterns("__pycache__", ".ruff_cache", "*.sync-conflict-*"))
    for path in code_files(new):
        path.unlink()
    for subdir in BUNDLE_SUBDIRS:
        remove_empty_dirs(new / subdir)
    for name, (data, mode) in files.items():
        target = new / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(mode)
    try:
        check_hashes(installed_hashes(new), wanted, f"the unpacked {new.name}")
    except ValueError:
        shutil.rmtree(new)
        raise

    scripts.rename(old)
    new.rename(scripts)
    try:
        check_hashes(installed_hashes(scripts), wanted, "the installed tree")
    except ValueError:
        scripts.rename(new)
        old.rename(scripts)
        shutil.rmtree(new)
        raise
    shutil.rmtree(old)
    record_deployed(scripts, manifest)
    return f"deployed {version}: {len(wanted)} scripts verified, tree swapped"


def running_version(scripts: Path) -> tuple[str, str | None]:
    """
    The code in `scripts`, read once at the runner's start (a re-exec is a start).

    Returns:
        (version, release): the last installed bundle's version and "v<seq>" while every file still matches
        its manifest; otherwise the tree's git revision (or "unknown") and "v<seq>+dirty" (a working copy
        edited or pulled after its deploy). The release is None without a recorded deploy or for a bundle
        older than the counter.
    """
    try:
        record = json.loads(deployed_record(scripts).read_text())
    except (OSError, ValueError):
        record = None
    if not isinstance(record, dict) or not record.get("version"):
        return git_revision(scripts) or "unknown", None
    seq = f"v{record['seq']}" if record.get("seq") else None
    if record.get("sha256") == installed_hashes(scripts):
        return record["version"], seq
    return git_revision(scripts) or "unknown", seq and f"{seq}+dirty"


def unpack_bundle(tarball: bytes) -> dict[str, tuple[bytes, int]]:
    """
    {file: (bytes, mode)} of a bundle, the file named by its path under scripts/ (`box/sources/paths.py`); a
    member is_bundle_path refuses (absolute, `..`, outside the folders of BUNDLE_SUBDIRS, another suffix) refuses the whole bundle before
    anything touches the disk. A runner older than this read every `/` as a refusal: it answers such a bundle
    `deploy failed` and keeps its tree (the reason the runner went first, see lamac_api's Code).
    """
    files = {}
    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.isfile() or not is_bundle_path(member.name):
                raise ValueError(f"the tarball holds {member.name!r}, not a top-level .py or .json file nor a file under {'/, '.join(BUNDLE_SUBDIRS)}/")
            files[member.name] = (tar.extractfile(member).read(), member.mode & 0o777 or 0o644)
    return files


def installed_hashes(scripts: Path) -> dict[str, str]:
    return {bundle_name(path, scripts): hashlib.sha256(path.read_bytes()).hexdigest() for path in code_files(scripts)}


def check_hashes(found: dict[str, str], wanted: dict[str, str], where: str) -> None:
    """ValueError naming every file of `where` that is missing, differs from the manifest or is not in it."""
    wrong = sorted(name for name in wanted if found.get(name) != wanted[name])
    extra = sorted(set(found) - set(wanted))
    if wrong or extra:
        raise ValueError(f"{where} does not match the manifest: " + ", ".join([*(f"{n} differs or is missing" for n in wrong), *(f"{n} is not in it" for n in extra)]))


def topic_of_name(name: str, slow: tuple[str, ...]) -> str:
    """The topic a job's message sits in, from its name (a job adopted from an in-flight record without one): sieve
    shards `sito`, brute-force shards `hruba` or `hruba_<tag>`, the slow families `pomalu`, the rest `cpu`."""
    if name.startswith("sito_"):
        return "sito"
    if name.startswith(TRY_PREFIX):
        return TRY_TOPIC
    if name.startswith("hruba_"):
        parts = name.removeprefix("hruba_").removeprefix("plant_").split("_")
        return f"hruba_{parts[2]}" if len(parts) >= 3 and parts[2] not in ("shbench", "shglyph") else "hruba"
    return "pomalu" if slow and name.startswith(slow) else "cpu"


def part_suffix(values: dict[str, str]) -> str:
    """`_kontrola` for a part, `_rukopis-null1_s2` for a piece (one phase, one seed), as lamac.piece_suffix."""
    if "--phase" in values:
        return f"_{values['--phase'].replace(':', '-')}" + ("" if "--seed" not in values else f"_s{values['--seed']}")
    return "" if values.get("--part", "all") == "all" else f"_{values['--part']}"


def breaker_processes() -> dict[int, str]:
    """Every breaker job process of this user on this machine: a scripts/lamac_*.py with a --checkpoint, pid -> the
    job's name from it. The runner, the puller, the overview and a run by hand without a checkpoint are not jobs
    and are left alone (15 Oct 2026: the first version killed the puller on the Pi)."""
    me, uid, found = os.getpid(), os.getuid(), {}
    for d in Path("/proc").iterdir():
        if not d.name.isdigit() or int(d.name) == me:
            continue
        try:
            if d.stat().st_uid != uid:
                continue
            parts = (d / "cmdline").read_bytes().decode(errors="replace").split("\0")
        except OSError:
            continue
        if not any(re.search(r"scripts/lamac_(?!queue\.py)\w+\.py$", p) for p in parts) or "--checkpoint" not in parts[:-1]:
            continue
        found[int(d.name)] = Path(parts[parts.index("--checkpoint") + 1]).stem
    return found


def stop_orphans(known: set[int], why: str, kill=os.kill, processes=breaker_processes) -> list[str]:
    """SIGTERM to every breaker process this runner does not hold: a job whose message went to another machine
    meanwhile (15 Oct 2026: the notebook kept running jobs the drain could not see, and as the older holder
    they threw the legitimate copies out elsewhere). They save their checkpoint and exit STOPPED."""
    stopped = []
    for pid, name in processes().items():
        if pid in known:
            continue
        try:
            kill(pid, signal.SIGTERM)
        except OSError:
            continue
        log(f"{name} (PID {pid}): orphan process, not held by this runner, SIGTERM ({why})")
        stopped.append(name)
    return stopped


def parsed_job(line: str) -> "Job | None":
    """The job of a message line, None when there is none to launch (launch reads its first word)."""
    try:
        args = shlex.split(line)
    except ValueError:
        return None
    return Job(args) if args else None


def job_name(job: list[str]) -> str:
    values = {job[i]: job[i + 1] for i in range(len(job) - 1) if job[i].startswith("--")}
    if job and job[0] == "prstenec3:":
        return f"prstenec{values.get('--ring', '3')}" + ("_pageline" if values.get("--state", "line") == "pageline" else "") + f"_{values.get('--lang', 'ofr')}" + ("" if values.get("--part", "all") == "all" else f"_{values['--part']}")
    if job and job[0] == "teorie:":
        walk = values.get("--walk", "word")
        return f"teorie_o{values.get('--open', '2')}_v{values.get('--out', '3')}_{values.get('--state', 'page')}" + ("" if values.get("--pieces", "items") == "items" else "_proj") + ("" if values.get("--click", "row") == "row" else f"_{values['--click']}") + ("" if walk == "word" else f"_{walk}") + ("" if "--sample" not in values else f"_s{values['--sample']}") + f"_{values.get('--lang', 'ofr')}" + part_suffix(values)
    if job and job[0] == "try:":
        return job[2]
    if job and job[0] == "sito:":
        return f"sito_{'plant_' if '--plant' in values else ''}{values.get('--shard', '0')}of{values.get('--shards', '1')}_{values.get('--lang', 'ofr')}_c{values.get('--cuts', '23').replace('+', '-')}" + (f"_{values['--tag']}" if values.get("--tag") else "") + SIEVE_MEASURE_MARK
    if job and job[0] == "solver:":
        return f"solver_c{values.get('--cuts', '23').replace('+', '-')}_{values.get('--bench', 'ete')}_{solver_list_tag(values.get('--programs'))}_{values.get('--rung', '3a')}_s{values.get('--seed', '0')}" + (f"_{values['--tag']}" if values.get("--tag") else "")
    if job and job[0] == "f66r_stateful:":
        second = f"_t{values.get('--second-turn', '0')}" if values.get("--cuts", "23") != "23" else ""
        return f"f66r_k{values.get('--ring', '2')}_c{values.get('--cuts', '23').replace('+', '-')}{second}_{values.get('--shard', '0')}of{values.get('--shards', '1')}" + (f"_{values['--tag']}" if values.get("--tag") else "")
    if job and job[0] == "sito_stateful:":
        version = ("fp1_" + ("fs_" if "--fixed-start" in job else "")) if values.get("--measure") == "fingerprints" else ""
        return "sitostav_" + version + ("control" if "--control" in job else f"{values.get('--shard', '0')}of{values.get('--shards', '600')}") + f"_{values.get('--lang', 'ofr')}"
    if job and (job[0].startswith("kostra_p") or job[0] == "ramstav:"):
        return values["--job"]
    if job and job[0] in ("solverkolo:", "solvermotion:", "verdict:", "sieve_pool:", "survread:", "survdl:", "geo_readback:", "geo_readback2:", "geo_readback3:", "label_readback:", "wheel_vm_power:", "f58r_blind:", "short_programs:", "short_programs_ei:", "short_programs_eiclock:", "short_programs_f66rcol:"):
        return values["--job"]
    if job and job[0] in ("short_programs_statecut:", "short_programs_tworot:", "short_programs_wordgrammar:", "thread_envelope:", "dial_sieve:", "dial_sweep:", "bench_sieve:", "reader_sweep:", "state_sweep:", "state_more:", "untwist_sweep:", "untwist_tongues:", "autokey_orders:", "last_orders:", "round_trip:", "round_trip_prefix:"):
        return values["--job"]
    if job and job[0] == "seam_constraints:":
        langs = job[job.index("--languages") + 1 : next((i for i in range(job.index("--languages") + 1, len(job)) if job[i].startswith("--")), len(job))] if "--languages" in job else ["all"]
        cuts = job[job.index("--cuts") + 1 : next((i for i in range(job.index("--cuts") + 1, len(job)) if job[i].startswith("--")), len(job))] if "--cuts" in job else ["all"]
        return f"seamc_{values.get('--form', 'B')}_q{values.get('--q', 'strip')}_rs{values.get('--rs', 'keep')}_{'-'.join(langs)}_{'-'.join(cuts)}"
    if job and job[0] == "hruba:":
        return f"hruba_{'plant_' if '--plant' in values else ''}{values.get('--shard', '0')}of{values.get('--shards', '1')}_{values.get('--lang', 'ofr')}" + (f"_{values['--tag']}" if values.get("--tag") else "")
    if job and job[0] == "jadro:":
        return f"jadro_{values.get('--unit', 'letter')}_{values.get('--lang', 'latin')}" + part_suffix(values)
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


def solver_list_tag(programs: str | None) -> str:
    """The recipe list of a solver shard in its name: wheel_programs_list.jsonl (or none) = v1, wheel_programs_list_<x>.jsonl = <x>."""
    stem = Path(programs).name.removesuffix(".jsonl") if programs else "wheel_programs_list"
    return "v1" if stem == "wheel_programs_list" else stem.removeprefix("wheel_programs_list_")


def status_text(api: Api, name: str) -> str:
    """The last status of a job from the store (what the job wrote), for the result message."""
    try:
        value = api.kv_get(f"voynich/status/{name}")
    except (OSError, ValueError):
        return ""
    return value.get("text", "") if isinstance(value, dict) else ""


def launch(job: Job, python: str) -> subprocess.Popen:
    pool_outputs.POOL.mkdir(exist_ok=True)
    out = open(pool_outputs.run_file(job.name), "a")
    err = open(pool_outputs.err_file(job.name), "w")
    env = job_env("../scripts")
    script = "../scripts/" + SCRIPTS[job.args[0]]
    return subprocess.Popen([python, script, *job.args[1:], "--checkpoint", f"checkpoints/{job.name}.json"], stdout=out, stderr=err, env=env, preexec_fn=prefer_for_oom_kill)


def job_env(pythonpath: str) -> dict[str, str]:
    """The environment of every job and try: the runner's own, the scripts on PYTHONPATH, one thread per math library."""
    return {**os.environ, **JOB_THREAD_CAPS, "PYTHONPATH": pythonpath}


def prefer_for_oom_kill() -> None:
    """
    In the job's child before its exec: oom_score_adj 1000, so the OOM killer takes a job before the runner or the
    API beside it. Raising one's own score needs no privilege; only os calls, the child of a threaded parent.
    """
    fd = os.open("/proc/self/oom_score_adj", os.O_WRONLY)
    os.write(fd, b"1000")
    os.close(fd)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--slots", type=int, default=3)
    p.add_argument("--drain", action="store_true", help="take this machine out of the pool by hand (SIGUSR1, the same drain as systemctl stop): the running runner stops its jobs cleanly (checkpoints saved), puts them back into the queue and ends")
    p.add_argument("--all-cores", action="store_true", help="slots may use every core (staging, shoggden: RemoteFox 14 Oct); default keeps one core free")
    p.add_argument("--mem-floor", type=int, default=MEM_FLOOR_MB, help="MB of MemAvailable kept for the system besides the next job's expected peak")
    p.add_argument("--python", default=sys.executable, help="the interpreter to run the breakers with")
    return p.parse_args()


@dataclass
class Job:
    args: list[str]

    @property
    def name(self) -> str:
        return job_name(self.args)

    @property
    def is_try(self) -> bool:
        return bool(self.args) and self.args[0] == "try:"

    def may_run_on(self, host: str) -> bool:
        """A try: its hosts field is `any` or names this machine; never one of NO_TRY_HOSTS."""
        return host not in NO_TRY_HOSTS and (self.args[4] == TRY_ANY_HOST or host in self.args[4].split(","))


if __name__ == "__main__":
    main()
