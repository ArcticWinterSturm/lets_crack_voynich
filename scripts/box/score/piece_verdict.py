"""
The verdict of a part of an annealing breaker's run: its states against its null draws, waiting while nulls are
missing (piece_verdict). Taken verbatim from lamac_view.py in phase 1b of the refactor.
"""

from __future__ import annotations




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
