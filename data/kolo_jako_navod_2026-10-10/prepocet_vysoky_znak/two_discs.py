"""
Second count, key vysoky_znak: the open tall signs of the wheel taken as two discs (RemoteFox's two wheels):
the outer one is ring 1 with place 9 of the row, the inner one rings 3 and 4 together. How many lie in two arcs,
and in how many of all deals of the loops among the same places as few lie outside. Also the open signs of
every band against two drawn borders: the second and third 169v of the row, and the halves of the row.

Reading: tedar at 207 to 220 degrees of ring 3 (scan), pchchy with p. Run from data/ with this folder on
PYTHONPATH.
"""

from __future__ import annotations

import json
import wheel_chance
from pathlib import Path

HERE = Path(__file__).parent


def main() -> None:
    signs = json.loads((HERE / "wheel_inventory.json").read_text())
    for sign in signs:
        sign["angle"] = wheel_chance.LEGS.get((sign["band"], sign["item"]), sign["angle"])
        if sign["band"] == "prstenec3" and sign["item"] == "kedar":
            sign.update(item="tedar", sign="t", loop="looped")
    open_signs = [sign for sign in signs if not wheel_chance.forced(sign, "report") and not (sign["band"] == "prstenec2" and sign["legs"] == 2) and not sign["band"].startswith("centre")]
    discs = {"outer disc (ring 1 and place 9 of the row)": ("prstenec1", "prstenec2"), "inner disc (rings 3 and 4)": ("prstenec3", "prstenec4")}
    for name, bands in discs.items():
        here = sorted((sign for sign in open_signs if sign["band"] in bands), key=lambda sign: sign["angle"])
        row = [sign["loop"] == "looped" for sign in here]
        wrong = wheel_chance.outside(row)
        good, whole = wheel_chance.dealt(row, wrong)
        print(f"{name}: open {len(row)}, looped {sum(row)}, in two arcs {len(row) - wrong}; dealt anew as few outside in {good} of {whole} ({100 * good / whole:.2f} %)")
        print("   " + " ".join(f"{sign['item']}:{sign['sign']}@{sign['angle']:.0f}" for sign in here))
    borders = {"between the second and third 169v of the row (90.3 to 180.7)": (90.3, 180.7), "the half of the row with p at place 9 (134.1 to 304.3)": (134.1, 304.3)}
    for name, (start, end) in borders.items():
        print(f"looped arc taken as {name}:")
        for band in ("prstenec1", "prstenec3", "prstenec4"):
            here = [sign for sign in open_signs if sign["band"] == band]
            fits = [sign for sign in here if (sign["loop"] == "looped") == ((sign["angle"] - start) % 360 <= (end - start) % 360)]
            print(f"   {band}: {len(fits)} of {len(here)}; misses: " + " ".join(f"{sign['item']}:{sign['sign']}@{sign['angle']:.0f}" for sign in here if sign not in fits))


if __name__ == "__main__":
    main()
