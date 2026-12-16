"""I546. Frozen manuscript and comparison runs after the calibration passed."""
import csv
import sys
from pathlib import Path

import conditional
import paired
from box import sources
from choice import source, write
from wide import sample, sizes, test_ranks


def check_gate():
    with Path(__file__).with_name("calibration.tsv").open() as stream:
        table = list(csv.DictReader(stream, delimiter="\t"))
    assert len(table) == 384
    for writer in ("ending", "position", "coin"):
        hits = {r["seed"] for r in table if r["writer"] == writer and r["hit"] == "1"
                and (writer == "coin" or r["test"] == writer)}
        assert (len(hits) <= 3 if writer == "coin" else len(hits) >= 24)


def benched(word):
    return "".join("c"+t+"h" if t in "ktpf" and len(t) == 1 else t for t in paired.TOK.findall(word))


def verify_mask(rows, sites):
    changes = {}
    for site in sites:
        key = site["page"], site["line"], site["index"]
        other = site["form"] if site["mark"] else benched(site["form"])
        assert other != site["actual"] and key not in changes
        changes[key] = other
    synthetic = []
    for r in rows:
        words = [changes.get((r["page"], r["line"], j), w) for j, w in enumerate(r["real"].split(), 1)]
        synthetic.append({**r, "real": " ".join(words)})
    flipped, _, _ = sample(synthetic)
    for a, b in zip(sites, flipped, strict=True):
        assert a["mark"] != b["mark"]
        assert all(a[k] == b[k] for k in a if k not in ("actual", "mark", "text", "before"))
    print("All", len(sites), "flips preserve inputs.")


def example_table(root, sites, y, cells, scores, records):
    best = max(range(1, 4), key=lambda j: round(records[j]["contrast"], 10))
    audit = []
    for g in cells:
        order = {j: sorted(g, key=lambda i: -round(scores[i, j], 10)) for j in (0, best)}
        for i in g:
            guesses = {"guess_"+records[j]["test"]: benched(sites[i]["form"]) if i in ranks[:sum(y[g])]
                       else sites[i]["form"] for j, ranks in order.items()}
            audit.append({"order": int(i), **guesses, **sites[i]})
    audit.sort(key=lambda r: r["order"])
    write(root/"choices.tsv", audit)
    print("page line before position", records[best]["test"], "actual")
    for row in audit[:10]:
        print(*(row[k] for k in ("page", "line", "before", "guess_position", "guess_"+records[best]["test"], "actual")))


def report(root):
    check_gate()
    rows = source()
    results = []

    def measure(data, name, field="real"):
        sites, y, groups = sample(data, field)
        info = sizes(sites, groups)
        if name == "real":
            assert info["enough"]
            verify_mask(rows, sites)
        if not all(groups):
            results.append({"name": name, **info, "test": "unavailable", "hit": 0})
            return
        records, scores = test_ranks(sites, y, groups)
        results.extend({"name": name, **info, **row} for row in records)
        print(name, info["cells0"], info["cells1"], info["enough"],
              [row["test"] for row in records if row["hit"]])
        if name == "real":
            print(*records, sep="\n")
            example_table(root, sites, y, groups[1], scores, records)

    measure(rows, "real")
    for field in rows[0]:
        if field.startswith(("b0_", "b5_")):
            measure(rows, field, field)
    indices = {r["page"]: r["odd"] for r in rows}
    for arm in ("zl", "it"):
        measure(conditional.transcribed(sources.pages(arm, language="B"), indices), arm)
    write(root/"scores.tsv", results)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True, exist_ok=True)
    report(target)
