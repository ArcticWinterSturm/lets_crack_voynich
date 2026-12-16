"""Upper bounds for two quarter turns at the selected y mark, including its whole angular width."""

from __future__ import annotations

import csv
import argparse
from pathlib import Path
from collections import Counter

from box import sources
from diameter import ROW
from box.wheel import cut
from diameter import save
from box.wheel import arcs
from diameter import targets
from box.language import attached

START = ROW[31]


def permitted() -> list[dict]:
    """Intersect the initial and final constraints before back-projecting the middle target."""
    source = arcs.arc(START.start, START.end)
    final = tuple(arcs.shifted(s, -180) for s in targets(True))
    initial = arcs.common((source,), final)
    assert len(initial) == 1 and abs(initial[0][1] - initial[0][0] - (START.end - START.start)) < 1e-8
    results = []
    for step in (90, -90):
        for ring in (4, 3, 1):
            for item in cut.items(ring):
                for a in cut.atoms_of(item, cut.UNIT):
                    back = arcs.shifted(arcs.arc(a.start, a.end), -step)
                    for lo, hi in arcs.common(initial, (back,)):
                        ray = (lo + hi) / 2
                        assert cut.cross(ring, ray + step, cut.UNIT)[0].through[0].text == a.text
                        assert cut.cross(4, ray + 180, cut.UNIT)[0].item.text == "o"
                        results.append(
                            dict(
                                step=step,
                                ring=ring,
                                item=item.text,
                                unit=a.text,
                                start=round(lo, 5),
                                end=round(hi, 5),
                                centre=int(lo <= START.middle < hi),
                            )
                        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    book = sources.pages("zl")
    print(sources.banner(book))
    paths = permitted()
    save(root / "paths.tsv", paths)
    examples = Path(__file__).resolve().parent.parent / "2026-12-16_signs" / "examples.tsv"
    with examples.open(encoding="utf-8") as stream:
        chosen = {r["location"] for r in csv.DictReader(stream, delimiter="\t")}
    index = attached.evidence()
    rows = []
    for line in book.lines():
        w = line[0]
        if w.sign_kind != "L" or w.sign != "y" or len(line) < 3 or line[2].readings(1)[0][0] != "o":
            continue

        loc = w.locus + ".1"
        head = line[1].readings(1)[0][0]
        matches = [r for r in paths if r["unit"] == head]
        r4 = [r for r in matches if r["ring"] == 4]
        rows.append(
            dict(
                location=loc,
                selected=int(loc in chosen),
                first=w.written,
                second=line[1].written,
                third=line[2].written,
                unit=head,
                cw=int(any(r["centre"] and r["step"] == 90 for r in r4)),
                ccw=int(any(r["centre"] and r["step"] == -90 for r in r4)),
                full_width=int(bool(r4)),
                any_ring=int(bool(matches)),
                gallery=index[loc]["gallery"],
            )
        )

    assert len(chosen) == 45 and chosen == {r["location"] for r in rows if r["selected"]}
    save(root / "middle.tsv", rows)
    for part in [[r for r in rows if r["selected"]], rows]:
        print(len(part), Counter(r["unit"] for r in part))
        print({k: sum(r[k] for r in part) for k in ("cw", "ccw", "full_width", "any_ring")})


if __name__ == "__main__":
    main()
