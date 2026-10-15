"""
The overview of the breakers (lamac_prehled.py) as one static HTML page: the machines as a table, the running
jobs per machine with their bars, times and hope, the queue, the results (brute force, sieve per cuts, pieces of
theories) and the finished jobs last. The data and the Czech sentences are lamac_prehled's; this script only
renders them. The page is self-contained (inline CSS, no JavaScript) and reloads itself every 30 s.

It always runs once and exits 0, also when the store does not answer: the page then says so and shows the last
state of the local checkpoints.

Run from data/:
    PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/lamac_dashboard.py [--out lamac_dashboard.html] [--stale 9]

Every 30 s: `watch -n 30 <the command above>` in a terminal, or a systemd user timer (OnUnitActiveSec=30s) with a
oneshot service running the command. The output is a plain file and can be copied to any static web host.
"""

from __future__ import annotations

import re
import html
import time
import argparse
import lamac_prehled
from pathlib import Path
from lamac_prehled import Row

DEFAULT_OUT = lamac_prehled.DATA / "lamac_dashboard.html"
REFRESH_SECONDS = 30
BAR_GLYPHS = re.compile(r"[█░]{4,}")
BALL_GLYPHS = re.compile(r"[●○]{4}|·{4}")
JOB_IN_PARENS = re.compile(r"\(([a-z][a-z0-9.\-]*_[a-z0-9_.\-]*)\)")
LEVEL_WORDS = {0: "žádná", 1: "nejasná", 2: "malá", 3: "je", 4: "velká", None: "neví"}
STORE_DOWN = "store nedostupný, poslední stav z lokálních checkpointů"


def main() -> None:
    args = parse_args()
    rows = lamac_prehled.load_rows(args.stale)
    page = render_page(rows, store_up=lamac_prehled.store() is not None)
    write_atomically(Path(args.out), page)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", default=str(DEFAULT_OUT), help="the HTML file to write (default data/lamac_dashboard.html)")
    p.add_argument("--stale", type=int, default=9, help="minutes after which a status without progress counts as quiet")
    return p.parse_args()


def render_page(rows: list[Row], store_up: bool) -> str:
    """The whole page: header, machines, running jobs, queue, results, finished jobs."""
    generated = time.strftime("%Y-%m-%d %H:%M:%S")
    body = [
        header_html(rows, generated, store_up),
        machines_html(),
        queue_html(rows),
        jobs_html(rows),
        results_html(rows),
        finished_html(rows),
    ]
    return PAGE.format(refresh=REFRESH_SECONDS, css=CSS, body="\n".join(part for part in body if part))


def header_html(rows: list[Row], generated: str, store_up: bool) -> str:
    """The summary line of the terminal header, the queue counts, the machines that fell out, the legend."""
    head = lamac_prehled.header_lines(rows)
    summary = head[0][10:].partition("   naděje:")[0]
    others = [line.strip() for line in head[1:] if line.startswith("   fronta:") or " vypadl: " in line]
    out = [f'<header><h1>Lamač: přehled</h1><p class="when">vygenerováno {esc(generated)} · obnova po {REFRESH_SECONDS} s</p>']
    if not store_up:
        out.append(f'<p class="notice">{esc(STORE_DOWN)}</p>')
    out.append(f'<p class="summary">{esc(summary)}</p>')
    out += [f'<p class="{"warn" if "←" in line or "vypadl" in line else "line"}">{esc(line)}</p>' for line in others]
    out.append(f'<p class="legend">naděje: {dots(0)} žádná · {dots(4)} velká · {dots(None)} neví</p></header>')
    return "\n".join(out)


def machines_html() -> str:
    """One table row per machine from its beat, in the overview's machine order."""
    view = lamac_prehled.store()
    if view is None:
        return ""

    now = time.time()
    hosts = sorted(set(lamac_prehled.KNOWN_MACHINES) | set(view.machines), key=lamac_prehled.host_order)
    cells = []
    for host in hosts:
        beat = view.machines.get(host)
        if not beat:
            cells.append(f'<tr class="silent"><td>{esc(host)}</td><td colspan="5">nehlásí se (runner neběží, nebo stroj spadl)</td></tr>')
            continue
        paused = beat.get("state") == "paused"
        state = "pozastaven" if paused else "běží"
        cores = " · všechna jádra" if beat.get("all_cores") else ""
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
    return f'<section><h2>Stroje</h2><div class="scroll"><table class="machines">{head}{"".join(cells)}</table></div></section>'


def jobs_html(rows: list[Row]) -> str:
    """Under every machine what runs there right now, as lamac_prehled.job_blocks lists it."""
    dead = lamac_prehled.dead_hosts(rows)
    alive = [r for r in rows if r.host not in dead and r.order in (0, 1)]
    if not alive:
        return '<section><h2>Běží</h2><p class="line">nic neběží</p></section>'

    out = ["<section><h2>Běží</h2>"]
    for host in dict.fromkeys(r.host for r in alive):
        title = lamac_prehled.host_header(alive, host).removeprefix(f"── {host} ──").strip()
        out.append(f'<h3>{esc(host)} <span class="sub">{esc(title)}</span></h3><div class="scroll"><table class="jobs">')
        out += [job_row(r) for r in alive if r.host == host]
        out.append("</table></div>")
    out.append("</section>")
    return "\n".join(out)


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
    if not lines:
        return ""
    return '<section class="queue">' + "".join(f'<p class="line">{esc(line)}</p>' for line in lines) + "</section>"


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
        result_section("hrubá síla přes programy kola", lamac_prehled.BRUTE_SENTENCE, brute or ["   zatím nic"]),
        result_section("síto programů kola", lamac_prehled.SIEVE_SENTENCE, sieve + plants),
    ]
    if pieces:
        sections.append(result_section("teorie a jádra po kusech", lamac_prehled.PIECES_SENTENCE, ["   " + line for line in pieces]))
    return "\n".join(sections)


def indent_brute_part(part: str) -> str:
    """The second line of a language is aligned under its name with spaces; here it is one level deeper."""
    return part if part.startswith("   ") and not part.startswith("    ") else "      " + part.strip()


def result_section(title: str, sentence: str, lines: list[str]) -> str:
    body = "".join(text_line(line) for line in lines if line.strip())
    return f'<section class="results"><h2>{esc(title)}</h2><p class="sentence">{esc(sentence)}</p>{body}</section>'


def finished_html(rows: list[Row]) -> str:
    """The finished jobs waiting for their write-up close the page."""
    lines = lamac_prehled.finished_lines(rows, 10**6)
    if not lines:
        return ""
    title = lines[0].strip("─ ")
    return f'<section class="finished"><h2>{esc(title)}</h2>' + "".join(text_line(line) for line in lines[1:]) + "</section>"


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


def esc(value: object) -> str:
    return html.escape(str(value))


def write_atomically(path: Path, text: str) -> None:
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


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
@media (max-width: 700px) {
  main { padding: 8px; }
  table.jobs tr { display: block; border-bottom: 1px solid var(--line); padding: 6px 0; }
  table.jobs td { display: block; border: 0; padding: 2px 4px; }
  .line.d2, .line.d3 { margin-left: .6em; }
}
"""


if __name__ == "__main__":
    main()
