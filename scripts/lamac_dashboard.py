"""
The overview of the breakers (lamac_prehled.py) as one static HTML page: the machines as a table, the running
jobs per machine with their bars, times and hope, the queue, the results (brute force, sieve per cuts, pieces of
theories) and the finished jobs last. The data and the Czech sentences are lamac_prehled's; this script only
renders them. The page is self-contained (inline CSS, no JavaScript) and reloads itself every 30 s.

It always runs once and exits 0, also when the store does not answer: the page then says so and shows the last
state of the local checkpoints.

Run from data/:
    PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/lamac_dashboard.py [--out lamac_dashboard.html] [--stale 9] [--no-record-queue]

Each run also records the queue for the chart "Fronta v čase" (lamac_metrics.record_queue: one snapshot a minute
at most, the time of the last one in `<out>.queue_stamp`); --no-record-queue only reads. Only this generator writes;
the terminal overview does not. A failed write is a notice on the page, never a crash.

Every 30 s: `watch -n 30 <the command above>` in a terminal, or a systemd user timer (OnUnitActiveSec=30s) with a
oneshot service running the command. The output is a plain file and can be copied to any static web host.
"""

from __future__ import annotations

import re
import html
import math
import time
import argparse
import datetime
import itertools
import lamac_metrics
import lamac_prehled
from pathlib import Path
from lamac_prehled import Row
from collections.abc import Callable

DEFAULT_OUT = lamac_prehled.DATA / "lamac_dashboard.html"
REFRESH_SECONDS = 30
BAR_GLYPHS = re.compile(r"[█░]{4,}")
BALL_GLYPHS = re.compile(r"[●○]{4}|·{4}")
JOB_IN_PARENS = re.compile(r"\(([a-z][a-z0-9.\-]*_[a-z0-9_.\-]*)\)")
LEVEL_WORDS = {0: "žádná", 1: "nejasná", 2: "malá", 3: "je", 4: "velká", None: "neví"}
STORE_DOWN = "store nedostupný, poslední stav z lokálních checkpointů"
CHART_WIDTH = 1100
CHART_HEIGHT = 220
CHART_MARGIN = {"left": 34, "right": 6, "top": 10, "bottom": 22}
PLOT_AREA = (CHART_MARGIN["left"], CHART_MARGIN["top"], CHART_WIDTH - CHART_MARGIN["left"] - CHART_MARGIN["right"], CHART_HEIGHT - CHART_MARGIN["top"] - CHART_MARGIN["bottom"])
SERIES_SLOTS = 8
QUEUE_TOPICS = ("sito", "hruba", "hruba_v2", "pomalu", "cpu", "test", "skipped")
QUEUE_TOPIC_WORDS = {"sito": "síto", "hruba": "hrubá síla", "hruba_v2": "hrubá síla v2", "pomalu": "teorie/pomalé", "skipped": "odložené"}
HEX_ACROSS = 26.0
HEX_RADIUS = 15.0
HEX_HUE_START = 120
HEX_HUE_END = 55
HEX_SATURATION_LIGHTNESS = "70%,45%"
HEX_LABEL_HEIGHT = 16.0
HEX_CLUSTER_GAP = 22.0
HEX_LABEL_CHAR = 6.2


def main() -> None:
    args = parse_args()
    out = Path(args.out)
    rows = lamac_prehled.load_rows(args.stale)
    notice = record_queue(out.with_name(out.name + ".queue_stamp")) if args.record_queue else ""
    page = render_page(rows, store_up=lamac_prehled.store() is not None, notice=notice)
    write_atomically(out, page)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", default=str(DEFAULT_OUT), help="the HTML file to write (default data/lamac_dashboard.html)")
    p.add_argument("--stale", type=int, default=9, help="minutes after which a status without progress counts as quiet")
    p.add_argument("--record-queue", action=argparse.BooleanOptionalAction, default=True, help="write the queue snapshot for the chart (default on)")
    return p.parse_args()


def record_queue(stamp: Path) -> str:
    """The queue's snapshot written to the metrics; the page's notice when that failed, else empty."""
    view = lamac_prehled.store()
    if view is None:
        return ""

    try:
        lamac_metrics.record_queue(view.api, view.counts, stamp, time.time())
    except (OSError, ValueError) as e:
        return f"fronta v čase se nezapsala: {e}"
    return ""


def render_page(rows: list[Row], store_up: bool, notice: str = "") -> str:
    """The whole page: header, machines, running jobs, queue, results, finished jobs."""
    generated = time.strftime("%Y-%m-%d %H:%M:%S")
    body = [
        header_html(rows, generated, store_up, notice),
        INTRO,
        machines_html(),
        core_time_html(),
        queue_chart_html(),
        queue_html(rows),
        jobs_html(rows),
        results_html(rows),
        finished_html(rows),
    ]
    return PAGE.format(refresh=REFRESH_SECONDS, css=CSS, body="\n".join(part for part in body if part))


def header_html(rows: list[Row], generated: str, store_up: bool, notice: str = "") -> str:
    """The summary line of the terminal header, the queue counts, the machines that fell out."""
    head = lamac_prehled.header_lines(rows)
    summary = head[0][10:].partition("   naděje:")[0]
    others = [line.strip() for line in head[1:] if line.startswith("   fronta:") or " vypadl: " in line]
    out = [f'<header><h1>Lamač: přehled</h1><p class="when">vygenerováno {esc(generated)} · obnova po {REFRESH_SECONDS} s</p>']
    if not store_up:
        out.append(f'<p class="notice">{esc(STORE_DOWN)}</p>')
    if notice:
        out.append(f'<p class="notice">{esc(notice)}</p>')
    out.append(f'<p class="summary">{esc(summary)}</p>')
    out += [f'<p class="{"warn" if "←" in line or "vypadl" in line else "line"}">{esc(line)}</p>' for line in others]
    out.append("</header>")
    return "\n".join(out)


def machines_html() -> str:
    """One table row per machine from its beat, in the overview's machine order."""
    view = lamac_prehled.store()
    if view is None:
        return ""

    now = time.time()
    hosts = pool_hosts(view)
    cells = []
    for host in hosts:
        beat = view.machines.get(host)
        if not beat:
            cells.append(f'<tr class="silent"><td>{esc(host)}</td><td colspan="5">nehlásí se (runner neběží, nebo stroj spadl)</td></tr>')
            continue
        paused = beat.get("state") == "paused"
        state = "pozastaven" if paused else "běží"
        cores = f" · jader {beat['cores']}" if beat.get("cores") else ""
        nice = esc(beat["nice"]) if beat.get("nice") is not None else "–"
        cells.append(
            f'<tr><td>{esc(host)}</td><td><span class="state {"paused" if paused else "running"}">{state}</span></td>'
            f'<td class="num">{esc(beat["running"])}/{esc(beat["slots"])}{esc(cores)}</td>'
            f'<td class="num">{beat["available_mb"] / 1024:.1f} GB</td><td class="num">{nice}</td>'
            f'<td class="num">před {max(0, now - beat["time"]):.0f} s</td></tr>'
        )
    busy, slots, alive = lamac_prehled.pool_cores(view.machines)
    cells.append(f'<tr class="total"><td>celkem</td><td></td><td class="num">{busy}/{slots}</td><td colspan="3">počítá {busy} jader z {slots} na {alive} strojích</td></tr>')
    head = "<tr><th>stroj</th><th>stav</th><th>běží/sloty</th><th>volná paměť</th><th>nice</th><th>hlásí se</th></tr>"
    return f'<section><h2>Stroje</h2>{hint("machines")}<div class="scroll"><table class="machines">{head}{"".join(cells)}</table></div></section>'


def pool_hosts(view: lamac_prehled.StoreView) -> list[str]:
    """The known machines, those beating and those the store lists, in the overview's machine order."""
    return sorted(set(lamac_prehled.KNOWN_MACHINES) | set(view.machines) | set(view.api.kv_get("voynich/hosts") or []), key=lamac_prehled.host_order)


def core_time_html() -> str:
    """
    The core time the runners report (lamac_metrics): per machine the cores busy now (its beat), core-hours
    today and in all, the pool's row; under it the last 24 hours as stacked bars of mean busy cores per hour.
    Nothing when the store is down or the metrics do not answer; one sentence when they hold nothing yet.
    """
    view = lamac_prehled.store()
    if view is None:
        return ""

    now = time.time()
    hours = lamac_metrics.chart_hours(now)
    hosts = pool_hosts(view)
    try:
        per_host = lamac_metrics.read_core_time(view.api, hosts, lamac_metrics.midnight(now), hours[0])
    except (OSError, ValueError):
        return ""
    pool = lamac_prehled.pool_core_time()
    if not per_host and pool is None:
        return f'<section><h2>Výpočetní čas</h2>{hint("core_time")}<p class="line">metriky zatím nic</p></section>'

    head = "<tr><th>stroj</th><th>jádra teď</th><th>jádro-hodiny dnes</th><th>jádro-hodiny celkem</th></tr>"
    cells = [core_time_row(esc(host), busy_now(view.machines.get(host)), core.today, core.total) for host, core in per_host.items()]
    busy, _, _ = lamac_prehled.pool_cores(view.machines)
    if pool is not None:
        hosts_sum = sum(core.total for core in per_host.values())
        differs = "" if pool.total == hosts_sum else f' <span class="sub">(součet strojů {decimal(lamac_metrics.core_hours(hosts_sum))})</span>'
        cells.append(core_time_row("celkem", str(busy), pool.today, pool.total, differs, row_class="total"))
    table = f'<div class="scroll"><table class="machines">{head}{"".join(cells)}</table></div>'
    colours = {host: series_slot(host) for host in per_host}
    chart = cores_chart_svg({host: lamac_metrics.hourly_cores(core.ticks, hours) for host, core in per_host.items()}, hours, colours)
    legend = "".join(f'<span class="key"><span class="swatch s{colours[host]}"></span>{esc(host)}</span>' for host in per_host)
    first = min((t for core in per_host.values() for t, _ in core.ticks), default=None)
    since = f'<p class="line">Měří se od {time.strftime("%d. %m. %H:%M", time.localtime(first))}; co běželo dřív, tady není.</p>' if first else ""
    return f'<section><h2>Výpočetní čas</h2>{hint("core_time")}{since}{table}<h3>posledních 24 hodin <span class="sub">průměr počítajících jader za hodinu, běžící hodina světleji</span></h3><div class="scroll">{chart}</div><p class="legend">{legend}</p></section>'


def core_time_row(host: str, busy: str, today: float, total: float, note: str = "", row_class: str = "") -> str:
    return f'<tr class="{row_class}"><td>{host}</td><td class="num">{busy}</td><td class="num">{decimal(lamac_metrics.core_hours(today))}</td><td class="num">{decimal(lamac_metrics.core_hours(total))}{note}</td></tr>'


def busy_now(beat: dict | None) -> str:
    if not beat:
        return "–"
    return "pozastaven" if beat.get("state") == "paused" else str(beat["running"])


def series_slot(host: str) -> int:
    """A machine's colour follows the machine (its place among the known ones), not its rank in the chart."""
    known = lamac_prehled.KNOWN_MACHINES
    return known.index(host) if host in known else SERIES_SLOTS - 1


def cores_chart_svg(series: dict[str, list[float]], hours: list[float], colours: dict[str, int]) -> str:
    """
    Stacked bars of the hosts' mean busy cores per hour, the first host at the bottom; one <g> per host with
    its full hours as one path and the running hour as another, a hover title per hour, hour labels on x and
    whole cores on y.
    """
    left, top, plot_w, plot_h = PLOT_AREA
    stacks = [sum(values[i] for values in series.values()) for i in range(len(hours))]
    y, grid = y_axis(max(stacks, default=0.0), "jader")
    slot = plot_w / len(hours)
    bar = max(1.0, slot - 2)

    out = [f'<svg class="chart" viewBox="0 0 {CHART_WIDTH} {CHART_HEIGHT}" role="img" aria-label="počítající jádra po hodinách za posledních 24 hodin">', grid]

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
        parts = " · ".join(f"{host} {decimal(values[i])}" for host, values in series.items() if values[i] > 0)
        title = f"{hour:%H}:00–{hour.hour + 1:02d}:00: " + (f"{parts} · celkem {decimal(stacks[i])} jader" if parts else "nic")
        out.append(f'<rect class="hit" x="{left + i * slot:.1f}" y="{top}" width="{slot:.1f}" height="{plot_h}"><title>{esc(title)}</title></rect>')
    out.append(f'<line class="axis" x1="{left}" x2="{left + plot_w}" y1="{top + plot_h}" y2="{top + plot_h}"/></svg>')
    return "".join(out)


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
        out.append(f'<text class="tick" x="{left - 5}" y="{y(value) + 4:.1f}" text-anchor="end">{decimal(value, 0 if step >= 1 else 1)}</text>')
    out.append(f'<text class="tick" x="{left - 5}" y="{top - 1}" text-anchor="end">{unit}</text>')
    return y, "".join(out)


def queue_chart_html() -> str:
    """
    The queue in the last 24 hours (lamac_metrics.read_queue, one request): stacked bars of the mean waiting
    messages per topic in every 10 minutes and a line of the messages in flight. Nothing when the store is down
    or the metrics do not answer; one sentence when they hold nothing yet.
    """
    view = lamac_prehled.store()
    if view is None:
        return ""

    starts = lamac_metrics.queue_bucket_starts(time.time())
    try:
        points = lamac_metrics.read_queue(view.api, starts[0])
    except (OSError, ValueError):
        return ""
    opening = f'<section><h2>Fronta v čase</h2>{hint("queue_time")}'
    if not points:
        return f'{opening}<p class="line">zatím nic</p></section>'

    waiting, in_flight = lamac_metrics.queue_buckets(points, starts)
    order = sorted(waiting, key=topic_order)
    colours = {topic: min(topic_order(topic), SERIES_SLOTS - 1) for topic in order}
    chart = queue_chart_svg({topic: waiting[topic] for topic in order}, in_flight, starts, colours)
    keys = [f'<span class="key"><span class="swatch s{colours[topic]}"></span>{esc(topic_word(topic))}</span>' for topic in order]
    keys.append('<span class="key"><span class="swatch line"></span>běží (vzaté stroji)</span>')
    first = points[0]["timestamp"]
    since = f'<p class="line">Zaznamenává se od {time.strftime("%d. %m. %H:%M", time.localtime(first))}; co bylo dřív, tady není.</p>' if first >= starts[0] + lamac_metrics.QUEUE_BUCKET else ""
    return f'{opening}{since}<h3>posledních 24 hodin <span class="sub">průměr čekajících úloh za 10 minut podle fronty, čára = úlohy, které stroje právě počítají</span></h3><div class="scroll">{chart}</div><p class="legend">{"".join(keys)}</p></section>'


def topic_order(topic: str) -> int:
    """A topic's place in the stack and its colour: the known ones in QUEUE_TOPICS's order, any other after them."""
    return QUEUE_TOPICS.index(topic) if topic in QUEUE_TOPICS else len(QUEUE_TOPICS)


def topic_word(topic: str) -> str:
    return QUEUE_TOPIC_WORDS.get(topic, topic)


def queue_chart_svg(waiting: dict[str, list[float]], in_flight: list[float | None], starts: list[float], colours: dict[str, int]) -> str:
    """
    Stacked bars of the waiting messages per topic (the first topic at the bottom), one <g> per topic as one
    path, the in-flight line over them (broken where no snapshot fell), a hover title per bucket, hour labels
    every three hours on x and messages on y.
    """
    left, top, plot_w, plot_h = PLOT_AREA
    stacks = [sum(values[i] for values in waiting.values()) for i in range(len(starts))]
    y, grid = y_axis(max([*stacks, *(v for v in in_flight if v is not None)], default=0.0), "úloh")
    slot = plot_w / len(starts)
    bar = max(1.0, slot - 1)

    out = [f'<svg class="chart" viewBox="0 0 {CHART_WIDTH} {CHART_HEIGHT}" role="img" aria-label="čekající úlohy po deseti minutách za posledních 24 hodin">', grid]
    base = [0.0] * len(starts)
    for topic, values in waiting.items():
        rects = []
        for i, value in enumerate(values):
            if value <= 0:
                continue
            x = left + i * slot + (slot - bar) / 2
            rects.append(f"M{x:.1f} {y(base[i] + value):.1f}h{bar:.1f}V{y(base[i]):.1f}h{-bar:.1f}Z")
            base[i] += value
        out.append(f'<g class="topic s{colours[topic]}" data-topic="{esc(topic)}"><path d="{"".join(rects)}"/></g>')

    line, pen = [], "M"
    for i, value in enumerate(in_flight):
        if value is None:
            pen = "M"
            continue
        line.append(f"{pen}{left + i * slot + slot / 2:.1f} {y(value):.1f}")
        pen = "L"
    out.append(f'<path class="inflight" d="{"".join(line)}"/>')

    for i, start in enumerate(starts):
        moment = datetime.datetime.fromtimestamp(start)
        if moment.minute == 0 and moment.hour % 3 == 0:
            out.append(f'<text class="tick" x="{left + i * slot + slot / 2:.1f}" y="{CHART_HEIGHT - 6}" text-anchor="middle">{moment:%H}</text>')
        if in_flight[i] is None:
            title = f"{moment:%H:%M}: nic nezaznamenáno"
        else:
            parts = " · ".join(f"{topic_word(topic)} {values[i]:.0f}" for topic, values in waiting.items() if values[i] > 0)
            title = f"{moment:%H:%M}: čeká {stacks[i]:.0f}" + (f" ({parts})" if parts else "") + f" · běží {in_flight[i]:.0f}"
        out.append(f'<rect class="hit" x="{left + i * slot:.1f}" y="{top}" width="{slot:.1f}" height="{plot_h}"><title>{esc(title)}</title></rect>')
    out.append(f'<line class="axis" x1="{left}" x2="{left + plot_w}" y1="{top + plot_h}" y2="{top + plot_h}"/></svg>')
    return "".join(out)


def axis_step(peak: float) -> tuple[float, float]:
    """A round grid step (1, 2, 5 × 10^n cores, at least 1) and the axis top, at most five steps over the peak."""
    for magnitude in itertools.count():
        for base in (1, 2, 5):
            step = float(base * 10**magnitude)
            if peak <= 5 * step:
                return step, max(step, step * math.ceil(peak / step))
    raise AssertionError("unreachable")


def decimal(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def jobs_html(rows: list[Row]) -> str:
    """Under every machine what runs there right now, as lamac_prehled.job_blocks lists it."""
    dead = lamac_prehled.dead_hosts(rows)
    alive = [r for r in rows if r.host not in dead and r.order in (0, 1)]
    opening = f"<section><h2>Běží</h2>{hint('jobs')}{honeycomb_html(rows)}{legend_html()}"
    if not alive:
        return f'{opening}<p class="line">nic neběží</p></section>'

    out = [opening]
    for host in dict.fromkeys(r.host for r in alive):
        title = lamac_prehled.host_header(alive, host).removeprefix(f"── {host} ──").strip()
        out.append(f'<h3>{esc(host)} <span class="sub">{esc(title)}</span></h3><div class="scroll"><table class="jobs">')
        out += [job_row(r) for r in alive if r.host == host]
        out.append("</table></div>")
    out.append("</section>")
    return "\n".join(out)


def honeycomb_html(rows: list[Row]) -> str:
    """The pool as a honeycomb over the beats: one hexagon per slot, its job's progress as colour; nothing without the store."""
    view = lamac_prehled.store()
    if view is None:
        return ""

    running = [r for r in rows if r.order == 0]
    svg = honeycomb_svg(pool_hosts(view), view.machines, running)
    return f"<h3>plást jader</h3>{hint('honeycomb')}{svg}{honeycomb_legend()}"


def honeycomb_svg(hosts: list[str], machines: dict[str, dict], running: list[Row]) -> str:
    """
    One labelled cluster per machine, left to right and wrapping at the chart width; the hexagon is one <path>
    in <defs> and every slot a <use> of it with its own fill or class and a hover title. The viewBox is always
    the chart width, so at the page's full width a hexagon stays about HEX_ACROSS pixels across.
    """
    clusters = [hex_cluster(host, machines.get(host), sorted((r for r in running if r.host == host), key=lambda r: r.name)) for host in hosts]

    x = y = row_height = 0.0
    out = []
    for width, height, body in clusters:
        if x > 0 and x + width > CHART_WIDTH:
            x, y, row_height = 0.0, y + row_height + HEX_CLUSTER_GAP, 0.0
        out.append(f'<g transform="translate({x:.0f},{y:.0f})">{body}</g>')
        row_height = max(row_height, height)
        x += width + HEX_CLUSTER_GAP

    half = HEX_ACROSS / 2
    hexagon = f"M0 {-HEX_RADIUS:g}L{half:g} {-HEX_RADIUS / 2:g}V{HEX_RADIUS / 2:g}L0 {HEX_RADIUS:g}L{-half:g} {HEX_RADIUS / 2:g}V{-HEX_RADIUS / 2:g}Z"
    return (
        f'<svg class="honeycomb" viewBox="-2 -2 {CHART_WIDTH + 4} {y + row_height + 4:.0f}" role="img" aria-label="jádra strojů, barva podle toho, jak daleko je úloha">'
        f'<defs><path id="hx" d="{hexagon}"/></defs>{"".join(out)}</svg>'
    )


def hex_cluster(host: str, beat: dict | None, jobs: list[Row]) -> tuple[float, float, str]:
    """
    A machine's label and its hexagons packed in offset rows: its jobs by name, then the slots its beat says are
    busy with a job the rows do not know, then the free ones. A paused machine's hexagons are dashed; a machine
    without a beat is one dotted hexagon. Returns (width, height, svg body).
    """
    if not beat:
        label = host
        cells = [("silent", "", f"{host}: nehlásí se")]
    else:
        paused = " paused" if beat.get("state") == "paused" else ""
        slots, busy = int(beat.get("slots") or 0), int(beat.get("running") or 0)
        label = f"{host} {busy}/{slots}" + (" pozastaven" if paused else "")
        cells = [(paused.strip(), progress_fill(r.pct), job_hex_title(host, r)) for r in jobs]
        cells += [(f"busy{paused}", "", f"{host}: běží úloha, kterou přehled nezná")] * max(0, min(busy, slots) - len(jobs))
        cells += [(f"idle{paused}", "", f"{host}: volné místo")] * max(0, slots - len(cells))

    columns = max(1, math.ceil(math.sqrt(len(cells))))
    rows = math.ceil(len(cells) / columns)
    body = [f'<text x="0" y="{HEX_LABEL_HEIGHT - 5:g}">{esc(label)}</text>']
    for i, (classes, fill, title) in enumerate(cells):
        row, column = divmod(i, columns)
        cx = HEX_ACROSS / 2 + column * HEX_ACROSS + (HEX_ACROSS / 2 if row % 2 else 0)
        cy = HEX_LABEL_HEIGHT + HEX_RADIUS + row * 1.5 * HEX_RADIUS
        attributes = (f' class="{classes}"' if classes else "") + (f' fill="{fill}"' if fill else "")
        body.append(f'<use href="#hx" x="{cx:g}" y="{cy:g}"{attributes}><title>{esc(title)}</title></use>')

    width = max(columns * HEX_ACROSS + (HEX_ACROSS / 2 if rows > 1 else 0), len(label) * HEX_LABEL_CHAR)
    height = HEX_LABEL_HEIGHT + 2 * HEX_RADIUS + max(0, rows - 1) * 1.5 * HEX_RADIUS
    return width, height, "".join(body)


def progress_fill(pct: float) -> str:
    """Green at 0 %, yellow at 100 %: the hue walks from HEX_HUE_START to HEX_HUE_END at one saturation and lightness."""
    share = max(0.0, min(100.0, pct)) / 100
    return f"hsl({HEX_HUE_START + (HEX_HUE_END - HEX_HUE_START) * share:.0f},{HEX_SATURATION_LIGHTNESS})"


def job_hex_title(host: str, r: Row) -> str:
    name = lamac_prehled.shard_label(r.name) if lamac_prehled.is_shard(r.name) else lamac_prehled.human_name(r.name)
    left = f" · zbývá {lamac_prehled.span(r.left)}" if r.left is not None else ""
    return f"{host} · {name} · {r.pct:.0f} %{left}"


def honeycomb_legend() -> str:
    return (
        '<p class="legend"><span class="key"><span class="gradient"></span>0 % … 100 % hotovo</span>'
        f'<span class="key">{hex_key("idle")}volné</span><span class="key">{hex_key("idle paused")}pozastaveno</span></p>'
    )


def hex_key(classes: str) -> str:
    return f'<svg class="hexkey" viewBox="-16 -17 32 34" width="12" height="13"><use href="#hx" class="{classes}"/></svg>'


def job_row(r: Row) -> str:
    """A running job (name, phase, bar, times, hope), a running shard (its program and time left), a quiet job."""
    if r.order != 0:
        quiet = f"ztichlo před {lamac_prehled.span(r.age)}, poslední stav: {r.phase_text or '?'}"
        return f'<tr class="quiet"><td>{name_cell(lamac_prehled.human_name(r.name), r.name)}</td><td colspan="4">{esc(quiet)}</td></tr>'

    progress = f'<td class="progress">{bar_div(r.pct)}<span class="pct">{r.pct:.0f} %</span></td>'
    if lamac_prehled.is_shard(r.name):
        tail = lamac_prehled.shard_line(r, 24, 0).partition(" %")[2].removeprefix(" · ")
        parts = tail.split(" · ")
        left = next((i for i, p in enumerate(parts) if p.startswith("zbývá")), None)
        times = "" if left is None else " ".join(parts.pop(left).split())
        what = " · ".join(parts)
        return f'<tr><td>{name_cell(lamac_prehled.shard_label(r.name), r.name)}</td><td>{esc(what)}</td>{progress}<td class="times">{esc(times)}</td><td></td></tr>'

    marks, text = lamac_prehled.hope(r)
    whole = lamac_prehled.whole_job_left(r)
    times = f"běží {lamac_prehled.span(r.elapsed)} · zbývá {lamac_prehled.span(r.left)}"
    if whole is not None and whole != r.left:
        times += f" · celá úloha ~ {lamac_prehled.span(whole)}"
    hope = f'<td class="hope">{balls_to_dots(marks, text)} {esc(text)}</td>'
    return f'<tr><td>{name_cell(lamac_prehled.human_name(r.name), r.name)}</td><td>{esc(r.phase_text)}</td>{progress}<td class="times">{esc(times)}</td>{hope}</tr>'


def queue_html(rows: list[Row]) -> str:
    """The queue line, the checkpoints no machine runs, those no message names, the messages in flight unnamed."""
    lines = [line.strip("─ ") for line in lamac_prehled.waiting_lines(rows)]
    if not lines:
        return ""
    return f'<section class="queue"><h2>Fronta</h2>{hint("queue")}' + "".join(f'<p class="line">{esc(line)}</p>' for line in lines) + "</section>"


def results_html(rows: list[Row]) -> str:
    """The results by family, as lamac_prehled.result_lines composes them, each opened by its sentence."""
    dead = lamac_prehled.dead_hosts(rows)
    wide = 10**6
    brute_shards = [r for r in rows if r.name.startswith("hruba_")] + lamac_prehled.put_aside_shards("hruba")
    brute = [indent_brute_part(part) for line in lamac_prehled.brute_force_lines(brute_shards, dead, with_shards=True, width=80) for part in line.split("\n")]
    sieve_rows = [r for r in rows if r.name.startswith("sito_") and not r.name.startswith("sito_plant_")]
    sieve = lamac_prehled.sieve_lines(sieve_rows + lamac_prehled.put_aside_shards("sito"), wide, top=5)
    pieces = lamac_prehled.piece_lines(rows, wide)
    plants = [
        f"   zasazená šifra (integrační test, {r.name}): {({0: 'běží', 1: 'ztichlo', 2: 'hotovo', 3: 've frontě'}).get(r.order, '?')} · {r.sieve_meaning or 'zatím bez verdiktu'}"
        for r in rows
        if r.name.startswith("sito_plant_")
    ]
    sections = [
        result_section("hrubá síla přes programy kola", "brute", lamac_prehled.BRUTE_SENTENCE, brute or ["   zatím nic"]),
        result_section("síto programů kola", "sieve", lamac_prehled.SIEVE_SENTENCE, sieve + plants),
    ]
    if pieces:
        sections.append(result_section("teorie a jádra po kusech", "pieces", lamac_prehled.PIECES_SENTENCE, ["   " + line for line in pieces]))
    return "\n".join(sections)


def indent_brute_part(part: str) -> str:
    """The second line of a language is aligned under its name with spaces; here it is one level deeper."""
    return part if part.startswith("   ") and not part.startswith("    ") else "      " + part.strip()


def result_section(title: str, section: str, sentence: str, lines: list[str]) -> str:
    body = "".join(text_line(line) for line in lines if line.strip())
    return f'<section class="results"><h2>{esc(title)}</h2>{hint(section)}<p class="sentence">{esc(sentence)}</p>{body}</section>'


def finished_html(rows: list[Row]) -> str:
    """The finished jobs waiting for their write-up close the page."""
    lines = lamac_prehled.finished_lines(rows, 10**6)
    if not lines:
        return ""
    title = lines[0].strip("─ ")
    return f'<section class="finished"><h2>{esc(title)}</h2>{hint("finished")}' + "".join(text_line(line) for line in lines[1:]) + "</section>"


def text_line(line: str) -> str:
    """One line of the terminal overview: indented by its leading spaces, its bars and balls drawn, a job name in
    parentheses small and grey."""
    depth = min(3, (len(line) - len(line.lstrip(" "))) // 3)
    content = esc(line.strip())
    content = BAR_GLYPHS.sub(lambda m: bar_div(100 * m.group(0).count("█") / len(m.group(0))), content)
    content = BALL_GLYPHS.sub(lambda m: balls_to_dots(m.group(0), ""), content)
    content = JOB_IN_PARENS.sub(lambda m: f'<span class="job">({m.group(1)})</span>', content)
    return f'<p class="line d{depth}">{content}</p>'


def name_cell(human: str, job: str) -> str:
    return f'{esc(human)}<br><span class="job">{esc(job)}</span>'


def bar_div(pct: float) -> str:
    width = max(0.0, min(100.0, pct))
    return f'<span class="bar" title="{width:.0f} %"><span style="width:{width:.1f}%"></span></span>'


def balls_to_dots(marks: str, sentence: str) -> str:
    """`●●○○` of lamac_prehled.balls as four coloured dots; `····` as unknown."""
    level = None if marks == "····" else marks.count("●")
    return dots(level, sentence)


def dots(level: int | None, sentence: str = "") -> str:
    title = f"naděje {LEVEL_WORDS.get(level, level)}" + (f": {sentence}" if sentence else "")
    kinds = ["unknown"] * 4 if level is None else ["on"] * level + ["off"] * (4 - level)
    inner = "".join(f'<span class="dot {kind}"></span>' for kind in kinds)
    return f'<span class="dots" title="{esc(title)}">{inner}</span>'


def hint(section: str) -> str:
    return f'<p class="hint">{HINTS[section]}</p>'


def legend_html() -> str:
    """The bar and the hope dots explained once, above the first running job."""
    return (
        '<div class="legendbox">'
        f"<p>{bar_div(60)} pruh = kolik má hotovo tahle úloha, ne celý výpočet</p>"
        '<p>naděje = jak slibně úloha vypadá právě teď: '
        f'<span class="item">{dots(0)} nic</span> <span class="item">{dots(2)} trochu</span> '
        f'<span class="item">{dots(4)} hodně</span> <span class="item">{dots(None)} zatím se neví</span></p>'
        "</div>"
    )


def esc(value: object) -> str:
    return html.escape(str(value))


def write_atomically(path: Path, text: str) -> None:
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


SITE = "http://kitakitsune.org/sync/tmp/voynich"

INTRO = f"""<section class="intro"><h2>Co se tu počítá</h2>
<p>Voynichův rukopis je kniha z 15. století psaná písmem, které dodnes nikdo nepřečetl. RemoteFox má hypotézu, že kolo nakreslené na listu f57v je šifrovací pomůcka: písmeno textu se najde na jednom z kruhů kola a do knihy se zapíše to, co stojí vedle něj. Nevíme, jak přesně se kolem šifrovalo, a tak tyhle stroje hrubou silou zkoušejí statisíce možných postupů.</p>
<p>Úlohy jsou tří druhů. <b>Síto</b> jde dopředu: zašifruje známý starofrancouzský text jedním postupem kola a změří, jestli se výsledek chová jako rukopis. <b>Lamač kola</b> jde pozpátku: vezme rukopis a hledá klíč, pod kterým se čte jako jazyk; <b>jádra</b> zkoušejí, jestli jádro slova není jedno písmeno nebo slabika. Každé číslo se porovnává s <b>nulou</b> (tentýž postup na kole s přeházenými texty) a platí jen tam, kde prošla <b>kontrola</b> (známý text zašifrovaný známým klíčem, který lamač musí najít zpátky).</p>
<p class="links">Víc: <a href="{SITE}/site/d/remotefox/remotefox_bruteforcer.html">Lamač: co měří a co vyšlo</a> · <a href="{SITE}/site/d/remotefox/lamac_design.html">Lamač: jak běží</a> · <a href="{SITE}/index.html">celý projekt</a></p>
</section>"""

HINTS = {
    "machines": "Každý řádek je jeden stroj v poolu (RemoteFoxovy vlastní i půjčené od kamarádů). „běží/sloty“ = kolik úloh teď počítá z kolika, které smí vzít (jedna úloha = jedno jádro); „hlásí se“ = kdy stroj naposledy poslal znamení, že žije. Šedý řádek = stroj se teď neozývá.",
    "core_time": "Kolik práce stroje odvedly. Jádro-hodina = jedno jádro počítalo hodinu. Graf ukazuje po hodinách, kolik jader v průměru počítalo; barva = stroj, po najetí myší se ukáže rozpis.",
    "queue_time": "Kolik úloh čekalo ve frontě během posledních 24 hodin: sloupec = průměr za 10 minut, barva = druh úloh, po najetí myší rozpis; čára = kolik úloh stroje právě počítaly. Zaznamenává se jednou za minutu od prvního bodu.",
    "queue": "Úlohy čekají ve společné frontě a první volné jádro na kterémkoli stroji si vezme další; kolik čeká, je nahoře v řádku „fronta“. Tady jsou rozdělané úlohy, které teď žádný stroj nepočítá: dopočítají se z uloženého stavu (checkpointu).",
    "honeycomb": "Jeden šestiúhelník = jedno místo pro úlohu na stroji (jedno jádro). Barva = jak daleko je úloha na něm: zelená teprve začala, žlutá končí; šedá = volné; čárkovaně = stroj je pozastavený. Po najetí myší název úlohy a kolik zbývá.",
    "jobs": "Pod každým strojem úlohy, které právě počítá: co dělá, jak daleko je, jak dlouho běží a kolik zbývá. Síto je rozdělené na střípky, každý je balík programů kola na zhruba hodinu.",
    "brute": "Lamač kola pro každý program kola hledá klíč, pod kterým se rukopis čte nejvíc jako jazyk. Měří se v bitech na znak: méně bitů = podobnější jazyku. Zisk = o kolik bitů je kolo lepší než nula; počítá se jen kladný zisk a jen s prošlou kontrolou.",
    "sieve": "Program kola je jedno pravidlo: na kterém kruhu písmeno hledat, kam se posunout a co opsat. Síto jím zašifruje francouzský text a spočítá, kolik z 36 statistik padne do rozpětí rukopisu a kolik vyjde jeho slov; řez = kde se kolo dělí mezi kruhy. „nad nulou“ = kolik programů dopadlo líp než tentýž program na přeházeném kole.",
    "pieces": "Teorie = jedno konkrétní čtení stránky s kolem podle RemoteFox; jádra = jádro slova jako písmeno nebo slabika. Běh je rozřezaný na kusy (fáze × seed, seed = jiný náhodný start), z každé fáze platí nejlepší seed a pod tím je složený verdikt: nejdřív musí projít kontrola, teprve pak se počítá rukopis.",
    "finished": "Úlohy, které doběhly a čekají, až je RemoteFox projde a zapíše do projektu; pak z přehledu zmizí.",
}

PAGE = """<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="{refresh}">
<title>Lamač: přehled</title>
<style>{css}</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""

CSS = """
tr.total td { font-weight: 600; border-top: 2px solid var(--line, #ccc); }
:root { --bg: #f6f5f1; --card: #ffffff; --ink: #24282d; --muted: #7a7f86; --line: #e2e0d9; --accent: #3c6e8f; --hope: #c08a2e; --warn: #a8473a; }
:root { --hex-start: hsl(120,70%,45%); --hex-end: hsl(55,70%,45%); }
:root { --s0: #2a78d6; --s1: #eb6834; --s2: #1baf7a; --s3: #eda100; --s4: #e87ba4; --s5: #008300; --s6: #6250d6; --s7: #e34948; }
@media (prefers-color-scheme: dark) {
  :root { --s0: #3987e5; --s1: #d95926; --s2: #199e70; --s3: #c98500; --s4: #d55181; --s5: #008300; --s6: #9085e9; --s7: #e66767; }
}
@media (prefers-color-scheme: dark) {
  :root { --bg: #1b1d20; --card: #23262a; --ink: #e3e1dc; --muted: #8d9198; --line: #34383d; --accent: #6fa3c4; --hope: #d9a548; --warn: #d0715f; }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, Ubuntu, sans-serif; }
main { max-width: 1200px; margin: 0 auto; padding: 16px; }
header, section { background: var(--card); border: 1px solid var(--line); border-radius: 8px; padding: 12px 16px; margin-bottom: 14px; }
h1 { font-size: 1.35rem; margin: 0 0 2px; }
h2 { font-size: 1.05rem; margin: 0 0 8px; color: var(--accent); }
h3 { font-size: .95rem; margin: 14px 0 6px; }
h3 .sub { font-weight: normal; color: var(--muted); }
p { margin: 3px 0; }
.when, .legend, .job, .sentence { color: var(--muted); }
.job { font-size: .8em; font-family: ui-monospace, "SFMono-Regular", Menlo, monospace; }
.sentence { font-style: italic; margin-bottom: 8px; }
.hint { color: var(--muted); font-size: .9em; margin: 0 0 8px; }
.intro p { margin: 4px 0 8px; }
.intro a, .links a { color: var(--accent); }
.legendbox { border: 1px dashed var(--line); border-radius: 6px; padding: 6px 10px; margin: 0 0 10px; font-size: .9em; color: var(--muted); }
.legendbox .item { white-space: nowrap; margin-right: 10px; }
.summary { font-weight: 600; }
.notice { background: var(--warn); color: #fff; padding: 6px 10px; border-radius: 6px; font-weight: 600; }
.warn { color: var(--warn); }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; }
th, td { text-align: left; padding: 5px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
th { font-weight: 600; color: var(--muted); font-size: .85em; }
td.num { font-variant-numeric: tabular-nums; white-space: nowrap; }
tr.silent td, tr.quiet td { color: var(--muted); }
.state.running { color: var(--accent); font-weight: 600; }
.state.paused { color: var(--hope); font-weight: 600; }
td.progress { white-space: nowrap; min-width: 150px; }
td.times { white-space: nowrap; font-variant-numeric: tabular-nums; }
.pct { margin-left: 6px; font-variant-numeric: tabular-nums; }
.bar { display: inline-block; vertical-align: middle; width: 110px; height: 8px; background: var(--line); border-radius: 4px; overflow: hidden; }
.bar > span { display: block; height: 100%; background: var(--accent); }
.dots { display: inline-flex; gap: 3px; vertical-align: middle; }
.dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
.dot.on { background: var(--hope); }
.dot.off { border: 1.5px solid var(--hope); }
.dot.unknown { background: var(--line); }
.line { font-variant-numeric: tabular-nums; }
.line.d1 { margin-left: 0; }
.line.d2 { margin-left: 1.2em; }
.line.d3 { margin-left: 2.4em; color: var(--muted); }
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
svg.honeycomb { display: block; width: 100%; height: auto; font-size: 11px; margin-bottom: 4px; }
svg.honeycomb text { fill: var(--ink); }
:is(svg.honeycomb, svg.hexkey) use { stroke: var(--card); stroke-width: 1.5; }
:is(svg.honeycomb, svg.hexkey) use.idle { fill: var(--muted); fill-opacity: .3; }
:is(svg.honeycomb, svg.hexkey) use.busy { fill: var(--accent); fill-opacity: .6; }
:is(svg.honeycomb, svg.hexkey) use.paused { stroke: var(--hope); stroke-dasharray: 3 2; }
svg.honeycomb use.silent { fill: none; stroke: var(--muted); stroke-dasharray: 1 2.5; }
svg.hexkey { vertical-align: -2px; margin-right: 5px; overflow: visible; }
.gradient { display: inline-block; width: 60px; height: 10px; border-radius: 2px; margin-right: 5px; vertical-align: -1px; background: linear-gradient(to right, var(--hex-start), var(--hex-end)); background: linear-gradient(in hsl to right, var(--hex-start), var(--hex-end)); }
.key { margin-right: 14px; white-space: nowrap; }
.swatch { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 5px; vertical-align: -1px; }
.swatch.line { height: 2px; border-radius: 0; background: var(--ink); vertical-align: 3px; }
@media (max-width: 700px) {
  main { padding: 8px; }
  table.jobs tr { display: block; border-bottom: 1px solid var(--line); padding: 6px 0; }
  table.jobs td { display: block; border: 0; padding: 2px 4px; }
  .line.d2, .line.d3 { margin-left: .6em; }
}
"""


if __name__ == "__main__":
    main()
