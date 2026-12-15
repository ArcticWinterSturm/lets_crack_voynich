"""Post hoc extreme sensitivity check on the manuscript, with fresh permutation draws."""

from collections import defaultdict, Counter
import json
from pathlib import Path
import random
import sys
from interior import slots, alternatives, reader, save, table


def main(root):
    pages = json.loads((root / "real.json").read_text())
    pools, windows = slots(pages)
    classify = reader(root)
    possible = sorted(set(w for _, parts in windows for w in alternatives(pools, parts)))
    codes = dict(zip(possible, classify([(w, None, None) for w in possible])))
    by_page = defaultdict(list)
    for info, parts in windows:
        by_page[parts[0][0][0]].append(parts)

    def evaluate(slots_in_page, groups):
        results = Counter(
            codes["".join(groups[k][i][a:b] for k, i, a, b in parts)] for parts in slots_in_page
        )
        return results[1], results[1] + results[2]

    def shuffled(p, rng):
        return {k: rng.sample(v, len(v)) for k, v in p.items()}

    search = random.Random(531051)
    test = random.Random(531052)
    totals = {panel: [[0, 0] for _ in range(1000)] for panel in ("odd", "all")}
    choices = []
    orig = defaultdict(Counter)
    for page, targets in by_page.items():
        local = {k: pools[k] for k in dict.fromkeys(k for parts in targets for k, _, _, _ in parts)}
        best = local
        loss, free = evaluate(targets, local)
        initial = (loss, free)
        for t in range(128):
            candidate = shuffled(local, search)
            a, b = evaluate(targets, candidate)
            if (a, -b) < (loss, -free):
                best, loss, free = candidate, a, b
        assert all(Counter(best[k]) == Counter(local[k]) for k in local)
        choices.append(
            dict(
                page=pages[page]["page"],
                odd=page % 2,
                windows=len(targets),
                original_loss=initial[0],
                original_free=initial[1],
                selected_loss=loss,
                selected_free=free,
            )
        )
        for panel in ("all", "odd"):
            if panel == "all" or page % 2:
                orig[panel].update(dict(lost=initial[0], free=initial[1], q=len(targets)))
        for rep in range(1000):
            a, b = evaluate(targets, shuffled(best, test) if rep else best)
            for panel in ("all", "odd"):
                if panel == "all" or page % 2:
                    totals[panel][rep][0] += a
                    totals[panel][rep][1] += b
    save(root / "selected.tsv", choices)
    for panel, rows in totals.items():
        (r,) = [r for r in table(root / "scores.tsv") if r["panel"] == panel and r["name"] == "real"]
        assert all(int(r[k]) == v for k, v in orig[panel].items())
        x, y = rows[0]
        assert all(b > 0 for a, b in rows)
        p = sum(a * y <= x * b for a, b in rows) / 1000
        print(
            panel,
            "selected",
            x,
            "of",
            y,
            "fresh shuffle mean %",
            round(sum(100 * a / b for a, b in rows[1:]) / 999, 4),
            "p",
            p,
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
