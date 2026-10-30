"""
The rings of f57v as items with their arcs (load_rings: ring -> [(text, start, end)] from f57v_prstence.tsv, the
reading joined as f57v_reading.joined does), the middle of an arc (middle), the click of the row (CLICK) and the
turns of the inner wheel (TURNS). Taken verbatim from lamac_kolo.py (the ring breaker of 14 Oct 2026, archived) in
phase 1b of the refactor.
"""

from __future__ import annotations

import csv
from pathlib import Path
from f57v_reading import joined

RINGS_TABLE = Path("f57v_prstence.tsv")
CLICK = 360 / 68
TURNS = 17


def load_rings() -> dict[int, list[tuple[str, float, float]]]:
    with RINGS_TABLE.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    raw = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}
    return {ring: joined(raw)[f"prstenec{ring}"] for ring in (1, 2, 3, 4)}


def middle(start: float, end: float) -> float:
    return (start + (end - start) % 360 / 2) % 360
