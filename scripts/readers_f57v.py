"""
Five blind readers over the centre of f57v: from which side is each figure seen, and who points at whom?
(RemoteFox, 5 Oct 2026)

The main session read the centre of f57v as one figure turned four times by a quarter (back, profile, front,
profile) with hands pointing from figure to figure round the circle, and a family of wheels was built with that
order of quarters as its candidate (docs/pozorovani/f57v_kola.md). One reader, one crop. Here five subagents
each got only the centre cut out as a disc (rings covered), each turned by another angle so that "the top" is
not the same for all, and only the task to describe (readers_f57v/zadani.txt). Their answers
(readers_f57v/<reader>.json) are turned back to the page by the key (readers_f57v/key.json: degrees the picture
was turned against the clock) and tabulated by the place of the figure on the page.

Places on the page as on a clock face: 12 top, 3 right, 6 bottom, 9 left.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/readers_f57v.py > readers_f57v_run.txt
"""

from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

READINGS = Path("readers_f57v")
PLACES = {12: "top", 3: "right", 6: "bottom", 9: "left"}
VIEWS = {"zezadu": "back", "zepředu": "front", "nejde poznat": "cannot tell"}


def main() -> None:
    key = json.loads((READINGS / "key.json").read_text())
    readers = {name: json.loads((READINGS / f"{name}.json").read_text()) for name in sorted(key)}
    views: dict[str, list[str]] = {place: [] for place in PLACES.values()}
    pairs: Counter = Counter()
    unsure: Counter = Counter()
    for name, reading in readers.items():
        turned = key[name] // 30
        for figure in reading["postavy"]:
            place = PLACES[on_page(figure["hlava_hodiny"], turned)]
            views[place].append(f"{name}: {view_of(figure['pohled'])} ({figure['jistota_pohledu']})")
        for pair in reading["kdo_na_koho"]:
            ends = (PLACES[on_page(pair["od_hodin"], turned)], PLACES[on_page(pair["k_hodinam"], turned)])
            (unsure if pair["jistota"] == "nejisté" else pairs)[ends] += 1
        print(f"{name}: turned {key[name]} degrees; {len(reading['postavy'])} figures, {len(reading['napisy'])} labels ({sum(1 for label in reading['napisy'] if label['smer'] == 'paprsek')} radial)")

    print("\nfrom which side is the figure seen, by its place on the page")
    for place, seen in views.items():
        counted = Counter(text.split(": ")[1].split(" (")[0] for text in seen)
        print(f"  {place:<7}" + ", ".join(f"{view} {n}" for view, n in counted.most_common()) + "   | " + "; ".join(seen))

    print("\nwho points at whom (from -> to), readers who called it certain or fairly certain / uncertain")
    for ends in sorted(set(pairs) | set(unsure), key=lambda e: -(pairs[e] + unsure[e])):
        print(f"  {ends[0]:<7}-> {ends[1]:<7}{pairs[ends]} / {unsure[ends]}")
    joined = Counter()
    for (a, b), n in (pairs + unsure).items():
        joined[tuple(sorted((a, b)))] += n
    print("\npairs of figures joined by a hand in either direction: " + ", ".join(f"{a} and {b} {n}" for (a, b), n in joined.most_common()))


def on_page(hour: int | float, turned: int) -> int:
    nearest = min(PLACES, key=lambda place: min(abs(float(hour) % 12 - place % 12), 12 - abs(float(hour) % 12 - place % 12)))
    return (nearest % 12 + turned - 1) % 12 + 1


def view_of(seen: str) -> str:
    return VIEWS.get(seen, seen.replace("profil", "profile").replace("po směru", "clockwise").replace("proti směru", "anticlockwise").replace("ke středu", "to the centre").replace("od středu", "from the centre"))


if __name__ == "__main__":
    main()
