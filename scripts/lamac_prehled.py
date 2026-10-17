"""
The watch screen of the breakers across all machines. Under every machine what runs there right now: a job in
Czech words with a progress bar, the time run and the time left and one line of "naděje" (hope: does this job
say anything about the Voynich text yet); a shard of the sieve or of the brute force on one line with the
program it is on, in words. Then the waiting messages by family (peeked, nothing taken), the unfinished
checkpoints no machine runs by family, those no waiting message names, and the messages in flight no record
names; then the results by family, each opened by the sentence of what it computes: the brute force per language,
the sieve per cuts with the best programs over their null (a program whose null failed or found no book word is
counted, never ranked); the finished jobs waiting for their write-up close the screen. A machine whose jobs all
went quiet is one line ("vypadl"). The old table (jazykovost in percent, states, nulls, gain, lexicon, key given
back, chance) is kept under --table.

Source of truth is the checkpoint (data/checkpoints/<job>.json: finished phases with their bits and seconds,
`finished`); the status file (data/lamac_status/<job>.txt) adds the live progress and the host, and is called
quiet when it is older than --stale minutes while the job is not finished. The status of a finished job is
moved to data/lamac_status/hotovo/. A finished job stays in the overview until it is read and written up; then
`--put-aside <job>` puts its checkpoint and status into zpracovano/ and it leaves the overview (RemoteFox, 13 Oct
2026); the job is deleted from the store only once its checkpoint lies in zpracovano/. The verdict follows the rules of lamac.py: control passes with gain >= 0.1 over its null and at least
15 % of the planted cells given back; manuscript gain >= 0.1 and above twice the spread of the nulls is "nad
nulou", below 0.05 or inside the spread is NE; a wheel family reading worse with the wheel than with one key
without it is NE as well.

The time left of the whole job: the rest of the running phase plus the phases to come times the length of a
phase (the mean of the finished phases' seconds when the checkpoint has them, else the running phase's
projected length). It is a tilde estimate: null phases and key phases take about the same number of moves.

Run from the repository root (the files are synced from every machine; the staging ones by lamac_pull.py):
    ~/voynich_venv/bin/python3 scripts/lamac_prehled.py   (a venv outside the synced tree; .venv in the tree is synced and gets broken)
    watch -n 30 ~/voynich_venv/bin/python3 scripts/lamac_prehled.py
    ~/voynich_venv/bin/python3 scripts/lamac_prehled.py --table [--bits]
"""

from __future__ import annotations

import os
import re
import sys
import gzip
import json
import time
import shlex
import random
import shutil
import argparse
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
HOST = re.compile(r"@(\S+)")
PROGRESS = re.compile(r"@\S+  (\S+) (\d+)/(\d+) (.+?)  (\d+)%  ([\d,.]+) (?:tahů|conf)/s  (?:zbývá|left) (\?|\d+)(?: min)?  (?:běží|running) (\d+) min  (\d\d:\d\d):\d\d")
PROGRAMS_TOTAL = 111859
SIEVE_PROGRAMS = {"v1": PROGRAMS_TOTAL, "v2": 631256}
SIEVE_LIST_WORDS = {"v2": "opisy 1 až 3 znaků, slepení"}
SIEVE_NAME = re.compile(r"sito_(plant_)?(\d+)of(\d+)_([a-z]+)_c([\d-]+)(?:_(?!m\d+$)([a-z0-9]+))?(?:_m(\d+))?$")
PLAIN = re.compile(r"čistý text ([\d.]+) na znak")
CELLS = re.compile(r"zasazených políček správně (\d+)%|zasazená otočení trefena v (\d+) z (\d+)")
LEXICON = re.compile(r"slovník ([\d.]+)")
FLOORS = DATA / "lamac_floors.json"
LANGS = ("ofr", "latin", "mhg", "oldczech", "frm", "enhg", "me", "castilian", "occitan", "italianmed")
GAUGE = re.compile(r"dno ([\d.]+) ├.*?┤ ([\d.]+) náhodný klíč\s+teď ([\d.]+)\s+nejlepší ([\d.]+)")
GOAL = re.compile(r"cíl ≤ ([\d.]+)")
WIDTH = 22
BAR = 28
DEAD_MINUTES = 120
QUEUE_HOSTS = {"vps": "vps", "pi": "rpi5", "staging": "rfoxstaging", "nb": "t14"}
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
SHORT_MOVES = {"below": "dovnitř", "above": "ven", "opposite": "naproti", "quarter": "čtvrt dál", "facing": "zrcadlo", "next": "dál", "prev": "zpět", "twin": "dvojník", "·": "stůj"}
SHORT_EMITS = {"whole": "opiš celé", "half1": "opiš 1. půl", "half2": "opiš 2. půl", "sign": "opiš značku", "first2": "opiš první 2", "first3": "opiš první 3", "last2": "opiš poslední 2", "last3": "opiš poslední 3", "proj_above": "opiš nad", "proj_below": "opiš pod"}
FAMILY_WORDS = (("sito_", "síto"), ("hruba_", "hrubá síla"), ("jadro_", "jádra"), ("teorie_", "teorie"), ("kolo_", "kolo"), ("prstenec", "dvojník"), ("slovo_", "slovo"), ("jednotky_", "jednotky"), ("solver_", "reverzní solver"), ("f66r_", "f66r stavové kolo"), ("sitostav_", "síto se stavem"))
SIEVE_SENTENCE = "francouzštinu zašifruj programem kola a změř: koncovky a rámy proti rukopisu (víc než 2× = ven), 36 měr v rozpětí B, slova knihy; nula = zamíchané prstence; platí jen odstup od nuly"
SOLVER_SENTENCE = "žíhej tabulku ≤ 10 receptů (3b i s přepisem) per slovo, otočení sdílené řádkem; rukopis proti nule slov a nule prstenců, zasazená šifra jako kontrola"
SOLVER_NAME = re.compile(r"solver_c([\d-]+)_([a-z]+)_(\w+)_(3a|3b)_s(\d+)(?:_(\w+))?$")
BRUTE_SENTENCE = "pro každý program kola žíhej klíč na rukopisu; zisk = bity nad zamíchanou nulou, a musí číst líp než jeden klíč bez kola"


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


def program_short(code: str) -> str:
    """`k2 opposite next whole + facing opposite proj_above` -> `k2: naproti · dál · opiš celé + od téhož: zrcadlo · naproti
    · opiš nad (vnější)`: the program in a few words, for one line of the screen."""
    joiner = " | " if " | " in code else " + "
    branches = []
    for branch in code.split(joiner):
        tokens = branch.split()
        head, tokens = (f"{tokens[0]}:", tokens[1:]) if tokens[0].startswith("k") else ("od téhož:", tokens)
        steps = [SHORT_MOVES.get(t, t) for t in tokens[:-1] if t != "·"] + [SHORT_EMITS.get(tokens[-1], tokens[-1])]
        branches.append(head + " " + " · ".join(steps))
    return (" + " if joiner == " + " else ", jinak ").join(branches)


def family_word(name: str) -> str:
    for prefix, word in FAMILY_WORDS:
        if name.startswith(prefix):
            return word
    return "jiné"


def is_shard(name: str) -> bool:
    return name.startswith(("hruba_", "sito_"))


def shard_label(name: str) -> str:
    """`síto 2/3+1/2, střípek 37/120`, `síto 2/3, střípek 1/600 (v2)` or `hrubá síla latina, střípek 3/4 (v2)`."""
    m = SIEVE_NAME.match(name)
    if m:
        cuts = m.group(5).replace("-", "+").replace("23", "2/3").replace("12", "1/2").replace("34", "3/4")
        return f"síto {cuts}, {'zasazená šifra, ' if m.group(1) else ''}střípek {int(m.group(2)) + 1}/{m.group(3)}" + (f" ({m.group(6)})" if m.group(6) else "") + (f" [m{m.group(7)}]" if m.group(7) else "")
    m = re.match(r"hruba_(\d+)of(\d+)_([a-z]+)(?:_(\w+))?$", name)
    if m:
        return f"hrubá síla {LANGUAGE_NAMES.get(m.group(3), m.group(3))}, střípek {int(m.group(1)) + 1}/{m.group(2)}" + (f" ({m.group(4)})" if m.group(4) else "")
    return name


def current_program(r: Row) -> str:
    """The program code a shard is on right now, from its status line (`sito 381/9321 · k1 below sign`)."""
    m = re.match(r"(?:sito|hruba) \d+/\d+ · (.+)$", r.phase_text)
    return m.group(1).strip() if m else ""


def null_failed(rec: dict) -> bool:
    """The sieve's null (the shuffled wheel) did not pass the gate of counts (records of version 2 say so), or,
    in an older record, gave no measures and no book word: the gain would be against nothing. Such a program
    is counted, never ranked."""
    if rec.get("v", 1) >= 2:
        return bool(rec.get("null_failed")) or rec.get("gain") is None
    return rec.get("null_inside", 0) == 0 and rec.get("null_known_share", 0.0) == 0.0


def degenerate(rec: dict) -> bool:
    """A program whose text has fewer kinds of endings or frames than a fifth of the book's: one glyph over and
    over, no content; version 2 of the sieve keeps it out before measuring, older records are judged here."""
    return rec.get("out") == "degenerate" or min(rec.get("endings_ratio", 1.0), rec.get("frames_ratio", 1.0)) < 0.2


def null_wordless(rec: dict) -> bool:
    """The null measured, but not one of its words is in the book: the book-word margin is then against nothing
    and the program stays out of the book-word ranking (the calibration null had 17 to 20 %)."""
    return rec.get("null_known_share", 0.0) == 0.0


def main() -> None:
    args = parse_args()
    if args.put_aside:
        put_aside_jobs(args.put_aside)
        return

    rows = load_rows(args.stale)
    if args.table:
        print_table(rows, args.bits)
        return

    width, height = screen_size()
    width = args.width or width
    height = args.height or height
    if width >= 200:
        print_columns(rows, width, height)
    else:
        print_overview(rows, width)


def load_rows(stale_minutes: int) -> list[Row]:
    """Every job's state from the store (the jobs write there) with the local checkpoint files as the fallback;
    nothing is written to the disk here. A put-aside name hides its checkpoint only while no run of that name is
    alive (a status or an in-flight record): a shard queued again under a written-up name must show (15 Oct 2026)."""
    remote = remote_statuses()
    live = set(remote) | set(remote_inflight())
    aside = {p.stem for folder in ("zpracovano", "stare") for p in (DATA / "checkpoints" / folder).glob("*.json")} - live
    states = checkpoint_states(aside, {job: float(v.get("time") or 0) for job, v in remote.items()})
    inflight = remote_inflight()
    rows = merged([describe(name, saved, stale_minutes, remote.get(name), inflight.get(name), remote_known=bool(remote or inflight)) for name, saved in sorted(states.items())])
    rows.sort(key=lambda r: (host_order(r.host), r.order, r.name))
    return rows


CHECKPOINT_CACHE = Path(tempfile.gettempdir()) / "voynich_prehled"
CACHE_SECONDS = 300
STATUSLESS_SECONDS = 1800
SINGLE_FETCHES = 3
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
    whose status had expired stayed unfinished here for hours while the store had them finished). Up to
    SINGLE_FETCHES due copies come one by one, more in one read of all checkpoints (341 were 8.5 MB in 0.23 s
    on 15 Oct 2026, cheaper than a few dozen requests).
    """
    jobs = [job for job in api.checkpoint_jobs() if job not in skip and is_job_name(job)]
    cached = {job: read_cached(cache_path(job)) for job in jobs}
    due = [job for job in jobs if cache_is_due(cache_path(job), cached[job], status_times.get(job, 0.0))]
    if len(due) > SINGLE_FETCHES:
        fresh = api.checkpoint_blobs()
    else:
        fresh = {job: blob for job in due if (blob := api.kv_get_bytes(f"voynich/checkpoint/{job}")) is not None}
    CHECKPOINT_CACHE.mkdir(parents=True, exist_ok=True)
    for job, blob in fresh.items():
        if job not in cached:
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


def print_overview(rows: list[Row], width: int) -> None:
    for line in overview_lines(rows, width):
        print(line)


def overview_lines(rows: list[Row], width: int) -> list[str]:
    """Narrow screen: the header, every running job under its machine, the queue, the results, the finished jobs
    waiting for their write-up last, all cut to the width."""
    lines = header_lines(rows) + job_blocks(rows, width) + [""] + result_lines(rows, width, rich=True) + finished_tail(rows, width)
    return [line[:width] for line in lines]


def finished_tail(rows: list[Row], width: int) -> list[str]:
    """The finished section closes the screen, one empty line above it."""
    finished = finished_lines(rows, width)
    return [""] + finished if finished else []


def screen_size() -> tuple[int, int]:
    """(columns, rows) of the terminal: from the controlling tty (watch pipes stdout, so stdout knows nothing),
    else COLUMNS and LINES, else a wide default."""
    import fcntl
    import struct
    import termios
    try:
        with open("/dev/tty") as tty:
            lines, cols, _, _ = struct.unpack("hhhh", fcntl.ioctl(tty, termios.TIOCGWINSZ, b"\0" * 8))
            if cols > 0 and lines > 0:
                return cols, lines
    except OSError:
        pass
    size = shutil.get_terminal_size((230, 50))
    return int(os.environ.get("COLUMNS", 0) or 0) or size.columns, int(os.environ.get("LINES", 0) or 0) or size.lines


JOB_COLUMN = 128


def print_columns(rows: list[Row], width: int, height: int) -> None:
    for line in column_lines(rows, width, height):
        print(line)


def column_lines(rows: list[Row], width: int, height: int) -> list[str]:
    """Wide screen, top to bottom: the header, the jobs, the results at full width below them, the finished jobs
    last. The jobs take the fullest form the height allows: three lines a job with long bars, else one line a job
    across the width, else one line a job in as many columns as needed."""
    head = header_lines(rows)
    tail = finished_tail(rows, width)
    rich, lean = result_lines(rows, width, rich=True), result_lines(rows, width, rich=False)
    full = job_blocks(rows, width)
    single = job_lines(rows, width)
    fits = lambda body, results: len(head) + len(body) + len(results) + len(tail) + 2 <= height
    if fits(full, rich):
        body, results = full, rich
    elif fits(single, rich):
        body, results = single, rich
    elif fits(single, lean):
        body, results = single, lean
    else:
        room = max(5, height - len(head) - len(lean) - len(tail) - 2)
        columns_by_width = max(1, width // (JOB_COLUMN + 3))
        n_columns = max(1, min(columns_by_width, -(-len(single) // room)))
        if n_columns == 1:
            body, results = single, lean
        else:
            narrow = job_lines(rows, JOB_COLUMN)
            per_column = -(-len(narrow) // n_columns)
            chunks = [narrow[i * per_column : (i + 1) * per_column] for i in range(n_columns)]
            body = [" │ ".join((c[k] if k < len(c) else "")[:JOB_COLUMN].ljust(JOB_COLUMN) for c in chunks).rstrip() for k in range(max(len(c) for c in chunks))]
            results = lean
    return head + body + [""] + results + tail


def job_blocks(rows: list[Row], width: int) -> list[str]:
    """The full form: under every machine what runs there right now, three lines a job (name, bar with times,
    hope) and one line a shard (what program it is on); a quiet job one line. Then the queue and the checkpoints
    no machine runs."""
    dead = dead_hosts(rows)
    alive = [r for r in rows if r.host not in dead and r.order in (0, 1)]
    bar_w = max(28, min(80, width - 100))
    lines, host = [], None
    for r in alive:
        if r.host != host:
            host = r.host
            lines.append(host_header(alive, host))
        if is_shard(r.name) and r.order == 0:
            lines.append(shard_line(r, 24, width))
        elif r.order == 0:
            marks, text = hope(r)
            whole = whole_job_left(r)
            times = f"běží {span(r.elapsed)} · zbývá {span(r.left)}" + (f" · celá úloha ~ {span(whole)}" if whole is not None and whole != r.left else "")
            lines.append(f"{human_name(r.name)}   ({r.name})")
            lines.append(f"   {r.phase_text[:34]:<34} {bar(r.pct, bar_w)} {r.pct:>3.0f} %   {times}")
            lines.append(f"   naděje {marks}  {text}")
        else:
            lines.append(f"  {human_name(r.name)}   ({r.name})  ·  ztichlo před {span(r.age)}, poslední stav: {r.phase_text or '?'}")
    return lines + waiting_lines(rows)


def finished_lines(rows: list[Row], width: int) -> list[str]:
    """Jobs that ended and wait for their verdict to be read and written up; shards are in the results instead,
    and the pieces of a run (one phase each, no verdict of their own) are one line per run."""
    done = [r for r in rows if r.order == 2 and not is_shard(r.name)]
    if not done:
        return []
    lines = [f"── hotovo, čeká na zápis: {len(done)} ──"]
    pieces: dict[str, int] = {}
    for r in done:
        m = PIECE.match(r.name)
        if m:
            pieces[m["base"]] = pieces.get(m["base"], 0) + 1
            continue
        marks, text = hope(r)
        lines.append(f"  {human_name(r.name)}   ({r.name})  ·  naděje {marks}  {text}"[:width])
    for base, n in sorted(pieces.items()):
        lines.append(f"  {human_name(base)}   ({base})  ·  hotových kusů {n}, verdikt v oddílu po kusech"[:width])
    return lines


def queue_families() -> str:
    """` (síto 1742, hrubá síla 1440 · odložených (skip) 3)` for the queue line of the header, from peek; empty without a store."""
    view = store()
    if view is None:
        return ""
    waiting = waiting_names(view)
    families = Counter(family_word(name) for name, _ in waiting)
    parked = sum(topic == "skipped" for _, topic in waiting)
    inside = by_count(families) + (f" · odložených (skip) {parked}" if parked else "")
    return f" ({inside})" if inside else ""


def waiting_lines(rows: list[Row]) -> list[str]:
    """
    The queue's waiting messages by family (read with peek, nothing taken), the unfinished checkpoints no machine
    runs by family, those of them no waiting message names, and the messages in flight that no in-flight record
    names (no runner will settle them; they come back only after their visibility timeout).
    """
    view = store()
    idle = [r.name for r in rows if r.order == 3]
    lines = []
    if view is not None:
        waiting = waiting_names(view)
        total = view.counts["ceka"]
        families = Counter(family_word(name) for name, _ in waiting)
        parked = sum(topic == "skipped" for _, topic in waiting)
    if idle:
        lines.append(f"── rozdělané checkpointy bez běžícího stroje: {by_count(Counter(family_word(name) for name in idle))} ──")
    if view is None:
        return lines

    queued = {name for name, _ in waiting}
    if len(waiting) == view.counts["ceka"]:
        lost = Counter(family_word(name) for name in idle if name not in queued)
        if lost:
            lines.append(f"── checkpointy bez zprávy ve frontě: {by_count(lost)} ──")
    if view.occupancy.orphans:
        lines.append(f"── v letu bez záznamu: {view.occupancy.orphans} (vrátit: lamac_api.py in-flight --put-back) ──")
    return lines


def waiting_names(view: StoreView) -> list[tuple[str, str]]:
    """(job name, topic) of every waiting message the peek returned."""
    from lamac_queue import job_name

    return [(job_name(shlex.split(m["content_str"] or "")), m["topic"]) for m in view.waiting]


def by_count(counts: Counter) -> str:
    """`teorie 16, hrubá síla 12`: most first, a tie alphabetically."""
    return ", ".join(f"{key} {n}" for key, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


def shard_line(r: Row, bar_w: int, width: int) -> str:
    """`síto řezy 2/3, střípek 37/120   49 % · programů 4 560/9 321 · zbývá 48m · k2 above sign = k2: ven · opiš
    značku`: the percent and the time left are the shard's (programs done of its programs), the program at the end
    is the one running now; whole, never cut (RemoteFox 14 Oct: the line must not end in the middle of the program)."""
    code = current_program(r)
    now = f" · {code} = {program_short(code)}" if code else (f" · {r.phase_text}" if r.phase_text else "")
    m = re.match(r"(?:sito|hruba) (\d+)/(\d+)", r.phase_text)
    programs = f" · programů {int(m.group(1)) - 1:,}/{int(m.group(2)):,}".replace(",", " ") if m else ""
    return f"  {shard_label(r.name):<30} {r.pct:3.0f} %{programs} · zbývá {short(r.left):>6}{now}"


def header_lines(rows: list[Row]) -> list[str]:
    dead = dead_hosts(rows)
    alive = [r for r in rows if r.host not in dead]
    lines = [f"{time.strftime('%H:%M:%S')}  běží {sum(r.order == 0 for r in alive)} · hotových, čeká na zápis {sum(r.order == 2 for r in alive if not is_shard(r.name))} · ztichlo {sum(r.order == 1 for r in alive)}   naděje: ○○○○ žádná · ●●●● velká · ···· neví"]
    q = queue_counts()
    if q:
        lines.append(f"   fronta: čeká {q['ceka']}{queue_families()} · v letu {q['bezi']} · výsledků k vyzvednutí {q['vysledky']} · DLQ {q['dlq']}" + ("   ← spadlé čekají na opravu" if q["dlq"] else ""))
    lines += machine_lines()
    lines += core_time_lines()
    for host, host_rows in dead.items():
        lines.append(f"   {host} vypadl: {len(host_rows)} úloh stojí, poslední stav před {span(max(r.age for r in host_rows if r.age is not None))}")
    return lines


def host_header(alive: list[Row], host: str) -> str:
    """`── t14 ──  běží 13: síto 12, teorie 1`."""
    running = [r for r in alive if r.host == host and r.order == 0]
    by_family = Counter(family_word(r.name) for r in running)
    kinds = ", ".join(f"{family} {n}" for family, n in sorted(by_family.items(), key=lambda kv: (-kv[1], kv[0])))
    return f"── {host} ──  běží {len(running)}" + (f": {kinds}" if kinds else "")


def job_lines(rows: list[Row], width: int) -> list[str]:
    """One line per job, grouped by machine; shards of the brute force and the sieve are on the right side."""
    bar_w = 16 if width < 200 else 24
    name_w = min(80, max(40, width - bar_w - 56 - 44))
    hope_w = max(30, width - name_w - bar_w - 56)
    dead = dead_hosts(rows)
    alive = [r for r in rows if r.host not in dead and r.order in (0, 1)]
    lines, host = [], None
    for r in alive:
        if r.host != host:
            host = r.host
            lines.append(host_header(alive, host))
        name = human_name(r.name)
        if is_shard(r.name) and r.order == 0:
            lines.append(shard_line(r, bar_w, width))
        elif r.order == 0:
            marks, text = hope(r)
            whole = whole_job_left(r)
            times = f"{short(r.elapsed):>6} / zbývá {short(r.left):>6}" + (f" / celá ~{short(whole):>6}" if whole is not None and whole != r.left else " " * 14)
            lines.append(f"  {name[:name_w]:<{name_w}} {bar(r.pct, bar_w)} {r.pct:3.0f} %  {times}  {marks} {text[:hope_w]}")
        else:
            lines.append(f"  {name[:name_w]:<{name_w}} ztichlo před {span(r.age)}, poslední stav: {r.phase_text or '?'}")
    return lines + waiting_lines(rows)


def result_lines(rows: list[Row], width: int, rich: bool = False) -> list[str]:
    """What the shards found so far, by family, each family opened by the sentence of what it computes."""
    lines = [f"── hrubá síla přes programy kola ──  {BRUTE_SENTENCE}"[:width]]
    shards = [r for r in rows if r.name.startswith("hruba_")] + put_aside_shards("hruba")
    dead = dead_hosts(rows)
    for line in brute_force_lines(shards, dead, with_shards=rich, width=width):
        lines += [part[:width] for part in line.split("\n")]
    lines.append("")
    lines.append(f"── síto programů kola ──  {SIEVE_SENTENCE}"[:width])
    lines += sieve_lines([r for r in rows if r.name.startswith("sito_") and not r.name.startswith("sito_plant_")] + put_aside_shards("sito"), width, top=5 if rich else 0)
    solver = [r for r in rows if r.name.startswith("solver_")]
    if solver:
        lines.append(f"── reverzní solver po střípcích ──  {SOLVER_SENTENCE}"[:width])
        lines += solver_lines(solver, width)
    pieces = piece_lines(rows, width)
    if pieces:
        lines.append(f"── teorie a jádra po kusech ──  {PIECES_SENTENCE}"[:width])
        lines += pieces
    for r in rows:
        if r.name.startswith("sito_plant_"):
            state = {0: "běží", 1: "ztichlo", 2: "hotovo", 3: "ve frontě"}.get(r.order, "?")
            lines.append(f"   zasazená šifra (integrační test, {r.name}): {state} · {r.sieve_meaning or 'zatím bez verdiktu'}"[:width])
    return lines


def solver_lines(rows: list[Row], width: int) -> list[str]:
    """One line per solver shard: its settings, its state, and the decision (finished) or the texts annealed so far."""
    lines = []
    for r in sorted(rows, key=lambda r: r.name):
        state = {0: "běží", 1: "ztichlo", 2: "hotovo", 3: "ve frontě"}.get(r.order, "?")
        decided = next((x["decision"]["text"] for x in r.records if isinstance(x.get("decision"), dict)), None)
        plant = next((x for x in r.records if x.get("text") == "plant"), None)
        meaning = decided + (f"; zasazená šifra {'drží' if plant.get('plant_holds') else 'NEDRŽÍ'}" if plant else "") if decided else r.sieve_meaning or "zatím nic"
        lines.append(f"   {human_name(r.name)}: {state} · {meaning}"[:width])
    return lines


PIECES_SENTENCE = "každá fáze × seed je vlastní úloha; z fáze platí nejlepší seed, verdikt jako u celého běhu (kontrola i s vráceným klíčem)"
PIECE = re.compile(r"^(?P<base>.+)_(?P<part>kontrola|rukopis)-(?P<phase>single|states|null\d+)(?:_s(?P<seed>\d+))?$")


def piece_lines(rows: list[Row], width: int) -> list[str]:
    """One line per run cut into pieces: pieces done, phases missing, and the verdict assembled from the best seed
    of every phase: the control as lamac.Job.verdict plus the key given back (key_back of kontrola:states), the
    manuscript as lamac.Job.verdict."""
    groups: dict[str, dict] = {}
    for r in rows:
        m = PIECE.match(r.name)
        if not m:
            continue
        g = groups.setdefault(m["base"], {"bits": {}, "key_back": {}, "phases": [], "floor": None, "pieces": 0, "done": 0})
        g["pieces"] += 1
        g["phases"] = g["phases"] or r.phases
        g["floor"] = g["floor"] if g["floor"] is not None else r.floor
        phase = f"{m['part']}:{m['phase']}"
        v = r.done.get(phase) if isinstance(r.done, dict) else None
        if not isinstance(v, dict) or "bits" not in v:
            continue
        g["done"] += 1
        if phase not in g["bits"] or v["bits"] < g["bits"][phase]:
            g["bits"][phase] = v["bits"]
            if phase == "kontrola:states":
                g["key_back"] = v.get("key_back", {})
    lines = []
    for base, g in sorted(groups.items()):
        expected = g["phases"] or sorted(g["bits"])
        missing = [p for p in expected if p not in g["bits"]]
        head = f"{base} · kusů hotovo {g['done']} z {g['pieces']}" + (f", chybí {', '.join(missing)}" if missing else ", všechny fáze")
        lines.append((head + " · " + " · ".join(piece_verdict(part, g, expected) for part in ("kontrola", "rukopis")))[:width])
    return lines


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


def sieve_lines(rows: list[Row], width: int, top: int = 0) -> list[str]:
    """Per cut: the bar over all programs, how many are sieved, measured and without a null, where the shards
    run; then how many programs beat their null, the best by gain and by book words, and the top programs in
    words. A program whose null failed (null_failed) is counted and never ranked. A program sieved by two shards
    (a coarse one and the fine one that completed its residue) counts once (15 Oct 2026: 101 %)."""
    by_cuts: dict[tuple[str, str, str], list[Row]] = {}
    for r in rows:
        m = SIEVE_NAME.match(r.name)
        by_cuts.setdefault((m.group(7) or "2", m.group(6) or "v1", m.group(5)) if m else ("2", "v1", "?"), []).append(r)
    lines = []
    for (measures, programs_list, cuts), rs in sorted(by_cuts.items(), key=lambda item: (-int(item[0][0]), item[0][1], item[0][2])):
        records = list({rec["program"]: rec for r in rs for rec in r.records}.values())
        measured = [rec for rec in records if "inside" in rec and not degenerate(rec)]
        ranked = [rec for rec in measured if not null_failed(rec)]
        total = SIEVE_PROGRAMS.get(programs_list, PROGRAMS_TOTAL)
        progress = len(records) / total
        label = cuts.replace("-", " + ").replace("23", "2/3").replace("12", "1/2").replace("34", "3/4")
        if programs_list != "v1":
            words = SIEVE_LIST_WORDS.get(programs_list)
            label += f" (seznam {programs_list}" + (f": {words})" if words else ")")
        label += f" [měření m{measures}]"
        running_hosts = Counter(r.host for r in rs if r.order == 0)
        where = " · běží " + ", ".join(f"{h} {n}" for h, n in sorted(running_hosts.items())) if running_hosts else " · neběží"
        lines.append(f"   řezy {label:<11} " + f"{bar(100 * progress, 20)} {100 * progress:3.0f} %  programů {len(records):,} z {total:,} · zdegenerovaných {sum(1 for rec in records if degenerate(rec)):,} · s mírami {len(measured):,} · nula selhala u {len(measured) - len(ranked):,}".replace(",", " ") + where)
        if not ranked:
            lines.append("      zatím nic s platnou nulou")
            continue
        over = sum(1 for rec in ranked if rec["gain"] > 0)
        best_gain = max(ranked, key=lambda rec: (rec["gain"], rec["known_share"] - rec["null_known_share"]))
        lines.append(f"      nad nulou {over} z {len(ranked)} · nejlepší zisk {best_gain['gain']:+d} měr ({best_gain['inside']}/36 proti {best_gain['null_inside']}): {best_gain['program']}"[:width])
        worded = [rec for rec in ranked if not null_wordless(rec)]
        if not worded:
            lines.append(f"      slova knihy: nula bez slov knihy u všech {len(ranked)}, odstup se nedá měřit")
            continue
        best_known = max(worded, key=lambda rec: (rec["known_share"] - rec["null_known_share"], rec["gain"]))
        lines.append(f"      slova knihy nejvíc nad nulou {100 * (best_known['known_share'] - best_known['null_known_share']):+.1f} b. ({best_known['known_share']:.1%} proti {best_known['null_known_share']:.1%}): {best_known['program']}   (nula bez slov knihy u {len(ranked) - len(worded)}, ty se neřadí)"[:width])
        if top:
            lines.append("      nejlepších podle slov knihy nad nulou (●●●● ≥ 20 b., ●●●○ ≥ 10, ●●○○ ≥ 5, ●○○○ > 0):")
            for rec in sorted(worded, key=lambda rec: (-(rec["known_share"] - rec["null_known_share"]), -rec["gain"]))[:top]:
                delta = 100 * (rec["known_share"] - rec["null_known_share"])
                level = 4 if delta >= 20 else 3 if delta >= 10 else 2 if delta >= 5 else 1 if delta > 0 else 0
                lines.append(f"      {balls(level)}  slova knihy {rec['known_share']:5.1%} (nula {rec['null_known_share']:5.1%}, {delta:+5.1f} b.) · měr {rec['inside']:2d}/36 (nula {rec['null_inside']:2d}) · rámy ×{rec['frames_ratio']:.2f} · krytí {rec['cover']:3.0%}   {rec['program']}"[:width])
                lines.append(f"            = {program_words(rec['program'])}"[:width])
            lines.append("")
    return lines or ["   zatím nic"]


def hope(r: Row) -> tuple[str, str]:
    """Four balls (○○○○ none to ●●●● big, ···· unknown) and one sentence: what the job says about the Voynich text, now."""
    v = r.verdict
    piece = PIECE.match(r.name)
    if piece:
        return piece_hope(r, piece["part"], piece["phase"], piece["seed"])
    if r.name.startswith("solver_"):
        return balls(None), r.sieve_meaning or "solver žíhá tabulku receptů; verdikt až po rukopisu a obou nulách"
    if r.name.startswith("sito_"):
        meaning = r.sieve_meaning or "síto šifruje a měří; verdikt až ze žebříčku (zisk nad nulou, slova knihy)"
        return balls(None), meaning
    if "KONTROLA neprošla" in v:
        return balls(0), "žádná: lamač by tuhle šifru ani nenašel, výsledek na rukopisu neříká nic"
    if "stavy nesou klíč" in v:
        return balls(4), "VELKÁ: stavy nesou klíč, čti klíče a řádky ve výpisu"
    if "něco tam je" in v:
        return balls(2), "malá: něco tam je, jestli šifra nebo jen nakreslené stavy, řekne silnější nula"
    if "kolo čtení zhoršuje" in v:
        return balls(0), "žádná: s kolem čte hůř než bez něj" + (f" ({r.single:.2f} bez, {r.states:.2f} s kolem)" if r.single is not None and r.states is not None else "")
    if "tahle šifra to není" in v:
        return balls(0), "žádná: tahle šifra to není"
    if "nerozhodnuto" in v:
        return balls(1), "nejasná: slabý rozdíl proti nulám"

    control = "kontrola prošla, " if "KONTROLA prošla" in v else ""
    if r.live_part != "rukopis":
        return balls(None), control + "zkouší sama sebe; jestli by šifru vůbec našla, řekne až po kontrole"
    if is_wheel(r.name) and r.single is not None and r.best is not None and r.best > r.single + 0.1:
        return balls(0), control + f"zatím žádná: s kolem čte hůř než bez něj ({r.single:.2f} bez, {r.best:.2f} s kolem)"
    if r.states is not None and r.nulls:
        gain = sum(r.nulls) / len(r.nulls) - r.states
        level, word = (1, "slabá") if gain < 0.1 else (3, "je")
        return balls(level), control + f"zatím {word}: nad nulou o {gain:+.2f} bitu ({len(r.nulls)} nuly ze 3)"
    if r.best is not None:
        return balls(None), control + f"zatím nic: počítá klíče po stavech, nejlepší {r.best:.2f}" + (f", cíl ≤ {r.goal:.2f}" if r.goal is not None else "")
    return balls(None), control + "zatím nic k posouzení"


def piece_hope(r: Row, part: str, phase: str, seed: str | None) -> tuple[str, str]:
    """One piece of a run (one phase, one seed) has no verdict of its own; the balls say how close its best bits are
    to the control's goal (floor + 0.25) on the way from a random key, and the text names the piece and its bits.
    A manuscript piece says only its bits: its verdict needs the null pieces, assembled in the pieces section."""
    label = {"single": "jeden klíč", "states": "klíče po stavech"}.get(phase, "nula " + phase[4:])
    who = f"{'kontrola' if part == 'kontrola' else 'rukopis'}, {label}" + (f", seed {seed}" if seed is not None else "")
    if r.best is None or r.order != 0:
        return balls(None), f"{who}: bity ještě nehlásí" if r.order == 0 else f"{who}: hotovo, verdikt v oddílu po kusech"
    if part == "kontrola" and r.goal is not None and r.start_bits is not None and r.start_bits > r.goal:
        reached = (r.start_bits - r.best) / (r.start_bits - r.goal)
        level = 4 if r.best <= r.goal else max(0, min(3, int(4 * reached)))
        return balls(level), f"{who}: nejlepší {r.best:.2f} bitu, cíl ≤ {r.goal:.2f}" + (" (dosažen)" if level == 4 else "")
    return balls(None), f"{who}: nejlepší {r.best:.2f} bitu; verdikt až proti nule v oddílu po kusech"


def balls(level: int | None) -> str:
    """0 to 4 filled balls; None = not known yet."""
    if level is None:
        return "····"
    return "●" * level + "○" * (4 - level)


def whole_job_left(r: Row) -> float | None:
    """Minutes to the end of the job: the rest of this phase plus the phases to come times a phase's length."""
    if r.phase_k is None or r.left is None:
        return None
    if r.name.startswith(("sito_", "hruba_")):
        return r.left
    phases_left = r.phase_n - r.phase_k
    if r.done_seconds:
        phase_minutes = sum(r.done_seconds) / len(r.done_seconds) / 60
    elif 0 < r.pct < 100:
        phase_minutes = r.left / (1 - r.pct / 100)
    else:
        return None
    return r.left + phases_left * phase_minutes


def bar(pct: float, width: int = BAR) -> str:
    full = int(round(pct / 100 * width))
    return "█" * full + "░" * (width - full)


def short(minutes: float | None) -> str:
    """`2h23m`, `41m`, `3d2h` for the one-line form."""
    if minutes is None:
        return "?"
    if minutes < 60:
        return f"{minutes:.0f}m"
    hours, rest = divmod(minutes, 60)
    if hours < 24:
        return f"{hours:.0f}h{rest:02.0f}m"
    days, hours = divmod(hours, 24)
    return f"{days:.0f}d{hours:.0f}h"


def span(minutes: float | None) -> str:
    if minutes is None:
        return "?"
    if minutes < 60:
        return f"{minutes:.0f} min"
    hours, rest = divmod(minutes, 60)
    if hours < 24:
        return f"{hours:.0f} h {rest:.0f} min"
    days, hours = divmod(hours, 24)
    return f"{days:.0f} d {hours:.0f} h"


def dead_hosts(rows: list[Row]) -> dict[str, list[Row]]:
    """Hosts whose every job went quiet hours ago: the machine is gone, not the jobs."""
    by_host: dict[str, list[Row]] = {}
    for r in rows:
        by_host.setdefault(r.host, []).append(r)
    return {host: rs for host, rs in by_host.items() if rs and all(r.order == 1 and (r.age or 0) > DEAD_MINUTES for r in rs)}


KNOWN_MACHINES = ("rpi5", "vps", "rfoxstaging", "shoggden", "t14", "rfoxplayground", "bherzet")


HOST_WIDTH = 14


def machine_lines() -> list[str]:
    """The latest bundle, then one line per machine from the store: alive with its code, slots and memory, or
    silent (no runner, or dead)."""
    view = store()
    if view is None:
        return []
    hosts = sorted(set(KNOWN_MACHINES) | set(view.machines) | set(view.api.kv_get("voynich/hosts") or []) | set(view.occupancy.by_host), key=host_order)
    latest = latest_release(view.latest)
    lines = [f"   {'code':<{HOST_WIDTH}} latest {latest} ({view.latest['version']})"] if latest else []
    lines += [machine_line(host, view.machines.get(host), time.time(), view.occupancy.on(host), latest) for host in hosts]
    busy, slots, alive = pool_cores(view.machines, view.occupancy)
    return lines + [f"   {'celkem':<{HOST_WIDTH}} počítá {busy} jader z {slots} na {alive} strojích"]


def core_time_lines() -> list[str]:
    """The pool's core-hours today and in all, from rfox_api's metrics; nothing without data or API."""
    from lamac_metrics import core_hours

    core = pool_core_time()
    if core is None:
        return []
    today, total = (f"{core_hours(value):.1f}".replace(".", ",") for value in (core.today, core.total))
    return [f"   {'výpočetní čas':<{HOST_WIDTH}} dnes {today} jádro-hodin · celkem {total}"]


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


def machine_line(host: str, beat: dict | None, now: float, count: int | None = None, latest: str | None = None) -> str:
    """
    One machine from its beat record: its code (`t14 (v37)`, marked when it is not the latest), its running
    jobs (the records' count when given, the beat's own as a check) and slots and cores (or paused), free
    memory, age of the beat, niceness.
    """
    if not beat:
        return f"   {host:<{HOST_WIDTH}} nehlásí se (runner neběží, nebo stroj spadl)" + (f" · podle záznamů běží {count}" if count else "")

    running = beat["running"] if count is None else count
    check = f" (stroj hlásí {beat['running']})" if count is not None and reported_differs(beat, count) else ""
    load = "pozastaven" if beat.get("state") == "paused" else f"běží {running}/{beat['slots']}{check}" + (f" · jader {beat['cores']}" if beat.get("cores") else "")
    label = f"{host} ({code_label(beat)})" if latest or beat.get("release") or beat.get("version") else host
    behind = f" · ≠ latest {latest}" if behind_latest(beat, latest) else ""
    return f"   {label:<{HOST_WIDTH}} {load} · volná paměť {beat['available_mb'] / 1024:.1f} GB · hlásí se před {max(0, now - beat['time']):.0f} s" + (f" · nice {beat['nice']}" if beat.get("nice") is not None else "") + behind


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


def queue_counts() -> dict:
    """The queues of rfox_api (waiting, running, results unread, DLQ, per topic); empty without the API."""
    view = store()
    return view.counts if view is not None else {}


def put_aside_shards(family: str) -> list[Row]:
    """Shards already written up (checkpoints/zpracovano, stare), brute force and sieve: finished, they still count
    in the bars. Archived copies of a retired run carry a prefix (`resplit_`, `old_`) and are not shards."""
    rows = []
    for folder in ("zpracovano", "stare"):
        for path in sorted((DATA / "checkpoints" / folder).glob(f"{family}_*.json")):
            if path.stem.startswith("sito_plant_"):
                continue
            row = Row(path.stem, order=2)
            row.records = json.loads(path.read_text()).get("records", [])
            rows.append(row)
    return rows


def brute_force_lines(shards: list[Row], dead: dict[str, list[Row]], with_shards: bool = False, width: int = 120) -> list[str]:
    """One line per language: the shards' bar, the programs annealed, how many beat no wheel, the hope; with
    with_shards a line and a bar for every shard that runs or stands (waiting ones are only counted). Of a
    language split more than one way (coarse shards re-split, lamac_hruba_resplit.py) only the finest split
    counts: it carries every record of the coarser one."""
    by_lang: dict[str, list[Row]] = {}
    for r in shards:
        by_lang.setdefault(lang_of(r.name), []).append(r)

    lines = []
    for lang, all_rs in sorted(by_lang.items()):
        total = max(split_of(r.name) for r in all_rs)
        rs = [r for r in all_rs if split_of(r.name) == total]
        done = [r for r in rs if r.order == 2]
        running = [r for r in rs if r.order == 0]
        stalled = [r for r in rs if r.order == 1]
        waiting = [r for r in rs if r.order == 3]
        records = [rec for r in rs for rec in r.records if "skipped" not in rec]
        better = sum(1 for rec in records if rec["vs_single"] > 0 and rec["gain"] > 0)
        best = max((min(rec["gain"], rec["vs_single"]) for rec in records), default=None)
        per_shard = PROGRAMS_TOTAL // total
        progress = len(done) + sum(min(1.0, len(r.records) / per_shard) for r in rs if r.order != 2)
        hosts = ", ".join(sorted({r.host for r in stalled if r.host in dead}))
        state = f"{len(done)}/{total} střípků hotovo · běží {len(running)}" + (f" · stojí {len(stalled)}" + (f" ({hosts} vypadl)" if hosts else "") if stalled else "") + (f" · čeká {len(waiting)}" if waiting else "")
        numbers = f"prožíháno {len(records):,}".replace(",", " ") + f" · lepší než bez kola {better}" + (f" · nejlepší {best:+.2f}" if best is not None else "")
        word = "je co číst, pusť lamac_hruba_rank.py" if better else ("žádná: každý program čte hůř než bez kola" if records else "zatím nic")
        lines.append(f"   {LANGUAGE_NAMES.get(lang, lang):<24} {bar(100 * progress / total)} {state}\n   {'':<24} {numbers}   naděje: {word}")
        if with_shards:
            lines += packed(shard_lines(rs, total, "hruba"), width)
    return lines


def split_of(name: str) -> int:
    """The number of shards in a shard's name (`hruba_3of480_latin` -> 480)."""
    return int(re.search(r"of(\d+)_", name).group(1))


def shard_lines(rs: list[Row], total: int, family: str) -> list[str]:
    """A bar for every shard that runs or stands: programs done against the shard's share, the machine."""
    out = []
    for r in sorted((r for r in rs if r.order in (0, 1)), key=lambda r: int(re.search(rf"{family}_(\d+)of", r.name).group(1))):
        done_all = len(r.records)
        expected_all = PROGRAMS_TOTAL // int(re.search(r"of(\d+)_", r.name).group(1))
        shard_no = int(re.search(rf"{family}_(\d+)of", r.name).group(1)) + 1
        out.append(f"střípek {shard_no:>2}/{total} {bar(100 * min(1.0, done_all / expected_all), 16)} {100 * done_all / expected_all:3.0f} % {done_all:>5,}/{expected_all:,} {'běží' if r.order == 0 else 'stojí'} @{r.host:<11}".replace(",", " "))
    return out


def packed(items: list[str], width: int, cell: int = 72) -> list[str]:
    """Short lines side by side, as many per line as the width takes."""
    per_line = max(1, (width - 6) // (cell + 2))
    return ["      " + "  ".join(item[:cell].ljust(cell) for item in items[i : i + per_line]).rstrip() for i in range(0, len(items), per_line)]


FAMILIES = ("teorie_", "hruba_", "sito_", "sitostav_", "solver_", "f66r_", "jadro_", "kolo_", "prstenec", "slovo_", "slozeny_", "jednotky_", "table_", "states64_", "states144_", "position_", "page_")


def is_job_name(name: str) -> bool:
    """A checkpoint of a breaker family; anything else in checkpoints/ (a stray test file) is not shown."""
    return name.startswith(FAMILIES)


def human_name(name: str) -> str:
    """The job in Czech words: the family, its settings, the language."""
    lang = lang_of(name)
    language = LANGUAGE_NAMES.get(lang, lang)
    extras = []
    if name.endswith("_kontrola"):
        extras.append("jen kontrola")
    if name.endswith("_rukopis"):
        extras.append("jen rukopis")
    if "_cap6" in name:
        extras.append("homofony 6")
    if "_tie0" in name:
        extras.append("klíč volný per stav")
    if "_nullclass" in name:
        extras.append("nula drží třídu slova")
    if "_ctext_" in name:
        extras.append("kontrola z jiného žánru")
    if "_ee" in name:
        extras.append("lavice jako e e")
    tail = f", {language}" + (f" ({', '.join(extras)})" if extras else "")

    m = re.match(r"jadro_(letter|syllable)_", name)
    if m:
        return f"jádro slova → {'písmeno' if m.group(1) == 'letter' else 'slabika'}" + tail
    m = re.match(r"teorie_o(\d)_v(\d+)_(pageline|page|line)(_proj)?(?:_(?!s\d+_)([a-z][a-z0-9]*?))?(?:_s(\d+))?_" + lang, name)
    if m:
        side = "řada sedmnácti" if m.group(1) == "2" else "kruh 4"
        written = {"1": "1", "3": "3", "13": "1 i 3"}[m.group(2)]
        turning = {"line": "řádek", "page": "stránka", "pageline": "stránka + řádek"}[m.group(3)]
        sample = f", {m.group(6)} stránek" if m.group(6) else ""
        return f"stroj z teorie: otevřená strana {side}, psaný prstenec {written}, otočení per {turning}{sample}" + tail
    m = SOLVER_NAME.match(name)
    if m:
        cuts = m.group(1).replace("-", " + ").replace("23", "2/3").replace("12", "1/2").replace("34", "3/4")
        return f"reverzní solver {m.group(4)}, řezy {cuts}, lavice {m.group(2)}, seznam {m.group(3)}, seed {m.group(5)}" + (f" ({m.group(6)})" if m.group(6) else "")
    m = re.match(r"hruba_(\d+)of(\d+)_", name)
    if m:
        return f"hrubá síla přes programy kola, střípek {int(m.group(1)) + 1}/{m.group(2)}" + tail
    m = SIEVE_NAME.match(name)
    if m and not m.group(1):
        cuts = m.group(5).replace("-", " + ").replace("23", "2/3").replace("12", "1/2").replace("34", "3/4")
        return f"síto programů kola (šifruj a změř), řezy {cuts}, střípek {int(m.group(2)) + 1}/{m.group(3)}" + (f", seznam {m.group(6)}" if m.group(6) else "") + (f", měření m{m.group(7)} (obě strany v abecedě kola)" if m.group(7) else "") + tail
    m = re.match(r"kolo_(shift|facing)_step(x|\d+)(_row12s)?(?:_(line|page|pageline))?_", name)
    if m:
        mode = "otočení" if m.group(1) == "shift" else "proti sobě"
        step = "krok hledaný" if m.group(2) == "x" else f"krok {m.group(2)}"
        turning = {"line": "řádek", "page": "stránka", "pageline": "stránka + řádek", None: "stav slova"}[m.group(4)]
        row12 = ", dvanácté místo s" if m.group(3) else ""
        return f"kolo řada → řada, {mode}, {step}, otočení per {turning}{row12}" + tail
    m = re.match(r"prstenec(1|3|13)(_pageline)?_", name)
    if m:
        written = {"1": "1", "3": "3", "13": "1 i 3"}[m.group(1)]
        return f"dvojník na kole 4, psaný prstenec {written}, otočení per {'stránka + řádek' if m.group(2) else 'řádek'}" + tail
    if name.startswith("slovo_"):
        return "slovo = písmeno" + tail
    if name.startswith("slozeny_"):
        return "složený stroj z prstenců" + tail
    if name.startswith("jednotky_"):
        return "jednotky z více glyfů" + tail
    if name.startswith("table_"):
        return f"kolo jako tabulka pravidel ({name[6:]})"
    m = re.match(r"(states64|states144|position|page)_", name)
    if m:
        state = {"states64": "64 stavů slova", "states144": "144 stavů slova", "position": "místo ve slově", "page": "stránka"}[m.group(1)]
        return f"klíč podle stavu: {state}" + tail
    return name


def print_table(rows: list[Row], bits_too: bool) -> None:
    width = max(len(r.name) for r in rows) if rows else 20
    print(f"{time.strftime('%H:%M:%S')}  úloh {len(rows)}: běží {sum(r.order == 0 for r in rows)}, hotovo {sum(r.order == 2 for r in rows)}, ztichlo {sum(r.order == 1 for r in rows)}\n")
    print("jazykovost: 0 % = text bez struktury, 100 % = skutečný text jazyka (přes 100 % = modelu se to líbí víc než skutečná ukázka, u latiny a němčiny běžné);")
    print("zisk = stavy − nuly v procentních bodech; slovník = podíl rozluštěného textu ve skutečných slovech; klíč vrácen = písmen kontroly správně\n")
    bits_head = f" {'jeden':>5} {'stavy':>5} {'nuly':>17}" if bits_too else ""
    print(f"{'úloha':<{width}}  {'kde':<12} {'stav':<30} {'bez kola':>8} {'stavy':>6} {'nuly':>6} {'zisk':>6} {'slovník':>8} {'klíč vrácen':>11} {'šance':>6}{bits_head}  verdikt")
    host = None
    for r in rows:
        if r.host != host:
            host = r.host
            print(f"\n── {host} ──  běží {sum(1 for x in rows if x.host == host and x.order == 0)}, hotovo {sum(1 for x in rows if x.host == host and x.order == 2)}")
        bits = f" {fmt(r.single):>5} {fmt(r.states):>5} {' '.join(f'{b:.2f}' for b in r.nulls) or '-':>17}" if bits_too else ""
        print(f"{r.name:<{width}}  {r.host:<12} {r.state[:30]:<30} {pct(r.pct_single):>8} {pct(r.pct_states):>6} {pct(r.pct_nulls):>6} {pct(r.pct_gain, '+'):>6} {pct(None if r.lexicon is None else r.lexicon * 100):>8} {pct(r.cells):>11} {('-' if r.score is None else f'{r.score:.0f}'):>6}{bits}  {r.verdict}")


def put_aside(name: str, api: Api | None = None) -> None:
    """One job put aside, see put_aside_jobs."""
    put_aside_jobs([name], api)


def put_aside_jobs(names: list[str], api: Api | None = None) -> None:
    """
    Written-up jobs out of the overview: their checkpoints and status files into zpracovano/, and only the jobs
    whose checkpoint lies there are deleted from the store. A job with no checkpoint here or in the store is
    neither moved nor deleted (15 Oct 2026: the old order deleted 23 finished sieve shards from the store that
    had no local copy). Any number of jobs costs two requests: the store's checkpoints read in one go, the
    jobs' keys deleted in one (until 16 Oct 2026 five requests a job, one after another).
    """
    from lamac_api import Api
    from lamac_api import fetch_checkpoints

    if api is None:
        api = Api.from_config_or_none()
    missing = {name for name in names if not (DATA / "checkpoints" / "zpracovano" / f"{name}.json").exists()}
    remote = fetch_checkpoints(api, missing) if api is not None else {}
    aside = [name for name in names if move_aside(name, remote.get(name))]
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


def host_from_queues(name: str) -> str:
    """The machine whose jobs file lists the job (for statuses written before the hostname was added)."""
    from lamac_queue import job_name
    for key, host in QUEUE_HOSTS.items():
        path = DATA / f"lamac_jobs_{key}.txt"
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and job_name(shlex.split(line)) == name:
                return host
    return "?"


def anchors(lang: str) -> tuple[float, float]:
    """(100 %, 0 %) in bits: the language model on its own held-out text, and on that text shuffled; cached."""
    cache = json.loads(FLOORS.read_text()) if FLOORS.exists() else {}
    if lang not in cache:
        from language_model import Language
        from language_model import shuffled
        model = Language(lang, "medieval")
        text = model.control(20000, random.Random(1))
        cache[lang] = [model.bits(text), model.bits(shuffled(text, random.Random(2)))]
        FLOORS.write_text(json.dumps(cache, indent=1))
    top, bottom = cache[lang]
    return top, bottom


def percent(bits: float | None, top: float, bottom: float) -> float | None:
    if bits is None:
        return None
    return (bottom - bits) / (bottom - top) * 100


def lang_of(name: str) -> str:
    for token in name.split("_"):
        if token in LANGS:
            return token
    return "ofr"


def pct(value: float | None, sign: str = "") -> str:
    return "-" if value is None else f"{value:{sign}.0f} %"


def merged(rows: list[Row]) -> list[Row]:
    """The control and the manuscript of one variant as one row: the test of the breaker and the result on the
    Voynich text in one sentence."""
    by_name = {r.name: r for r in rows}
    out, used = [], set()
    for r in rows:
        if r.name in used:
            continue
        base = re.sub(r"_(kontrola|rukopis)$", "", r.name)
        control = by_name.get(f"{base}_kontrola")
        manuscript = by_name.get(f"{base}_rukopis") or (by_name.get(base) if base != r.name else None)
        if r.name.endswith("_kontrola") and manuscript is not None:
            used.update({r.name, manuscript.name})
            out.append(join(manuscript, r))
        elif r.name.endswith("_rukopis") and control is not None:
            used.update({r.name, control.name})
            out.append(join(r, control))
        else:
            used.add(r.name)
            out.append(r)
    return out


def join(manuscript: Row, control: Row) -> Row:
    """The manuscript row carrying the control's cells and test sentence; the state shows both jobs."""
    row = manuscript
    row.name = re.sub(r"_rukopis$", "", row.name)
    row.cells = control.cells
    row.state = f"{row.state}; zkouška: {control.state}"[:30]
    test = control.verdict.split("  ")[0] if control.verdict else "KONTROLA běží"
    own = [p for p in row.verdict.split("  ") if p.startswith("VOYNICH")]
    row.verdict = "  ".join([test] + own)
    if control.order == 2 and row.order == 2:
        row.order = 2
    elif row.order == 2 or control.order == 2:
        row.order = 0
    return row


def host_order(host: str) -> tuple[int, str]:
    """Machines by slots, the biggest pool first, the name as the tie-breaker; a silent machine (no beat) last.
    The order is stable between refreshes, so the screen does not jump (RemoteFox 15 Oct 2026)."""
    view = store()
    beat = (view.machines.get(host) if view else None) or {}
    return (-int(beat.get("slots") or 0), host)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--put-aside", nargs="*", help="jobs read and written up: their checkpoint and status go to zpracovano/ and leave the overview; the run files stay")
    p.add_argument("--table", action="store_true", help="the old table of percentages instead of the blocks")
    p.add_argument("--bits", action="store_true", help="with --table: show the raw bits beside the percentages")
    p.add_argument("--stale", type=int, default=9, help="minutes after which a status without progress counts as quiet")
    p.add_argument("--width", type=int, default=None, help="columns of the screen (job columns from 200 up); default from the terminal")
    p.add_argument("--height", type=int, default=None, help="rows of the screen (how many job columns are needed); default from the terminal")
    return p.parse_args()


def describe(name: str, saved: dict | None, stale_minutes: int, remote: dict | None = None, held: dict | None = None, remote_known: bool = False) -> Row:
    row = Row(name)
    checkpoint = DATA / "checkpoints" / f"{name}.json"
    if saved is None:
        row.state, row.order, row.verdict = "checkpoint poškozen (JSON), čeká na opravu kopie", 1, ""
        return row
    done = saved.get("done", {})
    row.records = saved.get("records", [])
    row.done, row.floor, row.phases = done, saved.get("floor"), saved.get("phases", [])
    part = "rukopis" if any(k.startswith("rukopis:") for k in done) or saved.get("phase", {}) and saved["phase"]["name"].startswith("rukopis") else "kontrola"
    if "rukopis:states" in done or any(k.startswith("rukopis:null") for k in done):
        part = "rukopis"
    row.live_part = part
    control = numbers(done, "kontrola")
    manuscript = numbers(done, "rukopis")
    live = manuscript if part == "rukopis" else control
    row.single, row.states, row.nulls = live
    row.done_seconds = [v["seconds"] for v in done.values() if isinstance(v, dict) and "seconds" in v]
    status = DATA / "lamac_status" / f"{row.name}.txt"
    row.age = (time.time() - status.stat().st_mtime) / 60 if status.exists() else None
    text = status.read_text() if status.exists() else ""
    if remote and (row.age is None or (time.time() - remote["time"]) / 60 < row.age):
        row.age, text = (time.time() - remote["time"]) / 60, remote["text"]
    moved = DATA / "lamac_status" / "hotovo" / f"{row.name}.txt"
    host = HOST.search(text) or HOST.search(moved.read_text() if moved.exists() else "")
    row.host = host.group(1) if host else (remote or {}).get("host") or (held or {}).get("host") or host_from_queues(row.name)
    read_progress(row, text)
    if saved.get("finished"):
        row.order, row.state = 2, "hotovo"
    elif held is None and remote_known:
        row.order, row.state, row.phase_text = 3, "ve frontě, čeká na stroj", "ve frontě, čeká na stroj"
    elif row.age is not None and row.age < stale_minutes:
        row.state = f"{row.phase_text} {row.pct:.0f}%, {span(row.left)}" if row.phase_k else "běží"
    elif held and held.get("fresh"):
        row.state, row.phase_text, row.age = "běží (bez stavu)", "běží, stav ještě nepíše", 0.0
        shard_progress_from_checkpoint(row)
    else:
        row.order, row.state = 1, f"ztichlo před {row.age:.0f} min" if row.age is not None else "bez stavu"
    plain, cells, lexicon = run_file_plain(row.name)
    row.cells, row.lexicon = cells, lexicon
    row.gain, row.verdict = judge(row.name, control, manuscript, plain, cells)
    row.score = score_of(row.name, control, manuscript)
    row.gauge = gauge_of(row, text)
    top, bottom = anchors(lang_of(row.name))
    if live is control and plain is not None:
        bottom = bottom * plain / top
        top = plain
    row.pct_single = percent(row.single, top, bottom) if is_wheel(row.name) else None
    row.pct_states = percent(row.states, top, bottom)
    row.pct_nulls = percent(sum(row.nulls) / len(row.nulls), top, bottom) if row.nulls else None
    if row.pct_states is not None and row.pct_nulls is not None:
        row.pct_gain = row.pct_states - row.pct_nulls
    return row


def shard_progress_from_checkpoint(row: Row) -> None:
    """A shard (sieve, brute force) that writes no status yet: its progress from the records of its checkpoint,
    the programs done against the programs of the shard, the time from the seconds the records carry."""
    m = re.match(r"(?:sito|hruba)_(\d+)of(\d+)_", row.name)
    if not m or not row.records:
        return
    sieve = SIEVE_NAME.match(row.name)
    expected = (SIEVE_PROGRAMS.get(sieve.group(6) or "v1", PROGRAMS_TOTAL) if sieve else PROGRAMS_TOTAL) // int(m.group(2))
    done = len(row.records)
    seconds = [r.get("seconds", 0) for r in row.records if "seconds" in r]
    row.pct = min(100.0, 100.0 * done / max(1, expected))
    row.phase_k, row.phase_n = 1, 1
    row.phase_text = f"programů {done:,}/{expected:,}".replace(",", " ")
    if seconds:
        row.elapsed = sum(seconds) / 60
        row.left = (expected - done) * (sum(seconds) / len(seconds)) / 60


def read_progress(row: Row, status_text: str) -> None:
    """The live numbers of the status head and gauge into the row: phase, percent, times, best bits, goal."""
    m = PROGRESS.search(status_text)
    if m:
        part, k, n, label, pct_, speed, left, elapsed, stamp = m.groups()
        row.phase_k, row.phase_n = int(k), int(n)
        row.phase_text = f"{part} {k}/{n} · {label}"
        row.pct = float(pct_)
        row.speed = float(speed.replace(",", ""))
        row.left = None if left == "?" else float(left)
        row.elapsed = float(elapsed)
        row.stamp = stamp
    g = GAUGE.search(status_text)
    if g:
        row.floor, row.start_bits, row.now, row.best = (float(v) for v in g.groups())
    goal = GOAL.search(status_text)
    if goal:
        row.goal = float(goal.group(1))
    meaning = re.search(r"co to znamená: (.+)", status_text)
    if meaning:
        row.sieve_meaning = meaning.group(1).strip()


def gauge_of(row: Row, status_text: str) -> str:
    """Running: the floor and the random key of the status with ● best and ○ now. Done: · one key, ● keys by
    state and ○ every null on one axis from the lowest to the highest of them."""
    if row.order == 0:
        m = GAUGE.search(status_text)
        if not m:
            under = re.search(r"teď ([\d.]+)\s+nejlepší ([\d.]+)\s+POD DNEM ([\d.]+)", status_text)
            return f"pod dnem {under.group(3)}: teď {under.group(1)}, nejlepší {under.group(2)}" if under else ""
        floor, start, now, best = (float(v) for v in m.groups())
        return axis(floor, start, [(best, "●"), (now, "○")])
    values = [(row.single, "·"), (row.states, "●")] + [(b, "○") for b in row.nulls]
    values = [(v, mark) for v, mark in values if v is not None]
    if len(values) < 2:
        return ""
    low, high = min(v for v, _ in values), max(v for v, _ in values)
    return axis(low, high, values)


def axis(low: float, high: float, marks: list[tuple[float, str]]) -> str:
    span_ = max(0.05, high - low)
    cells = [" "] * WIDTH
    for value, mark in marks:
        i = int(round((value - low) / span_ * (WIDTH - 1)))
        cells[max(0, min(WIDTH - 1, i))] = mark
    return f"{low:.2f} ├{''.join(cells).replace(' ', '─')}┤ {high:.2f}"


def numbers(done: dict, part: str) -> tuple[float | None, float | None, list[float]]:
    single = done.get(f"{part}:single", {}).get("bits")
    states = done.get(f"{part}:states", {}).get("bits")
    nulls = [v["bits"] for k, v in sorted(done.items()) if k.startswith(f"{part}:null")]
    return single, states, nulls


def run_file_plain(name: str) -> tuple[float | None, int | None, float | None]:
    """The plain-text bits, the share of planted cells recovered and the lexicon share, from the run file."""
    path = DATA / f"lamac_{name}_run.txt"
    if not path.exists():
        return None, None, None
    text = path.read_text(errors="replace")
    plain = PLAIN.findall(text)
    cells = CELLS.findall(text)
    lexicon = LEXICON.findall(text)
    share = None
    if cells:
        a, b, c = cells[-1]
        share = int(a) if a else round(100 * int(b) / max(1, int(c)))
    return (float(plain[-1]) if plain else None), share, (float(lexicon[-1]) if lexicon else None)


def score_of(name: str, control: tuple, manuscript: tuple) -> float | None:
    """0 to 100: how far the manuscript behaves like the control cipher. The control's gain over its null is what
    this cipher produces when it is really there (100); the manuscript's gain over its null is measured against it.
    0 when the manuscript gains nothing, or when the wheel reads worse than no wheel. None while either is missing."""
    c_single, c_states, c_nulls = control
    m_single, m_states, m_nulls = manuscript
    if c_states is None or not c_nulls or m_states is None or not m_nulls:
        return None
    c_gain = sum(c_nulls) / len(c_nulls) - c_states
    m_gain = sum(m_nulls) / len(m_nulls) - m_states
    if c_gain < 0.1:
        return None
    if is_wheel(name) and m_single is not None and m_states > m_single + 0.1:
        return 0.0
    return max(0.0, min(100.0, 100.0 * m_gain / c_gain))


def is_wheel(name: str) -> bool:
    """Families whose first stage is the wheel: there "jeden klíč bez kola" is a reading the wheel must beat."""
    return name.startswith(("kolo_", "prstenec", "teorie_"))


def judge(name: str, control: tuple, manuscript: tuple, plain: float | None, cells: int | None) -> tuple[float | None, str]:
    parts = []
    gain = None
    c_single, c_states, c_nulls = control
    if c_states is not None and c_nulls:
        c_gain = sum(c_nulls) / len(c_nulls) - c_states
        ok = c_gain >= 0.1 and (cells is None or cells >= 15)
        parts.append("KONTROLA prošla: kdyby Voynich byl tahle šifra, lamač by ji našel" if ok else "KONTROLA neprošla: lamač by tuhle šifru ani nenašel, výsledek na Voynichu neříká nic")
    m_single, m_states, m_nulls = manuscript
    if m_states is not None and m_nulls:
        mean = sum(m_nulls) / len(m_nulls)
        spread = max(m_nulls) - min(m_nulls)
        gain = mean - m_states
        if is_wheel(name) and m_single is not None and m_states > m_single + 0.1:
            parts.append(f"VOYNICH: tahle šifra to není, kolo čtení zhoršuje (bez kola {m_single:.2f}, s kolem {m_states:.2f} bitu)")
        elif gain >= 0.1 and gain > 2 * spread:
            strong = ("nullclasspart" in name) if name.startswith("position") else ("nullclass" in name)
            parts.append("VOYNICH: stavy nesou klíč, číst klíče a řádky ve výpisu" if strong else "VOYNICH: něco tam je; jestli šifra, nebo jen nakreslené stavy (u místa ve slově i část slova), řekne silnější nula")
        elif gain < 0.05 or gain <= spread:
            parts.append("VOYNICH: tahle šifra to není")
        else:
            parts.append("VOYNICH: nerozhodnuto, slabý rozdíl")
        if len(m_nulls) < 3 and "kontrola" not in name:
            parts[-1] += f" (zatím {len(m_nulls)} nuly ze 3)"
    if m_states is None and not name.endswith("_kontrola"):
        parts.append("VOYNICH: ještě se počítá")
    return gain, "  ".join(parts)


def fmt(value: float | None, sign: str = "") -> str:
    return "-" if value is None else f"{value:{sign}.2f}"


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


if __name__ == "__main__":
    main()
