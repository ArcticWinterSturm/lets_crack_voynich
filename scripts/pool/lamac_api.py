"""
The breaker machines' client of rfox_api (api.rfox.eu, RemoteFox's personal REST API): the SQS-like queue that
hands out jobs, and the key-value store that holds who runs what. Credentials come from
~/.config/voynich/rfox_api.toml (url, token, host, and basic_user + basic_password where nginx asks for them;
a worker joined by lamac_bootstrap.py has none), written by lamac_api_setup.py or lamac_bootstrap.py;
the file never enters the synced tree.

Queue  `voynich_lamac`: one message = one job line (the arguments of the breaker, as in lamac_fronta/*.job);
       topic `hruba` for brute-force shards (only machines with the programs list ask for it), `cpu` otherwise.
       `voynich/priorita` in the store says in which order the runners ask the topics and which families are
       slow (topic `pomalu`, taken last) and which families no runner takes (`--skip`: such a message is parked
       under the topic `skipped`, which no runner asks; changing the skip list moves the parked messages that no
       longer match back to their topic); `lamac_api.py priority sito cpu hruba_v2 hruba pomalu --slow teorie_`.
       Job messages have a visibility timeout of 48 hours (MESSAGE_TIMEOUT): the runner that took a job acks it
       when the job is finished, puts it back when the job was killed (by hand, by the kernel), any runner puts
       back a job whose heartbeat in the store is gone (the machine died), and a message whose in-flight record
       got lost comes back by itself after 48 hours. So no job may run longer than that: the pieces are
       hour-sized by design. Messages added before 15 Oct 2026 evening still carry timeout 0.
Results `voynich_lamac_vysledky`: every finished job lands here (name, line, host, time, final status) and
       leaves its finished checkpoint in the store; `collect-results` copies that checkpoint into
       data/checkpoints/ here and logs the message into data/results_log.jsonl, and only then acks it (RemoteFox
       15 Oct: the jobs send their data through the API, it is collected here). The assistant then verifies the
       result and writes it up (result README, FAKTA, ZMENY); the runner that finished it already took the next job.
DLQ    `voynich_lamac_dlq`: a job that died on a traceback goes here as JSON (job line, name, host, time, exit
       code, tail of its .err) and leaves the main queue, so a bug does not loop through the machines; the
       assistant reads it with `lamac_api.py dlq` now and then, fixes the cause and `dlq-retry <receipt>` sends
       the job back into the queue.
Store  `voynich/inflight/<job>` = {"receipt", "host", "pid", "started", "line", "topic"} while a job runs somewhere
       (line and topic for the runner that adopts it after a re-exec; records of runners before 26 Oct 2026 lack them);
       `voynich/heartbeat/<job>` = time, with a TTL, refreshed by the runner every round;
       `voynich/status/<job>` = {"host", "time", "text"}: the job's status file, TTL a day, so the overview
       reads it without a synced folder or ssh;
       `voynich/machine/<host>` = {"time", "slots", "running", "available_mb", "all_cores", "state", "nice",
       "version", "release", …}, TTL two minutes: which machines are alive right now, whether they are
       "running" or "paused", the runner's niceness in effect and the code it runs (`release` "v37" of the
       bundle it last installed, "v37+dirty" when its tree no longer matches that bundle, `version` the
       bundle's long version or the tree's git revision), so the overview shows an idle machine, misses a
       dead one and marks one not on the latest bundle;
       `voynich/log/<host>` = the last 200 lines of that runner's log as text, TTL a day, refreshed at most
       once a minute (`lamac_api.py logs <host>`);
       `voynich/checkpoint/<job>` = the checkpoint gzipped, TTL 30 days, refreshed with every save: a machine
       that takes a job over starts from it, and what nobody touches for a month disappears by itself. The
       jobs write their status and their checkpoints HERE, not to local files (RemoteFox 14 Oct: the API is
       atomic, two processes never overwrite each other there, and the machines' disks are spared); a local
       checkpoint file is written only when a phase ends, and the run output stays local.
Control the control plane is the only way to operate the pool; ssh is for debugging and for bootstrapping
       (lamac_deploy.py). `voynich/command/<host>` = {"id", "command", "job" | "version", "time"}: one pending
       order for that machine's runner, which reads it every round and answers in `voynich/command_ack/<host>`
       (RemoteFox 14 Oct: "abys mohla prostě poslat t14, že se má drainnout, restartovat a načíst novej kód";
       15 Oct: "systemd service zůstane běžet, akorát při stopu prostě nic nedělá"). `command all <order>`
       writes the order for every known host (lamac_api_setup.HOSTS plus the machines registered in the store). Orders:
         pause          stop every job cleanly (SIGTERM: checkpoint saved, message back into the queue), then
                        idle: beat, obey orders, take no job. The flag `voynich/paused/<host>` = {"time", "by":
                        "pause"} (no TTL) keeps it paused across a restart or a deploy.
         resume         take jobs again (clears the flag, whichever order set it).
         restart        the runner re-executes itself with the same arguments and the code on its disk; its
                        jobs go on and are adopted.
         deploy <ver>   install the code bundle <ver> from the store and re-execute (below).
         stop <job>     SIGTERM to that one job: checkpoint saved, message back, not taken there for an hour.
         drain          stop every job cleanly and leave: the runner ends (maintenance; systemd restarts it
                        only when told to). It sets the pause flag first ("by": "drain"), so whatever starts the
                        runner again (a reboot, a unit start, a re-exec) brings it back paused until `resume`
                        (5 Nov 2026: t14, drained in the morning, booted at noon and took eleven jobs on its
                        stored slots). `systemctl stop` drains too but sets no flag.
         nice <n>       niceness 0..19 for the runner and every running job; new jobs inherit it. Lowering it
                        below the current value is refused by the kernel for an unprivileged runner (the units
                        with Nice=19): the answer says so and gives the value in effect.
         slots <n>      at least 1; the runner caps it at the cores (minus one without --all-cores) and says
                        so. Lowered below the running jobs, the surplus is stopped one a round, lowest topic
                        first, without the hour's cooldown; raised, the next round fills.
         slots all      the cap becomes every core (as --all-cores) and the slots that many;
         slots spare    the cap goes back to one core free (as without --all-cores) and the slots that many.
       `voynich/nice/<host>`, `voynich/slots/<host>` and `voynich/cores/<host>` = {"value", "time"} (no TTL) keep
       the last `nice`, `slots` and cap ("all" or "spare") across a restart or a deploy; at the runner's start
       the stored cap overrides --all-cores either way and the stored slots override --slots.
Code   `lamac_api.py deploy` packs scripts/*.py, scripts/*.json and the tree under scripts/box/ (.py, .json,
       .md, .tsv; lamac_bootstrap.code_files) into a tar.gz with a manifest {"version", "seq", "sha256":
       {path under scripts/: hash}} (`seq` the deploy's number from the counter `voynich/code/seq`, shown as v<seq>; the
       long version stays the bundle's key), stores them as `voynich/code/<version>` and `voynich/code/<version>/manifest` (TTL 30 days),
       sets `voynich/code/current` and sends `deploy <version>` to every host. The runner downloads both,
       checks every file of the tarball against the manifest, builds `scripts.new` (the current tree without
       the files a bundle carries, plus the bundle's), checks it again, swaps it in (`scripts` -> `scripts.old`,
       `scripts.new` -> `scripts`), checks the installed files a third time (a mismatch swaps the old tree
       back), removes `scripts.old`, answers `deployed <version>` and re-executes; a failure answers
       `deploy failed: <why>` and leaves the old tree as it was. A tree already equal to the manifest (the
       Pi, where the bundle comes from) is not touched. Running jobs go on as children on the code they
       started with, so a fix of a measurement needs `pause` -> `deploy` -> `resume`. An older version still
       in the store is a rollback: `command all deploy <version>`. Each deploy keeps the last KEEP_BUNDLES
       bundles by `seq` (plus `current` and any version a live machine beats or a pending order names) and
       removes the older ones; the TTL is the fallback. A runner older than box/ refuses every bundle with a
       `/` in a name (`deploy failed`, the old tree stays, the hourly catch-up fails the same way), so box/ came
       in two phases: a flat bundle (the new runner, no box/) until every machine beat it, then the tree.
       The package folders of phase 3 of the refactor (pool/, bruteforcers/, analysis/ ...; BUNDLE_SUBDIRS of
       lamac_bootstrap) came the same way: a runner that knows them first, then the tree that has them. Since
       then the runner itself imports pool/, so a bundle without the package folders would leave every machine
       without a runner that starts: there is no flat deploy any more.
Metrics compute accounting in rfox_api's metrics (claim METRICS_ALL, `lamac_api_setup.py claims --add
       METRICS_ALL`): every METRIC_EVERY seconds each runner increments `voynich_core_10min` (tag `host`) and
       `voynich_core_10min_total` (no tag) by the jobs it runs at that moment, so one core busy for ten minutes
       is 1 and core-hours are the value / 6. The server keeps a running total per tag set (an increment reads
       the last value of the rows carrying its tags); an untagged increment would read the last row of any
       host, so the pool total is a metric of its own. `lamac_api.py metrics` shows both.

Run from anywhere; a quick check:
python scripts/lamac_api.py stats
python scripts/lamac_api.py add "teorie: --open 2 --out 13 --state pageline --lang ofr --sample 6 --moves 300000"
python scripts/lamac_api.py add --file jobs.txt
python scripts/lamac_api.py list-inflight
python scripts/lamac_api.py in-flight [--put-back]   (the queue's messages in flight; --put-back returns those no record names)
python scripts/lamac_api.py peek [--topic hruba]     (the waiting messages by family, without taking them)
python scripts/lamac_api.py where <job>              (every trace of one job by its whole name, one line each; reads only)
python scripts/lamac_api.py dlq            (what died on a traceback)
python scripts/lamac_api.py dlq-retry <receipt>
python scripts/lamac_api.py dlq-drop <receipt>
python scripts/lamac_api.py results          (finished jobs waiting to be collected and written up)
python scripts/lamac_api.py collect-results  (run from data/: their checkpoints into checkpoints/, then acked)
python scripts/lamac_api.py result-done <receipt>
python scripts/lamac_api.py priority [topics ...] [--slow prefixes ...] [--skip prefixes ...]
python scripts/lamac_api.py purge hruba_ 're:^sito_\\d+of600_ofr_c23-' [--topic skipped] [--yes]
                                       (deletes waiting jobs by name prefix or regex; without --yes a dry run)
python scripts/lamac_api.py command t14 restart        (also: pause, resume, drain, stop <job>, deploy <version>, nice <n>, slots <n|all|spare>)
python scripts/lamac_api.py command all pause
python scripts/lamac_api.py commands                   (pending orders and the last answers)
python scripts/lamac_api.py deploy [--only rpi5,vps]   (the code of this tree to every runner)
python scripts/lamac_api.py logs vps [--lines 50]
python scripts/lamac_api.py metrics                    (core-ten-minutes and core-hours per host and for the pool)
python scripts/lamac_api.py try [--hosts vps,rfoxstaging] probe.py [args…]   (a quick test on the pool, no deploy)
python scripts/lamac_api.py try --wait <name>           (waits for its output and prints it)
Try    `try` uploads a script into the store (`voynich/scratch/<sha256>`, TTL a day) and queues the line
       `try: <sha256> <name> <timeout> <hosts> args…` under the topic `urgent`, which every runner but rpi5's asks
       before everything else. The runner fetches the script, checks its sha256, runs it from a temporary folder
       with data/ as the working directory and the deployed scripts/ on PYTHONPATH, and posts its stdout and
       stderr as the result; `collect-results` saves that into data/try/<name>.txt. No checkpoint: a stopped try
       is put back and starts afresh.
VOYNICH_API_TRACE=1 logs every request to stderr (method, path, status, bytes, milliseconds).
"""

from __future__ import annotations

import io
import os
import re
import sys
import gzip
import json
import time
import shlex
import base64
import socket
import hashlib
import tarfile
import tomllib
import argparse
import threading
import subprocess
import http.client
import urllib.error
import urllib.parse
from pathlib import Path
from dataclasses import field
from pool import pool_outputs
from dataclasses import replace
from box.memory import job_family
from dataclasses import dataclass
from collections.abc import Callable
from collections.abc import Iterator
from pool.lamac_bootstrap import code_files
from pool.lamac_api_setup import known_hosts
from pool.lamac_bootstrap import bundle_name
from concurrent.futures import ThreadPoolExecutor

QUEUE = "voynich_lamac"
DLQ = "voynich_lamac_dlq"
RESULTS = "voynich_lamac_vysledky"
CONFIG = Path.home() / ".config" / "voynich" / "rfox_api.toml"
HEARTBEAT_TTL = 900
REQUEST_TIMEOUT = 60
DEFAULT_TOPICS = ["cpu", "hruba", "hruba_v2", "sito", "pomalu"]
MACHINE_TTL = 120
STATUS_TTL = 86400
CHECKPOINT_TTL = 30 * 86400
COMMAND_TTL = 86400
COMMANDS = ("pause", "resume", "restart", "deploy", "stop", "drain", "nice", "slots")
ARGUMENT_OF = {"stop": "job", "deploy": "version", "nice": "value", "slots": "value"}
SLOT_CAPS = ("all", "spare")
NICE_RANGE = (0, 19)
MESSAGE_TIMEOUT = 48 * 3600
SKIPPED_TOPIC = "skipped"
LATER_TOPIC = "later"
CODE_TTL = 30 * 86400
KEEP_BUNDLES = 3
LOG_TTL = 86400
DEPLOY_WAIT = 180
SCRIPTS_DIR = Path(__file__).resolve().parents[1]
PEEK_LIMIT = 5000
PURGE_PEEK_LIMIT = 100_000
PURGE_BATCH = 1000  # messages taken per batch: a purge of 35 000 taken at once restarted the vps (23 Oct 2026)
PURGE_PAUSE = 0.2  # seconds between batches
PURGE_EXAMPLES = 5
ORPHAN_GRACE = 300
WHERE_PAUSE = 0.34  # seconds before each request of `where`: the API takes at most 3 a second
TRACE = bool(os.environ.get("VOYNICH_API_TRACE"))
METRIC_EVERY = 600
METRIC_CORES = "voynich_core_10min"
METRIC_CORES_TOTAL = "voynich_core_10min_total"
TICKS_TODAY_LIMIT = 100_000
PARALLEL = 8
BATCH_ACK_SINCE = (0, 6, 22)
TRY_TOPIC = "urgent"
TRY_PREFIX = "try_"
CHECKPOINT_PREFIX = "voynich/checkpoint/"
TRY_SCRATCH = "voynich/scratch/"
TRY_TTL = 86400
TRY_TIMEOUT = 1800
TRY_ANY_HOST = "any"
TRY_WAIT = 600
TRY_POLL_SECONDS = 10
RESULT_STATUS_LIMIT = 3000


def main() -> None:
    args = parse_args()
    api = Api.from_config()
    if args.command == "stats":
        print(f"rfox_api {api.version()}")
        print(json.dumps(api.stats(), ensure_ascii=False))
    elif args.command == "add":
        lines = [line.strip() for line in Path(args.file).read_text().splitlines()] if args.file else [args.line]
        lines = [line for line in lines if line and not line.startswith("#")]
        receipts = api.add_jobs(lines, args.topic)
        for line, receipt in zip(lines, receipts):
            print(f"{receipt}  {line}")
    elif args.command == "list-inflight":
        beats = api.heartbeats()
        for job, info in sorted(api.inflight().items()):
            beat = beats.get(job)
            print(f"{job:40} {info.get('host', '?'):12} since {info.get('started', '?')}  heartbeat {str(round((time.time() - beat) / 60)) + ' min ago' if beat else 'none'}")
    elif args.command == "in-flight":
        show_inflight_messages(api, args.put_back)
    elif args.command == "peek":
        show_waiting(api, args.topic, args.lines)
    elif args.command == "where":
        for line in where(api, args.job) or [f"{args.job}: found nowhere (not waiting, not in flight, no record, flag, checkpoint, result or DLQ message)"]:
            print(line)
    elif args.command == "create-queue":
        print(api.create_queue())
    elif args.command == "dlq":
        dead = api.dead_letters()
        print(f"{len(dead)} jobs in the DLQ" + ("" if dead else ", nothing to fix"))
        for receipt, info in dead:
            print(f"\n{receipt}  {info.get('name', '?')} @{info.get('host', '?')} {info.get('time', '?')}  code {info.get('code', '?')}\n   {info.get('line', '')}\n   " + "\n   ".join(info.get("traceback", "").strip().splitlines()[-6:]))
    elif args.command == "dlq-retry":
        print(api.retry_dead_letter(args.receipt))
    elif args.command == "dlq-drop":
        print(api.drop_dead_letter(args.receipt))
    elif args.command == "results":
        done = api.results()
        print(f"{len(done)} finished jobs to write up" + ("" if done else ", nothing new"))
        for receipt, info in done:
            print(f"\n{receipt}  {info.get('name', '?')} @{info.get('host', '?')} {info.get('time', '?')}\n   {info.get('line', '')}\n   " + "\n   ".join(info.get("status", "").strip().splitlines()[-4:]))
    elif args.command == "result-done":
        api.result_done(args.receipt)
        print("acked")
    elif args.command == "collect-results":
        lines = [f"{name}: {verdict}" for name, verdict in collect_results(api, Path("checkpoints")).items()]
        for line in lines:
            print(line)
        if lines:
            print(f"saved to {save_collect_output(lines)}")
    elif args.command == "refetch":
        given = Path(args.collect_output)
        for name, verdict in refetch_results(api, Path("checkpoints"), given if given.exists() else pool_outputs.find(given.name)):
            print(f"{name}: {verdict}", flush=True)
    elif args.command == "priority":
        if args.topics or args.slow is not None or args.skip is not None:
            current = api.priority()
            api.set_priority(args.topics or current["topics"], current["pomalu"] if args.slow is None else args.slow, current["skip"] if args.skip is None else args.skip)
            released, parked = release_skipped(api, api.priority()["skip"])
            print(f"parked messages: {released} moved back to their topic, {parked} stay under `{SKIPPED_TOPIC}`")
        pr = api.priority()
        print("topic order: " + ", ".join(pr["topics"]))
        print("slow (only when nothing else waits): " + (", ".join(pr["pomalu"]) or "none"))
        print("skipped (never taken): " + (", ".join(pr["skip"]) or "none"))
    elif args.command == "purge":
        show_purge(api, args.patterns, args.topic, delete=args.yes and not args.dry_run)
    elif args.command == "command":
        hosts = known_hosts(api) if args.host == "all" else (args.host,)
        for host in hosts:
            order = api.send_command(host, args.order, args.argument)
            print(f"{host}: {describe_order(order)} sent ({order['id']}); the runner answers within a round, see `commands`")
    elif args.command == "deploy":
        deploy(api, args.only.split(",") if args.only else known_hosts(api))
    elif args.command == "logs":
        text = api.runner_log(args.host)
        if text is None:
            print(f"no log of {args.host} in the store (its runner has not written one for a day)")
        else:
            print("\n".join(text.splitlines()[-args.lines:]))
    elif args.command == "commands":
        pending, acks = api.commands(), api.command_acks()
        for host in sorted(set(pending) | set(acks)):
            if host in pending:
                print(f"{host:12} pending: {describe_order(pending[host])} since {pending[host].get('time', '?')}")
            if host in acks:
                print(f"{host:12} answered: {describe_order(acks[host])} at {acks[host].get('time', '?')}: {acks[host].get('text', '')}")
        if not pending and not acks:
            print("no orders pending, no answers kept")
    elif args.command == "metrics":
        show_core_time(api)
    elif args.command == "try":
        if args.wait:
            wait_for_try(api, args.wait, args.wait_timeout)
        else:
            submit_try(api, Path(args.script), args.args, args.hosts, args.ttl, args.timeout)


def submit_try(api: Api, script: Path, args: list[str], hosts: str | None, ttl: int, timeout: int) -> None:
    """The script into the store and its line into the topic `urgent`; prints the job's name and how to wait."""
    sha = api.put_scratch(script.read_bytes(), ttl)
    stem = re.sub(r"[^A-Za-z0-9-]", "-", script.stem)
    # The suffix keeps tries sent within one second apart: same names collided in the runner and left messages in flight with no record.
    name = f"{TRY_PREFIX}{stem}_{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}_{os.urandom(3).hex()}"
    line = shlex.join(["try:", sha, name, str(timeout), hosts or TRY_ANY_HOST, *args])
    receipt = api.add_jobs([line], TRY_TOPIC)[0]
    print(f"{name}  queued under `{TRY_TOPIC}` ({receipt}), script {sha[:12]} in the store for {ttl} s")
    print(f"wait: scripts/lamac_api.py try --wait {name}   (or later from data/: scripts/lamac_api.py collect-results -> data/try/{name}.txt)")


def wait_for_try(api: Api, name: str, timeout: int) -> None:
    """Polls the results queue for the try's message and prints its output; the message stays for collect-results."""
    deadline = time.time() + timeout
    while True:
        for _, info in api.results():
            if info.get("name") == name:
                print(f"{name} on {info.get('host', '?')} at {info.get('time', '?')}:\n{info.get('status', '')}")
                return
        if time.time() >= deadline:
            raise ValueError(f"{name}: no result within {timeout} s (see `stats`, `list-inflight`, `logs <host>`)")
        time.sleep(TRY_POLL_SECONDS)


def show_inflight_messages(api: Api, put_back: bool) -> None:
    """
    Every message the queue holds in flight, with its age and the job whose in-flight record names its receipt.
    A message no record names and taken more than ORPHAN_GRACE seconds ago is an orphan: no runner will settle
    it, and it would come back only after its visibility timeout; `put_back` returns the orphans now.
    """
    owners = {info["receipt"]: (job, info) for job, info in api.inflight().items()}
    messages = api.inflight_messages()
    print(f"{len(messages)} messages in flight")
    orphans = []
    for msg in messages:
        timeout = f"timeout {msg['timeout_s'] / 3600:.0f} h" if msg["timeout_s"] else "no timeout"
        head = f"{msg['receipt']}  {msg['topic']:8} {msg['age_s'] / 60:6.0f} min  {timeout:12}"
        if msg["topic"] == LATER_TOPIC:
            print(f"{head}  deferred (a lower floor missing), returns by its timeout")
            continue
        if msg["receipt"] in owners:
            job, info = owners[msg["receipt"]]
            print(f"{head}  {job} @{info.get('host', '?')} PID {info.get('pid', '?')}")
            continue

        if msg["age_s"] < ORPHAN_GRACE:
            print(f"{head}  no record yet (just taken)")
            continue
        orphans.append(msg["receipt"])
        print(f"{head}  NO RECORD")

    if not put_back:
        if orphans:
            print(f"{len(orphans)} without a record; `in-flight --put-back` returns them into the queue")
        return
    for receipt in orphans:
        print(f"{receipt}: " + ("put back" if api.put_back(receipt) else "already settled"))


def show_waiting(api: Api, topic: str | None, lines: int) -> None:
    """
    The waiting messages (not taken, so nothing changes), grouped by family as docs/distributed/rodiny/rodiny.toml says
    (lamac_dashboard.family_of_name), with their count and first lines. Until 29 Oct 2026 the family was the name
    up to its first `_`: geo_readback3d sat among the geo_readback2e lines of `geo`, its line was not among the
    three shown and the controller added it a second time. One job by its whole name: `where`.
    """
    from pool.lamac_dashboard import family_of_name

    by_family: dict[str, list[dict]] = {}
    messages = api.peek(PEEK_LIMIT, topic)
    for msg in messages:
        line = (msg["content_str"] or "").strip()
        family = family_of_name(name_of(line)) if line else "?"
        by_family.setdefault(family, []).append(msg)
    print(f"{len(messages)} messages waiting" + (f" under the topic {topic}" if topic else "") + (f" (one peek reads at most {PEEK_LIMIT}, more may wait)" if len(messages) >= PEEK_LIMIT else ""))
    for family, msgs in sorted(by_family.items(), key=lambda item: (-len(item[1]), item[0])):
        topics = sorted({m["topic"] for m in msgs})
        print(f"\n{family}: {len(msgs)}  (topic {', '.join(topics)})")
        for m in msgs[:lines]:
            print(f"   {m['receipt']}  {(m['content_str'] or '<binary or oversized>').strip()}")


def where(api: Api, job: str, pause: Callable[[], None] = lambda: time.sleep(WHERE_PAUSE)) -> list[str]:
    """
    Every trace of one job, matched by its whole name, one line each: its waiting messages in every topic (with
    their place in the topic) and under `later`, the messages in flight that carry it (by the record that names
    their receipt; a message no record names, `later` ones included, by its content), its in-flight record and
    heartbeat, its status, the flags memneed / killed / deferred, the state of its checkpoint in the store (not
    its content), its result and DLQ messages and a priority prefix that skips or slows it. Read only: nothing is
    taken, every request waits `pause` (the API takes at most 3 a second), the store is read key by key and
    the checkpoint of this job alone.
    """
    def ask(read: Callable[[], object]) -> object:
        pause()
        return read()

    found = []
    for topic in sorted(ask(api.stats).get("topics", {})):
        messages = ask(lambda: api.peek(PURGE_PEEK_LIMIT, topic))
        for place, msg in enumerate(messages, 1):
            line, due = waiting_line(msg["topic"], msg["content_str"])
            if line is not None and name_of(line) == job:
                found.append(f"waiting    {msg['receipt']}  {msg['topic']} #{place} of {len(messages)}" + (f" (back into {due} at once)" if due else "") + f"  {line}")

    records = ask(api.inflight)
    owners = {info["receipt"]: name for name, info in records.items()}
    flying = ask(api.inflight_messages)
    for msg in flying:
        head = f"in flight  {msg['receipt']}  {msg['topic']} {msg['age_s'] / 60:.0f} min"
        holder = owners.get(msg["receipt"])
        if holder is not None:
            if holder == job:
                found.append(f"{head}, its record: {records[job].get('host', '?')} PID {records[job].get('pid', '?')}")
            continue
        content = ask(lambda: api.message_content(msg["receipt"]))
        line, due = waiting_line(msg["topic"], content.decode(errors="replace") if content is not None else None)
        if line is None or name_of(line) != job:
            continue
        if msg["topic"] == LATER_TOPIC:
            found.append(f"{head}, deferred: back into {due} in {max(0, msg['timeout_s'] - msg['age_s']) / 60:.0f} min  {line}")
        else:
            found.append(f"{head}, NO RECORD names it" + (" (just taken?)" if msg["age_s"] < ORPHAN_GRACE else " (orphan: `in-flight --put-back` returns it)") + f"  {line}")

    if job in records:
        info = records[job]
        beat = ask(lambda: api.heartbeat(job))
        held = any(msg["receipt"] == info["receipt"] for msg in flying)
        found.append(f"record     {info['receipt']}  {info.get('host', '?')} PID {info.get('pid', '?')} since {info.get('started', '?')}, heartbeat " + (f"{(time.time() - beat) / 60:.0f} min ago" if beat else "none") + ("" if held else ", its receipt is NOT in flight"))
    status = ask(lambda: api.kv_get(f"voynich/status/{job}"))
    if isinstance(status, dict):
        text = str(status.get("text", "")).strip().splitlines()
        found.append(f"status     {status.get('host', '?')} {time.strftime('%Y-%m-%d %H:%M', time.localtime(status['time'])) if isinstance(status.get('time'), (int, float)) else '?'}  {text[0][:160] if text else ''}")
    for kind in ("memneed", "killed", "deferred"):
        flag = ask(lambda: api.kv_get(f"voynich/{kind}/{job}"))
        if flag is not None:
            found.append(f"flag       {kind} {json.dumps(flag, ensure_ascii=False)}")
    state = ask(lambda: api.checkpoint_state(job))
    if state is not None:
        found.append("checkpoint finished" if state.get("finished") else f"checkpoint not finished, progress {checkpoint_progress(state)}")

    for receipt, info in ask(api.results):
        if info.get("name") == job:
            found.append(f"result     {receipt}  {info.get('host', '?')} {info.get('time', '?')}")
    for receipt, info in ask(api.dead_letters_waiting):
        if info.get("name") == job:
            found.append(f"dlq        {receipt}  {info.get('host', '?')} {info.get('time', '?')} code {info.get('code', '?')}")
    priority = ask(api.priority)
    for kind in ("skip", "pomalu"):
        prefixes = [p for p in priority.get(kind, []) if job.startswith(p)]
        if prefixes:
            found.append(f"priority   {kind} {', '.join(prefixes)}")
    return found


def waiting_line(topic: str, content: str | None) -> tuple[str | None, str | None]:
    """(job line, topic it goes back into) of a message's content: under LATER_TOPIC the deferred job's line and topic, else the line itself and None."""
    if content is None or not content.strip():
        return None, None
    if topic != LATER_TOPIC:
        return content.strip(), None
    try:
        body = json.loads(content)
    except ValueError:
        return None, None
    return body.get("line"), body.get("topic")


def show_core_time(api: Api) -> None:
    """
    The core-ten-minutes the runners reported, per host and for the pool, with core-hours in all and since
    local midnight and the ticks since midnight (lamac_metrics: one request for every host's ticks of the day,
    one for the pool, one per host with no tick today). A pool total that differs from the sum of the hosts
    says so: an increment of the total failed after the host's own went through (the server serialises
    increments, one worker with a lock per metric, so the hosts do not race).
    """
    from pool import lamac_metrics

    since = lamac_metrics.midnight()
    hosts = lamac_metrics.read_core_time(api, known_hosts(api), since, since)
    pool = lamac_metrics.read_pool_core_time(api, since)
    print(f"core time: one core busy for {METRIC_EVERY // 60} minutes = 1, core-hours = value / {lamac_metrics.TICKS_PER_HOUR:g}")
    print(f"{'host':16} {'core-10min':>11} {'core-hours':>11} {'core-h today':>13} {'ticks today':>12}")
    for host, core in hosts.items():
        print(f"{host:16} {core.total:11.0f} {lamac_metrics.core_hours(core.total):11.1f} {lamac_metrics.core_hours(core.today):13.1f} {len(core.ticks):12}")

    hosts_sum = sum(core.total for core in hosts.values())
    if pool is None:
        print("no core time reported yet" if not hosts else "total: no data in the pool metric")
        return
    differs = f"  (hosts sum {hosts_sum:.0f})" if pool.total != hosts_sum else ""
    ticks = sum(len(core.ticks) for core in hosts.values())
    print(f"{'total':16} {pool.total:11.0f} {lamac_metrics.core_hours(pool.total):11.1f} {lamac_metrics.core_hours(pool.today):13.1f} {ticks:12}{differs}")


def describe_order(order: dict) -> str:
    argument = order.get(ARGUMENT_OF.get(order.get("command"), ""))
    return order.get("command", "?") + (f" {argument}" if argument is not None else "")


def deploy(api: Api, hosts: list[str]) -> None:
    """
    The code of this tree into the store and the order `deploy <version>` to every host; then up to DEPLOY_WAIT
    seconds for the answers of the hosts that beat, one line per host as it answers. A host that does not
    beat keeps the order for a day and installs it when its runner comes back. Bundles older than the last
    KEEP_BUNDLES go from the store (prune_bundles).
    """
    version = code_version(SCRIPTS_DIR)
    seq = api.next_seq()
    tarball, manifest = build_bundle(SCRIPTS_DIR, version, seq)
    api.put_bundle(version, tarball, manifest)
    nested = sum("/" in name for name in manifest["sha256"])
    print(f"v{seq} {version}: {len(manifest['sha256'])} files ({nested} in package folders), {len(tarball) // 1024} kB in the store", flush=True)

    alive = api.machines()
    orders = {host: api.send_command(host, "deploy", version) for host in hosts}
    waiting = {host for host in hosts if host in alive}
    for host in sorted(set(hosts) - waiting):
        print(f"{host:15} not beating: the order waits a day for its runner", flush=True)
    dropped = prune_bundles(api)
    print(f"old bundles removed from the store: {', '.join(dropped) or 'none'}", flush=True)

    deadline = time.time() + DEPLOY_WAIT
    while waiting and time.time() < deadline:
        time.sleep(5)
        acks = api.command_acks()
        for host in sorted(waiting):
            ack = acks.get(host)
            if ack and ack.get("id") == orders[host]["id"]:
                print(f"{host:15} {ack.get('text', '')}", flush=True)
                waiting.discard(host)
    for host in sorted(waiting):
        print(f"{host:15} NO ANSWER within {DEPLOY_WAIT} s (the order stays pending, see `commands`)", flush=True)


def prune_bundles(api: Api) -> list[str]:
    """
    Every bundle but the last KEEP_BUNDLES out of the store, key by key, never `current` nor one a live
    machine beats or a pending order names. Only keys and manifests are read, no tarball.

    Returns:
        The versions removed.
    """
    prefix = "voynich/code/"
    versions = {key[len(prefix):].split("/")[0] for key in api.kv_keys(prefix)} - {"current", "seq"}
    seqs = {}
    for version in versions:
        manifest = api.kv_get(f"{prefix}{version}/manifest")
        seqs[version] = manifest.get("seq") if isinstance(manifest, dict) else None
    protected = {api.kv_get(f"{prefix}current")}
    protected |= {beat.get("version") for beat in api.machines().values() if isinstance(beat, dict)}
    protected |= {order.get("version") for order in api.commands().values() if isinstance(order, dict) and order.get("command") == "deploy"}

    dropped = bundles_to_drop(seqs, protected)
    for version in dropped:
        api.kv_delete(f"{prefix}{version}")
        api.kv_delete(f"{prefix}{version}/manifest")
    return dropped


def bundles_to_drop(seqs: dict[str, int | None], protected: set, keep: int = KEEP_BUNDLES) -> list[str]:
    """
    The versions beyond the newest `keep` that nothing protects. Newest by `seq`; a bundle
    without one is older than every numbered bundle (the counter came later), and among those the UTC time
    their name starts with orders them.
    """
    newest_first = sorted(seqs, key=lambda v: (seqs[v] is not None, seqs[v] or 0, v), reverse=True)
    return [v for v in newest_first[keep:] if v not in protected]


def code_version(scripts: Path) -> str:
    """UTC time plus the git short hash, `+dirty` when scripts/ differs from that commit; the time alone outside git."""
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    revision = git_revision(scripts)
    return f"{stamp}-{revision}" if revision else stamp


def git_revision(scripts: Path) -> str | None:
    """The git short hash of HEAD, `+dirty` when scripts/ differs from that commit; None outside git."""
    try:
        commit = subprocess.run(["git", "-C", str(scripts), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(scripts), "status", "--porcelain", "--", "."], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return commit + ("+dirty" if dirty else "")


def build_bundle(scripts: Path, version: str, seq: int | None = None, subdirs: bool = True) -> tuple[bytes, dict]:
    """
    A tar.gz of the files code_files picks (top-level scripts/*.py and *.json, with `subdirs` the tree under
    scripts/box/ too) and its manifest {"version", "seq", "sha256": {path under scripts/: hash}}; every file is
    read once, so the hash is of the very bytes packed.
    """
    buffer = io.BytesIO()
    hashes = {}
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for path in code_files(scripts, subdirs):
            data = path.read_bytes()
            name = bundle_name(path, scripts)
            hashes[name] = hashlib.sha256(data).hexdigest()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            info.mtime = int(path.stat().st_mtime)
            info.mode = path.stat().st_mode & 0o777
            tar.addfile(info, io.BytesIO(data))
    return buffer.getvalue(), {"version": version, "seq": seq, "sha256": hashes}


def release_skipped(api: Api, skip: list[str]) -> tuple[int, int]:
    """
    Every message parked under SKIPPED_TOPIC whose job no longer matches the skip list goes back to its topic
    (topic_of its line: a message forced into `test` returns to its own topic); the rest stays parked.

    Returns:
        (moved back, still parked).
    """
    from lamac_queue import job_name

    released = parked = 0
    for receipt, line in api.take_all(SKIPPED_TOPIC):
        if skip and job_name(shlex.split(line)).startswith(tuple(skip)):
            api.put_back(receipt)
            parked += 1
            continue

        api.requeue_as(receipt, line, topic_of(line))
        released += 1
    return released, parked


def show_purge(api: Api, patterns: list[str], topics: list[str] | None, delete: bool) -> None:
    """
    The waiting jobs the patterns name, counted by family with a few names; with `delete` they leave the queue,
    and either way the skip list without the prefixes only they needed is printed as a command (not set).
    """
    matches = name_matcher(patterns)
    found, kept = scan_waiting(api, matches, topics)
    names = sorted(name for _, name in found)
    print(f"{len(found)} waiting jobs match" + ("" if delete else " (dry run, nothing deleted; --yes deletes)") + f", {len(kept)} other waiting jobs seen")
    by_family: dict[str, list[str]] = {}
    for topic, name in found:
        by_family.setdefault(f"{job_family(name)} (topic {topic})", []).append(name)
    for family, members in sorted(by_family.items(), key=lambda item: (-len(item[1]), item[0])):
        print(f"   {len(members):6}  {family}")
    if names:
        print("e.g. " + ", ".join(names[:: max(1, len(names) // PURGE_EXAMPLES)][:PURGE_EXAMPLES]))
    if not found:
        return

    if delete:
        deleted, returned = purge_waiting(api, matches, sorted({topic for topic, _ in found}), topics)
        print(f"deleted {len(deleted)}, put back {returned}")
        names = deleted
    skip = api.priority()["skip"]
    rest = skip_without(skip, names, kept)
    if rest == skip:
        print("skip list unchanged: no skip prefix served only the purged jobs")
        return
    print(f"skip list without the {len(skip) - len(rest)} prefixes only the purged jobs needed (not set, run it yourself):")
    print("scripts/lamac_api.py priority --skip" + ("" if not rest else " " + shlex.join(rest)))


def name_matcher(patterns: list[str]) -> Callable[[str], bool]:
    """A job name matches a pattern that is its prefix, or a `re:` pattern whose regex matches from its start."""
    prefixes = tuple(p for p in patterns if not p.startswith("re:"))
    regexes = [re.compile(p[3:]) for p in patterns if p.startswith("re:")]
    return lambda name: name.startswith(prefixes) or any(r.match(name) for r in regexes)


def scan_waiting(api: Api, matches: Callable[[str], bool], topics: list[str] | None) -> tuple[list[tuple[str, str]], list[str]]:
    """
    Every visible job message of the topics, read with peek (nothing is taken, so nothing goes invisible).
    Without `topics`: every topic of the queue, and a message counts only under `skipped` or under its own
    topic (topic_of its line), so a job forced into e.g. `test` is left alone.

    Returns:
        ([(topic, job name)] of the matching messages, [job name] of the others).
    """
    found, kept = [], []
    for topic in topics or sorted(api.stats().get("topics", {})):
        messages = api.peek(PURGE_PEEK_LIMIT, topic)
        if len(messages) >= PURGE_PEEK_LIMIT:
            print(f"topic {topic} has {PURGE_PEEK_LIMIT}+ waiting messages, one peek reads only those: the counts below are partial; --yes still deletes every match in it (purge_waiting takes the whole topic)")
        for msg in messages:
            line = (msg["content_str"] or "").strip()
            name = name_of(line)
            if matches(name) and is_purgeable(msg["topic"], line, topics):
                found.append((msg["topic"], name))
            else:
                kept.append(name)
    return found, kept


def purge_waiting(api: Api, matches: Callable[[str], bool], take: list[str], topics: list[str] | None) -> tuple[list[str], int]:
    """
    Takes the visible messages of each topic in `take` in batches of PURGE_BATCH with a pause between them, acks the matching
    ones of every batch at once, holds the others and puts them back at the end (put back earlier, they would be
    taken again). Only visible messages are taken, so a job in flight (someone else's receipt) is never
    touched; neither are the results and the DLQ, which are other queues.

    Returns:
        (names of the deleted jobs, number of messages put back).
    """
    deleted, returned = [], 0
    for topic in take:
        held = []
        while taken := api.take_batch(topic, PURGE_BATCH):
            doomed = [(receipt, name_of(line)) for receipt, line in taken if matches(name_of(line)) and is_purgeable(topic, line, topics)]
            doomed_receipts = {receipt for receipt, _ in doomed}
            held.extend(receipt for receipt, _ in taken if receipt not in doomed_receipts)
            acked = run_concurrently(api, lambda client, receipt: client.ack(receipt), [receipt for receipt, _ in doomed])
            deleted.extend(name for (_, name), ok in zip(doomed, acked) if ok)
            time.sleep(PURGE_PAUSE)
        returned += sum(run_concurrently(api, lambda client, receipt: client.put_back(receipt), held))
    return deleted, returned


def is_purgeable(topic: str, line: str, topics: list[str] | None) -> bool:
    """Topics given by hand take any message; by default only `skipped` and the job's own topic do."""
    return topics is not None or topic in (SKIPPED_TOPIC, topic_of(line))


def name_of(line: str) -> str:
    """The job name of a queue line; "" for an empty line or one shlex cannot split."""
    from lamac_queue import job_name

    try:
        return job_name(shlex.split(line)) if line else ""
    except ValueError:
        return ""


def skip_without(skip: list[str], purged: list[str], kept: list[str]) -> list[str]:
    """The skip list without the prefixes that matched a purged job and match none of the jobs still waiting."""
    return [s for s in skip if not any(n.startswith(s) for n in purged) or any(n.startswith(s) for n in kept)]


def collect_results(api: Api, folder: Path) -> dict[str, str]:
    """
    Every message of the results queue: the job's finished checkpoint copied from the store into
    `<folder>/<name>.json`, the message appended to `<folder>/../results_log.jsonl`, and only then the message
    acked. A message whose data is not here and not in the store stays in the queue.

    The queue peeked once, each message's checkpoint read on its own over the kept connection and dropped
    after it is written, the acks in one batch (one DELETE each on PARALLEL threads where the server has no
    batch ack). Until 16 Oct 2026 every ack took and put back the whole queue, so 500 messages took ten
    minutes; until 17 Oct 2026 the checkpoints came in one read of the whole store, 400 MB every hour.

    Returns:
        {job name: what happened to its message}; a name with a second message gets ` <receipt>` appended.
    """
    folder.mkdir(parents=True, exist_ok=True)
    log = folder.parent / "results_log.jsonl"
    messages = api.results()
    verdicts = {}
    collected = []
    with log.open("a") as f:
        for receipt, info in messages:
            name = info.get("name") or "?"
            key = name if name not in verdicts else f"{name} {receipt}"
            if name.startswith(TRY_PREFIX):
                verdict = save_try_output(folder.parent / "try", name, info.get("status", ""))
            else:
                verdict = copy_result_here(folder, name, None if name == "?" else api.fetch_checkpoint(name))
            if not verdict.startswith("NOT acked"):
                f.write(json.dumps({"receipt": receipt, **info, "collected": time.strftime("%Y-%m-%dT%H:%M:%S")}, ensure_ascii=False) + "\n")
                collected.append((key, receipt))
            verdicts[key] = verdict

    api.results_done([receipt for _, receipt in collected])
    for key, _ in collected:
        verdicts[key] += ", acked"
    return verdicts


def save_collect_output(lines: list[str]) -> Path:
    """
    The printout of a collect-results run into pool/collect_<MMDD>_<HHMM>.txt (appended when one of the same minute
    is there), where verify_collect.py and refetch read it.
    """
    pool_outputs.POOL.mkdir(exist_ok=True)
    path = pool_outputs.POOL / time.strftime("collect_%m%d_%H%M.txt")
    with path.open("a") as f:
        f.write("\n".join(lines) + "\n")
    return path


def refetch_results(api: Api, folder: Path, collect_output: Path, pause: float = 1.0) -> Iterator[tuple[str, str]]:
    """
    The jobs a saved `collect-results` output says were "already here, acked", their store checkpoints read one
    at a time and laid down by copy_result_here: what the store holds beyond the copy in `folder` is saved, the
    rest is left. Read only; the queue is not touched. On 23 Oct 2026 25 redone sieve shards were acked against
    their put-aside copies without being saved.
    """
    names = dict.fromkeys(m.group(1) for m in re.finditer(r"^(\S+)(?: \S+)?: already here, acked$", collect_output.read_text(), re.M))
    for i, name in enumerate(names):
        if i:
            time.sleep(pause)
        data = api.fetch_checkpoint(name)
        yield name, "nothing in the store" if data is None else copy_result_here(folder, name, data)


def save_try_output(folder: Path, name: str, output: str) -> str:
    """
    The output of a try (its result message carries it, there is no checkpoint) into `<folder>/<name>.txt`.
    A REFUSED status leaves an existing file alone: on 19 Oct 2026 orphans put back after their script's TTL
    ran out came back refused and overwrote the outputs of their first, successful run.
    """
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{name}.txt"
    if output.startswith("REFUSED on ") and path.exists():
        return f"REFUSED, kept the existing {path}"
    path.write_text(output)
    return f"output saved to {folder / name}.txt"


def copy_result_here(folder: Path, name: str, data: bytes | None) -> str:
    """
    The finished checkpoint of the job (`data`, the store's copy unzipped, None when the store has none) onto
    the local disk, unless a finished local copy in the folder with at least as many records is already here.
    A verdict starting with "NOT acked" means the data is not safely here.

    A copy put aside in zpracovano/ only stands for the data when the store has none: putting aside deletes the
    job from the store, so a checkpoint in the store under a put-aside name is a new run of that name. On 23 Oct
    2026 the put-aside copies of 25 redone sieve shards had as many records as the redo and the redo was acked
    without being saved.
    """
    if name == "?":
        return "NOT acked: the message carries no job name"

    path = folder / f"{name}.json"
    local = read_finished(path)
    if data is None:
        if local is None:
            local = read_finished(folder / "zpracovano" / path.name)
        return "already here" if local is not None else "NOT acked: no checkpoint in the store and none here"

    try:
        remote = json.loads(data)
    except ValueError:
        return "NOT acked: the store's checkpoint is not JSON"
    if not isinstance(remote, dict) or not remote.get("finished"):
        return "NOT acked: the store's checkpoint is not finished"
    if local is not None and record_count(local) >= record_count(remote):
        return "already here"

    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    return f"saved {record_count(remote)} records"


def read_finished(path: Path) -> dict | None:
    """The checkpoint at `path` when it exists, parses and says it is finished, else None."""
    if not path.exists():
        return None
    try:
        state = json.loads(path.read_text())
    except ValueError:
        return None
    return state if isinstance(state, dict) and state.get("finished") else None


def record_count(state: dict | None) -> int:
    """Records of a shard's checkpoint, finished phases of a whole job's; -1 for no checkpoint."""
    if state is None:
        return -1
    return len(state.get("records") or state.get("done") or {})


def machine_name(path: Path = CONFIG) -> str:
    """How this machine calls itself in heartbeats, in-flight records and the statuses of its jobs: `host` of the
    config, the hostname only without one (15 Oct 2026: a borrowed box called itself debian)."""
    if path.exists():
        host = tomllib.loads(path.read_text()).get("host")
        if host:
            return host
    return socket.gethostname()


@dataclass(frozen=True)
class Api:
    url: str
    basic: str
    token: str
    host: str
    link: list = field(default_factory=list, compare=False, repr=False)

    @classmethod
    def from_config_or_none(cls, path: Path = CONFIG) -> Api | None:
        """The client when this machine has credentials, else None: jobs run the same without the store.
        VOYNICH_OFFLINE=1 (the tests) means None as well."""
        if os.environ.get("VOYNICH_OFFLINE") or not path.exists():
            return None
        return cls.from_config(path)

    def clone(self) -> Api:
        """The same client with a connection of its own, for another thread."""
        return replace(self, link=[])

    @classmethod
    def from_config(cls, path: Path = CONFIG) -> Api:
        if not path.exists():
            raise FileNotFoundError(f"{path}: run scripts/pool/lamac_api_setup.py first")
        cfg = tomllib.loads(path.read_text())
        basic = ""
        if "basic_user" in cfg:
            basic = base64.b64encode(f"{cfg['basic_user']}:{cfg['basic_password']}".encode()).decode()
        return cls(cfg["url"].rstrip("/"), basic, cfg["token"], machine_name(path))

    def call(self, method: str, path: str, body: dict | list | bytes | None = None, content_type: str = "application/json", retry: bool | None = None) -> object:
        data = body if isinstance(body, bytes) or body is None else json.dumps(body, ensure_ascii=False).encode()
        text = self.request(method, path, data, content_type, retry).decode()
        return json.loads(text) if text else None

    def request(self, method: str, path: str, body: bytes | None = None, content_type: str = "application/json", retry: bool | None = None) -> bytes:
        """
        One request over a connection kept open between calls: a TLS handshake per call was most of what the
        API's server did (15 Oct 2026, 87 requests a second from the breakers). A connection the server closed
        meanwhile is opened again and the request repeated once, for the idempotent methods only (`retry`
        defaults to every method but POST; a take of a message is a GET that is not idempotent and passes
        False). An answer of 400 and up raises HTTPError as urllib did, so the callers' 404 handling stays.

        Raises:
            ConnectionError: For a broken exchange (http.client's IncompleteRead, BadStatusLine, ...): those are
                no OSError, and on 24 Oct 2026 one of them most likely ended the runners of every machine at once, each
                catching only URLError, OSError and ValueError, and systemd took their jobs with them.
        """
        headers = {"X-API-Key": self.token, "Content-Type": content_type}
        if self.basic:
            headers["Authorization"] = f"Basic {self.basic}"
        base = urllib.parse.urlsplit(self.url)
        retry = method != "POST" if retry is None else retry
        for attempt in (1, 2):
            connection = self.connection(base)
            began = time.time()
            try:
                connection.request(method, base.path + path, body=body, headers=headers)
                response = connection.getresponse()
                data = response.read()
            except (http.client.HTTPException, OSError) as error:
                self.link.clear()
                if attempt == 1 and retry:
                    continue
                if isinstance(error, OSError):
                    raise
                raise ConnectionError(f"{method} {path}: {type(error).__name__}: {error}") from error
            if TRACE:
                print(f"api {method} {path} {response.status} {len(data)} B {1000 * (time.time() - began):.0f} ms", file=sys.stderr, flush=True)
            if response.status >= 400:
                raise urllib.error.HTTPError(self.url + path, response.status, response.reason, response.headers, None)
            return data
        raise AssertionError("unreachable")

    def connection(self, base: urllib.parse.SplitResult) -> http.client.HTTPConnection:
        """The open connection of this client (one per Api instance; a thread takes its own instance)."""
        if not self.link:
            make = http.client.HTTPSConnection if base.scheme == "https" else http.client.HTTPConnection
            self.link.append(make(base.hostname, base.port, timeout=REQUEST_TIMEOUT))
        return self.link[0]

    def create_queue(self) -> object:
        existing = self.call("GET", "/queue/sqs/")
        made = []
        for name in (QUEUE, DLQ, RESULTS):
            if name not in existing:
                made.append(self.call("POST", "/queue/sqs/", {"name": name, "default_timeout": 0}))
        return made or {"existed": [QUEUE, DLQ]}

    def version(self) -> str:
        """The rfox_api version installed on the server, e.g. "0.6.19"."""
        return self.call("GET", "/version")

    def server_has(self, since: tuple[int, ...]) -> bool:
        """Whether the server's rfox_api is at least `since`, e.g. (0, 6, 22)."""
        return tuple(int(part) for part in self.version().split(".")) >= since

    def stats(self) -> dict:
        """{"visible", "in_flight", "empty", "topics": {topic: {"visible", "in_flight"}}}; a topic without messages is absent."""
        return self.call("GET", f"/queue/sqs/{QUEUE}/stats")

    def queue_counts(self) -> dict:
        """{"ceka", "bezi", "vysledky", "dlq", "topics"}: what waits, what runs, what is finished and unread, what
        died, and the job queue's {topic: {"visible", "in_flight"}}."""
        q = self.stats()
        return {"ceka": q["visible"], "bezi": q["in_flight"], "vysledky": self.call("GET", f"/queue/sqs/{RESULTS}/stats")["visible"], "dlq": self.call("GET", f"/queue/sqs/{DLQ}/stats")["visible"], "topics": q.get("topics", {})}

    def peek(self, amount: int = 50, topic: str | None = None) -> list[dict]:
        """Up to `amount` visible job messages in queue order without taking them: [{"receipt", "topic",
        "content_str"}], content_str None for a binary or oversized content."""
        return self.call("GET", f"/queue/sqs/{QUEUE}/peek" + query(amount=amount, topic=topic))

    def message_content(self, receipt: str) -> bytes | None:
        """The content of a job message in flight (the server gives it for no other state), None when the queue no longer holds it in flight."""
        try:
            return self.request("GET", f"/queue/sqs/{QUEUE}/message/{receipt}/content")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise

    def inflight_messages(self, topic: str | None = None) -> list[dict]:
        """The job messages taken and not settled, oldest first, without their content: [{"receipt", "topic",
        "age_s", "timeout_s"}]; age_s counts from the take, timeout_s 0 never times out."""
        return self.call("GET", f"/queue/sqs/{QUEUE}/in_flight" + query(topic=topic))

    def add_jobs(self, lines: list[str], topic: str | None = None) -> list[str]:
        """
        The job lines into the queue, each with the visibility timeout MESSAGE_TIMEOUT: a message whose
        in-flight record got lost comes back by itself after 48 hours, so no job may run longer than that (the
        pieces are hour-sized by design; the queue counts the timeout from the take, a heartbeat does not
        extend it).
        """
        messages = [{"content": line, "topic": (topic or topic_of(line)), "timeout": MESSAGE_TIMEOUT} for line in lines]
        return self.call("POST", f"/queue/sqs/{QUEUE}/messages", messages)["receipts"]

    def take_job(self, topic: str) -> tuple[str, str] | None:
        """(receipt, job line) of the next visible job of the topic, or None."""
        msg = self.call("GET", f"/queue/sqs/{QUEUE}/message?topic={topic}", retry=False)
        if not msg:
            return None
        return msg["receipt"], msg["content_str"].strip()

    def take_batch(self, topic: str, amount: int = 50) -> list[tuple[str, str]]:
        """(receipt, job line) of up to `amount` visible jobs of the topic, held in flight for the caller to settle."""
        msgs = self.call("GET", f"/queue/sqs/{QUEUE}/messages?amount={amount}&topic={topic}", retry=False) or []
        return [(m["receipt"], m["content_str"].strip()) for m in msgs]

    def take_all(self, topic: str) -> list[tuple[str, str]]:
        """(receipt, job line) of every visible job of the topic, all held in flight for the caller to settle."""
        taken = []
        while batch := self.take_batch(topic):
            taken.extend(batch)
        return taken

    def ack(self, receipt: str) -> bool:
        """False when the queue no longer holds the receipt (already acked or put back): nothing to do."""
        return self._settle("DELETE", f"/queue/sqs/{QUEUE}/message/{receipt}")

    def put_back(self, receipt: str) -> bool:
        return self._settle("POST", f"/queue/sqs/{QUEUE}/message/{receipt}/put_back")

    def _settle(self, method: str, path: str) -> bool:
        try:
            self.call(method, path)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return False
            raise
        return True

    def dead_letter(self, name: str, line: str, code: int, traceback: str) -> str:
        """The job into the DLQ with everything needed to read why; returns the DLQ receipt."""
        body = {"name": name, "line": line, "host": self.host, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "code": code, "traceback": traceback[-4000:]}
        return self.call("POST", f"/queue/sqs/{DLQ}/messages", [{"content": json.dumps(body, ensure_ascii=False), "topic": topic_of(line), "timeout": 0}])["receipts"][0]

    def post_result(self, name: str, line: str, status: str, limit: int = RESULT_STATUS_LIMIT) -> str:
        """A finished job into the results queue: the assistant reads these, verifies, writes up, then acks."""
        body = {"name": name, "line": line, "host": self.host, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "status": status[-limit:]}
        return self.call("POST", f"/queue/sqs/{RESULTS}/messages", [{"content": json.dumps(body, ensure_ascii=False), "topic": "", "timeout": 0}])["receipts"][0]

    def results(self) -> list[tuple[str, dict]]:
        """
        The messages of the results queue (up to PEEK_LIMIT, the rest on the next call) in one read that takes
        none of them.
        """
        msgs = self.call("GET", f"/queue/sqs/{RESULTS}/peek" + query(amount=PEEK_LIMIT))
        return [(m["receipt"], json.loads(m["content_str"])) for m in msgs]

    def result_done(self, receipt: str) -> None:
        """
        A result collected: its message leaves the results queue. The server deletes a message in any state,
        visible too (SimpleSqliteQueue.ack, read 16 Oct 2026 in 0.6.21), so nothing is taken first.
        """
        self.call("DELETE", f"/queue/sqs/{RESULTS}/message/{receipt}")

    def results_done(self, receipts: list[str]) -> None:
        """Results collected: one request where the server has the batch ack, else one DELETE each on PARALLEL threads."""
        if not receipts:
            return
        if self.server_has(BATCH_ACK_SINCE):
            try:
                self.call("POST", f"/queue/sqs/{RESULTS}/messages/ack", {"receipts": receipts})
                return
            except urllib.error.HTTPError as error:
                if error.code != 404:
                    raise
                print(f"batch ack: rfox_api {self.version()} has no /messages/ack yet, acking one by one", flush=True)
        run_concurrently(self, lambda api, receipt: api.result_done(receipt), receipts)

    def _read_all(self, queue: str, keep: bool = True) -> list[tuple[str, dict]]:
        taken = []
        while True:
            msgs = self.call("GET", f"/queue/sqs/{queue}/messages?amount=50", retry=False) or []
            if not msgs:
                break
            taken.extend(msgs)
        if keep:
            for msg in taken:
                self.call("POST", f"/queue/sqs/{queue}/message/{msg['receipt']}/put_back")
        return [(m["receipt"], json.loads(m["content_str"])) for m in taken]

    def dead_letters(self) -> list[tuple[str, dict]]:
        """Every message of the DLQ, read and put straight back, so reading changes nothing."""
        taken = []
        while True:
            msgs = self.call("GET", f"/queue/sqs/{DLQ}/messages?amount=50", retry=False) or []
            if not msgs:
                break
            taken.extend(msgs)
        for msg in taken:
            self.put_back_dlq(msg["receipt"])
        return [(m["receipt"], json.loads(m["content_str"])) for m in taken]

    def dead_letters_waiting(self) -> list[tuple[str, dict]]:
        """The visible messages of the DLQ (up to PEEK_LIMIT) in one read that takes none of them."""
        msgs = self.call("GET", f"/queue/sqs/{DLQ}/peek" + query(amount=PEEK_LIMIT))
        return [(m["receipt"], json.loads(m["content_str"])) for m in msgs if m["content_str"]]

    def put_back_dlq(self, receipt: str) -> None:
        self.call("POST", f"/queue/sqs/{DLQ}/message/{receipt}/put_back")

    def retry_dead_letter(self, receipt: str) -> str:
        """The job of a DLQ message back into the queue; the DLQ message is gone, the others go back."""
        taken = self._read_all(DLQ, keep=False)
        target = next((info for r, info in taken if r == receipt), None)
        for r, _ in taken:
            if r != receipt:
                self.put_back_dlq(r)
        if target is None:
            raise ValueError(f"receipt {receipt} is not in the DLQ")
        new = self.add_jobs([target["line"]])[0]
        self.call("DELETE", f"/queue/sqs/{DLQ}/message/{receipt}")
        return f"{target['name']} back in the queue ({new})"

    def drop_dead_letter(self, receipt: str) -> str:
        """A DLQ message deleted without retrying (a job made obsolete by a newer one); the others go back."""
        taken = self._read_all(DLQ, keep=False)
        target = next((info for r, info in taken if r == receipt), None)
        for r, _ in taken:
            if r != receipt:
                self.put_back_dlq(r)
        if target is None:
            raise ValueError(f"receipt {receipt} is not in the DLQ")
        self.call("DELETE", f"/queue/sqs/{DLQ}/message/{receipt}")
        return f"{target['name']} dropped from the DLQ; its line, to add it again: {target['line']}"

    def kv_get(self, key: str) -> object:
        try:
            return self.call("GET", f"/kv/{key}")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise

    def kv_get_bytes(self, key: str) -> bytes | None:
        try:
            return self.request("GET", f"/kv/{key}")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise

    def kv_put_bytes(self, key: str, data: bytes, content_type: str, ttl: int | None = None) -> None:
        query = f"?ttl={ttl}" if ttl else ""
        self.call("PUT", f"/kv/{key}{query}", data, content_type)

    def kv_put(self, key: str, value: object, ttl: int | None = None) -> None:
        query = f"?ttl={ttl}" if ttl else ""
        self.call("PUT", f"/kv/{key}{query}", json.dumps(value, ensure_ascii=False).encode(), "application/json")

    def kv_delete(self, key: str) -> None:
        try:
            self.call("DELETE", f"/kv/{key}")
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise

    def kv_delete_many(self, keys: list[str]) -> None:
        """The keys deleted in one atomic request (`/kv/_batch`); a key that is not there is no error."""
        if keys:
            self.call("POST", "/kv/_batch", {"operations": [{"op": "delete", "key": key} for key in keys]})

    def kv_keys(self, prefix: str) -> list[str]:
        return self.call("GET", "/kv/" + query(prefix=prefix))

    def kv_values(self, prefix: str) -> dict[str, object]:
        """
        {key: value} of every key under the prefix in one request: JSON parsed, text as str, anything else (a
        code bundle) as bytes again. Never the checkpoints: all of them in one answer were 400 MB on 17 Oct 2026
        and the API's server held 1.4 GB for it; they are read one by one (fetch_checkpoint).
        """
        if prefix.startswith(CHECKPOINT_PREFIX):
            raise ValueError(f"{prefix}: checkpoints are read one by one, not with their values under a prefix")
        values = self.call("GET", "/kv/" + query(prefix=prefix, values=1))
        return {key: bytes_of_marker(value) for key, value in values.items()}

    def kv_values_by_name(self, prefix: str) -> dict[str, object]:
        """kv_values with the prefix cut off the keys: {job or host: value}."""
        return {key[len(prefix):]: value for key, value in self.kv_values(prefix).items()}

    def inflight_record(self, job: str) -> dict | None:
        value = self.kv_get(f"voynich/inflight/{job}")
        return value if isinstance(value, dict) else None

    def mark_inflight(self, job: str, receipt: str, pid: int, started: str, line: str, topic: str, expected_mb: int | None = None) -> None:
        """The job's lease; `expected_mb` is the memory it was admitted with, so a re-executed runner knows what the job outgrew."""
        self.kv_put(f"voynich/inflight/{job}", {"receipt": receipt, "host": self.host, "pid": pid, "started": started, "line": line, "topic": topic, "expected_mb": expected_mb})
        self.beat(job)

    def priority(self) -> dict:
        """
        {"topics": [...], "pomalu": [family prefixes], "skip": [job name prefixes]}: in which order every runner
        asks the queue, which families go to the topic `pomalu` that runners take only when nothing else is
        there, and which jobs no runner takes. Set with `lamac_api.py priority`; the default when nothing is set.
        """
        value = self.kv_get("voynich/priorita")
        if not isinstance(value, dict) or "topics" not in value:
            value = {"topics": DEFAULT_TOPICS}
        return {"pomalu": [], "skip": [], **value}

    def set_priority(self, topics: list[str], pomalu: list[str], skip: list[str]) -> None:
        self.kv_put("voynich/priorita", {"topics": topics, "pomalu": pomalu, "skip": skip, "time": time.strftime("%Y-%m-%dT%H:%M:%S")})

    def requeue_as(self, receipt: str, line: str, topic: str) -> str:
        """The job line under another topic (with the MESSAGE_TIMEOUT of add_jobs); the message held under `receipt` leaves the queue."""
        new = self.call("POST", f"/queue/sqs/{QUEUE}/messages", [{"content": line, "topic": topic, "timeout": MESSAGE_TIMEOUT}])["receipts"][0]
        self.ack(receipt)
        return new

    def defer(self, line: str, topic: str, delay: int) -> str:
        """
        The job line out of sight for `delay` seconds: posted under LATER_TOPIC with that visibility timeout as
        {"line", "topic", "not_before"} and taken at once by take_due, so the queue itself returns it after the
        delay. Returns the new receipt.
        """
        body = {"line": line, "topic": topic, "not_before": time.time() + delay}
        receipt = self.call("POST", f"/queue/sqs/{QUEUE}/messages", [{"content": json.dumps(body), "topic": LATER_TOPIC, "timeout": delay}])["receipts"][0]
        self.take_due()
        return receipt

    def take_due(self) -> list[str]:
        """
        Every visible message of LATER_TOPIC taken: a due one goes back to its topic as a plain job line, one not
        yet due stays in flight until its visibility timeout returns it. Returns the lines put back.
        """
        released = []
        while (taken := self.take_job(LATER_TOPIC)) is not None:
            receipt, content = taken
            body = json.loads(content)
            if body["not_before"] > time.time():
                continue
            self.requeue_as(receipt, body["line"], body["topic"])
            released.append(body["line"])
        return released

    def machine_beat(self, slots: int, running: int, available_mb: int, all_cores: bool, state: str = "running", nice: int | None = None, metric_at: float | None = None, metric_cores: int | None = None, cores: int | None = None, version: str | None = None, release: str | None = None, mem_skipped: int | None = None) -> None:
        """Every runner, every round: the machine is alive, how many jobs it runs, how much memory it has,
        whether it takes jobs ("running") or idles on an order ("paused"), its niceness, when it last
        reported core time and how many cores that was, the code it runs (its release "v37" and version) and
        how many waiting jobs its last round put back for want of memory."""
        self.kv_put(f"voynich/machine/{self.host}", {"time": time.time(), "slots": slots, "running": running, "available_mb": available_mb, "all_cores": all_cores, "state": state, "nice": nice, "metric_at": metric_at, "metric_cores": metric_cores, "cores": cores, "version": version, "release": release, "mem_skipped": mem_skipped}, ttl=MACHINE_TTL)

    def is_paused(self) -> bool:
        """The order `pause` or `drain` stands for this machine; kept without a TTL so it survives a restart and a deploy."""
        return self.kv_get(f"voynich/paused/{self.host}") is not None

    def set_paused(self, paused: bool, by: str = "pause") -> None:
        if paused:
            self.kv_put(f"voynich/paused/{self.host}", {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "by": by})
        else:
            self.kv_delete(f"voynich/paused/{self.host}")

    def runner_setting(self, name: str) -> int | str | None:
        """The last `nice`, `slots` or `cores` ordered to this machine's runner; kept without a TTL, read at its start."""
        value = self.kv_get(f"voynich/{name}/{self.host}")
        return value.get("value") if isinstance(value, dict) else None

    def set_runner_setting(self, name: str, value: int | str) -> None:
        self.kv_put(f"voynich/{name}/{self.host}", {"value": value, "time": time.strftime("%Y-%m-%dT%H:%M:%S")})

    def put_log(self, text: str) -> None:
        self.kv_put_bytes(f"voynich/log/{self.host}", text.encode(), "text/plain; charset=utf-8", ttl=LOG_TTL)

    def runner_log(self, host: str) -> str | None:
        data = self.kv_get_bytes(f"voynich/log/{host}")
        return data.decode(errors="replace") if data is not None else None

    def put_bundle(self, version: str, tarball: bytes, manifest: dict) -> None:
        """A code bundle and its manifest into the store for CODE_TTL; `voynich/code/current` names it."""
        self.kv_put_bytes(f"voynich/code/{version}", tarball, "application/gzip", ttl=CODE_TTL)
        self.kv_put(f"voynich/code/{version}/manifest", manifest, ttl=CODE_TTL)
        self.kv_put("voynich/code/current", version)

    def put_scratch(self, script: bytes, ttl: int = TRY_TTL) -> str:
        """A try's script into the store under its sha256, which is returned."""
        sha = hashlib.sha256(script).hexdigest()
        self.kv_put_bytes(f"{TRY_SCRATCH}{sha}", script, "application/octet-stream", ttl=ttl)
        return sha

    def fetch_scratch(self, sha: str) -> bytes | None:
        return self.kv_get_bytes(f"{TRY_SCRATCH}{sha}")

    def fetch_bundle(self, version: str) -> tuple[bytes | None, dict | None]:
        return self.kv_get_bytes(f"voynich/code/{version}"), self.kv_get(f"voynich/code/{version}/manifest")

    def next_seq(self) -> int:
        """The next deploy's number; read and write are not atomic, which is enough while one hand deploys."""
        seq = int(self.kv_get("voynich/code/seq") or 0) + 1
        self.kv_put("voynich/code/seq", seq)
        return seq

    def current_release(self) -> dict | None:
        """{"version", "seq"} of the bundle the last `lamac_api.py deploy` stored (`seq` None for a bundle
        older than the counter); None before the first deploy or once its manifest expired."""
        version = self.kv_get("voynich/code/current")
        manifest = self.kv_get(f"voynich/code/{version}/manifest") if version else None
        return {"version": version, "seq": manifest.get("seq")} if isinstance(manifest, dict) else None

    def machines(self) -> dict[str, dict]:
        return self.kv_values_by_name("voynich/machine/")

    def beat(self, job: str) -> None:
        self.kv_put(f"voynich/heartbeat/{job}", time.time(), ttl=HEARTBEAT_TTL)

    def heartbeat(self, job: str) -> float | None:
        value = self.kv_get(f"voynich/heartbeat/{job}")
        return float(value) if value is not None else None

    def heartbeats(self) -> dict[str, float]:
        """{job: time of its last heartbeat} of every job whose heartbeat has not expired."""
        return {job: float(value) for job, value in self.kv_values_by_name("voynich/heartbeat/").items()}

    def inflight(self) -> dict[str, dict]:
        """Jobs some runner holds: {job: {"receipt", "host", "pid", "started", "line", "topic"}}."""
        return {job: info for job, info in self.kv_values_by_name("voynich/inflight/").items() if isinstance(info, dict) and "receipt" in info}

    def clear_inflight(self, job: str) -> None:
        self.kv_delete(f"voynich/inflight/{job}")
        self.kv_delete(f"voynich/heartbeat/{job}")

    def put_status(self, job: str, text: str) -> None:
        self.kv_put(f"voynich/status/{job}", {"host": self.host, "time": time.time(), "text": text}, ttl=STATUS_TTL)

    def statuses(self) -> dict[str, dict]:
        return self.kv_values_by_name("voynich/status/")

    def put_checkpoint(self, job: str, path: Path) -> None:
        self.put_checkpoint_bytes(job, path.read_bytes())

    def put_checkpoint_bytes(self, job: str, data: bytes) -> None:
        self.kv_put_bytes(f"voynich/checkpoint/{job}", gzip.compress(data), "application/gzip", ttl=CHECKPOINT_TTL)

    def checkpoint_state(self, job: str) -> dict | None:
        data = self.fetch_checkpoint(job)
        if data is None:
            return None
        try:
            return json.loads(data)
        except ValueError:
            return None

    def checkpoint_finished(self, job: str) -> bool:
        state = self.checkpoint_state(job)
        return bool(state and state.get("finished"))

    def held_by_me(self, job: str, started_at: str) -> tuple[str, str, str] | None:
        """
        (host, pid, started) of another live holder of the job, else None: the job itself asks this before every
        save and gives up when there is one. The in-flight record is the lease, whoever it names runs the job,
        no matter who started first: a notebook woken after a long suspend started earlier than the machine
        that took the job over after its heartbeat expired, and until 15 Oct 2026 it ran on to the end for
        nothing and overwrote the live holder's checkpoint with its older state. `started_at` is kept for the
        message; a holder without a heartbeat is not live and does not count.
        """
        info = self.kv_get(f"voynich/inflight/{job}")
        if not isinstance(info, dict) or (info.get("host") == self.host and str(info.get("pid")) == str(os.getpid())):
            return None
        if self.heartbeat(job) is None:
            return None
        return info.get("host", "?"), str(info.get("pid", "?")), str(info.get("started") or "?")

    def fetch_checkpoint(self, job: str) -> bytes | None:
        data = self.kv_get_bytes(f"voynich/checkpoint/{job}")
        return gzip.decompress(data) if data else None

    def checkpoint_jobs(self) -> list[str]:
        return [key[len(CHECKPOINT_PREFIX):] for key in self.kv_keys(CHECKPOINT_PREFIX)]

    def send_command(self, host: str, command: str, argument: str | None = None) -> dict:
        """
        One pending order for the runner of `host`; a newer order replaces an older unanswered one. `stop`
        takes the job name (stored as "job"), `deploy` the version (stored as "version"), `nice` 0..19 and
        `slots` at least 1 or `all`/`spare` (stored as "value"; the runner caps slots at its cores), the others
        nothing.
        """
        if command not in COMMANDS:
            raise ValueError(f"unknown command {command!r}; one of {', '.join(COMMANDS)}")
        if (command in ARGUMENT_OF) != bool(argument):
            raise ValueError("`stop` needs the job name, `deploy` the version, `nice` and `slots` a number; the other commands take nothing")
        order = {"id": f"{host}-{int(time.time())}", "command": command, "job": argument if command == "stop" else None, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
        if command == "deploy":
            order["version"] = argument
        if command == "nice":
            order["value"] = int(argument)
            if not NICE_RANGE[0] <= order["value"] <= NICE_RANGE[1]:
                raise ValueError(f"nice {argument}: the niceness is {NICE_RANGE[0]}..{NICE_RANGE[1]}")
        if command == "slots":
            order["value"] = argument if argument in SLOT_CAPS else int(argument)
            if order["value"] not in SLOT_CAPS and order["value"] < 1:
                raise ValueError(f"slots {argument}: at least 1, or {' or '.join(SLOT_CAPS)}")
        self.kv_put(f"voynich/command/{host}", order, ttl=COMMAND_TTL)
        return order

    def command(self) -> dict | None:
        """The order pending for this machine, if any."""
        value = self.kv_get(f"voynich/command/{self.host}")
        return value if isinstance(value, dict) and "command" in value else None

    def ack_command(self, order: dict, text: str) -> None:
        """The order is done (or refused): the answer stays a day, the order goes."""
        self.kv_put(f"voynich/command_ack/{self.host}", {**order, "text": text, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}, ttl=COMMAND_TTL)
        self.kv_delete(f"voynich/command/{self.host}")

    def commands(self) -> dict[str, dict]:
        return self.kv_values_by_name("voynich/command/")

    def command_acks(self) -> dict[str, dict]:
        return self.kv_values_by_name("voynich/command_ack/")

    def increment_metric(self, name: str, value: float = 1, tags: dict[str, str] | None = None) -> None:
        """The metric's running total for this tag set (the server reads its last value) raised by `value`."""
        body = {"timestamp": time.time(), "value": value}
        if tags:
            body["tags"] = tags
        self.call("POST", f"/metrics/{name}/increment", body)

    def metric_latest(self, name: str, tags: dict[str, str] | None = None) -> dict | None:
        """{"timestamp", "value", "tags"} of the newest point carrying the tags; None when there is none or no such metric."""
        try:
            return self.call("GET", f"/metrics/{name}/latest" + query(**tag_params(tags)))
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise

    def metric_values(self, name: str, since: float | None = None, tags: dict[str, str] | None = None, limit: int = 1000) -> list[dict]:
        """[{"timestamp", "value", "tags"}] from `since` on, oldest first, at most `limit`; [] for no such metric."""
        try:
            return self.call("GET", f"/metrics/{name}" + query(**{"from": since, "limit": limit, **tag_params(tags)}))
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return []
            raise

    def metrics(self) -> list[str]:
        return self.call("GET", "/metrics/")

    def forget_job(self, job: str) -> None:
        """Written up and put aside: nothing of it stays in the store."""
        self.forget_jobs([job])

    def forget_jobs(self, jobs: list[str]) -> None:
        """forget_job for many jobs in one request."""
        self.kv_delete_many([f"voynich/{kind}/{job}" for job in jobs for kind in ("checkpoint", "status", "inflight", "heartbeat")])


def run_concurrently(api: Api, work: Callable[[Api, str], object], items: list[str]) -> list[object]:
    """
    work(client, item) for every item on PARALLEL threads, each thread with a clone of the client: one Api keeps
    one connection and is not thread-safe. Returns the results in the order of the items.
    """
    local = threading.local()

    def run(item: str) -> object:
        if not hasattr(local, "api"):
            local.api = api.clone()
        return work(local.api, item)

    with ThreadPoolExecutor(max_workers=PARALLEL) as pool:
        return list(pool.map(run, items))


def query(**params: object) -> str:
    """`?a=1&b=x` of the parameters that are not None, "" when none is."""
    given = {key: value for key, value in params.items() if value is not None}
    return "?" + urllib.parse.urlencode(given) if given else ""


def tag_params(tags: dict[str, str] | None) -> dict[str, str]:
    """The metrics' tag filter as query parameters, `tag.<key>=<value>`."""
    return {f"tag.{key}": value for key, value in (tags or {}).items()}


def bytes_of_marker(value: object) -> object:
    """A value kv sends as {"base64", "content_type"} (anything neither JSON nor text) back as its bytes."""
    if isinstance(value, dict) and value.keys() == {"base64", "content_type"}:
        return base64.b64decode(value["base64"])
    return value


def checkpoint_progress(state: dict) -> tuple[int, int]:
    """How far a checkpoint got: (finished phases, move of the running one), or (programs, 0) for a brute-force
    shard; a finished one beats everything."""
    if state.get("finished"):
        return (10**9, 0)
    if "records" in state:
        return (len(state["records"]), 0)
    phase = state.get("phase") or {}
    return (len(state.get("done", {})), int(phase.get("move", 0)))


def topic_of(line: str) -> str:
    """`cpu` for everything but brute-force shards; those need a source file: `hruba` the programs list
    (VOYNICH_PROGRAMS), `hruba_<tag>` the file of a tagged round (VOYNICH_TABLES_<TAG>, e.g. v2), the round being
    the first part of the tag; a tag that starts with the reading (shbench_open_s2, shglyph_s2) is no round of tables."""
    if line.startswith("sito:"):
        return "sito"
    if line.startswith("try:"):
        return TRY_TOPIC
    if not line.startswith("hruba:"):
        return "cpu"
    words = line.split()
    round_ = words[words.index("--tag") + 1].split("_")[0] if "--tag" in words else ""
    return "hruba" if round_ in ("", "shbench", "shglyph") else f"hruba_{round_}"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("stats")
    sub.add_parser("create-queue")
    sub.add_parser("list-inflight")
    fl = sub.add_parser("in-flight", help="the queue's messages in flight with their age and in-flight record")
    fl.add_argument("--put-back", action="store_true", help=f"return the messages no record names and taken more than {ORPHAN_GRACE} s ago")
    pk = sub.add_parser("peek", help="the waiting messages by family, without taking them")
    pk.add_argument("--topic", default=None)
    pk.add_argument("--lines", type=int, default=3, help="first lines shown per family")
    wh = sub.add_parser("where", help="every trace of one job by its whole name: waiting (every topic, `later`), in flight (orphans too), record, flags, checkpoint state, result, DLQ; reads only")
    wh.add_argument("job", help="the whole job name, e.g. geo_readback3d_3aq_plantC1_real_00")
    sub.add_parser("dlq")
    pr = sub.add_parser("priority", help="show or set the order of topics every runner asks in, and the families that go slow")
    pr.add_argument("topics", nargs="*", help="e.g. sito cpu hruba_v2 hruba pomalu")
    pr.add_argument("--slow", nargs="*", default=None, help="family prefixes taken only when nothing else waits (topic `pomalu`), e.g. teorie_; left out = kept, given empty = cleared")
    pr.add_argument("--skip", nargs="*", default=None, help="job name prefixes no runner takes (parked under the topic `skipped`), e.g. hruba_ teorie_o2_v13; left out = kept, given empty = cleared and every parked message goes back")
    pg = sub.add_parser("purge", help="delete waiting jobs (never ones in flight, never results or the DLQ) by job name; without --yes a dry run")
    pg.add_argument("patterns", nargs="+", help="job name prefixes, or regexes as `re:<regex>` matched from the start of the name")
    pg.add_argument("--topic", nargs="+", default=None, help=f"only these topics, any message in them; default every topic, a message counting under `{SKIPPED_TOPIC}` or its own topic")
    pg.add_argument("--dry-run", action="store_true", help="only count (the default without --yes); wins over --yes")
    pg.add_argument("--yes", action="store_true", help="really delete")
    sub.add_parser("results", help="finished jobs waiting to be collected and written up")
    rf = sub.add_parser("refetch", help="run from data/: for the jobs a saved collect-results output reports `already here, acked`, the store's finished checkpoint into checkpoints/ when it holds more than the copy there; reads the store one job at a time, never touches the queue")
    rf.add_argument("collect_output", help="the saved output of collect-results, e.g. pool/collect_1027_2328.txt (a bare name is looked up in pool/ too)")
    sub.add_parser("collect-results", help="run from data/: every finished job's checkpoint from the store into checkpoints/ here, its result message logged into results_log.jsonl and acked only once the copy is on disk; the printout is saved to pool/collect_<MMDD>_<HHMM>.txt (RemoteFox 15 Oct: the jobs send their data through the API, it is collected here)")
    done = sub.add_parser("result-done", help="ack one result message by hand")
    done.add_argument("receipt")
    retry = sub.add_parser("dlq-retry")
    retry.add_argument("receipt")
    drop = sub.add_parser("dlq-drop", help="delete a DLQ message without retrying, e.g. a job a newer one replaced")
    drop.add_argument("receipt")
    c = sub.add_parser("command", help="an order for one machine's runner (or `all`): pause, resume, restart, deploy <version>, stop <job>, drain, nice <0..19>, slots <n|all|spare>")
    c.add_argument("host", help="a machine name, or `all` for every known host (HOSTS plus the store)")
    c.add_argument("order", choices=list(COMMANDS))
    c.add_argument("argument", nargs="?", default=None, help="the job of `stop`, the version of `deploy`, the number of `nice` and `slots` (or `all`/`spare` for `slots`)")
    sub.add_parser("commands", help="pending orders and the last answers of the runners")
    d = sub.add_parser("deploy", help="pack scripts/*.py into the store and order every runner to install it and re-execute")
    d.add_argument("--only", default=None, help="comma-separated machine names; default every known host (HOSTS plus the store)")
    sub.add_parser("metrics", help="core-ten-minutes and core-hours the runners reported, per host and for the pool")
    lg = sub.add_parser("logs", help="the last lines of a runner's log, from the store")
    lg.add_argument("host")
    lg.add_argument("--lines", type=int, default=200)
    a = sub.add_parser("add")
    a.add_argument("line", nargs="?", default=None)
    a.add_argument("--file", default=None, help="one job line per file line, # comments skipped")
    a.add_argument("--topic", default=None, help="force the topic (e.g. `test`: taken first when `priority test …` says so) instead of deriving it from the line")
    t = sub.add_parser("try", help="a quick test on the pool without a deploy: the script into the store, its run queued under `urgent` (options before the script)")
    t.add_argument("--hosts", default=None, help="comma-separated machines that may run it; default any but rpi5")
    t.add_argument("--ttl", type=int, default=TRY_TTL, help="seconds the script stays in the store")
    t.add_argument("--timeout", type=int, default=TRY_TIMEOUT, help="seconds the run may take, then it is killed")
    t.add_argument("--wait", default=None, metavar="NAME", help="wait for the output of the try NAME and print it")
    t.add_argument("--wait-timeout", type=int, default=TRY_WAIT)
    t.add_argument("script", nargs="?", default=None)
    t.add_argument("args", nargs=argparse.REMAINDER)
    args = p.parse_args()
    if args.command == "try" and not (args.wait or args.script):
        p.error("try needs a script or --wait <name>")
    if args.command == "add" and not (args.line or args.file):
        p.error("add needs a job line or --file")
    return args


if __name__ == "__main__":
    main()
