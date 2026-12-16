"""Post hoc provenance and display audit only. No ranking or model fit."""
import csv
from collections import Counter
from pathlib import Path

import conditional
from box import sources
from choice import source
from wide import sample


def indexed(rows):
    sites, _, _ = sample(rows)
    counts, result = Counter(), {}
    for site in sites:
        key = site["page"], site["form"]
        counts[key] += 1
        result[(*key, counts[key])] = site
    return result


rows = source()
indices = {r["page"]: r["odd"] for r in rows}
primary = indexed(rows)
other = indexed(conditional.transcribed(sources.pages("zl", language="B"), indices))
keys = primary.keys() & other.keys()
print("page, base spelling and occurrence index", len(primary), len(other), "shared", len(keys))
for name in ("actual", "before", "pos", "start", "end", "ending", "previous", "quarter"):
    print(name, "different", sum(primary[key][name] != other[key][name] for key in keys))
for key in sorted(keys):
    a, b = primary[key], other[key]
    if a["end"] != b["end"]:
        print(*key, "panel", a["panel"], "I529 line", a["line"], "end", a["end"], "ZL line", b["line"], "end", b["end"], a["text"])

with Path(__file__).with_name("choices.tsv").open() as stream:
    audit = list(csv.DictReader(stream, delimiter="\t"))
held = [s for s in primary.values() if s["panel"] == 1]
for r, s in zip(audit, held, strict=True):
    assert all(r[k] == str(v) for k, v in s.items())
    i = int(r["index"])-1
    assert r["text"].split()[i-1:i+1] == [r["before"], r["actual"]]
for guess in ("guess_position", "guess_previous"):
    assert Counter((r["page"], r[guess]) for r in audit) == Counter((r["page"], r["actual"]) for r in audit)
print("Both sets of guesses preserve all quotas. All", len(audit), "test records match the input in order.")
