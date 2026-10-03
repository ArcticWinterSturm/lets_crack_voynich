"""
Catalogue of word parts: prefixes, cores and endings of the paragraph text, and what combines with what.

Writes ../docs/gramatika/KATALOG.md (generated; do not edit by hand).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/part_catalog.py
"""

from __future__ import annotations

from pathlib import Path
from collections import Counter
from pages import voynich_pages
from word_parts import split

CORES = 80
NONE = "∅"


def main() -> None:
    rows = []
    for page in voynich_pages():
        if page.language not in ("A", "B"):
            continue
        for word in page.words:
            prefix, core, ending = ("".join(part) or NONE for part in split(word))
            rows.append((page.language, prefix, core, ending))
    total = len(rows)
    out = ["# Katalog částí slova", "", f"Generuje `scripts/part_catalog.py` z odstavcového textu ({total} slov; A {sum(r[0] == 'A' for r in rows)}, B {sum(r[0] == 'B' for r in rows)}). Slovo = předpona + jádro + koncovka (`scripts/word_parts.py`), volné varianty sloučené. {NONE} = část chybí.", ""]

    for index, title in ((1, "Předpony"), (3, "Koncovky")):
        counts = Counter(r[index] for r in rows)
        out += [f"## {title}", "", "| část | slov | podíl | podíl v A | podíl v B | různých jader |", "|---|---|---|---|---|---|"]
        for part, count in counts.most_common():
            shares = [sum(r[index] == part for r in rows if r[0] == lang) / sum(r[0] == lang for r in rows) for lang in "AB"]
            out.append(f"| `{part}` | {count} | {count / total:.1%} | {shares[0]:.1%} | {shares[1]:.1%} | {len({r[2] for r in rows if r[index] == part})} |")
        out.append("")

    prefixes = [p for p, _ in Counter(r[1] for r in rows).most_common()]
    endings = [e for e, _ in Counter(r[3] for r in rows).most_common()]
    pair = Counter((r[1], r[3]) for r in rows)
    prefix_count = Counter(r[1] for r in rows)
    ending_count = Counter(r[3] for r in rows)
    out += ["## Předpona × koncovka", "", "Počet slov; v závorce násobek toho, co by vyšlo, kdyby se předpona a koncovka volily nezávisle (1,0 = nezávislé).", "", "| | " + " | ".join(f"`{e}`" for e in endings) + " |", "|---|" + "---|" * len(endings)]
    for p in prefixes:
        cells = []
        for e in endings:
            expected = prefix_count[p] * ending_count[e] / total
            cells.append(f"{pair[p, e]} ({pair[p, e] / expected:.1f})" if expected >= 5 else str(pair[p, e]))
        out.append(f"| `{p}` | " + " | ".join(cells) + " |")
    out.append("")

    cores = Counter(r[2] for r in rows)
    ranked = cores.most_common()
    running, marks = 0, {}
    for rank, (_, count) in enumerate(ranked, 1):
        running += count
        for level in (0.5, 0.8, 0.9, 0.95):
            if level not in marks and running >= level * total:
                marks[level] = rank
    out += ["## Jádra", "", f"{len(cores)} různých jader; {sum(c == 1 for c in cores.values())} se vyskytne jednou. Polovinu slov pokryje {marks[0.5]} jader, 80 % {marks[0.8]}, 90 % {marks[0.9]}, 95 % {marks[0.95]}.", "", f"Prvních {CORES} jader: s kolika různými předponami a koncovkami se pojí a které jsou nejčastější.", "", "| jádro | slov | A | B | předpon | koncovek | nejčastější předpony | nejčastější koncovky | nejčastější celá slova |", "|---|---|---|---|---|---|---|---|---|"]
    for core, count in ranked[:CORES]:
        own = [r for r in rows if r[2] == core]
        with_prefix = Counter(r[1] for r in own)
        with_ending = Counter(r[3] for r in own)
        whole = Counter((r[1] + r[2] + r[3]).replace(NONE, "") or NONE for r in own)
        out.append(f"| `{core}` | {count} | {sum(r[0] == 'A' for r in own)} | {sum(r[0] == 'B' for r in own)} | {len(with_prefix)} | {len(with_ending)} | " + " | ".join(", ".join(f"`{k}` {v}" for k, v in table.most_common(4)) for table in (with_prefix, with_ending, whole)) + " |")
    out.append("")

    grid = len(prefixes) * len(endings)
    out += ["## Jak plná je mřížka", "", "Kolik z možných kombinací předpona × koncovka se u jádra opravdu vyskytne (z " + str(grid) + " možných).", "", "| jádro | slov | obsazených kombinací | podíl |", "|---|---|---|---|"]
    for core, count in ranked[:20]:
        filled = len({(r[1], r[3]) for r in rows if r[2] == core})
        out.append(f"| `{core}` | {count} | {filled} | {filled / grid:.0%} |")
    Path("../docs/gramatika/KATALOG.md").write_text("\n".join(out) + "\n")
    print("\n".join(out[:40]))
    print("\n".join(line[:230] for line in out if line.startswith("| `") and "možných" not in line)[-6000:])


if __name__ == "__main__":
    main()
