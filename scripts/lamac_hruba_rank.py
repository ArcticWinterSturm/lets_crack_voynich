"""
The watch screen of the brute force over wheel procedures (lamac_hruba.py): the shards per language with a bar,
the programs annealed and skipped, how many programs beat reading without the wheel (the one number that matters),
a histogram of the smaller of the two gains, the best few programs and a verdict in words. Programs skipped for
low cover are counted, not listed. All shards are read: the running ones, the finished ones and those put aside
(checkpoints/zpracovano, stare).

Run from the root or data/:
python scripts/lamac_hruba_rank.py [--top 5] [--lang ofr]
watch -n 30 ~/voynich_venv/bin/python3 scripts/lamac_hruba_rank.py
"""

from __future__ import annotations

import re
import sys
import json
import time
import argparse
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lamac_prehled import bar  # noqa: E402
from lamac_prehled import balls  # noqa: E402
from lamac_prehled import program_words  # noqa: E402
from lamac_prehled import LANGUAGE_NAMES  # noqa: E402
from lamac_prehled import checkpoint_states  # noqa: E402
from lamac_prehled import remote_statuses  # noqa: E402

STALE_MINUTES = 9
TABLES_TOTAL = {"": 111859}
BINS = [(-9.0, -1.0), (-1.0, -0.5), (-0.5, -0.3), (-0.3, -0.15), (-0.15, -0.05), (-0.05, 0.05), (0.05, 0.15), (0.15, 0.3), (0.3, 9.0)]
BLOCKS = " ▁▂▃▄▅▆▇█"
LEVELS = {"velmi dobrý": 4, "dobrý": 3, "nevíme": 2, "meh": 1, "špatný": 0}


def main() -> None:
    args = parse_args()
    shards = read_shards(args.lang)
    records = [r for shard in shards for r in shard["records"] if "skipped" not in r]
    skipped = sum(1 for shard in shards for r in shard["records"] if "skipped" in r)
    print(f"{time.strftime('%H:%M:%S')}  hrubá síla přes programy kola: písmeno na kruhu 1 až 4, až dva tahy, opis kusu, dvě cesty")
    for line in shard_lines(shards):
        print(line)
    better = [r for r in records if r["vs_single"] > 0 and r["gain"] > 0]
    above_null = sum(1 for r in records if r["gain"] > 0)
    print(f"\nprogramů prožíháno {len(records):,} · vynecháno pro malé krytí {skipped:,}".replace(",", " "))
    print(f"LEPŠÍ NEŽ BEZ KOLA: {len(better)} z {len(records)}      nad nulou (ale pod čtením bez kola): {above_null - len(better)}")
    if records:
        gains = sorted(min(r["gain"], r["vs_single"]) for r in records)
        print(f"menší ze zisků:  {histogram(gains)}   medián {gains[len(gains) // 2]:+.2f} · 90. percentil {gains[int(len(gains) * 0.9)]:+.2f} · nejlepší {gains[-1]:+.2f}")
    print(f"\nverdikt: {overall_verdict(records, better)}")

    if records:
        records.sort(key=lambda r: -min(r["gain"], r["vs_single"]))
        print(f"\nnejlepších {min(args.top, len(records))} (řazeno podle menšího ze dvou zisků; hledaný program čte líp než bez kola i než nula)")
        print("   ●●●● velmi dobrý · ●●●○ dobrý · ●●○○ nevíme · ●○○○ meh · ○○○○ špatný")
        for r in records[: args.top]:
            print(f"   {balls(LEVELS[verdict(r)])}  {program_words(r['program'])}   [{r['program']}]")
            print(f"         {LANGUAGE_NAMES.get(r['lang'], r['lang'])}: kolo umí napsat {r['cover']:.0%} kusů textu · s kolem {r['program_bits']:.2f} bitu, bez kola {r['single']:.2f}, zpřeházené kolo {r['null']:.2f} · ve slovech jazyka {r['lexicon']:.0%} textu")


def read_shards(lang: str | None) -> list[dict]:
    """Every shard with its language, state (hotovo, běží, stojí) and records: from the store and the local
    files (checkpoint_states), plus the put-aside files; the state and the machine from the statuses in the store."""
    statuses = remote_statuses()
    states = dict(checkpoint_states(set(), {job: float(v.get("time") or 0) for job, v in statuses.items()}))
    for folder in ("zpracovano", "stare"):
        for path in sorted((DATA / "checkpoints" / folder).glob("hruba_*.json")):
            if ".sync-conflict-" not in path.name:
                states[path.stem] = json.loads(path.read_text())
    shards = []
    for name, saved in sorted(states.items()):
        m = re.match(r"hruba_(\d+)of(\d+)_([a-z]+)(?:_(\w+))?$", name)
        if not m or saved is None or (lang and m.group(3) != lang):
            continue
        shards.append({"name": name, "shard": int(m.group(1)), "shards": int(m.group(2)), "lang": m.group(3), "tag": m.group(4) or "", "state": shard_state(saved, statuses.get(name)), "host": shard_host(statuses.get(name)), "records": saved.get("records", [])})
    for shard in shards:
        for r in shard["records"]:
            r["lang"] = shard["lang"]
    return shards


def shard_state(saved: dict, status: dict | None) -> str:
    """hotovo by the checkpoint; běží with a status fresher than STALE_MINUTES; stojí otherwise."""
    if saved.get("finished"):
        return "hotovo"
    if status and (time.time() - float(status.get("time") or 0)) / 60 < STALE_MINUTES:
        return "běží"
    return "stojí"


def shard_host(status: dict | None) -> str:
    """The machine named in the shard's status (`job @host ...`), or nothing."""
    m = re.search(r"@(\S+)", status["text"]) if status else None
    return m.group(1) if m else ""


def shard_lines(shards: list[dict]) -> list[str]:
    """One line per language: the bar of the shards, how many are done, run and stand."""
    lines = []
    for lang in sorted({s["lang"] for s in shards}):
        own = [s for s in shards if s["lang"] == lang]
        total = own[0]["shards"]
        done = [s for s in own if s["state"] == "hotovo"]
        per_shard = max((sum(1 for r in s["records"] if "skipped" not in r) for s in done), default=0)
        partial = sum(min(1.0, sum(1 for r in s["records"] if "skipped" not in r) / per_shard) for s in own if s["state"] != "hotovo") if per_shard else 0
        standing = [s for s in own if s["state"] == "stojí"]
        hosts = ", ".join(sorted({s["host"] for s in standing if s["host"]}))
        counts = [f"běží {sum(1 for s in own if s['state'] == 'běží')}"] if any(s["state"] == "běží" for s in own) else []
        if standing:
            counts.append(f"stojí {len(standing)}" + (f" ({hosts} vypadl)" if hosts else ""))
        if len(own) < total:
            counts.append(f"nezačato {total - len(own)}")
        lines.append(f"   {LANGUAGE_NAMES.get(lang, lang):<24} {bar(100 * (len(done) + partial) / total)} {len(done)}/{total} střípků hotovo" + "".join(f" · {c}" for c in counts))
        for s in sorted((s for s in own if s["state"] != "hotovo"), key=lambda s: s["shard"]):
            seen = len(s["records"])
            expected = per_shard or (TABLES_TOTAL.get(s["tag"], 0) // s["shards"] if TABLES_TOTAL.get(s["tag"]) else 0)
            progress = f"{bar(100 * min(1.0, seen / expected), 20)} {100 * seen / expected:3.0f} %  {seen:,}/{expected:,} tabulek".replace(",", " ") if expected else f"{seen} tabulek"
            lines.append(f"      střípek {s['shard'] + 1:>2}/{s['shards']}  {progress}  {s['state']}" + (f" @{s['host']}" if s["host"] else ""))
    return lines


def histogram(gains: list[float]) -> str:
    counts = [sum(1 for g in gains if low <= g < high) for low, high in BINS]
    top = max(counts) or 1
    cells = "".join(BLOCKS[min(8, int(round(8 * c / top)))] if c else " " for c in counts)
    return f"−1 │{cells[:5]}│0│{cells[5:]}│ +0,3"


def overall_verdict(records: list[dict], better: list[dict]) -> str:
    if not records:
        return "zatím nic prožíháno"
    if any(min(r["gain"], r["vs_single"]) >= 0.3 for r in better):
        return "JE CO ČÍST: aspoň jeden program čte líp než bez kola i než nula o 0,3 bitu, číst jeho klíč a řádky ve výpisu"
    if better:
        return f"slabé: {len(better)} programů čte o fous líp než bez kola, zisk pod 0,3 bitu, nejspíš šum"
    return "žádná naděje: každý prožíhaný program čte hůř než bez kola; kolo jako postup po položkách text nenese"


def verdict(r: dict) -> str:
    """One word by the smaller of the two gains (the control of the wheel breaker had +0.5 and +0.7)."""
    g = min(r["gain"], r["vs_single"])
    if g >= 0.3:
        return "velmi dobrý"
    if g >= 0.15:
        return "dobrý"
    if g >= 0.05:
        return "nevíme"
    if g > -0.05:
        return "meh"
    return "špatný"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--top", type=int, default=5)
    p.add_argument("--lang", default=None)
    return p.parse_args()


if __name__ == "__main__":
    main()
