"""
One line per breaker job, across all machines: what runs, what is done, the gain and the verdict.

Source of truth is the checkpoint (data/checkpoints/<job>.json: finished phases with their bits, `finished`);
the status file (data/lamac_status/<job>.txt) only adds the live progress and the host, and is called dead when
it is older than --stale minutes while the job is not finished. The verdict is computed here with the rules of
lamac.py: control passes within 0.25 bits of the plain text and gain >= 0.1; manuscript gain >= 0.1 and above
twice the spread of the nulls is "nad nulou" (or ANO with a class null), below 0.05 or inside the spread is NE.

Run from the repository root (the files are synced from every machine; the staging ones by lamac_pull.py):
    uv run python scripts/lamac_prehled.py
    watch -n 30 uv run python scripts/lamac_prehled.py
"""

from __future__ import annotations

import re
import json
import time
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

DATA = Path(__file__).resolve().parent.parent / "data"
HOST = re.compile(r"@(\S+)")
PROGRESS = re.compile(r"(kontrola|rukopis) (\d+)/(\d+) (.+?)  (\d+)%  ([\d,]+) tahů/s  zbývá (\S+( min)?)")
PLAIN = re.compile(r"čistý text ([\d.]+) na znak")


def main() -> None:
    args = parse_args()
    rows = [describe(path, args.stale) for path in sorted(DATA.glob("checkpoints/*.json"))]
    rows.sort(key=lambda r: (r.order, r.name))
    width = max(len(r.name) for r in rows) if rows else 20
    print(f"{time.strftime('%H:%M:%S')}  úloh {len(rows)}: běží {sum(r.order == 0 for r in rows)}, hotovo {sum(r.order == 2 for r in rows)}, ztichlo {sum(r.order == 1 for r in rows)}\n")
    print(f"{'úloha':<{width}}  {'kde':<12} {'stav':<34} {'jeden':>5} {'stavy':>5} {'nuly':>17} {'zisk':>6}  verdikt")
    for r in rows:
        nulls = " ".join(f"{b:.2f}" for b in r.nulls) or "-"
        print(f"{r.name:<{width}}  {r.host:<12} {r.state:<34} {fmt(r.single):>5} {fmt(r.states):>5} {nulls:>17} {fmt(r.gain, '+'):>6}  {r.verdict}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--stale", type=int, default=4, help="minutes after which a status without progress counts as dead")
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


def describe(checkpoint: Path, stale_minutes: int) -> Row:
    row = Row(checkpoint.stem)
    saved = json.loads(checkpoint.read_text())
    done = saved.get("done", {})
    part = "rukopis" if any(k.startswith("rukopis:") for k in done) or saved.get("phase", {}) and saved["phase"]["name"].startswith("rukopis") else "kontrola"
    if "rukopis:states" in done or any(k.startswith("rukopis:null") for k in done):
        part = "rukopis"
    control = numbers(done, "kontrola")
    manuscript = numbers(done, "rukopis")
    live = manuscript if manuscript[1] is not None or manuscript[2] else control
    row.single, row.states, row.nulls = live
    status = DATA / "lamac_status" / f"{row.name}.txt"
    age = (time.time() - status.stat().st_mtime) / 60 if status.exists() else None
    text = status.read_text() if status.exists() else ""
    host = HOST.search(text)
    row.host = host.group(1) if host else "?"
    if saved.get("finished"):
        row.order, row.state = 2, "hotovo"
    elif age is not None and age < stale_minutes:
        m = PROGRESS.search(text)
        row.state = f"{m.group(1)} {m.group(2)}/{m.group(3)} {m.group(4)} {m.group(5)}%, {m.group(7)}" if m else "běží"
    else:
        row.order, row.state = 1, f"ztichlo před {age:.0f} min" if age is not None else "bez stavu"
    row.gain, row.verdict = judge(row.name, control, manuscript, run_file_plain(row.name))
    return row


def numbers(done: dict, part: str) -> tuple[float | None, float | None, list[float]]:
    single = done.get(f"{part}:single", {}).get("bits")
    states = done.get(f"{part}:states", {}).get("bits")
    nulls = [v["bits"] for k, v in sorted(done.items()) if k.startswith(f"{part}:null")]
    return single, states, nulls


def run_file_plain(name: str) -> float | None:
    path = DATA / f"lamac_{name}_run.txt"
    if not path.exists():
        return None
    found = PLAIN.findall(path.read_text(errors="replace"))
    return float(found[-1]) if found else None


def judge(name: str, control: tuple, manuscript: tuple, plain: float | None) -> tuple[float | None, str]:
    parts = []
    gain = None
    c_single, c_states, c_nulls = control
    if c_states is not None and c_nulls:
        c_gain = sum(c_nulls) / len(c_nulls) - c_states
        ok = c_gain >= 0.1 and (plain is None or c_states <= plain + 0.25)
        parts.append(f"kontrola {'✔' if ok else '✖'} ({c_gain:+.2f}{'' if plain is None else f', {c_states:.2f}/{plain:.2f}'})")
    m_single, m_states, m_nulls = manuscript
    if m_states is not None and m_nulls:
        mean = sum(m_nulls) / len(m_nulls)
        spread = max(m_nulls) - min(m_nulls)
        gain = mean - m_states
        if gain >= 0.1 and gain > 2 * spread:
            parts.append("✔ ANO (třídní nula)" if "nullclass" in name else "? nad nulou (slabá nula)")
        elif gain < 0.05 or gain <= spread:
            parts.append("✖ NE")
        else:
            parts.append("? nerozhodnuto")
        if len(m_nulls) < 3 and "kontrola" not in name:
            parts[-1] += f" [{len(m_nulls)}/3 nul]"
    return gain, "  ".join(parts)


def fmt(value: float | None, sign: str = "") -> str:
    return "-" if value is None else f"{value:{sign}.2f}"


if __name__ == "__main__":
    main()
