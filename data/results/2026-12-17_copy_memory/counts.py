"""Measure necessary start-state counts without fitting a wheel or a plaintext."""

from pathlib import Path
from collections import Counter, defaultdict
from itertools import groupby
import re, sys, argparse

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_unit_reset"))
from alphabet import corpus, runs, UNIT, save

MASKS = ("e", "i", "bench", "all")


def books():
    zl = corpus("zl")
    it = corpus("it")
    yield "zl", zl
    same = {}
    for loc, line in zl.items():
        alt = it.get(loc, [])
        same[loc] = [
            dict(
                t,
                clean=t["clean"] and j < len(alt) and alt[j]["clean"] and t["word"] == alt[j]["word"],
                space=t["space"] and j < len(alt) and alt[j]["space"],
            )
            for j, t in enumerate(line)
        ]
    yield "agreement", same


def contacts(group, mask):
    cells = [(w, t["position"], i + 1) for t in group for i, w in enumerate(UNIT.findall(t["word"]))]
    i = 0
    while i < len(cells):
        w, pos, idx = cells[i]
        i += 1
        z = w
        if w == "q" and i < len(cells) and cells[i][0] == "o":
            w = z = "qo"
            i += 1
        elif w == "e" and mask in ("all", "e"):
            while i < len(cells) and cells[i][0] == "e":
                w += "e"
                i += 1
            if i == len(cells):
                break
        elif mask in ("all", "i") and re.fullmatch("ai+n", w):
            z = "ain"
        elif mask in ("all", "bench") and re.fullmatch("c[ktpf]h", w):
            z = w[1]
        yield z, w, pos, idx


def sites(book, mask):
    for group in runs(book):
        line = group[0]["locus"]
        page = group[0]["page"]
        seq = list(contacts(group, mask))
        for i, (base, _, word, unit) in enumerate(seq):
            if base != "qo":
                continue
            yield page, line, f"{line}.{word}/{unit}", seq[i + 1 :]


def prefix_data(book, mask):
    # A basic prefix ending in a marked contact gives a bound
    # at least as large as any extension up to its next mark.
    data = defaultdict(list)
    for page, line, loc, tail in sites(book, mask):
        base = []
        visible = []
        for z, w, *_ in tail:
            base.append(z)
            visible.append(w)
            if (
                (z == "e" and mask in ("all", "e"))
                or (z == "ain" and mask in ("all", "i"))
                or (z in ("k", "t", "p", "f") and mask in ("all", "bench"))
            ):
                data[tuple(base)].append((page, line, loc, tuple(visible)))
    return data


def examine(book, name, mask):
    data = prefix_data(book, mask)
    for domain, j in (("book", None), ("side", 0), ("line", 1)):
        for base, items in data.items():
            groups = defaultdict(list)
            for x in items:
                groups["*" if j is None else x[j]].append(x)
            for group, rows in groups.items():
                readings = Counter(x[-1] for x in rows)
                if len(readings) < 2:
                    continue
                counts = sorted(readings.values(), reverse=True)
                examples = {}
                for _, _, loc, t in rows:
                    examples.setdefault(t, loc)
                yield dict(
                    sample=name,
                    mask=mask,
                    domain=domain,
                    key=group,
                    base=" ".join(base),
                    sites=len(rows),
                    variants=len(readings),
                    **{f"miss{n}": sum(counts[n:]) for n in (1, 2, 4)},
                    examples=" | ".join(f"{''.join(t)} ({readings[t]}) {examples[t]}" for t in sorted(examples)),
                )


def run(out):
    details = []
    summary = []
    for name, book in books():
        for mask in MASKS:
            rows = list(examine(book, name, mask))
            details.extend(rows)
            for domain in ("book", "side", "line"):
                group = [r for r in rows if r["domain"] == domain]
                stats = dict(sample=name, mask=mask, domain=domain, conflicts=len(group))
                for k in ("variants", "miss1", "miss2", "miss4"):
                    if not group:
                        stats[k] = int(k == "variants")
                        stats[k + "_at"] = "-"
                        continue
                    w = min(group, key=lambda r: (-r[k], len(r["base"].split()), -r["sites"], r["base"], r["key"]))
                    stats[k] = w[k]
                    stats[k + "_at"] = w["key"] + ":" + w["base"] if w[k] else "-"
                summary.append(stats)
                print(
                    name,
                    mask,
                    domain,
                    stats["variants"],
                    stats["variants_at"],
                    stats["miss1"],
                    stats["miss2"],
                    stats["miss4"],
                )
    save(out / "prefixes.tsv", details)
    save(out / "bounds.tsv", summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
