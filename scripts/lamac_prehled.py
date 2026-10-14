"""
One line per breaker job, across all machines: what runs, what is done, the gain and the verdict, on a human
scale: "jazykovost" in percent, 0 % = text without structure (the language model on shuffled text), 100 % = the
real text of the language; the keys by state and the nulls both as percent, the gain in percentage points;
"slovník" = share of the decoded text covered by real words of five letters or more; "klíč vrácen" = share of
the letters of the control's text that come back right. Bits only with --bity.

Source of truth is the checkpoint (data/checkpoints/<job>.json: finished phases with their bits, `finished`);
the status file (data/lamac_status/<job>.txt) only adds the live progress and the host, and is called dead when
it is older than --stale minutes while the job is not finished. The status of a finished job is moved to
data/lamac_status/hotovo/, so that `watch cat data/lamac_status/*.txt` shows only what runs. A finished job stays
in the overview until it is read and written up; then `--odloz <job>` puts its checkpoint and status into
zpracovano/ and it leaves the overview (RemoteFox, 13 Oct 2026). The verdict is computed here with the rules of
lamac.py: control passes with gain >= 0.1 over its null and at least 15 % of the planted cells given back
(the bits against the plain text are not used: for languages with a mixed corpus the held-out text is far from
the model and the breaker goes "below the floor" without cheating); manuscript gain >= 0.1 and above
twice the spread of the nulls is "nad nulou" (or ANO with a class null), below 0.05 or inside the spread is NE.

Run from the repository root (the files are synced from every machine; the staging ones by lamac_pull.py):
    ~/voynich_venv/bin/python3 scripts/lamac_prehled.py   (a venv outside the synced tree; .venv in the tree is synced and gets broken)
    watch -n 30 ~/voynich_venv/bin/python3 scripts/lamac_prehled.py
"""

from __future__ import annotations

import re
import sys
import json
import time
import random
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

DATA = Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(Path(__file__).resolve().parent))
HOST = re.compile(r"@(\S+)")
PROGRESS = re.compile(r"(kontrola|rukopis) (\d+)/(\d+) (.+?)  (\d+)%  ([\d,]+) tahů/s  zbývá (\S+( min)?)")
PLAIN = re.compile(r"čistý text ([\d.]+) na znak")
CELLS = re.compile(r"zasazených políček správně (\d+)%|zasazená otočení trefena v (\d+) z (\d+)")
LEXICON = re.compile(r"slovník ([\d.]+)")
FLOORS = DATA / "lamac_floors.json"
LANGS = ("ofr", "latin", "mhg", "oldczech", "frm", "enhg", "me", "castilian", "occitan", "italianmed")
GAUGE = re.compile(r"dno ([\d.]+) ├.*?┤ ([\d.]+) náhodný klíč\s+teď ([\d.]+)\s+nejlepší ([\d.]+)")
WIDTH = 22


def main() -> None:
    args = parse_args()
    if args.odloz:
        for name in args.odloz:
            put_aside(name)
        return
    aside = {p.stem for folder in ("zpracovano", "stare") for p in (DATA / "checkpoints" / folder).glob("*.json")}
    rows = merged([describe(path, args.stale) for path in sorted(DATA.glob("checkpoints/*.json")) if path.stem not in aside and ".sync-conflict-" not in path.name])
    rows.sort(key=lambda r: (host_order(r.host), r.order, r.name))
    width = max(len(r.name) for r in rows) if rows else 20
    print(f"{time.strftime('%H:%M:%S')}  úloh {len(rows)}: běží {sum(r.order == 0 for r in rows)}, hotovo {sum(r.order == 2 for r in rows)}, ztichlo {sum(r.order == 1 for r in rows)}\n")
    print("jazykovost: 0 % = text bez struktury, 100 % = skutečný text jazyka (přes 100 % = modelu se to líbí víc než skutečná ukázka, u latiny a němčiny běžné);")
    print("zisk = stavy − nuly v procentních bodech; slovník = podíl rozluštěného textu ve skutečných slovech; klíč vrácen = písmen kontroly správně\n")
    bits_head = f" {'jeden':>5} {'stavy':>5} {'nuly':>17}" if args.bity else ""
    print(f"{'úloha':<{width}}  {'kde':<12} {'stav':<30} {'bez kola':>8} {'stavy':>6} {'nuly':>6} {'zisk':>6} {'slovník':>8} {'klíč vrácen':>11} {'šance':>6}{bits_head}  verdikt")
    host = None
    for r in rows:
        if r.host != host:
            host = r.host
            print(f"\n── {host} ──  běží {sum(1 for x in rows if x.host == host and x.order == 0)}, hotovo {sum(1 for x in rows if x.host == host and x.order == 2)}")
        bits = f" {fmt(r.single):>5} {fmt(r.states):>5} {' '.join(f'{b:.2f}' for b in r.nulls) or '-':>17}" if args.bity else ""
        print(f"{r.name:<{width}}  {r.host:<12} {r.state[:30]:<30} {pct(r.pct_single):>8} {pct(r.pct_states):>6} {pct(r.pct_nulls):>6} {pct(r.pct_gain, '+'):>6} {pct(None if r.lexicon is None else r.lexicon * 100):>8} {pct(r.cells):>11} {('-' if r.score is None else f'{r.score:.0f}'):>6}{bits}  {r.verdict}")


def put_aside(name: str) -> None:
    moved = []
    for folder, suffixes in (("checkpoints", (".json", ".lock")), ("lamac_status", (".txt",)), ("lamac_status/hotovo", (".txt",))):
        for suffix in suffixes:
            path = DATA / folder / f"{name}{suffix}"
            if path.exists():
                target = DATA / "checkpoints" / "zpracovano" if folder == "checkpoints" else DATA / "lamac_status" / "zpracovano"
                target.mkdir(parents=True, exist_ok=True)
                path.replace(target / path.name)
                moved.append(path.name)
    print(f"{name}: odloženo {', '.join(moved) or 'nic'}")


QUEUE_HOSTS = {"vps": "vps", "pi": "rpi5", "staging": "rfoxstaging"}


def host_from_queues(name: str) -> str:
    """The machine whose jobs file lists the job (for statuses written before the hostname was added)."""
    import shlex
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
    return ({"vps": 0, "rpi5": 1, "rfoxstaging": 2}.get(host, 3), host)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--odloz", nargs="*", help="jobs read and written up: their checkpoint and status go to zpracovano/ and leave the overview; the run files stay")
    p.add_argument("--bity", action="store_true", help="show the raw bits beside the percentages")
    p.add_argument("--stale", type=int, default=9, help="minutes after which a status without progress counts as dead")
    return p.parse_args()


@dataclass
class Row:
    name: str
    host: str = "?"
    state: str = ""
    order: int = 0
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


def describe(checkpoint: Path, stale_minutes: int) -> Row:
    row = Row(checkpoint.stem)
    saved = json.loads(checkpoint.read_text())
    done = saved.get("done", {})
    part = "rukopis" if any(k.startswith("rukopis:") for k in done) or saved.get("phase", {}) and saved["phase"]["name"].startswith("rukopis") else "kontrola"
    if "rukopis:states" in done or any(k.startswith("rukopis:null") for k in done):
        part = "rukopis"
    control = numbers(done, "kontrola")
    manuscript = numbers(done, "rukopis")
    live = manuscript if part == "rukopis" else control
    row.single, row.states, row.nulls = live
    status = DATA / "lamac_status" / f"{row.name}.txt"
    age = (time.time() - status.stat().st_mtime) / 60 if status.exists() else None
    text = status.read_text() if status.exists() else ""
    moved = DATA / "lamac_status" / "hotovo" / f"{row.name}.txt"
    host = HOST.search(text) or HOST.search(moved.read_text() if moved.exists() else "")
    row.host = host.group(1) if host else host_from_queues(row.name)
    if saved.get("finished"):
        row.order, row.state = 2, "hotovo"
        if status.exists():
            done_dir = status.parent / "hotovo"
            done_dir.mkdir(exist_ok=True)
            status.replace(done_dir / status.name)
    elif age is not None and age < stale_minutes:
        m = PROGRESS.search(text)
        row.state = f"{m.group(1)} {m.group(2)}/{m.group(3)} {m.group(4)} {m.group(5)}%, {m.group(7)}" if m else "běží"
    else:
        row.order, row.state = 1, f"ztichlo před {age:.0f} min" if age is not None else "bez stavu"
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
    span = max(0.05, high - low)
    cells = [" "] * WIDTH
    for value, mark in marks:
        i = int(round((value - low) / span * (WIDTH - 1)))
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


if __name__ == "__main__":
    main()
