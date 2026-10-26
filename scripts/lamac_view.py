"""
What the breakers' overviews read, shared by lamac_dashboard.py, lamac_hruba_rank.py, lamac_hruba_resplit.py and
lamac_system_figures.py: one refresh's reading of rfox_api (store(), StoreView, Occupancy: what runs where by the
in-flight records with a live heartbeat), the checkpoints from the store and data/checkpoints through a local
cache (checkpoint_states, cache_is_due), the live progress of a status head (read_progress, PROGRESS, the head line
every breaker writes), the jobs finished per machine (done_by_host), the machines' code (code_label,
behind_latest) and the job rows (Row). Until 17 Oct 2026 this was lamac_prehled.py, a text watch screen of the same
data; the screen went, the HTML dashboard replaced it.

Source of truth is the checkpoint (data/checkpoints/<job>.json: finished phases with their bits and seconds,
`finished`); the status adds the live progress and the host. A finished job stays in the overviews until it is
read and written up; then put_aside_jobs (scripts/lamac_put_aside.py <job>...) puts its checkpoint and status into
zpracovano/ (RemoteFox, 13 Oct 2026); the job is deleted from the store only once its checkpoint lies there.
"""

from __future__ import annotations

import os
import re
import sys
import gzip
import json
import time
import datetime
import tempfile
import functools
from pathlib import Path
from collections import Counter
from typing import TYPE_CHECKING
from dataclasses import field
from dataclasses import dataclass

if TYPE_CHECKING:
    from lamac_api import Api
    from lamac_metrics import CoreTime

DATA = Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(Path(__file__).resolve().parent))
# The rate is optional: geo_readback.Progress (locked, wave 1) writes `NN%  … left`, sieve_survivor_read none at all.
PROGRESS = re.compile(r"@\S+  (\S+) (\d+)/(\d+) (.+?)  (\d+)%  (?:([\d,.]+) \S+/s  |… )?(?:zbývá|left) (\?|\d+)(?: min)?  (?:běží|running) (\d+) min  (\d\d:\d\d):\d\d")
GAUGE = re.compile(r"dno ([\d.]+) ├.*?┤ ([\d.]+) náhodný klíč\s+teď ([\d.]+)\s+nejlepší ([\d.]+)")
GOAL = re.compile(r"cíl ≤ ([\d.]+)")
BAR = 28
LANGUAGE_NAMES = {
    "ofr": "stará francouzština",
    "latin": "latina",
    "italianmed": "italština",
    "mhg": "středohornoněmčina",
    "oldczech": "stará čeština",
    "frm": "střední francouzština",
    "enhg": "raná nová horní němčina",
    "me": "střední angličtina",
    "castilian": "kastilština",
    "occitan": "okcitánština",
}
MOVE_WORDS = {"below": "dovnitř", "above": "ven", "opposite": "naproti", "quarter": "o čtvrtinu dál", "facing": "zrcadlově ve čtvrtině", "next": "o položku dál", "prev": "o položku zpět", "twin": "na stejný text jiného kruhu", "·": "zůstaň"}
EMIT_WORDS = {"whole": "opiš celou položku", "half1": "opiš první půlku", "half2": "opiš druhou půlku", "sign": "opiš značku", "first2": "opiš první 2 glyfy", "first3": "opiš první 3 glyfy", "last2": "opiš poslední 2 glyfy", "last3": "opiš poslední 3 glyfy", "proj_above": "opiš, co leží nad tím na vnějším kruhu", "proj_below": "opiš, co leží pod tím na vnitřním kruhu"}


def program_words(code: str) -> str:
    """`k4 opposite opposite sign` -> `písmeno najdi na kruhu 4 → naproti → naproti → opiš značku`."""
    branches = []
    joiner = " | " if " | " in code else " + "
    for branch in code.split(joiner):
        tokens = branch.split()
        if tokens[0].startswith("k"):
            head, tokens = f"písmeno najdi na kruhu {tokens[0][1:]}", tokens[1:]
        else:
            head = "od téhož písmene"
        moves = [MOVE_WORDS.get(t, t) for t in tokens[:-1] if t != "·"]
        branches.append(" → ".join([head, *moves, EMIT_WORDS.get(tokens[-1], tokens[-1])]))
    return (" a k tomu přidej: " if joiner == " + " else ", a když tam nic není: ").join(branches)


CHECKPOINT_CACHE = Path(tempfile.gettempdir()) / "voynich_prehled"
CACHE_SECONDS = 300
STATUSLESS_SECONDS = 1800
WAITING_WINDOW = 20_000


@functools.cache
def store() -> StoreView | None:
    """
    Everything the overview reads from rfox_api, read once per refresh over one connection; None without
    credentials or when the API does not answer (then the synced files serve). The heartbeats are read before the
    in-flight records: a job that ends between the two reads loses its record too and is not counted, where the
    other order showed it as a record without a heartbeat. A refresh read every status,
    machine and in-flight record key by key, 368 requests on 15 Oct 2026, when the API fell over at 87 a
    second; now it is ten at most, plus the checkpoints whose cached copy is due.
    """
    from lamac_api import Api

    api = Api.from_config_or_none()
    if api is None:
        return None
    try:
        counts = api.queue_counts()
        machines = api.machines()
        heartbeats = api.heartbeats()
        return StoreView(
            api=api,
            counts=counts,
            statuses={job: v for job, v in api.statuses().items() if isinstance(v, dict) and "text" in v},
            machines=machines,
            inflight=api.inflight(),
            heartbeats=heartbeats,
            waiting=waiting_by_topic(api, counts),
            in_flight=api.inflight_messages() if counts["bezi"] else [],
            latest=api.current_release(),
        )
    except (OSError, ValueError):
        return None


def waiting_by_topic(api: Api, counts: dict) -> list[dict]:
    """
    The waiting messages topic by topic, up to WAITING_WINDOW of each. One peek over the whole queue returns
    only its first topic: on 17 Oct 2026 5000 of `test` and none of the 323 under `urgent`.
    """
    topics = sorted(topic for topic, t in counts.get("topics", {}).items() if t.get("visible"))
    return [m for topic in topics for m in api.peek(min(counts["topics"][topic]["visible"], WAITING_WINDOW), topic)]


def checkpoint_states(skip: set[str], status_times: dict[str, float] | None = None) -> dict[str, dict | None]:
    """{job: checkpoint} from the store and from data/checkpoints (the store's copy wins when it got further);
    None marks a file that is not JSON."""
    from lamac_api import checkpoint_progress
    states: dict[str, dict | None] = {}
    for path in sorted(DATA.glob("checkpoints/*.json")):
        if path.stem in skip or ".sync-conflict-" in path.name or not is_job_name(path.stem):
            continue
        try:
            states[path.stem] = json.loads(path.read_text())
        except ValueError:
            states[path.stem] = None
    view = store()
    if view is None:
        return states
    try:
        remote_states = remote_checkpoints(view.api, skip, status_times or {})
    except (OSError, ValueError):
        return states
    for job, remote in remote_states.items():
        local = states.get(job)
        if local is None or checkpoint_progress(remote) > checkpoint_progress(local):
            states[job] = remote
    return states


def remote_checkpoints(api: Api, skip: set[str], status_times: dict[str, float]) -> dict[str, dict]:
    """
    {job: checkpoint} of every checkpoint in the store, through the cache in CHECKPOINT_CACHE: a cached copy is
    fetched again only when it is older than CACHE_SECONDS and the job's status moved since (a watch every 30 s
    pulled every gzipped checkpoint every time, a third of the API's traffic); a finished job is fetched once.
    An unfinished copy of a job with no status in the store is fetched again after STATUSLESS_SECONDS (pieces
    whose status had expired stayed unfinished here for hours while the store had them finished). The due
    copies come one by one, never all checkpoints in one read (400 MB on 17 Oct 2026).
    """
    jobs = [job for job in api.checkpoint_jobs() if job not in skip and is_job_name(job)]
    cached = {job: read_cached(cache_path(job)) for job in jobs}
    due = [job for job in jobs if cache_is_due(cache_path(job), cached[job], status_times.get(job, 0.0))]
    CHECKPOINT_CACHE.mkdir(parents=True, exist_ok=True)
    for job in due:
        blob = api.kv_get_bytes(f"voynich/checkpoint/{job}")
        if blob is None:
            continue
        path = cache_path(job)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(blob)
        tmp.replace(path)
        cached[job] = read_cached(path)
    return {job: state for job, state in cached.items() if state is not None}


def cache_path(job: str) -> Path:
    return CHECKPOINT_CACHE / f"{job}.json.gz"


def read_cached(path: Path) -> dict | None:
    """The cached checkpoint, None when there is none or it does not decode."""
    if not path.exists():
        return None
    try:
        return json.loads(gzip.decompress(path.read_bytes()))
    except (ValueError, OSError):
        return None


def cache_is_due(path: Path, state: dict | None, status_time: float) -> bool:
    """No usable cached copy, or one older than CACHE_SECONDS while the job's status moved after it was cached,
    or an unfinished one older than STATUSLESS_SECONDS of a job that has no status to say it moved."""
    if state is None:
        return True
    mtime = path.stat().st_mtime
    age = time.time() - mtime
    if age < CACHE_SECONDS:
        return False
    if status_time:
        return status_time > mtime
    return not state.get("finished") and age >= STATUSLESS_SECONDS


def piece_verdict(part: str, g: dict, expected: list[str]) -> str:
    states = g["bits"].get(f"{part}:states")
    nulls = [b for p, b in g["bits"].items() if p.startswith(f"{part}:null")]
    wanted = sum(1 for p in expected if p.startswith(f"{part}:null"))
    if states is None or len(nulls) < max(1, wanted):
        return f"{part}: čeká"
    mean = sum(nulls) / len(nulls)
    spread = max(nulls) - min(nulls)
    gain = mean - states
    text = f"{part}: stavy {states:.2f} / nula {mean:.2f} / zisk {gain:+.2f}"
    if part == "rukopis":
        verdict = "✔ ANO" if gain >= 0.1 and gain > 2 * spread else ("✖ NE" if gain < 0.05 or gain <= spread else "? NEROZHODNUTO")
        return text + f" (rozpětí {spread:.2f}) → {verdict}"
    back = g["key_back"]
    units, turns, of = back.get("units_right"), back.get("turns_right"), back.get("turns_of")
    if units is not None:
        key_ok, key_text = units >= 0.3, f", klíč vrácen {units:.0%}"
    elif turns is not None and of:
        key_ok, key_text = turns >= 0.6 * of, f", otočení trefena {turns} z {of}"
    else:
        key_ok, key_text = True, ""
    ok = gain >= 0.1 and (g["floor"] is None or states <= g["floor"] + 0.25) and key_ok
    return text + key_text + (" → prošla" if ok else " → NEPROŠLA, rukopis slabý")


def balls(level: int | None) -> str:
    """0 to 4 filled balls; None = not known yet."""
    if level is None:
        return "····"
    return "●" * level + "○" * (4 - level)


def bar(pct: float, width: int = BAR) -> str:
    full = int(round(pct / 100 * width))
    return "█" * full + "░" * (width - full)


KNOWN_MACHINES = ("rpi5", "vps", "rfoxstaging", "shoggden", "t14", "rfoxplayground", "bherzet", "jirkavpsfree", "desktop")
# A dead machine stays in KNOWN_MACHINES, which fixes each machine's chart colour; here it leaves the pool's lists and is not shown as a fault.
RETIRED_MACHINES = {"rpi5": "out of service since 21 Oct 2026"}


@functools.cache
def pool_core_time() -> CoreTime | None:
    """The pool metric read once per process (one request, two on a day it has no point before)."""
    import lamac_metrics

    view = store()
    if view is None:
        return None
    try:
        return lamac_metrics.read_pool_core_time(view.api, lamac_metrics.midnight())
    except (OSError, ValueError):
        return None


def pool_cores(machines: dict[str, dict], occupancy: Occupancy) -> tuple[int, int, int]:
    """(jobs running by the records, slots of the machines beating, machines beating)."""
    beating = [b for b in machines.values() if b]
    return len(occupancy.jobs), sum(int(b.get("slots") or 0) for b in beating), len(beating)


DONE_WINDOW = 24 * 3600
DONE_CACHE_VERSION = 1


@dataclass
class DoneCounts:
    """
    The jobs each machine finished, from data/results_log.jsonl: a (job, host) pair counts once however often it
    was collected; a job finished on two machines (taken over, or queued twice) counts on both, `jobs` once.
    """

    total: Counter
    recent: Counter
    jobs: int


def done_by_host(now: float | None = None) -> DoneCounts:
    """
    Every (job, host) of data/results_log.jsonl with its latest finish time (the runner's `time`), recent when
    within DONE_WINDOW of now. The log only grows: the pairs and the byte offset read so far are kept in
    CHECKPOINT_CACHE/results_done.json and a run reads only what was appended; a log shorter than the offset or
    with another first line is read again whole. The records without a host (notes of acks without data) are
    not results.
    """
    now = time.time() if now is None else now
    log = DATA / "results_log.jsonl"
    cache = CHECKPOINT_CACHE / "results_done.json"
    try:
        kept = json.loads(cache.read_text())
    except (OSError, ValueError):
        kept = {}
    if not isinstance(kept, dict) or kept.get("version") != DONE_CACHE_VERSION:
        kept = {}
    offset, head, finished = kept.get("offset", 0), kept.get("head", ""), kept.get("finished", {})

    try:
        with log.open("rb") as f:
            first = f.readline(4096).decode(errors="replace")
            size = f.seek(0, os.SEEK_END)
            if size < offset or first != head:
                offset, finished = 0, {}
            f.seek(offset)
            tail = f.read()
    except FileNotFoundError:
        first, tail, offset, finished = "", b"", 0, {}

    end = tail.rfind(b"\n") + 1
    for line in tail[:end].splitlines():
        rec = json.loads(line) if line.strip() else {}
        if not rec.get("host") or not rec.get("name"):
            continue
        key = f"{rec['host']}\t{rec['name']}"
        moment = datetime.datetime.fromisoformat(rec["time"]).timestamp()
        finished[key] = max(moment, finished.get(key, 0.0))
    if end or not kept:
        cache.parent.mkdir(parents=True, exist_ok=True)
        tmp = cache.with_suffix(".tmp")
        tmp.write_text(json.dumps({"version": DONE_CACHE_VERSION, "offset": offset + end, "head": first, "finished": finished}))
        tmp.replace(cache)

    total, recent, names = Counter(), Counter(), set()
    for key, moment in finished.items():
        host, name = key.split("\t", 1)
        total[host] += 1
        names.add(name)
        if now - moment <= DONE_WINDOW:
            recent[host] += 1
    return DoneCounts(total, recent, len(names))


def reported_differs(beat: dict | None, count: int) -> bool:
    """The machine's own count of its running jobs (its beat) disagrees with the records' count."""
    return bool(beat) and int(beat.get("running") or 0) != count


def latest_release(latest: dict | None) -> str | None:
    """"v37" of the latest deploy (StoreView.latest), None without one or for a bundle older than the counter."""
    return f"v{latest['seq']}" if latest and latest.get("seq") else None


def behind_latest(beat: dict, latest: str | None) -> bool:
    """The machine runs other code than the latest deploy: an older release, a dirty tree, or a runner that
    does not say (older than the release in the beat)."""
    return latest is not None and beat.get("release") != latest


def code_label(beat: dict) -> str:
    """The machine's code in short: its release, else the git revision it reports (`9dccdc65+dirty`, a runner
    without a recorded deploy), else "?"."""
    version = beat.get("version")
    return beat.get("release") or (version if version and version != "unknown" else "?")


def remote_inflight() -> dict[str, dict]:
    """{job: {"host", "fresh"}} for every job some runner holds right now (the store's inflight and heartbeat)."""
    view = store()
    if view is None:
        return {}
    return {job: {"host": info.get("host", "?"), "fresh": job in view.occupancy.jobs} for job, info in view.inflight.items()}


def remote_statuses() -> dict[str, dict]:
    """{job: {"host", "time", "text"}} from the store of rfox_api (written by every runner each round), or nothing
    when this machine has no credentials or the API is down: then the synced status files serve."""
    view = store()
    return view.statuses if view is not None else {}


FAMILIES = ("teorie_", "hruba_", "sito_", "sitostav_", "solver_", "f66r_", "jadro_", "kolo_", "prstenec", "slovo_", "slozeny_", "jednotky_", "table_", "states64_", "states144_", "position_", "page_")


def is_job_name(name: str) -> bool:
    """A checkpoint of a breaker family; anything else in checkpoints/ (a stray test file) is not shown."""
    return name.startswith(FAMILIES)


def put_aside(name: str, api: Api | None = None) -> None:
    """One job put aside, see put_aside_jobs."""
    put_aside_jobs([name], api)


def put_aside_jobs(names: list[str], api: Api | None = None) -> None:
    """
    Written-up jobs out of the overview: their checkpoints and status files into zpracovano/, and only the jobs
    whose checkpoint lies there are deleted from the store. A job with no checkpoint here or in the store is
    neither moved nor deleted (15 Oct 2026: the old order deleted 23 finished sieve shards from the store that
    had no local copy). The checkpoint of a job not yet in zpracovano/ is read from the store on its own, the
    jobs' keys are deleted in one request (until 16 Oct 2026 five requests a job; until 17 Oct 2026 the
    checkpoints of more than five jobs came in one read of the whole store, 400 MB).
    """
    from lamac_api import Api

    if api is None:
        api = Api.from_config_or_none()
    aside = []
    for name in names:
        done = (DATA / "checkpoints" / "zpracovano" / f"{name}.json").exists()
        if move_aside(name, None if done or api is None else api.fetch_checkpoint(name)):
            aside.append(name)
    if api is not None:
        api.forget_jobs(aside)


def move_aside(name: str, remote: bytes | None) -> bool:
    """
    The job's checkpoint (the store's copy `remote` first, when it got further than the local one or there is no
    local one) and status files into zpracovano/, with its line printed; True when the checkpoint lies there.
    """
    from lamac_api import checkpoint_progress

    checkpoint = DATA / "checkpoints" / f"{name}.json"
    aside = DATA / "checkpoints" / "zpracovano" / checkpoint.name
    if remote is None and not checkpoint.exists() and not aside.exists():
        print(f"{name}: no checkpoint here or in the store, nothing moved, nothing deleted")
        return False

    if remote is not None and (not checkpoint.exists() or checkpoint_progress(json.loads(remote)) > checkpoint_progress(json.loads(checkpoint.read_text()))):
        tmp = checkpoint.with_suffix(".tmp")
        tmp.write_bytes(remote)
        tmp.replace(checkpoint)

    moved = []
    for folder, patterns in (("checkpoints", (f"{name}.json", f"{name}.lock*")), ("lamac_status", (f"{name}.txt",)), ("lamac_status/hotovo", (f"{name}.txt",))):
        for pattern in patterns:
            for path in (DATA / folder).glob(pattern):
                target = DATA / "checkpoints" / "zpracovano" if folder == "checkpoints" else DATA / "lamac_status" / "zpracovano"
                target.mkdir(parents=True, exist_ok=True)
                path.replace(target / path.name)
                moved.append(path.name)
    print(f"{name}: put aside {', '.join(moved) or 'nothing'}" + ("" if aside.exists() else "; NOT deleted from the store, no checkpoint in zpracovano/"))
    return aside.exists()


def host_order(host: str) -> tuple[int, str]:
    """Machines by slots, the biggest pool first, the name as the tie-breaker; a silent machine (no beat) last.
    The order is stable between refreshes, so the screen does not jump (RemoteFox 15 Oct 2026)."""
    view = store()
    beat = (view.machines.get(host) if view else None) or {}
    return (-int(beat.get("slots") or 0), host)


def read_progress(row: Row, status_text: str) -> None:
    """The live numbers of the status head and gauge into the row: phase, percent, times, best bits, goal."""
    m = PROGRESS.search(status_text)
    if m:
        part, k, n, label, pct_, speed, left, elapsed, stamp = m.groups()
        row.phase_k, row.phase_n = int(k), int(n)
        row.phase_text = f"{part} {k}/{n} · {label}"
        row.pct = float(pct_)
        row.speed = None if speed is None else float(speed.replace(",", ""))
        row.left = None if left == "?" else float(left)
        row.elapsed = float(elapsed)
        row.stamp = stamp
    g = GAUGE.search(status_text)
    if g:
        row.floor, row.start_bits, row.now, row.best = (float(v) for v in g.groups())
    goal = GOAL.search(status_text)
    if goal:
        row.goal = float(goal.group(1))
    meaning = re.search(r"(?:co to znamená|meaning): (.+)", status_text)
    if meaning:
        row.sieve_meaning = meaning.group(1).strip()


@dataclass
class StoreView:
    """One refresh's reading of rfox_api (store())."""

    api: Api
    counts: dict
    statuses: dict[str, dict]
    machines: dict[str, dict]
    inflight: dict[str, dict]
    heartbeats: dict[str, float]
    waiting: list[dict]
    in_flight: list[dict]
    latest: dict | None = None

    @functools.cached_property
    def occupancy(self) -> Occupancy:
        """What runs where, computed once per refresh; every view of the running jobs counts from this."""
        return occupancy_of(self)


@dataclass
class Occupancy:
    """
    The one source of "running": an in-flight record (who holds which job) whose heartbeat is alive. A record
    without a heartbeat and a queue message in flight that no record names are not running; they are counted
    apart. The machines' own counts (their beats) lag a runner's round and serve only as a check.
    """

    jobs: dict[str, str]
    stale: list[str]
    orphans: int

    @functools.cached_property
    def by_host(self) -> Counter:
        return Counter(self.jobs.values())

    def on(self, host: str) -> int:
        return self.by_host[host]


def occupancy_of(view: StoreView) -> Occupancy:
    from lamac_api import ORPHAN_GRACE

    jobs = {job: info.get("host", "?") for job, info in sorted(view.inflight.items()) if job in view.heartbeats}
    stale = sorted(job for job in view.inflight if job not in view.heartbeats)
    receipts = {info.get("receipt") for info in view.inflight.values()}
    orphans = sum(1 for m in view.in_flight if m["receipt"] not in receipts and m["age_s"] >= ORPHAN_GRACE)
    return Occupancy(jobs, stale, orphans)


@dataclass
class Row:
    name: str
    host: str = "?"
    state: str = ""
    order: int = 0
    live_part: str = "kontrola"
    single: float | None = None
    states: float | None = None
    nulls: list[float] = field(default_factory=list)
    gain: float | None = None
    verdict: str = ""
    gauge: str = ""
    pct_single: float | None = None
    pct_states: float | None = None
    pct_nulls: float | None = None
    pct_gain: float | None = None
    lexicon: float | None = None
    cells: int | None = None
    score: float | None = None
    records: list[dict] = field(default_factory=list)
    done: dict = field(default_factory=dict)
    floor: float | None = None
    phases: list[str] = field(default_factory=list)
    done_seconds: list[float] = field(default_factory=list)
    age: float | None = None
    phase_k: int | None = None
    phase_n: int = 0
    phase_text: str = ""
    pct: float = 0.0
    speed: float | None = None
    left: float | None = None
    elapsed: float | None = None
    stamp: str = ""
    floor: float | None = None
    start_bits: float | None = None
    now: float | None = None
    best: float | None = None
    goal: float | None = None
    sieve_meaning: str = ""
