"""
Summary of the brute force score checks of 20 Oct 2026 (scores s2 and s3 of lamac_hruba), read from the kept
outputs data/hruba_s2_controls_run.txt, data/hruba_s3_controls_run.txt and data/hruba_s3_manuscript_run.txt.

Question  does the score find a plant that the program writes only in part (foreign pieces), and how large is the
          manuscript's statistic against the null text under s3?
Measure   per control section: the planted program's rank among the annealed programs by
          lamac_hruba.ranking_score (s2: min(gain, vs single); s3: gain per written piece; nsh: the smaller of that gain and that gain
          less the same program's gain on the shuffled text), recomputed from the rows, so runs cut by the time limit get a
          rank too. Per manuscript section: the distribution of the ranking statistic over its annealed programs.
Null      s3: the regrouped null of each program; nsh: the same program on the text with its words shuffled
          across the lines; "s3 null" section: the s6 sample's words shuffled across its pages.
Control   the plant sections themselves (program A = k2 opposite prev proj_above + prev prev proj_below).
Merging   none here; every run read the manuscript in the canon units (sh bench, bench order open, p and f apart).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/hruba_score_summary.py > hruba_score_summary_run.txt
"""

from __future__ import annotations

import re
import statistics
from pathlib import Path

CONTROLS = (Path("hruba_s2_controls_run.txt"), Path("hruba_s3_controls_run.txt"))
MANUSCRIPT = Path("hruba_s3_manuscript_run.txt")
PLANT = "k2 opposite prev proj_above + prev prev proj_below"
SECTION = re.compile(r"^=== (.+) \((\w+)\)$", re.MULTILINE)
ROW = re.compile(r"^   (k\d .+?)\s{2,}cover (\d+)%.*?\| single ([\d.]+) \| program ([\d.]+)(.*)$")
FIELD = {
    "written": re.compile(r"\| written (\d+) "),
    "gain": re.compile(r"\| gain ([+-][\d.]+)"),
    "diff": re.compile(r"\| diff ([+-][\d.]+)"),
}


def main() -> None:
    print("controls: the plant's rank by the ranking score, recomputed from the rows")
    print(f"{'section':70} {'rank':>9} {'gain':>7} {'vs single':>9} {'diff':>7} {'written':>7}  plant line")
    for path in CONTROLS:
        for tag, try_id, rows, plant_line in read_sections(path):
            print_control(f"{tag} ({try_id})", rows, plant_line)

    print()
    print("manuscript and null: the ranking statistic over the annealed programs")
    for tag, try_id, rows, _ in read_sections(MANUSCRIPT):
        print_distribution(f"{tag} ({try_id})", rows)


def read_sections(path: Path) -> list[tuple[str, str, list[dict], str]]:
    text = path.read_text()
    marks = list(SECTION.finditer(text))
    sections = []
    for mark, following in zip(marks, marks[1:] + [None]):
        body = text[mark.end() : following.start() if following else len(text)]
        rows = [row for line in body.splitlines() if (row := parse_row(line)) is not None]
        plant_line = next((line for line in body.splitlines() if line.startswith("PLANT")), "")
        sections.append((mark.group(1), mark.group(2), rows, plant_line))
    return sections


def parse_row(line: str) -> dict | None:
    match = ROW.match(line)
    if match is None:
        return None

    program, cover, single, program_bits, rest = match.groups()
    row = {
        "program": program.strip(),
        "cover": int(cover) / 100,
        "vs_single": round(float(single) - float(program_bits), 3),
    }
    for name, pattern in FIELD.items():
        found = pattern.search(rest)
        if found:
            row[name] = float(found.group(1))
    row["score"] = "s3" if "written" in row else "s2"
    return row if "gain" in row else None


def ranking_score(row: dict) -> float:
    if "diff" in row:
        return min(row["gain"], row["diff"])
    return row["gain"] if row["score"] == "s3" else min(row["gain"], row["vs_single"])


def print_control(label: str, rows: list[dict], plant_line: str) -> None:
    plant = next((r for r in rows if r["program"] == PLANT), None)
    if plant is None:
        print(f"{label:70} {'-':>9}  plant not annealed ({len(rows)} rows)")
        return

    ranked = sorted(rows, key=ranking_score, reverse=True)
    rank = f"{1 + ranked.index(plant)}/{len(rows)}"
    diff = f"{plant['diff']:+.3f}" if "diff" in plant else ""
    written = f"{plant['written']:.0f}" if "written" in plant else ""
    shown = plant_line.split(": ", 1)[1] if plant_line else "(no plant line: run cut)"
    print(f"{label:70} {rank:>9} {plant['gain']:+7.3f} {plant['vs_single']:+9.3f} {diff:>7} {written:>7}  {shown}")


def print_distribution(label: str, rows: list[dict]) -> None:
    values = [ranking_score(r) for r in rows]
    statistic = (
        "diff (gain less the shuffled text's gain)" if all("diff" in r for r in rows) else "gain per written piece"
    )
    deciles = statistics.quantiles(values, n=10, method="inclusive")
    best = max(rows, key=ranking_score)
    print(f"{label}: {len(values)} programs, {statistic}")
    print(
        f"   mean {statistics.mean(values):+.3f}, sd {statistics.stdev(values):.3f}, median {statistics.median(values):+.3f}, p90 {deciles[-1]:+.3f}, max {max(values):+.3f} ({best['program']}, written {best.get('written', 0):.0f})"
    )


if __name__ == "__main__":
    main()
