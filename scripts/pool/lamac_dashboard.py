"""
The breakers' operations page, one static HTML file that reloads itself every 30 s (one script counts its age, swaps the new page in and keeps every fold with an id, the finished families and each family's numbers, open or folded as left, localStorage across loads): on top the
live architecture picture (the controller, rfox_api's queue, kv and metrics, the machines with a honeycomb per core, the control
plane's last order, read in one request), the machines (slots, memory,
beat, pause) with their cores as a honeycomb, the core time and the queue over 24 hours (by topic or by family), what runs where. Then
the families: a family is what docs/distributed/rodiny/rodiny.toml says (the first pattern that matches the job name,
family_of_name: `kostra_p2v2_s8`, `hruba_cap1`, `f66r`; a name no pattern matches shows on top as an unregistered family), one table row each for those running or waiting, in the order the
runners get to them (the topics in `voynich/priorita` order, then queue order): what runs on which machine,
what waits under which topic, done / all, the last done, DLQ, the write-up in docs/distributed/rodiny. Done is counted
from checkpoint names alone (the store's list and data/checkpoints); the numbers so far are read from the
checkpoints only for an active family the registry marks with `numbers`, folded to the best one. Finished families fold below.

Cost: a checkpoint of an active family is summarised once per (path, mtime, size) into SUMMARY_CACHE (summarize);
a store copy is downloaded into lamac_view's CHECKPOINT_CACHE only when lamac_view.cache_is_due says so,
one by one (the family's checkpoints with their values in one request were what the API's server choked on). A run in which no
checkpoint changed parses none and reads the API in about 25 requests.

It always runs once and exits 0, also when the store does not answer: the page then says so.

Run from data/:
    ~/voynich_venv/bin/python3 ../scripts/lamac_dashboard.py [--out lamac_dashboard.html] [--no-record-queue]

Each run also records the queue for the chart "Queue over time" (lamac_metrics.record_queue: one snapshot a
minute at most, the time of the last one in `<out>.queue_stamp`) and the jobs left per family for its second chart
(lamac_metrics.record_queue_families: one snapshot per 10 minutes at most, `<out>.queue_family_stamp`); a switch
over the chart picks one of the two, kept in localStorage; --no-record-queue only reads. Only one machine may run
it: two would write the snapshots twice. On the vps a systemd user timer (voynich-lamac-dashboard.timer) runs it
every 30 s in its Syncthing copy of the repository, which the controller's machine (rfoxstaging) feeds.
"""

from __future__ import annotations

import os
import re
import gzip
import html
import json
import math
import time
import zlib
import base64
import tomllib
import argparse
import datetime
import textwrap
import functools
import itertools
from pathlib import Path
from pool import lamac_view
from dataclasses import field
from pool import lamac_metrics
from collections import Counter
from pool.lamac_view import Row
from dataclasses import dataclass
from collections.abc import Callable
from pool.lamac_view import StoreView

DEFAULT_OUT = lamac_view.DATA / "lamac_dashboard.html"
SUMMARY_CACHE = lamac_view.CHECKPOINT_CACHE / "dashboard_summaries.json"
RATE_WINDOW = 2 * 3600
SUMMARY_VERSION = 3
REFRESH_SECONDS = 30
STORE_DOWN = "the store does not answer: nothing to show"
WRITEUPS = "../site/d/docs/distributed/rodiny"
TOP = 5
CHART_WIDTH = 1100
CHART_HEIGHT = 200
CHART_MARGIN = {"left": 34, "right": 6, "top": 10, "bottom": 22}
PLOT_AREA = (CHART_MARGIN["left"], CHART_MARGIN["top"], CHART_WIDTH - CHART_MARGIN["left"] - CHART_MARGIN["right"], CHART_HEIGHT - CHART_MARGIN["top"] - CHART_MARGIN["bottom"])
SERIES_SLOTS = 10
QUEUE_TOPICS = ("sito", "hruba", "hruba_v2", "pomalu", "cpu", "test", "skipped")
QUEUE_VIEWS = (("topic", "by topic"), ("family", "by family"))
FAMILY_SHOWN = SERIES_SLOTS - 1
OTHER = "other"
HEX_ACROSS = 26.0
HEX_RADIUS = 15.0
HEX_HUE_START = 120
HEX_HUE_END = 55
HEX_SATURATION_LIGHTNESS = "70%,45%"
HEX_LABEL_HEIGHT = 16.0
HEX_CLUSTER_GAP = 22.0
HEX_LABEL_CHAR = 6.2
ICONS = Path(__file__).resolve().parents[2] / "images" / "lamac" / "icons"
FLOW_ICONS = ("server", "laptop", "cloud", "queue", "database", "chart", "terminal", "robot", "browser", "box", "folder", "notepad")
FLOW_WIDTH = 1100
FLOW_ICON = 40
FLOW_LINE = 14
FLOW_WRAP = 34
FLOW_MACHINES_TOP = 470
FLOW_PER_ROW = 9
FLOW_HEX_ACROSS = 12.0
FLOW_HEX_RADIUS = 7.0
FLOW_ORDER_ARGUMENT = 16


FAMILY_DOCS = Path(__file__).resolve().parents[2] / "docs" / "distributed" / "rodiny"
JOB_OPTION = re.compile(r"--job (\S+)")
SHARDS = re.compile(r"\d+of(\d+)")


HRUBA_OPTION = re.compile(r"--([a-z-]+) (?!--)(\S+)")
HRUBA_PLANT = re.compile(r"--plant\b")
UNREGISTERED = "unregistered: "
FAMILY_FIELDS = {"id", "pattern", "title", "description", "writeup", "status", "note", "numbers", "remotefox", "agent"}
FAMILY_STATUSES = ("reads", "control", "old")
REGISTRY = FAMILY_DOCS / "rodiny.toml"


@dataclass(frozen=True)
class Family:
    """One family of the registry docs/distributed/rodiny/rodiny.toml: which job names it takes, its short title and the long description shown on hover, its write-up docs/distributed/rodiny/<writeup>.md, what it is (reads, control, old), whether its checkpoints carry numbers worth summarising, and its assumptions: what RemoteFox said (remotefox) apart from what an agent added or the code forced (agent)."""

    id: str
    pattern: re.Pattern
    title: str
    status: str
    writeup: str = ""
    note: str = ""
    numbers: bool = False
    description: str = ""
    remotefox: str = ""
    agent: str = ""


@dataclass
class FamilyRow:
    """One family of jobs on the page: what runs where, what waits under which topic, what is done."""

    key: str
    running: Counter = field(default_factory=Counter)
    waiting: Counter = field(default_factory=Counter)
    first: int | None = None
    beyond: int = 0
    done: set[str] = field(default_factory=set)
    names: set[str] = field(default_factory=set)
    dlq: int = 0
    last: float | None = None

    @property
    def active(self) -> bool:
        return bool(self.running or self.waiting)


def main() -> None:
    args = parse_args()
    out = Path(args.out)
    view = lamac_view.store()
    record = args.record_queue and view is not None
    notice = record_queue(view, out.with_name(out.name + ".queue_stamp")) if record else ""
    summaries = Summaries(SUMMARY_CACHE)
    page = render_page(view, summaries, notice, out.with_name(out.name + ".family_counts.json"), out.with_name(out.name + ".queue_family_stamp") if record else None)
    summaries.save()
    write_atomically(out, page)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", default=str(DEFAULT_OUT), help="the HTML file to write (default data/lamac_dashboard.html)")
    p.add_argument("--record-queue", action=argparse.BooleanOptionalAction, default=True, help="write the queue snapshot for the chart (default on)")
    return p.parse_args()


def record_queue(view: StoreView, stamp: Path) -> str:
    """The queue's snapshot written to the metrics; the page's notice when that failed, else empty."""
    try:
        lamac_metrics.record_queue(view.api, view.counts, stamp, time.time())
    except (OSError, ValueError) as e:
        return f"queue over time not recorded: {e}"
    return ""


def record_queue_families(view: StoreView, rows: dict[str, FamilyRow], stamp: Path) -> str:
    """The jobs left per active family written to the metrics; the page's notice when that failed, else empty."""
    try:
        lamac_metrics.record_queue_families(view.api, {key: remaining(r) for key, r in rows.items() if r.active}, stamp, time.time())
    except (OSError, ValueError) as e:
        return f"queue by family not recorded: {e}"
    return ""


def render_page(view: StoreView | None, summaries: Summaries, notice: str = "", counts: Path | None = None, family_stamp: Path | None = None) -> str:
    """
    The whole page; without the store only the header with the notice. Family rates come from counts, kept between
    runs; with family_stamp the jobs left per family are also written to the metrics (record_queue_families).
    """
    generated = time.time()
    if view is None:
        body = [header_html(None, [], generated, STORE_DOWN)]
        return PAGE.format(css=CSS, page_script=PAGE_SCRIPT, body="\n".join(body))

    hosts = pool_hosts(view)
    running = running_rows(view)
    store_jobs = view.api.checkpoint_jobs()
    local = local_checkpoints()
    families, order, notes = family_rows(view, store_jobs, local)
    rates = family_rates(counts, families, generated) if counts else {}
    if family_stamp is not None:
        notice = " · ".join(n for n in (notice, record_queue_families(view, families, family_stamp)) if n)
    body = [
        header_html(view, running, generated, notice),
        unregistered_html(families),
        flow_html(view, hosts, running, order, local, generated),
        machines_html(view, hosts, running),
        core_time_html(view, hosts),
        queue_chart_html(view),
        families_html(view, families, order, notes, rates, store_jobs, summaries),
        running_html(running),
    ]
    return PAGE.format(css=CSS, page_script=PAGE_SCRIPT, body="\n".join(part for part in body if part))


def pool_hosts(view: StoreView) -> list[str]:
    """The known machines, those beating and those the store lists, in the overview's machine order; a retired machine only when it beats or runs something."""
    hosts = set(lamac_view.KNOWN_MACHINES) | set(view.machines) | set(view.api.kv_get("voynich/hosts") or []) | set(view.occupancy.by_host)
    retired = {host for host in lamac_view.RETIRED_MACHINES if not view.machines.get(host) and not view.occupancy.on(host)}
    return sorted(hosts - retired, key=lamac_view.host_order)


def running_rows(view: StoreView) -> list[Row]:
    """
    One row per running job (view.occupancy: an in-flight record with a live heartbeat), its progress from its
    status. The machines table, the honeycomb and the Running list all draw these rows. No checkpoint is read.
    """
    now = time.time()
    rows = []
    for job, host in view.occupancy.jobs.items():
        row = Row(job, host=host)
        status = view.statuses.get(job)
        if status:
            lamac_view.read_progress(row, status["text"])
            row.age = (now - float(status.get("time") or now)) / 60
        rows.append(row)
    return rows


@functools.cache
def load_registry(path: Path = REGISTRY) -> dict[str, Family]:
    """
    The registry of families, {id: Family} in the file's order (that order is the priority of the patterns).

    Raises:
        KeyError: A family lacks id, pattern, title or status.
        ValueError: An unknown field, a repeated id or an unknown status.
    """
    registry: dict[str, Family] = {}
    for entry in tomllib.loads(path.read_text(encoding="utf-8"))["family"]:
        if unknown := set(entry) - FAMILY_FIELDS:
            raise ValueError(f"{path}: family {entry.get('id')} has unknown fields {sorted(unknown)}")
        family = Family(entry["id"], re.compile(entry["pattern"]), entry["title"], entry["status"], entry.get("writeup", ""), entry.get("note", ""), entry.get("numbers", False), entry.get("description", ""), entry.get("remotefox", ""), entry.get("agent", ""))
        if family.id in registry:
            raise ValueError(f"{path}: family {family.id} is listed twice")
        if family.status not in FAMILY_STATUSES:
            raise ValueError(f"{path}: family {family.id} has status {family.status!r}, expected one of {FAMILY_STATUSES}")
        registry[family.id] = family
    return registry


@functools.cache
def family_of_name(name: str) -> str:
    """
    The id of the first family of the registry whose pattern matches the job name; no match gives
    `unregistered: <prefix>`, which the page shows on top (the prefix: the program token and a phase token after it).
    """
    for family in load_registry().values():
        if family.pattern.match(name):
            return family.id
    return UNREGISTERED + unregistered_prefix(name)


def unregistered_prefix(name: str) -> str:
    """The program token of a job name and, when the next one is a short word with a number (`p9`, `o2`), that one too; not a shard (`3of20`)."""
    tokens = name.split("_")
    if len(tokens) > 1 and re.fullmatch(r"[a-z]+\d*", tokens[1]):
        return "_".join(tokens[:2])
    return tokens[0]


def family_of_line(line: str) -> tuple[str, str | None]:
    """
    (family, job name or None) of a queue line, without lamac_queue.job_name (its import and shlex cost 1.5 s
    for 6200 lines): the name from `--job`, for a brute-force line the name its options make (as job_name does),
    else the family from the line's first token.
    """
    if named := JOB_OPTION.search(line):
        return family_of_name(named.group(1)), named.group(1)
    first = line.split(maxsplit=1)[0].removesuffix(":") if line.strip() else "?"
    if first == "hruba":
        name = hruba_job_name(line)
        return family_of_name(name), name
    return family_of_name(first), None


def hruba_job_name(line: str) -> str:
    """The job name of a `hruba:` line, as lamac_queue.job_name makes it: hruba_[plant_]<shard>of<shards>_<lang>[_<tag>]."""
    values = dict(HRUBA_OPTION.findall(line))
    tag = f"_{values['tag']}" if values.get("tag") else ""
    plant = "plant_" if HRUBA_PLANT.search(line) else ""
    return f"hruba_{plant}{values.get('shard', '0')}of{values.get('shards', '1')}_{values.get('lang', 'ofr')}{tag}"


def registered(family: str) -> Family | None:
    return load_registry().get(family)


def family_title(family: str) -> str:
    """The registry's title of the family id; for a name no pattern matches `unregistered family: <prefix>`."""
    if family.startswith(UNREGISTERED):
        return "unregistered family: " + family.removeprefix(UNREGISTERED)
    known = registered(family)
    return known.title if known else family


def family_cell(family: str) -> str:
    """The family's title cell, with the registry's description as its hover title when there is one."""
    known = registered(family)
    tooltip = f' title="{esc(known.description)}"' if known and known.description else ""
    return f'<td class="family"{tooltip}>{esc(family_title(family))}</td>'


def family_writeup(family: str) -> str:
    """The family's write-up link when the registry names a page, else empty."""
    known = registered(family)
    if not known or not known.writeup:
        return ""
    return f'<a href="{WRITEUPS}/{known.writeup}.html">write-up</a>'


def unregistered_html(rows: dict[str, FamilyRow]) -> str:
    """A warning line per unregistered family: its prefix and how many jobs wait, run, sit in the DLQ or are done; empty when the registry knows every name."""
    lines = []
    for key in sorted(k for k in rows if k.startswith(UNREGISTERED)):
        r = rows[key]
        jobs = sum(r.waiting.values()) + sum(r.running.values()) + r.dlq + len(r.done)
        lines.append(f'<p class="line warn">{esc(family_title(key))}: {jobs:,} jobs (add a pattern to docs/distributed/rodiny/rodiny.toml)</p>')
    return f"<section>{''.join(lines)}</section>" if lines else ""


def run_order(view: StoreView) -> list[str]:
    """The topics in the order the runners ask them (`voynich/priorita`), any other after them, `skipped` (never asked) last."""
    from pool.lamac_api import SKIPPED_TOPIC

    asked = [t for t in view.api.priority()["topics"] if t != SKIPPED_TOPIC]
    present = set(view.counts.get("topics", {})) | {m.get("topic") for m in view.waiting}
    return asked + sorted(present - set(asked) - {SKIPPED_TOPIC}) + [SKIPPED_TOPIC]


def family_rows(view: StoreView, store_jobs: list[str], local: dict[str, os.DirEntry] | None = None) -> tuple[dict[str, FamilyRow], list[str], list[str]]:
    """
    Every family the queue, the in-flight records, the DLQ or a checkpoint (the store's and data/checkpoints,
    names only) knows: ({family: row}, the topic order, notes). Waiting messages go in run order, so `first` is
    how many wait before the family's first one. A topic with more visible messages than the peek returned
    gives the rest to the family of its last message seen, said in a note. Done = a checkpoint whose job neither
    waits (by name, when the line names it), nor runs, nor sits in the DLQ.
    """
    from pool.lamac_api import SKIPPED_TOPIC

    rows: dict[str, FamilyRow] = {}

    def row(family: str) -> FamilyRow:
        if family not in rows:
            rows[family] = FamilyRow(family)
        return rows[family]

    order = run_order(view)
    by_topic: dict[str, list[dict]] = {}
    for message in view.waiting:
        by_topic.setdefault(message.get("topic") or "?", []).append(message)
    position, notes, queued = 0, [], set()
    for topic in order + sorted(set(by_topic) - set(order)):
        last = None
        for message in by_topic.get(topic, []):
            family, name = family_of_line(message.get("content_str") or "")
            r = row(family)
            r.waiting[topic] += 1
            if name:
                queued.add(name)
                r.names.add(name)
            if topic != SKIPPED_TOPIC and r.first is None:
                r.first = position
            position += topic != SKIPPED_TOPIC
            last = r
        unseen = view.counts.get("topics", {}).get(topic, {}).get("visible", 0) - len(by_topic.get(topic, []))
        if unseen > 0:
            r = last or row("?")
            r.waiting[topic] += unseen
            r.beyond += unseen
            if topic != SKIPPED_TOPIC:
                r.first = position if r.first is None else r.first
                position += unseen
            notes.append(f"{topic}: {unseen} waiting beyond the peek window, counted to {family_title(r.key)} (the last family seen there)")

    for job in view.inflight:
        r = row(family_of_name(job))
        r.names.add(job)
        if job in view.occupancy.jobs:
            r.running[view.occupancy.jobs[job]] += 1

    dead = dlq_names(view)
    for name in dead:
        r = row(family_of_name(name))
        r.dlq += 1
        r.names.add(name)

    local = local_checkpoints() if local is None else local
    for name in set(store_jobs) | set(local):
        r = row(family_of_name(name))
        r.names.add(name)
        if name not in queued and name not in view.inflight and name not in dead:
            r.done.add(name)
    for r in rows.values():
        r.last = last_done(r, view.statuses, local)
    return rows, order, notes


def dlq_names(view: StoreView) -> list[str]:
    """The job names of the DLQ's messages (one peek, only when the DLQ is not empty); empty when they do not read."""
    from pool.lamac_api import DLQ
    from pool.lamac_api import PEEK_LIMIT
    from pool.lamac_api import query

    if not view.counts.get("dlq"):
        return []
    try:
        messages = view.api.call("GET", f"/queue/sqs/{DLQ}/peek" + query(amount=PEEK_LIMIT)) or []
        return [str(json.loads(m.get("content_str") or "{}").get("name") or "?") for m in messages]
    except (OSError, ValueError):
        return []


def local_checkpoints() -> dict[str, os.DirEntry]:
    """{job: directory entry} of the checkpoints in data/checkpoints and its zpracovano/, listed without reading them."""
    found: dict[str, os.DirEntry] = {}
    for folder in (lamac_view.DATA / "checkpoints", lamac_view.DATA / "checkpoints" / "zpracovano"):
        try:
            entries = list(os.scandir(folder))
        except FileNotFoundError:
            continue
        for entry in entries:
            name = entry.name.removesuffix(".gz").removesuffix(".json")
            if entry.name.endswith((".json", ".json.gz")) and "_" in name and ".sync-conflict-" not in name:
                found.setdefault(name, entry)
    return found


def last_done(r: FamilyRow, statuses: dict[str, dict], local: dict[str, os.DirEntry]) -> float | None:
    """When the family's last job finished: its newest status (kept a day), else the newest local checkpoint file."""
    times = [float(statuses[n].get("time") or 0) for n in r.done if n in statuses]
    if times:
        return max(times)
    files = [local[n].stat().st_mtime for n in r.done if n in local]
    return max(files) if files else None


def planned(r: FamilyRow) -> int:
    """The family's size: its jobs in every state, or the shard counts its names promise (`…_3of625`) when more."""
    counted = len(r.done) + sum(r.running.values()) + sum(r.waiting.values()) + r.dlq
    plans = {SHARDS.sub("*", n): int(m.group(1)) for n in r.names if (m := SHARDS.search(n))}
    return max(counted, sum(plans.values()))


def header_html(view: StoreView | None, running: list[Row], generated: float, notice: str = "") -> str:
    """
    The title, the time, the pool and queue totals in one line, the warnings. Beside the time the page's age
    counts up in red from `generated` (PAGE_SCRIPT): a failed or unfinished reload keeps the old page, and the timer
    on the vps may lag too. Without JavaScript the span stays empty.
    """
    stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(generated))
    out = [f'<header><h1>Breakers: operations</h1><p class="when">generated {esc(stamp)} · reloads every {REFRESH_SECONDS} s <span class="age" data-generated="{generated:.0f}"></span></p>']
    if notice:
        out.append(f'<p class="notice">{esc(notice)}</p>')
    if view is None:
        out.append("</header>")
        return "\n".join(out)

    counts = view.counts
    occupancy = view.occupancy
    busy, slots, alive = lamac_view.pool_cores(view.machines, occupancy)
    out.append(f'<p class="summary">{busy}/{slots} slots busy on {alive} machines · waiting {counts["ceka"]} · in flight {counts["bezi"]} · results to collect {counts["vysledky"]} · DLQ {counts["dlq"]}</p>')
    if counts["dlq"]:
        out.append(f'<p class="warn">DLQ {counts["dlq"]}: crashed jobs wait for a fix (lamac_api.py dlq)</p>')
    if occupancy.orphans:
        out.append(f'<p class="warn">in flight without record: {occupancy.orphans} (not counted as running; lamac_api.py in-flight --put-back)</p>')
    quiet = occupancy.stale
    if quiet:
        out.append(f'<p class="warn">records without heartbeat: {len(quiet)} (not counted as running): {esc(", ".join(quiet[:8]))}' + (f" and {len(quiet) - 8} more" if len(quiet) > 8 else "") + "</p>")
    out.append("</header>")
    return "\n".join(out)


def flow_html(view: StoreView, hosts: list[str], running: list[Row], order: list[str], local: dict[str, os.DirEntry], generated: float) -> str:
    """The breakers' architecture (images/lamac/architektura.svg) drawn live from what the page has already read, plus the orders."""
    svg = flow_svg(view, hosts, running, order, local, time.strftime("%H:%M:%S", time.localtime(generated)), read_orders(view))
    hint = "How the jobs flow: the controller feeds the queue in rfox_api, the machines below take jobs and send results back, the controller collects and writes them up. The numbers are the page's own; hover for more."
    return f'<section><h2>How it flows</h2><p class="hint">{hint}</p><div class="scroll">{svg}</div></section>'


def read_orders(view: StoreView) -> tuple[dict, dict] | None:
    """(pending orders, last answers) per machine, both under `voynich/command` in one request; None when it fails."""
    try:
        values = view.api.kv_values("voynich/command")
    except (OSError, ValueError):
        return None

    pending = {key.removeprefix("voynich/command/"): v for key, v in values.items() if key.startswith("voynich/command/") and isinstance(v, dict)}
    answered = {key.removeprefix("voynich/command_ack/"): v for key, v in values.items() if key.startswith("voynich/command_ack/") and isinstance(v, dict)}
    return pending, answered


def flow_svg(view: StoreView, hosts: list[str], running: list[Row], order: list[str], local: dict[str, os.DirEntry], clock: str, orders: tuple[dict, dict] | None) -> str:
    """
    A fixed layout in a FLOW_WIDTH-wide viewBox: the controller on top with the page beside it, rfox_api's three
    stores under it with the storage on the right, the machines in rows of at most FLOW_PER_ROW at the bottom.
    Every number is one the page prints elsewhere or one already read: the header's totals, the machines table.
    """
    counts = view.counts
    busy, slots, alive = lamac_view.pool_cores(view.machines, view.occupancy)
    paused = sum(1 for beat in view.machines.values() if beat and beat.get("state") == "paused")
    topics = view.counts.get("topics", {})
    by_topic = " · ".join(f"{t} {topics[t].get('visible', 0):,}" for t in order if topics.get(t, {}).get("visible"))
    put_aside = sum(1 for entry in local.values() if os.path.basename(os.path.dirname(entry.path)) == "zpracovano")
    pool = lamac_view.pool_core_time()
    machines, machines_height = flow_machines(view, hosts, running)
    height = FLOW_MACHINES_TOP + machines_height

    queue_lines = ["queue voynich_lamac", f"waiting {counts['ceka']:,}", *textwrap.wrap(by_topic, FLOW_WRAP, max_lines=2, placeholder=" …")]
    queue_lines += [f"in flight {counts['bezi']} · to collect {counts['vysledky']}", f"crashed (DLQ) {counts['dlq']}"]
    kv_lines = ["kv", f"{len(hosts)} machines · {paused} paused"]
    kv_lines += ["orders" if orders is None else f"{len(orders[0])} order{'' if len(orders[0]) == 1 else 's'} pending", "code bundle · checkpoints"]
    metric_lines = ["metrics", f"busy now {busy}/{slots} slots"]
    if pool is not None and pool.ticks:
        moment, cores = last_round(pool.ticks)
        metric_lines.append(f"10 min to {time.strftime('%H:%M', time.localtime(moment))}: mean {cores:.1f} cores")
    metric_lines.append("core time · queue over time")

    nodes = [
        flow_group(10, 8, 660, 172, "controller (rfoxstaging)"),
        flow_group(860, 8, 230, 172, "vps", end=True),
        flow_group(60, 232, 800, 186, "rfox_api", end=True),
        '<use href="#fl-cloud" x="70" y="238" width="30" height="30"/>',
        flow_group(10, FLOW_MACHINES_TOP, FLOW_WIDTH - 20, machines_height - 4, f"Machines: {busy} of {slots} slots busy on {alive} machines"),
        flow_node(80, 34, "notepad", ["write-ups", "docs, pages"], "Claude checks a result's output and writes it up in the project's documents and pages."),
        flow_node(250, 34, "folder", ["data/checkpoints/", f"{len(local) - put_aside:,} collected", f"{put_aside:,} put aside"], "Finished jobs collected from the result queue (collect-results); put aside (zpracovano/) once written up."),
        flow_node(430, 34, "terminal", ["control plane", "lamac_api.py", *last_order_lines(orders)], "lamac_api.py: add (jobs into the queue) · deploy · pause · nice · slots · drain (orders to the machines through kv)"),
        flow_node(590, 34, "robot", ["Claude", "hourly check"], "Once an hour Claude goes through the queue, the results and the crashes and feeds more jobs."),
        flow_node(975, 34, "browser", ["this page", "lamac_dashboard.py", f"refreshed {clock}"], "This page: a timer on the vps regenerates it every 30 s from rfox_api, in the copy of the repository Syncthing brings from rfoxstaging."),
        flow_node(1040, 300, "box", ["storage", "bootstrap ·", "data bundle"], "storage: the bootstrap of a new machine and the data bundle (corpora) a runner downloads when it joins."),
        flow_node(230, 250, "queue", queue_lines, f"Queue voynich_lamac: waiting {counts['ceka']:,}" + (f" ({by_topic})" if by_topic else "") + f"; in flight {counts['bezi']}; results to collect {counts['vysledky']}; DLQ {counts['dlq']}"),
        flow_node(470, 250, "database", kv_lines, "kv: the code bundle, the machines, pauses, orders and their answers, checkpoints of unfinished jobs, heartbeats."),
        flow_node(700, 250, "chart", metric_lines, "metrics: the core time the runners report, and the queue over time this page records."),
    ]
    edges = [
        flow_edge([(566, 54), (456, 54)], ["controls"], (511, 47)),
        flow_edge([(226, 54), (104, 54)], ["checks, writes up"], (165, 47)),
        flow_edge([(420, 134), (420, 200), (250, 200), (250, 246)], ["add"], (335, 195)),
        flow_edge([(440, 134), (440, 200), (470, 200), (470, 246)], ["orders"], (476, 222), anchor="start"),
        flow_edge([(210, 246), (210, 122)], ["collect-results", f"to collect {counts['vysledky']}"], (204, 190), back=True, anchor="end"),
        flow_edge([(975, 122), (975, 270), (724, 270)], ["reads the API every 30 s,", "writes the queue over time"], (967, 196), both=True, anchor="end"),
        flow_edge([(1040, 388), (1040, FLOW_MACHINES_TOP - 2)], ["a machine joins"], (1034, 446), anchor="end"),
        flow_edge([(230, 424), (230, FLOW_MACHINES_TOP - 2)], ["job / done · crash", f"in flight {counts['bezi']}"], (236, 440), both=True, anchor="start"),
        flow_edge([(470, 424), (470, FLOW_MACHINES_TOP - 2)], ["order · code /", "checkpoint · beat"], (476, 440), both=True, anchor="start"),
        flow_edge([(700, FLOW_MACHINES_TOP - 2), (700, 424)], ["core time"], (706, 448), back=True, anchor="start"),
    ]
    return (
        f'<svg class="flow" viewBox="0 0 {FLOW_WIDTH} {height:.0f}" role="img" aria-label="how jobs flow between the controller, rfox_api and the machines">'
        f"{flow_defs()}{''.join(nodes)}{''.join(edges)}{machines}</svg>"
    )


def last_round(ticks: list[tuple[float, float]]) -> tuple[float, float]:
    """
    The pool's busy cores over its last 10 minutes: every runner adds its own point to the pool series, so one round
    is the points within half a period of the newest one, and their sum is the round's mean busy cores.
    """
    newest = ticks[-1][0]
    return newest, sum(cores for moment, cores in ticks if moment > newest - lamac_metrics.METRIC_EVERY / 2)


def last_order_lines(orders: tuple[dict, dict] | None) -> list[str]:
    """The newest answered order (`last pause` / `→ vps 21:03`), else the commands the control plane knows."""
    answered = orders[1] if orders else {}
    if not answered:
        return ["add · deploy · pause", "nice · slots · drain"]

    host, order = max(answered.items(), key=lambda item: str(item[1].get("time", "")))
    argument = str(next((order[key] for key in ("value", "version", "job") if order.get(key) is not None), ""))
    argument = argument if len(argument) <= FLOW_ORDER_ARGUMENT else argument[: FLOW_ORDER_ARGUMENT - 1] + "…"
    return [f"last {order.get('command', '?')} {argument}".rstrip(), f"→ {host} {str(order.get('time', ''))[11:16]}".rstrip()]


def flow_machines(view: StoreView, hosts: list[str], running: list[Row]) -> tuple[str, float]:
    """The machines in the table's order, in rows of at most FLOW_PER_ROW boxes of equal size. Returns (svg, the group's height)."""
    per_row = math.ceil(len(hosts) / max(1, math.ceil(len(hosts) / FLOW_PER_ROW)))
    width = (FLOW_WIDTH - 40) / max(1, per_row)
    boxes = [flow_machine(view, host, running_on(running, host), width - 8) for host in hosts]
    box_height = max((h for _, h, _ in boxes), default=0.0)
    out = []
    for i, (host, (body, _, state)) in enumerate(zip(hosts, boxes, strict=True)):
        row, column = divmod(i, per_row)
        out.append(
            f'<g class="machine {state}" transform="translate({20 + column * width:.1f},{FLOW_MACHINES_TOP + 26 + row * (box_height + 8):.0f})"><title>{esc(machine_title(view, host))}</title>'
            f'<rect class="box" width="{width - 8:.1f}" height="{box_height:.0f}" rx="6"/>{body}</g>'
        )
    rows = math.ceil(len(hosts) / max(1, per_row))
    return "".join(out), 26 + rows * (box_height + 8) + 6


def flow_machine(view: StoreView, host: str, jobs: list[Row], width: float) -> tuple[str, float, str]:
    """A machine's icon, name, `running r/s` and its cores as small hexagons, shrunk to the box when too wide. Returns (svg, height, state class)."""
    beat = view.machines.get(host)
    if not beat:
        state, line = "silent", "silent"
    else:
        state = "paused" if beat.get("state") == "paused" else "running"
        line = f"{state} {len(jobs)}/{int(beat.get('slots') or 0)}"

    hexes, hex_width, hex_height = place_hexagons(core_cells(host, beat, jobs), "#fl-hx", FLOW_HEX_ACROSS, FLOW_HEX_RADIUS, 0)
    scale = min(1.0, (width - 8) / hex_width) if hex_width else 1.0
    icon = "laptop" if host == "t14" else "server"
    body = (
        f'<use href="#fl-{icon}" x="{width / 2 - 16:.1f}" y="6" width="32" height="32"/>'
        f'<text class="name" x="{width / 2:.1f}" y="51">{esc(host)}</text><text class="info" x="{width / 2:.1f}" y="64">{esc(line)}</text>'
        f'<g class="cells" transform="translate({(width - hex_width * scale) / 2:.1f},72) scale({scale:.3g})">{hexes}</g>'
    )
    return body, 72 + hex_height * scale + 8, state


def machine_title(view: StoreView, host: str) -> str:
    beat = view.machines.get(host)
    count = view.occupancy.on(host)
    if not beat:
        return f"{host}: silent (no runner, or the machine is down)" + (f" · {count} running by the records" if count else "")
    cores = f" of {beat['cores']} cores" if beat.get("cores") else ""
    memory = f" · {beat['available_mb'] / 1024:.1f} GB free" if beat.get("available_mb") is not None else ""
    age = f" · beat {max(0, time.time() - beat['time']):.0f} s ago" if beat.get("time") else ""
    return f"{host}: {beat.get('state') or 'running'} · {count}/{int(beat.get('slots') or 0)} slots{cores}{memory}{age} · code {lamac_view.code_label(beat)}"


def flow_group(x: float, y: float, width: float, height: float, label: str, end: bool = False) -> str:
    label_x = x + width - 10 if end else x + 10
    return f'<rect class="area" x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="10"/><text class="area {"end" if end else "start"}" x="{label_x:g}" y="{y + 18:g}">{esc(label)}</text>'


def flow_node(x: float, y: float, icon: str, lines: list[str], tooltip: str) -> str:
    """An icon centred on x with its top at y, the lines under it (the first one bold), the tooltip over all of it."""
    texts = "".join(f'<text class="{"name" if i == 0 else "info"}" x="{x:g}" y="{y + FLOW_ICON + 12 + FLOW_LINE * i:g}">{esc(line)}</text>' for i, line in enumerate(lines))
    return f'<g class="node"><title>{esc(tooltip)}</title><use href="#fl-{icon}" x="{x - FLOW_ICON / 2:g}" y="{y:g}" width="{FLOW_ICON}" height="{FLOW_ICON}"/>{texts}</g>'


def flow_edge(points: list[tuple[float, float]], label: list[str], at: tuple[float, float], back: bool = False, both: bool = False, anchor: str = "middle") -> str:
    """A polyline arrow from the first point to the last (both ends with `both`), dashed in the hope colour when it carries results back; its label lines from `at` down."""
    arrow = "url(#fl-back)" if back else "url(#fl-arrow)"
    d = "M" + "L".join(f"{x:g} {y:g}" for x, y in points)
    start = f' marker-start="{arrow}"' if both else ""
    texts = "".join(f'<text class="edge {anchor}" x="{at[0]:g}" y="{at[1] + 13 * i:g}">{esc(line)}</text>' for i, line in enumerate(label))
    return f'<path class="edge{" back" if back else ""}" d="{d}" marker-end="{arrow}"{start}/>{texts}'


def flow_defs() -> str:
    """Each icon once as a <symbol> (the file as a data: image), the small hexagon and the two arrowheads."""
    symbols = "".join(
        f'<symbol id="fl-{name}" viewBox="0 0 1 1"><image width="1" height="1" href="data:image/svg+xml;base64,{data}"/></symbol>' for name, data in icon_data().items()
    )
    marker = '<marker id="fl-{id}" class="{id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z"/></marker>'
    return f'<defs>{symbols}<path id="fl-hx" d="{hexagon_path(FLOW_HEX_ACROSS, FLOW_HEX_RADIUS)}"/>{marker.format(id="arrow")}{marker.format(id="back")}</defs>'


@functools.cache
def icon_data() -> dict[str, str]:
    """The icons of images/lamac/icons/ as base64, read once per run."""
    return {name: base64.b64encode((ICONS / f"{name}.svg").read_bytes()).decode("ascii") for name in FLOW_ICONS}


def machines_html(view: StoreView, hosts: list[str], running: list[Row]) -> str:
    """
    The latest deploy under the heading, then one table row per machine: its code by the name (marked when it
    is not the latest), its running jobs by the records (the same rows as the honeycomb and the Running
    list) with a mark where the machine's own beat says otherwise, its slots, memory and beat, the jobs it
    finished in the last 24 hours and in all (lamac_view.done_by_host); a machine out of the pool that has
    results greyed below; the pool's total, and the cores as a honeycomb.
    """
    now = time.time()
    done = lamac_view.done_by_host(now)
    latest = lamac_view.latest_release(view.latest)
    cells = []
    for host in hosts:
        finished = done_cells(done, host)
        beat = view.machines.get(host)
        count = view.occupancy.on(host)
        if not beat:
            jobs = f" · {count} running by the records" if count else ""
            cells.append(f'<tr class="silent"><td>{esc(host)}</td><td colspan="5">silent (no runner, or the machine is down){jobs}</td>{finished}</tr>')
            continue
        paused = beat.get("state") == "paused"
        cores = f" of {beat['cores']} cores" if beat.get("cores") else ""
        nice = esc(beat["nice"]) if beat.get("nice") is not None else "–"
        cells.append(
            f'<tr><td>{esc(host)}{release_mark(beat, latest)}</td><td><span class="state {"paused" if paused else "running"}">{"paused" if paused else "running"}</span></td>'
            f'<td class="num">{count}/{esc(beat["slots"])}{esc(cores)}{reported_mark(beat, count)}</td>'
            f'<td class="num">{beat["available_mb"] / 1024:.1f} GB</td><td class="num">{nice}</td>'
            f'<td class="num">{max(0, now - beat["time"]):.0f} s ago</td>{finished}</tr>'
        )
    for host in sorted(set(done.total) - set(hosts)):
        cells.append(f'<tr class="silent"><td>{esc(host)}</td><td colspan="5">{esc(lamac_view.RETIRED_MACHINES.get(host, "not in the pool"))}</td>{done_cells(done, host)}</tr>')
    busy, slots, alive = lamac_view.pool_cores(view.machines, view.occupancy)
    runs = sum(done.total.values())
    jobs = f" · {done.jobs} distinct jobs done ({runs - done.jobs} finished on two machines too)" if runs > done.jobs else ""
    cells.append(
        f'<tr class="total"><td>total</td><td></td><td class="num">{busy}/{slots}</td><td colspan="3">{alive} machines beating{jobs}</td>'
        f'<td class="num">{sum(done.recent.values())}</td><td class="num">{runs}</td></tr>'
    )
    head = "<tr><th>machine</th><th>state</th><th>jobs/slots</th><th>free memory</th><th>nice</th><th>beat</th><th>done 24&nbsp;h</th><th>done in&nbsp;all</th></tr>"
    svg = honeycomb_svg(hosts, view.machines, running)
    newest = f'<p class="summary">latest <span title="{esc(view.latest["version"])}">{esc(latest)}</span></p>' if latest else ""
    return f'<section><h2>Machines</h2>{newest}<div class="scroll"><table class="machines">{head}{"".join(cells)}</table></div>{svg}{honeycomb_legend()}</section>'


def done_cells(done: lamac_view.DoneCounts, host: str) -> str:
    return f'<td class="num">{done.recent[host]}</td><td class="num">{done.total[host]}</td>'


def release_mark(beat: dict, latest: str | None) -> str:
    """
    ` (v37)` by the machine's name (its git revision without a release, lamac_view.code_label), its long
    version in the tooltip; in the warning colour when it is not the latest.
    """
    if not latest and not beat.get("release") and not beat.get("version"):
        return ""
    title = beat.get("version") or "the runner does not report its code (older than the version in the beat)"
    behind = lamac_view.behind_latest(beat, latest)
    title += f"; not the latest {latest}" if behind else ""
    return f'&nbsp;<span class="release{" behind" if behind else ""}" title="{esc(title)}">({esc(lamac_view.code_label(beat))})</span>'


def reported_mark(beat: dict, count: int) -> str:
    """A small mark where the machine's own count (its beat, a runner's round behind) differs from the records'."""
    if not lamac_view.reported_differs(beat, count):
        return ""
    reported = int(beat.get("running") or 0)
    return f' <span class="differs" title="the machine itself reports {reported} running (its beat lags a runner round)">≠{reported}</span>'


def running_html(running: list[Row]) -> str:
    """
    Per machine the jobs it runs: name, phase, bar, time left; one table with a heading row per machine, so the
    columns line up across the machines.
    """
    if not running:
        return '<section><h2>Running</h2><p class="line">nothing runs</p></section>'

    out = ['<section><h2>Running</h2><div class="scroll"><table class="jobs">']
    by_host: dict[str, list[Row]] = {}
    for r in running:
        by_host.setdefault(r.host, []).append(r)
    for host in sorted(by_host, key=lamac_view.host_order):
        rows = by_host[host]
        families = Counter(family_title(family_of_name(r.name)) for r in rows)
        kinds = ", ".join(f"{title} {n}" for title, n in families.most_common())
        out.append(f'<tr class="host"><th colspan="5">{esc(host)} <span class="sub">{len(rows)}: {esc(kinds)}</span></th></tr>')
        out += [job_row(r) for r in sorted(rows, key=lambda r: r.name)]
    out.append("</table></div></section>")
    return "\n".join(out)


def job_row(r: Row) -> str:
    progress = f'<td class="progress">{bar_div(r.pct)}<span class="pct">{r.pct:.0f} %</span></td>'
    left = f"left {duration(r.left)}" if r.left is not None else ""
    state = f"status {duration(r.age)} old" if r.age is not None and r.age > 10 else ""
    return f'<tr><td class="job">{esc(r.name)}</td><td>{esc(r.phase_text or "no status yet")}</td>{progress}<td class="times">{esc(left)}</td><td class="times">{esc(state)}</td></tr>'


def families_html(view: StoreView, rows: dict[str, FamilyRow], order: list[str], notes: list[str], rates: dict[str, float], store_jobs: list[str], summaries: Summaries) -> str:
    """
    The queue by topic in run order, then one table row per active family (running or waiting): the running ones first,
    then the ones next in the queue in the order the runners get to them, with the numbers of its checkpoints so far in one row
    under it (no line between the two, one background, the line under the numbers), folded to its best number by default;
    the finished families folded below.
    """
    topics = view.counts.get("topics", {})
    by_topic = " · ".join(f"{esc(t)} {topics[t].get('visible', 0)}" + (f" ({topics[t]['in_flight']} in flight)" if topics[t].get("in_flight") else "") for t in order if t in topics)
    waiting = sum(sum(r.waiting.values()) for r in rows.values())
    check = "" if waiting == view.counts["ceka"] else f' <span class="warn">(the families add up to {waiting})</span>'
    out = [f'<section><h2>Families</h2><p class="line">topics in the order the runners ask them: {by_topic or "nothing waits"} · waiting in all {view.counts["ceka"]}{check}</p>']
    out += [f'<p class="line warn">{esc(note)}</p>' for note in notes]

    active = sorted((r for r in rows.values() if r.active), key=family_rank)
    if active:
        head = "<tr><th></th><th>family</th><th>done / all</th><th>next</th><th>waiting</th><th>running now</th><th>last done</th><th>DLQ</th></tr>"
        body = []
        for r in active:
            known = registered(r.key)
            headline, numbers = "", []
            if known and known.numbers and (r.running or r.first is not None):
                headline, numbers = family_numbers(list(family_checkpoints(view, r.key, store_jobs, summaries).values()))
            body.append(family_row(r, rates.get(r.key), bool(numbers)))
            if numbers:
                lines = "".join(f"<div>{esc(line)}</div>" for line in numbers)
                body.append(f'<tr class="numbers"><td colspan="8"><details id="numbers-{esc(r.key)}"><summary>{esc(headline)}</summary>{lines}</details></td></tr>')
        out.append(f'<div class="scroll"><table class="families">{head}{"".join(body)}</table></div>')
    out.append(finished_families_html([r for r in rows.values() if not r.active]))
    out.append("</section>")
    return "\n".join(out)


def family_rank(r: FamilyRow) -> tuple:
    """
    By the label family_row shows: `running` (running, nothing waiting) first, then `next` and `after N` by the place
    of the first waiting message (`first`: topics in `voynich/priorita` order, then queue order), running or not,
    then the rest (parked, finished) by key.
    """
    if r.first is not None:
        return (1, r.first, r.key)
    if r.running:
        return (0, 0, r.key)
    return (2, 0, r.key)


def family_row(r: FamilyRow, rate: float | None, numbered: bool) -> str:
    """One active family: write-up, title, progress with the end estimated, queue place, topics, hosts, last done, DLQ; `numbered` when its numbers follow in the next row."""
    from pool.lamac_api import SKIPPED_TOPIC

    hosts = ", ".join(f"{host} {n}" for host, n in sorted(r.running.items(), key=lambda kv: lamac_view.host_order(kv[0])))
    runs = f'{sum(r.running.values())} <span class="sub">{esc(hosts)}</span>' if r.running else "–"
    topics = " · ".join(f"{n} {topic}" + (" (parked)" if topic == SKIPPED_TOPIC else "") for topic, n in r.waiting.most_common())
    waits = esc(topics) + (f' <span class="sub">({r.beyond} beyond the window)</span>' if r.beyond else "") if r.waiting else "–"
    if r.first is not None:
        nxt = "next" if r.first == 0 else f"after {r.first:,}"
    else:
        nxt = "running" if r.running else "parked"
    total = planned(r)
    end = f' <span class="sub">end ~{end_time(time.time() + remaining(r) / rate)}</span>' if rate and rate > 0 else ""
    progress = f'{bar_div(100 * len(r.done) / max(1, total))}<span class="pct">{len(r.done):,}/{total:,}</span>{end}'
    dlq = f'<span class="warn">{r.dlq}</span>' if r.dlq else ""
    opening = '<tr class="numbered">' if numbered else "<tr>"
    return (
        f'{opening}<td class="times">{family_writeup(r.key)}</td>{family_cell(r.key)}<td class="progress">{progress}</td><td class="num">{nxt}</td>'
        f'<td class="num">{waits}</td><td class="hosts">{runs}</td><td class="times">{esc(ago(r.last))}</td><td class="num">{dlq}</td></tr>'
    )


def ago(moment: float | None) -> str:
    return "–" if moment is None else duration(max(0.0, time.time() - moment) / 60) + " ago"


def family_checkpoints(view: StoreView, family: str, store_jobs: list[str], summaries: Summaries) -> dict[str, dict]:
    """
    {job: summary} of every checkpoint of the family (the jobs of its program that family_of_name puts in it), the
    local files (data/checkpoints and zpracovano/) and the store's copies (refreshed when due); of two copies the
    finished one, else the one with more records.
    """
    prefix = family.split("_", 1)[0] + "_"
    in_store = [job for job in store_jobs if job.startswith(prefix) and family_of_name(job) == family]
    refresh_store_copies(view, in_store, summaries)
    paths = [lamac_view.cache_path(job) for job in in_store]
    for folder in ("checkpoints", "checkpoints/zpracovano"):
        paths += [p for p in sorted((lamac_view.DATA / folder).glob(f"{prefix}*.json")) if ".sync-conflict-" not in p.name and family_of_name(p.name.removesuffix(".json")) == family]

    jobs: dict[str, dict] = {}
    for path in paths:
        summary = summaries.of(path)
        if summary is None:
            continue
        name = path.name.removesuffix(".gz").removesuffix(".json")
        known = jobs.get(name)
        if known is None or (summary["finished"], summary["records"]) > (known["finished"], known["records"]):
            jobs[name] = {**summary, "name": name}
    return jobs


def refresh_store_copies(view: StoreView, jobs: list[str], summaries: Summaries) -> None:
    """The store copies that lamac_view.cache_is_due calls due, one by one."""
    due = []
    for job in jobs:
        path = lamac_view.cache_path(job)
        summary = summaries.of(path)
        state = None if summary is None else {"finished": summary["finished"]}
        status_time = float((view.statuses.get(job) or {}).get("time") or 0.0)
        if lamac_view.cache_is_due(path, state, status_time):
            due.append(job)
    if not due:
        return

    lamac_view.CHECKPOINT_CACHE.mkdir(parents=True, exist_ok=True)
    for job in due:
        blob = view.api.kv_get_bytes(f"voynich/checkpoint/{job}")
        if blob is None:
            continue
        path = lamac_view.cache_path(job)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(blob)
        tmp.replace(path)


def family_rates(path: Path, rows: dict[str, FamilyRow], now: float) -> dict[str, float]:
    """
    Jobs per second each active family went down by over RATE_WINDOW, from its remaining counts kept in path
    between runs (older samples dropped); none for a family whose samples span less than half the window.
    """
    try:
        kept = json.loads(path.read_text())
    except (OSError, ValueError):
        kept = {}

    rates, history = {}, {}
    for key, r in rows.items():
        if not r.active:
            continue
        samples = [s for s in kept.get(key, []) if now - s[0] <= RATE_WINDOW]
        if samples and now - samples[0][0] >= RATE_WINDOW / 2:
            rates[key] = (samples[0][1] - remaining(r)) / (now - samples[0][0])
        history[key] = [*samples, [now, remaining(r)]]

    write_atomically(path, json.dumps(history))
    return rates


def remaining(r: FamilyRow) -> int:
    """Jobs the family still has to run: running plus waiting, parked ones left out."""
    from pool.lamac_api import SKIPPED_TOPIC

    return sum(r.running.values()) + sum(n for t, n in r.waiting.items() if t != SKIPPED_TOPIC)


def end_time(moment: float) -> str:
    """HH:MM of the moment, with the date in front when it is not today."""
    when = datetime.datetime.fromtimestamp(moment)
    return when.strftime("%H:%M" if when.date() == datetime.date.today() else "%Y-%m-%d %H:%M")


def family_numbers(summaries: list[dict]) -> tuple[str, list[str]]:
    """
    What the family found so far, a line or two: composing configurations against the nulls, the best by vs single
    (turn matters) or by gain over the null, the controls, the fingerprints.

    Returns:
        (headline, lines): the headline is the best number for the folded row, the first of best vs single, best
        gain over the null, the worst control rank, the fingerprints closer than their null, the composing configs.
    """
    lines, headlines = [], []
    texts = [s for s in summaries if "book" in s]
    if texts:
        configs, programs, book_texts = (sum(s["book"][i] for s in texts) for i in range(3))
        null_configs, null_hits, null_texts = (sum(s["nulls"][i] for s in texts) for i in range(3))
        lines.append(f"manuscript: {configs:,} composing configs in {programs:,} programs over {book_texts:,} texts · nulls: {null_configs:,} configs over {null_texts:,} texts ({null_hits:,} with any)")
        headlines.append((4, f"manuscript {configs:,} configs"))
    best: dict[str, tuple[float, float]] = {}
    for s in summaries:
        for vs_single, gain, label in s.get("top", []):
            best[label] = max((vs_single, gain), best.get(label, (-math.inf, -math.inf)))
    if best:
        top = sorted(best.items(), key=lambda kv: (-kv[1][0], -kv[1][1]))[:TOP]
        lines.append("best (vs no wheel): " + " · ".join(f"{label} {vs_single:+g} (null {gain:+g})" for label, (vs_single, gain) in top))
        headlines.append((0, f"best {top[0][1][0]:+g}"))
    by_s3: dict[str, float] = {}
    for s in summaries:
        for rank, label in s.get("top_s3", []):
            by_s3[label] = max(rank, by_s3.get(label, -math.inf))
    if by_s3:
        top = sorted(by_s3.items(), key=lambda kv: -kv[1])[:TOP]
        lines.append("best (s3, min(gain, diff)): " + " · ".join(f"{label} ({rank:+g})" for label, rank in top))
        headlines.append((0, f"best s3 {top[0][1]:+g}"))
    by_gain: dict[str, float] = {}
    for s in summaries:
        for gain, label in s.get("top_by_gain", []):
            by_gain[label] = max(gain, by_gain.get(label, -math.inf))
    if by_gain:
        top = sorted(by_gain.items(), key=lambda kv: -kv[1])[:TOP]
        lines.append("best (vs null): " + " · ".join(f"{label} ({gain:+g})" for label, gain in top))
        headlines.append((1, f"best vs null {top[0][1]:+g}"))
    controls = [c for s in summaries for c in s.get("controls", [])]
    for rule, rank, of, lead in controls:
        lines.append(f"control: planted {rule} ranks {rank} of {of}" + ("" if lead is None else f", lead {lead:+.2f} over the closest other rule"))
    if controls:
        headlines.append((2, f"controls: worst rank {max(c[1] for c in controls)}"))
    printed = [s["fingerprints"] for s in summaries if "fingerprints" in s]
    if printed:
        scored, over = sum(p[0] for p in printed), sum(p[1] for p in printed)
        closest = sorted(tuple(c) for p in printed for c in p[2])[:TOP]
        tail = "; closest: " + " · ".join(f"{label} d {distance:.2f} ({gain:+.2f})" for distance, gain, label in closest) if closest else ""
        lines.append(f"fingerprints: {over:,} of {scored:,} configs closer than their null{tail}")
        headlines.append((3, f"fingerprints {over:,} of {scored:,}"))
    return min(headlines, default=(0, ""))[1], lines


def finished_families_html(rows: list[FamilyRow]) -> str:
    """The families with nothing waiting and nothing running, folded: done, when last, write-up; newest first. Their checkpoints are not read."""
    if not rows:
        return ""
    rows = sorted(rows, key=lambda r: -(r.last or 0))
    body = "".join(f'<tr>{family_cell(r.key)}<td class="num">{len(r.done):,}</td><td class="times">{esc(ago(r.last))}</td><td class="num">{f"<span class=warn>{r.dlq}</span>" if r.dlq else ""}</td><td class="times">{family_writeup(r.key)}</td></tr>' for r in rows)
    head = "<tr><th>family</th><th>done</th><th>last done</th><th>DLQ</th><th></th></tr>"
    return f'<details id="finished-families"><summary>finished families ({len(rows)}): nothing waits or runs · <a href="{WRITEUPS}/README.html">all write-ups</a></summary><div class="scroll"><table class="families">{head}{body}</table></div></details>'


class Summaries:
    """
    The summary (summarize) of every checkpoint file read, keyed by its path and valid while its mtime and size
    stay; kept as JSON between runs under SUMMARY_VERSION (a cache of another version is dropped whole). A file
    that does not decode has the summary None. Entries no run asked for are dropped on save.
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        try:
            kept = json.loads(path.read_text())
        except (OSError, ValueError):
            kept = {}
        self.old = kept.get("files", {}) if isinstance(kept, dict) and kept.get("version") == SUMMARY_VERSION else {}
        self.used: dict[str, list] = {}
        self.parsed = 0

    def of(self, path: Path) -> dict | None:
        try:
            stat = path.stat()
        except FileNotFoundError:
            return None

        key = str(path)
        entry = self.old.get(key) or self.used.get(key)
        if not entry or entry[0] != stat.st_mtime_ns or entry[1] != stat.st_size:
            state = read_state(path)
            self.parsed += 1
            entry = [stat.st_mtime_ns, stat.st_size, None if state is None else summarize(state)]
        self.used[key] = entry
        return entry[2]

    def save(self) -> None:
        if self.used == self.old:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        write_atomically(self.path, json.dumps({"version": SUMMARY_VERSION, "files": self.used}))


def read_state(path: Path) -> dict | None:
    """A checkpoint, plain JSON or gzipped; None when it does not decode."""
    try:
        raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
        state = json.loads(raw)
    except (OSError, EOFError, ValueError):
        return None
    return state if isinstance(state, dict) else None


def summarize(state: dict) -> dict:
    """
    What the page needs of one checkpoint: finished, the number of records, and, when the records carry them,
    the composing configurations of the manuscript texts against the null texts (f66r: [configs, programs or
    texts with any, texts]) and the TOP records: those carrying vs_single (brute force: gain over reading without
    the wheel) by it, a program whose turn does not matter left out (fixed tables read as a cipher whatever the
    turn, 20 Oct 2026 `k4 opposite proj_above` topped the gain over the null and read as mush), each with its gain
    over the null; the others by gain over their null. A degenerate record or one whose null failed is left out.
    """
    records = [r for r in state.get("records") or [] if isinstance(r, dict)]
    summary: dict = {"finished": bool(state.get("finished")), "records": len(records)}
    texts = [r for r in records if "configs" in r and "label" in r]
    if texts:
        book = [r for r in texts if str(r["label"]).startswith("manuscript")]
        nulls = [r for r in texts if not str(r["label"]).startswith("manuscript")]
        summary["book"] = [sum(r["configs"] for r in book), sum(r.get("programs", 0) for r in book), len(book)]
        summary["nulls"] = [sum(r["configs"] for r in nulls), sum(1 for r in nulls if r["configs"]), len(nulls)]
    ranked = [r for r in records if is_number(r.get("gain")) and r.get("out") != "degenerate" and not r.get("null_failed")]
    s3 = [r for r in ranked if r.get("score") == "s3"]
    if s3:
        summary["top_s3"] = [[s3_rank(r), record_label(r)] for r in sorted(s3, key=lambda r: -s3_rank(r))[:TOP]]
    wheel = [r for r in ranked if is_number(r.get("vs_single")) and r.get("turn_matters") is not False and r.get("score") != "s3"]
    if wheel:
        summary["top"] = [[r["vs_single"], r["gain"], record_label(r)] for r in sorted(wheel, key=lambda r: (-r["vs_single"], -r["gain"]))[:TOP]]
    by_gain = [r for r in ranked if "vs_single" not in r]
    if by_gain:
        summary["top_by_gain"] = [[r["gain"], record_label(r)] for r in sorted(by_gain, key=lambda r: -r["gain"])[:TOP]]
    scored = [(v, r, rewrite) for r in records for rewrite, v in (r.get("variants") or {}).items() if isinstance(v, dict) and is_number(v.get("distance"))]
    if scored:
        over = sorted((v["distance"], v["gain"], str(r.get("config", "?")) + ("" if rewrite == "none" else f" / {rewrite}")) for v, r, rewrite in scored if is_number(v.get("gain")) and v["gain"] > 0)
        summary["fingerprints"] = [len(scored), len(over), [list(c) for c in over[:TOP]]]
    controls = [control_line(rule, result) for r in records for rule, result in r.items() if isinstance(result, dict) and "rank" in result]
    if controls:
        summary["controls"] = controls
    return summary


def s3_rank(record: dict) -> float:
    """The rank of a brute force s3 record, as lamac_hruba.ranking_score: its gain, with the shuffled text the smaller of the gain and the gain less the shuffled text's."""
    return min(record["gain"], record["gain_diff"]) if is_number(record.get("gain_diff")) else record["gain"]


def record_label(record: dict) -> str:
    return str(record.get("config") or record.get("program") or "?")


def control_line(rule: str, result: dict) -> list:
    """[rule, rank, of, lead] of a fingerprint control (sito_stateful --control): the lead is the distance of the closest other rule minus the planted rule's."""
    records = result.get("records") or {}
    mine = (records.get(rule) or {}).get("distance")
    others = [r["distance"] for name, r in records.items() if name != rule and isinstance(r, dict) and is_number(r.get("distance"))]
    lead = round(min(others) - mine, 3) if is_number(mine) and others else None
    return [rule, result["rank"], result.get("of"), lead]


def is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value == value


def core_time_html(view: StoreView, hosts: list[str]) -> str:
    """
    The core time the runners report (lamac_metrics): per machine its busy slots now, core-hours today and in
    all, the pool's row; under it the last 24 hours as stacked bars of mean busy cores per hour. A retired
    machine keeps its row here: the core time it gave stays counted (RemoteFox, 23 Oct 2026).
    """
    now = time.time()
    hours = lamac_metrics.chart_hours(now)
    hosts = hosts + [host for host in lamac_view.RETIRED_MACHINES if host not in hosts]
    try:
        per_host = lamac_metrics.read_core_time(view.api, hosts, lamac_metrics.midnight(now), hours[0])
    except (OSError, ValueError):
        return ""
    pool = lamac_view.pool_core_time()
    if not per_host and pool is None:
        return '<section><h2>Core time</h2><p class="line">no metrics yet</p></section>'

    head = "<tr><th>machine</th><th>busy now</th><th>core-hours today</th><th>core-hours in all</th></tr>"
    cells = [core_time_row(esc(host), busy_now(view.machines.get(host), view.occupancy.on(host)), core.today, core.total) for host, core in per_host.items()]
    busy, _, _ = lamac_view.pool_cores(view.machines, view.occupancy)
    if pool is not None:
        cells.append(core_time_row("total", str(busy), pool.today, pool.total, row_class="total"))
    table = f'<div class="scroll"><table class="machines">{head}{"".join(cells)}</table></div>'
    colours = {host: series_slot(host) for host in per_host}
    chart = cores_chart_svg({host: lamac_metrics.hourly_cores(core.ticks, hours) for host, core in per_host.items()}, hours, colours)
    legend = "".join(f'<span class="key"><span class="swatch s{colours[host]}"></span>{esc(host)}</span>' for host in per_host)
    return f'<section><h2>Core time</h2>{table}<h3>last 24 hours <span class="sub">mean busy cores per hour</span></h3><div class="scroll">{chart}</div><p class="legend">{legend}</p></section>'


def core_time_row(host: str, busy: str, today: float, total: float, row_class: str = "") -> str:
    return f'<tr class="{row_class}"><td>{host}</td><td class="num">{busy}</td><td class="num">{lamac_metrics.core_hours(today):.1f}</td><td class="num">{lamac_metrics.core_hours(total):.1f}</td></tr>'


def busy_now(beat: dict | None, count: int) -> str:
    if beat and beat.get("state") == "paused":
        return "paused"
    return str(count) if beat or count else "–"


def series_slot(host: str) -> int:
    """A machine's colour follows the machine (its place among the known ones), not its rank in the chart."""
    known = lamac_view.KNOWN_MACHINES
    return known.index(host) if host in known else SERIES_SLOTS - 1


def cores_chart_svg(series: dict[str, list[float]], hours: list[float], colours: dict[str, int]) -> str:
    """Stacked bars of the hosts' mean busy cores per hour, the running hour lighter, a hover title per hour."""
    left, top, plot_w, plot_h = PLOT_AREA
    stacks = [sum(values[i] for values in series.values()) for i in range(len(hours))]
    y, grid = y_axis(max(stacks, default=0.0), "cores")
    slot = plot_w / len(hours)
    bar = max(1.0, slot - 2)

    out = [f'<svg class="chart" viewBox="0 0 {CHART_WIDTH} {CHART_HEIGHT}" role="img" aria-label="busy cores per hour over the last 24 hours">', grid]
    base = [0.0] * len(hours)
    for host, values in series.items():
        full, running = [], []
        for i, value in enumerate(values):
            if value <= 0:
                continue
            x = left + i * slot + (slot - bar) / 2
            rect = f"M{x:.1f} {y(base[i] + value):.1f}h{bar:.1f}V{y(base[i]):.1f}h{-bar:.1f}Z"
            (running if i == len(hours) - 1 else full).append(rect)
            base[i] += value
        paths = "".join(f'<path class="{kind}" d="{"".join(d)}"/>' for kind, d in (("full", full), ("running", running)) if d)
        out.append(f'<g class="host s{colours[host]}" data-host="{esc(host)}">{paths}</g>')

    for i, start in enumerate(hours):
        hour = datetime.datetime.fromtimestamp(start)
        if hour.hour % 3 == 0:
            out.append(f'<text class="tick" x="{left + i * slot + slot / 2:.1f}" y="{CHART_HEIGHT - 6}" text-anchor="middle">{hour:%H}</text>')
        parts = " · ".join(f"{host} {values[i]:.1f}" for host, values in series.items() if values[i] > 0)
        title = f"{hour:%H}:00–{hour.hour + 1:02d}:00: " + (f"{parts} · total {stacks[i]:.1f} cores" if parts else "nothing")
        out.append(f'<rect class="hit" x="{left + i * slot:.1f}" y="{top}" width="{slot:.1f}" height="{plot_h}"><title>{esc(title)}</title></rect>')
    out.append(f'<line class="axis" x1="{left}" x2="{left + plot_w}" y1="{top + plot_h}" y2="{top + plot_h}"/></svg>')
    return "".join(out)


def queue_chart_html(view: StoreView) -> str:
    """
    The queue in the last 24 hours, two charts behind a switch (PAGE_SCRIPT shows one, keeps the choice in
    localStorage, by topic without one): waiting per topic with the in-flight line (lamac_metrics.read_queue), jobs
    left per family (family_chart_html). One request each; the section vanishes when the topics do not read.
    """
    starts = lamac_metrics.queue_bucket_starts(time.time())
    try:
        points = lamac_metrics.read_queue(view.api, starts[0])
    except (OSError, ValueError):
        return ""

    if points:
        waiting, in_flight = lamac_metrics.queue_buckets(points, starts)
        order = sorted(waiting, key=topic_order)
        colours = {topic: min(topic_order(topic), SERIES_SLOTS - 1) for topic in order}
        chart = queue_chart_svg({topic: waiting[topic] for topic in order}, in_flight, starts, colours)
        keys = [f'<span class="key"><span class="swatch s{colours[topic]}"></span>{esc(topic)}</span>' for topic in order]
        keys.append('<span class="key"><span class="swatch line"></span>in flight</span>')
        by_topic = f'<h3>last 24 hours <span class="sub">mean waiting jobs per 10 minutes by topic, the line = in flight</span></h3><div class="scroll">{chart}</div><p class="legend">{"".join(keys)}</p>'
    else:
        by_topic = '<p class="line">nothing recorded yet</p>'

    switch = "".join(f'<button type="button" data-queue-view="{view_id}">{label}</button>' for view_id, label in QUEUE_VIEWS)
    return (
        f'<section><h2>Queue over time</h2><p class="switch" role="group" aria-label="queue chart">{switch}</p>'
        f'<div class="queue-view" data-view="topic">{by_topic}</div><div class="queue-view" data-view="family">{family_chart_html(view, starts)}</div></section>'
    )


def family_chart_html(view: StoreView, starts: list[float]) -> str:
    """
    The jobs left per family (lamac_metrics.read_queue_families) as stacked bars per 10 minutes, the FAMILY_SHOWN
    largest over the window by their titles, the rest as one layer `other`; a sentence while the history is shorter
    than the window or empty (it begins with the deploy that started recording it).
    """
    try:
        points = lamac_metrics.read_queue_families(view.api, starts[0])
    except (OSError, ValueError) as e:
        return f'<p class="line warn">by family: the metrics did not answer ({esc(e)})</p>'
    left, recorded = lamac_metrics.family_buckets(points, starts)
    if not any(recorded):
        return '<p class="line">nothing recorded by family yet: the history begins with the deploy of this chart, one snapshot per 10 minutes</p>'

    ranked = sorted(left, key=lambda family: (-sum(left[family]), family))
    shown, rest = ranked[:FAMILY_SHOWN], ranked[FAMILY_SHOWN:]
    series = {family: left[family] for family in shown}
    colours = family_slots(shown)
    titles = {family: family_title(family) for family in shown}
    if rest:
        series[OTHER] = [sum(left[family][i] for family in rest) for i in range(len(starts))]
        colours[OTHER] = SERIES_SLOTS - 1
        titles[OTHER] = f"other ({len(rest)} families)"

    notes = []
    if len(points) >= lamac_metrics.FAMILY_LIMIT:
        notes.append(f'<p class="line warn">the read hit its limit of {lamac_metrics.FAMILY_LIMIT:,} points: the newest snapshots are missing</p>')
    first = recorded.index(True)
    if first > 0:
        notes.append(f'<p class="line">recorded by family since {datetime.datetime.fromtimestamp(starts[first]):%H:%M}, earlier not</p>')
    chart = family_chart_svg(series, recorded, starts, colours, titles)
    keys = "".join(f'<span class="key"><span class="swatch s{colours[family]}"></span>{esc(titles[family])}</span>' for family in series)
    return f'<h3>last 24 hours <span class="sub">jobs left per family (running + waiting, parked not counted), one snapshot per 10 minutes</span></h3>{"".join(notes)}<div class="scroll">{chart}</div><p class="legend">{keys}</p>'


def family_slots(families: list[str]) -> dict[str, int]:
    """
    Each family's colour from its name (crc32), so it keeps it between runs and as others come and go; two shown
    together never share one: in name order a taken slot passes to the next free one. The last slot stays for `other`.
    """
    if len(families) > FAMILY_SHOWN:
        raise ValueError(f"{len(families)} families for {FAMILY_SHOWN} colours")
    slots: dict[str, int] = {}
    for family in sorted(families):
        slot = zlib.crc32(family.encode()) % FAMILY_SHOWN
        while slot in slots.values():
            slot = (slot + 1) % FAMILY_SHOWN
        slots[family] = slot
    return slots


def topic_order(topic: str) -> int:
    """A topic's place in the stack and its colour: the known ones in QUEUE_TOPICS's order, any other after them."""
    return QUEUE_TOPICS.index(topic) if topic in QUEUE_TOPICS else len(QUEUE_TOPICS)


def queue_chart_svg(waiting: dict[str, list[float]], in_flight: list[float | None], starts: list[float], colours: dict[str, int]) -> str:
    """Stacked bars of the waiting messages per topic, the in-flight line over them, a hover title per bucket."""
    left, top, plot_w, plot_h = PLOT_AREA
    stacks = [sum(values[i] for values in waiting.values()) for i in range(len(starts))]
    y, grid = y_axis(max([*stacks, *(v for v in in_flight if v is not None)], default=0.0), "jobs")
    slot = plot_w / len(starts)

    out = [f'<svg class="chart" viewBox="0 0 {CHART_WIDTH} {CHART_HEIGHT}" role="img" aria-label="waiting jobs per 10 minutes over the last 24 hours">', grid]
    out += stacked_bars(waiting, y, slot, "topic", colours)

    line, pen = [], "M"
    for i, value in enumerate(in_flight):
        if value is None:
            pen = "M"
            continue
        line.append(f"{pen}{left + i * slot + slot / 2:.1f} {y(value):.1f}")
        pen = "L"
    out.append(f'<path class="inflight" d="{"".join(line)}"/>')

    titles = []
    for i, start in enumerate(starts):
        moment = datetime.datetime.fromtimestamp(start)
        if in_flight[i] is None:
            titles.append(f"{moment:%H:%M}: nothing recorded")
            continue
        parts = " · ".join(f"{topic} {values[i]:.0f}" for topic, values in waiting.items() if values[i] > 0)
        titles.append(f"{moment:%H:%M}: waiting {stacks[i]:.0f}" + (f" ({parts})" if parts else "") + f" · in flight {in_flight[i]:.0f}")
    out += bucket_ticks_and_titles(starts, slot, titles)
    return "".join(out)


def family_chart_svg(series: dict[str, list[float]], recorded: list[bool], starts: list[float], colours: dict[str, int], titles: dict[str, str]) -> str:
    """Stacked bars of the jobs left per family, a hover title per bucket with the families by their titles."""
    stacks = [sum(values[i] for values in series.values()) for i in range(len(starts))]
    y, grid = y_axis(max(stacks, default=0.0), "jobs")
    slot = PLOT_AREA[2] / len(starts)

    out = [f'<svg class="chart" viewBox="0 0 {CHART_WIDTH} {CHART_HEIGHT}" role="img" aria-label="jobs left per family per 10 minutes over the last 24 hours">', grid]
    out += stacked_bars(series, y, slot, "family", colours)
    hover = []
    for i, start in enumerate(starts):
        moment = datetime.datetime.fromtimestamp(start)
        if not recorded[i]:
            hover.append(f"{moment:%H:%M}: nothing recorded")
            continue
        parts = " · ".join(f"{titles[family]} {values[i]:,.0f}" for family, values in series.items() if values[i] > 0)
        hover.append(f"{moment:%H:%M}: left {stacks[i]:,.0f}" + (f" ({parts})" if parts else ""))
    out += bucket_ticks_and_titles(starts, slot, hover)
    return "".join(out)


def stacked_bars(series: dict[str, list[float]], y: Callable[[float], float], slot: float, kind: str, colours: dict[str, int]) -> list[str]:
    """One <g> per series (class and data attribute `kind`) of its bars, each over the series before it."""
    left = PLOT_AREA[0]
    bar = max(1.0, slot - 1)
    base = [0.0] * len(next(iter(series.values()), []))
    out = []
    for name, values in series.items():
        rects = []
        for i, value in enumerate(values):
            if value <= 0:
                continue
            x = left + i * slot + (slot - bar) / 2
            rects.append(f"M{x:.1f} {y(base[i] + value):.1f}h{bar:.1f}V{y(base[i]):.1f}h{-bar:.1f}Z")
            base[i] += value
        out.append(f'<g class="{kind} s{colours[name]}" data-{kind}="{esc(name)}"><path d="{"".join(rects)}"/></g>')
    return out


def bucket_ticks_and_titles(starts: list[float], slot: float, titles: list[str]) -> list[str]:
    """The hour labels every 3 hours, a hover area per bucket with its title, the axis; closes the <svg>."""
    left, top, plot_w, plot_h = PLOT_AREA
    out = []
    for i, start in enumerate(starts):
        moment = datetime.datetime.fromtimestamp(start)
        if moment.minute == 0 and moment.hour % 3 == 0:
            out.append(f'<text class="tick" x="{left + i * slot + slot / 2:.1f}" y="{CHART_HEIGHT - 6}" text-anchor="middle">{moment:%H}</text>')
        out.append(f'<rect class="hit" x="{left + i * slot:.1f}" y="{top}" width="{slot:.1f}" height="{plot_h}"><title>{esc(titles[i])}</title></rect>')
    out.append(f'<line class="axis" x1="{left}" x2="{left + plot_w}" y1="{top + plot_h}" y2="{top + plot_h}"/></svg>')
    return out


def y_axis(peak: float, unit: str) -> tuple[Callable[[float], float], str]:
    """The value -> y mapping of the plot area and its grid: round steps (axis_step) labelled, the unit on top."""
    left, top, plot_w, plot_h = PLOT_AREA
    step, y_max = axis_step(peak)

    def y(value: float) -> float:
        return top + plot_h - plot_h * value / y_max

    out = []
    for k in range(int(round(y_max / step)) + 1):
        value = k * step
        out.append(f'<line class="grid" x1="{left}" x2="{left + plot_w}" y1="{y(value):.1f}" y2="{y(value):.1f}"/>')
        label = f"{value / 1000:g}k" if step >= 1000 and value else f"{value:.{0 if step >= 1 else 1}f}"
        out.append(f'<text class="tick" x="{left - 5}" y="{y(value) + 4:.1f}" text-anchor="end">{label}</text>')
    out.append(f'<text class="tick" x="{left - 5}" y="{top - 1}" text-anchor="end">{unit}</text>')
    return y, "".join(out)


def axis_step(peak: float) -> tuple[float, float]:
    """A round grid step (1, 2, 5 × 10^n, at least 1) and the axis top, at most five steps over the peak."""
    for magnitude in itertools.count():
        for base in (1, 2, 5):
            step = float(base * 10**magnitude)
            if peak <= 5 * step:
                return step, max(step, step * math.ceil(peak / step))
    raise AssertionError("unreachable")


def honeycomb_svg(hosts: list[str], machines: dict[str, dict], running: list[Row]) -> str:
    """
    One labelled cluster per machine, left to right and wrapping at the chart width; the hexagon is one <path>
    in <defs> and every core a <use> of it with its own fill or class and a hover title.
    """
    clusters = [hex_cluster(host, machines.get(host), running_on(running, host)) for host in hosts]

    x = y = row_height = 0.0
    out = []
    for width, height, body in clusters:
        if x > 0 and x + width > CHART_WIDTH:
            x, y, row_height = 0.0, y + row_height + HEX_CLUSTER_GAP, 0.0
        out.append(f'<g transform="translate({x:.0f},{y:.0f})">{body}</g>')
        row_height = max(row_height, height)
        x += width + HEX_CLUSTER_GAP

    return (
        f'<svg class="honeycomb" viewBox="-2 -2 {CHART_WIDTH + 4} {y + row_height + 4:.0f}" role="img" aria-label="the machines\' cores, coloured by how far their job is">'
        f'<defs><path id="hx" d="{hexagon_path(HEX_ACROSS, HEX_RADIUS)}"/></defs>{"".join(out)}</svg>'
    )


def hexagon_path(across: float, radius: float) -> str:
    """A pointy-top hexagon centred on 0,0."""
    half = across / 2
    return f"M0 {-radius:g}L{half:g} {-radius / 2:g}V{radius / 2:g}L0 {radius:g}L{-half:g} {radius / 2:g}V{-radius / 2:g}Z"


def running_on(running: list[Row], host: str) -> list[Row]:
    """A machine's running jobs by name, the order its hexagons take."""
    return sorted((r for r in running if r.host == host), key=lambda r: r.name)


def hex_cluster(host: str, beat: dict | None, jobs: list[Row]) -> tuple[float, float, str]:
    """A machine's label over its hexagons. Returns (width, height, svg body)."""
    if not beat:
        label = host
    else:
        paused = " paused" if beat.get("state") == "paused" else ""
        label = f"{host} {len(jobs)}/{int(beat.get('slots') or 0)}{paused}"

    hexes, width, height = place_hexagons(core_cells(host, beat, jobs), "#hx", HEX_ACROSS, HEX_RADIUS, HEX_LABEL_HEIGHT)
    body = f'<text x="0" y="{HEX_LABEL_HEIGHT - 5:g}">{esc(label)}</text>{hexes}'
    return max(width, len(label) * HEX_LABEL_CHAR), height, body


def core_cells(host: str, beat: dict | None, jobs: list[Row]) -> list[tuple[str, str, str]]:
    """
    (classes, fill, title) per core: its running jobs by name (the rows of the Running list), then the free
    slots, last the cores left out of the pool (beat's `cores` over its `slots`). The beat's own count of running
    jobs is not drawn. A paused machine's slots are dashed; a machine without a beat is one dotted cell, or its
    jobs when the records name some.
    """
    if not beat:
        return [("", progress_fill(r.pct), job_hex_title(host, r)) for r in jobs] or [("silent", "", f"{host}: silent")]

    paused = " paused" if beat.get("state") == "paused" else ""
    slots = int(beat.get("slots") or 0)
    cores = int(beat.get("cores") or slots)
    cells = [(paused.strip(), progress_fill(r.pct), job_hex_title(host, r)) for r in jobs]
    cells += [(f"idle{paused}", "", f"{host}: free slot")] * max(0, slots - len(cells))
    cells += [("unused", "", f"{host}: core left out of the pool")] * max(0, cores - slots)
    return cells


def place_hexagons(cells: list[tuple[str, str, str]], href: str, across: float, radius: float, top: float) -> tuple[str, float, float]:
    """The cells as <use>s of the hexagon `href`, packed in offset rows from `top` down. Returns (svg, width, height from 0)."""
    columns = max(1, math.ceil(math.sqrt(len(cells))))
    rows = math.ceil(len(cells) / columns)
    out = []
    for i, (classes, fill, title) in enumerate(cells):
        row, column = divmod(i, columns)
        cx = across / 2 + column * across + (across / 2 if row % 2 else 0)
        cy = top + radius + row * 1.5 * radius
        attributes = (f' class="{classes}"' if classes else "") + (f' fill="{fill}"' if fill else "")
        out.append(f'<use href="{href}" x="{cx:g}" y="{cy:g}"{attributes}><title>{esc(title)}</title></use>')

    width = columns * across + (across / 2 if rows > 1 else 0)
    height = top + 2 * radius + max(0, rows - 1) * 1.5 * radius
    return "".join(out), width, height


def progress_fill(pct: float) -> str:
    """Green at 0 %, yellow at 100 %: the hue walks from HEX_HUE_START to HEX_HUE_END at one saturation and lightness."""
    share = max(0.0, min(100.0, pct)) / 100
    return f"hsl({HEX_HUE_START + (HEX_HUE_END - HEX_HUE_START) * share:.0f},{HEX_SATURATION_LIGHTNESS})"


def job_hex_title(host: str, r: Row) -> str:
    left = f" · left {duration(r.left)}" if r.left is not None else ""
    return f"{host} · {r.name} · {r.pct:.0f} %{left}"


def honeycomb_legend() -> str:
    return (
        '<p class="legend"><span class="key"><span class="gradient"><span>0 %</span><span>100 %</span></span>done</span>'
        f'<span class="key">{hex_key("idle")}free</span><span class="key">{hex_key("idle paused")}paused</span><span class="key">{hex_key("unused")}out of the pool</span></p>'
    )


def hex_key(classes: str) -> str:
    return f'<svg class="hexkey" viewBox="-16 -17 32 34" width="12" height="13"><use href="#hx" class="{classes}"/></svg>'


def bar_div(pct: float) -> str:
    width = max(0.0, min(100.0, pct))
    return f'<span class="bar" title="{width:.0f} %"><span style="width:{width:.1f}%"></span></span>'


def duration(minutes: float | None) -> str:
    """`41 min`, `2 h 05 min`, `3 d 2 h`."""
    if minutes is None:
        return "?"
    if minutes < 60:
        return f"{minutes:.0f} min"
    hours, rest = divmod(minutes, 60)
    if hours < 24:
        return f"{hours:.0f} h {rest:02.0f} min"
    days, hours = divmod(hours, 24)
    return f"{days:.0f} d {hours:.0f} h"


def esc(value: object) -> str:
    return html.escape(str(value))


def write_atomically(path: Path, text: str) -> None:
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


PAGE_SCRIPT = (
    "const generated = (doc) => doc.querySelector(\".age\").dataset.generated;"
    " const tick = () => { document.querySelector(\".age\").textContent = `+${Math.max(0, Math.round(Date.now() / 1000 - generated(document)))} s`; };"
    " const reload = async () => { try { const response = await fetch(location.href, { cache: \"no-store\" }); const text = await response.text();"
    " if (response.ok && text.trimEnd().endsWith(\"</html>\")) { const page = new DOMParser().parseFromString(text, \"text/html\");"
    " if (page.querySelector(\"main .age\") && generated(page) !== generated(document)) { const fresh = page.querySelector(\"main\");"
    " fresh.querySelectorAll(\"details[id]\").forEach((d) => { const old = document.getElementById(d.id); if (old) d.open = old.open; });"
    " document.querySelector(\"main\").replaceWith(fresh); showQueue(document.documentElement.dataset.queue); tick(); } } }"
    f" catch {{}} finally {{ setTimeout(reload, {REFRESH_SECONDS * 1000}); }} }};"
    " document.addEventListener(\"toggle\", (e) => { if (e.target.id) try { localStorage.setItem(`open:${e.target.id}`, e.target.open ? \"1\" : \"0\"); } catch {} }, true);"
    " document.querySelectorAll(\"details[id]\").forEach((d) => { try { const open = localStorage.getItem(`open:${d.id}`); if (open !== null) d.open = open === \"1\"; } catch {} });"
    " const showQueue = (view) => { document.documentElement.dataset.queue = view;"
    " document.querySelectorAll(\"button[data-queue-view]\").forEach((b) => b.setAttribute(\"aria-pressed\", String(b.dataset.queueView === view))); };"
    " let queueView = \"topic\"; try { if (localStorage.getItem(\"queue-view\") === \"family\") queueView = \"family\"; } catch {}"
    " showQueue(queueView);"
    " document.addEventListener(\"click\", (e) => { const b = e.target.closest(\"button[data-queue-view]\"); if (!b) return;"
    " showQueue(b.dataset.queueView); try { localStorage.setItem(\"queue-view\", b.dataset.queueView); } catch {} });"
    f" tick(); setInterval(tick, 1000); setTimeout(reload, {REFRESH_SECONDS * 1000});"
)
PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Breakers: operations</title>
<style>{css}</style>
</head>
<body>
<main>
{body}
</main>
<script>{page_script}</script>
</body>
</html>
"""

CSS = """
:root { --bg: #f6f5f1; --card: #ffffff; --ink: #24282d; --muted: #7a7f86; --line: #e2e0d9; --accent: #3c6e8f; --hope: #c08a2e; --warn: #a8473a; }
:root { --hex-start: hsl(120,70%,45%); --hex-end: hsl(55,70%,45%); }
:root { --s0: #2a78d6; --s1: #ee8a12; --s2: #1baf7a; --s3: #d4b106; --s4: #6250d6; --s5: #17a9c4; --s6: #8c5a45; --s7: #d42fa6; --s8: #d62728; --s9: #8a8f96; }
@media (prefers-color-scheme: dark) {
  :root { --bg: #1b1d20; --card: #23262a; --ink: #e3e1dc; --muted: #8d9198; --line: #34383d; --accent: #6fa3c4; --hope: #d9a548; --warn: #d0715f; }
  :root { --s0: #3987e5; --s1: #f0962e; --s2: #23c08a; --s3: #e3c84a; --s4: #9085e9; --s5: #3fc6dc; --s6: #b0806a; --s7: #e85cc0; --s8: #e66767; --s9: #9aa0a8; }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 14px/1.4 system-ui, -apple-system, "Segoe UI", Roboto, Ubuntu, sans-serif; }
main { max-width: 1200px; margin: 0 auto; padding: 12px 16px; }
header, section { background: var(--card); border: 1px solid var(--line); border-radius: 8px; padding: 10px 14px; margin-bottom: 10px; }
h1 { font-size: 1.25rem; margin: 0 0 2px; }
h2 { font-size: 1rem; margin: 0 0 6px; color: var(--accent); }
h3 { font-size: .92rem; margin: 10px 0 4px; }
.sub { font-weight: normal; color: var(--muted); }
a { color: var(--accent); }
p { margin: 3px 0; }
.when, .legend { color: var(--muted); }
.age { color: #d62d20; font-weight: 600; font-variant-numeric: tabular-nums; }
.job { font-family: ui-monospace, "SFMono-Regular", Menlo, monospace; font-size: .88em; }
.summary { font-weight: 600; }
.notice { background: var(--warn); color: #fff; padding: 6px 10px; border-radius: 6px; font-weight: 600; }
.warn { color: var(--warn); }
.differs { color: var(--warn); font-size: 85%; cursor: help; }
.release { color: var(--muted); cursor: help; white-space: nowrap; }
.release.behind { color: var(--warn); font-weight: 600; }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; }
table.jobs tr.host th { color: var(--ink); font-size: 1em; text-align: left; padding-top: 14px; }
th, td { text-align: left; padding: 4px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
th { font-weight: 600; color: var(--muted); font-size: .85em; }
td.num { font-variant-numeric: tabular-nums; white-space: nowrap; }
tr.silent td { color: var(--muted); }
tr.total td { font-weight: 600; border-top: 2px solid var(--line); }
.state.running { color: var(--accent); font-weight: 600; }
.state.paused { color: var(--hope); font-weight: 600; }
td.progress { white-space: nowrap; min-width: 150px; }
td.times { white-space: nowrap; font-variant-numeric: tabular-nums; }
.pct { margin-left: 6px; font-variant-numeric: tabular-nums; }
.bar { display: inline-block; vertical-align: middle; width: 110px; height: 8px; background: var(--line); border-radius: 4px; overflow: hidden; }
.bar > span { display: block; height: 100%; background: var(--accent); }
.line { font-variant-numeric: tabular-nums; }
.line.d2 { margin-left: 1.2em; }
td.family { white-space: normal; overflow-wrap: anywhere; min-width: 12em; max-width: 24em; font-weight: 600; }
td.hosts { min-width: 14em; }
td.hosts .sub { font-size: .88em; }
tr.numbered td { border-bottom: 0; }
tr.numbered td, tr.numbers td { background: var(--bg); }
tr.numbers td { color: var(--muted); font-size: .88em; font-variant-numeric: tabular-nums; padding: 0 8px 6px 2em; white-space: normal; overflow-wrap: anywhere; }
details { margin-top: 8px; }
tr.numbers details { margin-top: 0; }
tr.numbers summary { list-style: none; }
tr.numbers summary::-webkit-details-marker { display: none; }
tr.numbers summary::after { content: " ▸"; }
tr.numbers details[open] > summary::after { content: " ▾"; }
summary { cursor: pointer; color: var(--muted); }
svg.chart { display: block; width: 100%; height: auto; font-size: 11px; }
svg.chart .grid { stroke: var(--line); stroke-width: 1; }
svg.chart .axis { stroke: var(--muted); stroke-width: 1; }
svg.chart .tick { fill: var(--muted); }
svg.chart path { stroke: var(--card); stroke-width: 1; }
svg.chart path.running { opacity: .5; }
svg.chart path.inflight { fill: none; stroke: var(--ink); stroke-width: 1.5; }
svg.chart .hit { fill: transparent; }
svg.chart .hit:hover { fill: var(--line); fill-opacity: .35; }
svg.chart .s0 { fill: var(--s0); } .swatch.s0 { background: var(--s0); }
svg.chart .s1 { fill: var(--s1); } .swatch.s1 { background: var(--s1); }
svg.chart .s2 { fill: var(--s2); } .swatch.s2 { background: var(--s2); }
svg.chart .s3 { fill: var(--s3); } .swatch.s3 { background: var(--s3); }
svg.chart .s4 { fill: var(--s4); } .swatch.s4 { background: var(--s4); }
svg.chart .s5 { fill: var(--s5); } .swatch.s5 { background: var(--s5); }
svg.chart .s6 { fill: var(--s6); } .swatch.s6 { background: var(--s6); }
svg.chart .s7 { fill: var(--s7); } .swatch.s7 { background: var(--s7); }
svg.chart .s8 { fill: var(--s8); } .swatch.s8 { background: var(--s8); }
svg.chart .s9 { fill: var(--s9); } .swatch.s9 { background: var(--s9); }
svg.honeycomb { display: block; width: 100%; height: auto; font-size: 11px; margin: 8px 0 4px; }
svg.honeycomb text { fill: var(--ink); }
:is(svg.honeycomb, svg.hexkey) use { stroke: var(--card); stroke-width: 1.5; }
:is(svg.honeycomb, svg.hexkey) use.idle { fill: var(--muted); fill-opacity: .3; }
:is(svg.honeycomb, svg.hexkey) use.paused { stroke: var(--hope); stroke-dasharray: 3 2; }
svg.honeycomb use.silent { fill: none; stroke: var(--muted); stroke-dasharray: 1 2.5; }
:is(svg.honeycomb, svg.hexkey) use.unused { fill: var(--muted); fill-opacity: .6; }
svg.hexkey { vertical-align: -2px; margin-right: 5px; overflow: visible; }
.gradient { display: inline-flex; justify-content: space-between; width: 110px; height: 16px; padding: 0 4px; box-sizing: border-box; align-items: center; font-size: 11px; font-weight: 600; border-radius: 2px; margin-right: 5px; vertical-align: middle; background: linear-gradient(to right, var(--hex-start), var(--hex-end)); }
.gradient > span { color: #fff; text-shadow: 0 0 2px #000, 0 0 2px #000; }
.key { margin-right: 14px; white-space: nowrap; }
.hint { color: var(--muted); font-size: .9em; margin: 0 0 6px; }
svg.flow { display: block; width: 100%; min-width: 820px; height: auto; font-size: 11px; }
svg.flow text { fill: var(--ink); text-anchor: middle; }
svg.flow text.name { font-weight: 600; font-size: 12px; }
svg.flow text.area { font-weight: 600; font-size: 13px; }
svg.flow text.edge { fill: var(--muted); font-style: italic; }
svg.flow text.start { text-anchor: start; }
svg.flow text.end { text-anchor: end; }
svg.flow rect.area { fill: var(--bg); stroke: var(--muted); stroke-width: 1; stroke-dasharray: 4 3; }
svg.flow path.edge { fill: none; stroke: var(--muted); stroke-width: 1.5; }
svg.flow path.edge.back { stroke: var(--hope); stroke-dasharray: 5 3; }
svg.flow marker.arrow path { fill: var(--muted); }
svg.flow marker.back path { fill: var(--hope); }
svg.flow .machine rect.box { fill: var(--card); stroke: var(--line); stroke-width: 1; }
svg.flow .machine.paused rect.box { stroke: var(--hope); stroke-dasharray: 4 3; }
svg.flow .machine.silent { opacity: .55; }
svg.flow .machine.silent rect.box { stroke: var(--muted); stroke-dasharray: 1 3; }
svg.flow .cells use { stroke: var(--card); stroke-width: 1; }
svg.flow .cells use.idle { fill: var(--muted); fill-opacity: .3; }
svg.flow .cells use.paused { stroke: var(--hope); stroke-dasharray: 2 1.5; }
svg.flow .cells use.silent { fill: none; stroke: var(--muted); stroke-dasharray: 1 2; }
svg.flow .cells use.unused { fill: var(--muted); fill-opacity: .6; }
.swatch { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 5px; vertical-align: -1px; }
.swatch.line { height: 2px; border-radius: 0; background: var(--ink); vertical-align: 3px; }
.switch { margin: 0 0 4px; }
.switch button { font: inherit; font-size: .85em; color: var(--muted); background: var(--bg); border: 1px solid var(--line); padding: 2px 10px; cursor: pointer; }
.switch button:first-child { border-radius: 4px 0 0 4px; }
.switch button:last-child { border-radius: 0 4px 4px 0; border-left: 0; }
.switch button[aria-pressed="true"] { color: var(--card); background: var(--accent); border-color: var(--accent); }
.queue-view[data-view="family"], :root[data-queue="family"] .queue-view[data-view="topic"] { display: none; }
:root[data-queue="family"] .queue-view[data-view="family"] { display: block; }
@media (max-width: 700px) {
  main { padding: 8px; }
  table.jobs tr { display: block; border-bottom: 1px solid var(--line); padding: 6px 0; }
  table.jobs td { display: block; border: 0; padding: 2px 4px; }
}
"""


if __name__ == "__main__":
    main()
