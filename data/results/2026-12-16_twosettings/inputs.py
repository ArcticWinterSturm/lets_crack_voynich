"""Line samples, measured wheel and bounds that hold even for an unknown layout."""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path

from box import sources
from box.wheel import two_discs


def save(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def lines(name: str) -> dict:
    book = sources.pages(name)
    print(sources.banner(book))
    rows = {}
    for line in book.lines():
        first = line[0]
        if len(line) < 3 or first.sign_kind != "L":
            continue

        pair = tuple(w.readings(1)[0][0] for w in line[1:3])
        assert first.locus not in rows
        rows[first.locus] = dict(
            locus=first.locus,
            sign=first.sign,
            first=first.written,
            second=line[1].written,
            third=line[2].written,
            a=pair[0],
            b=pair[1],
            plain=int(
                all(w.before == " " for w in line[1:3]) and not any(w.uncertain or "?" in w.written for w in line[:3])
            ),
            fold=0 if first.page == "fRos" else int(re.match(r"f(\d+)", first.page).group(1)) % 5,
        )
    return rows


def wheel() -> dict:
    disc = two_discs.Discs.drawn().standing(0)
    return {r: [h.signs[h.under] if (h := disc.on_spoke(i)[r]) else "-" for i in range(68)] for r in (1, 3, 4)}


def samples() -> dict:
    zl, it = lines("zl"), lines("it")
    keys = ("first", "sign", "a", "b")
    both = {
        k: z for k, z in zl.items() if z["plain"] and k in it and it[k]["plain"] and all(z[f] == it[k][f] for f in keys)
    }
    return dict(zl=zl, it=it, both=both)


def bounds(rows: list, merge: bool) -> dict:
    def unit(name: str) -> str:
        return "s" if merge and name == "r" else name

    counts = Counter((unit(r["a"]), unit(r["b"])) for r in rows)
    top = sorted(counts.values(), reverse=True)
    return dict(
        merge_rs=int(merge),
        lines=len(rows),
        pairs=len(top),
        top17=sum(top[:17]),
        top68=sum(top[:68]),
        need90=next(i for i in range(1, len(top) + 1) if 10 * sum(top[:i]) >= 9 * len(rows)),
        qq=counts["q", "q"],
    )


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    data = samples()
    rings = wheel()
    save(out / "spokes.tsv", [dict(place=i + 1, **{f"r{k}": v[i] for k, v in rings.items()}) for i in range(68)])
    save(out / "lines.tsv", [dict(sample=s, **r) for s, batch in data.items() for r in batch.values()])
    limits = []
    for sample, batch in data.items():
        for sign in sorted({r["sign"] for r in batch.values()}):
            rows = [r for r in batch.values() if r["sign"] == sign]
            for merge in (False, True):
                limits.append(dict(sample=sample, sign=sign, **bounds(rows, merge)))
    save(out / "limits.tsv", limits)
    for result in limits:
        if result["sign"] == "y":
            print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
