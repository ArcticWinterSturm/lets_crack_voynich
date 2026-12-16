"""Audit masked predictors and independently check the released site choices."""
import csv
from collections import Counter
from pathlib import Path

from choice import BARE, FORMS, extract, source

here = Path(__file__).resolve().parent
flipped = FORMS | BARE
rows = source()
sites, _ = extract(rows)
alternate, _ = extract([dict(r, real=" ".join(flipped.get(w, w) for w in r["real"].split())) for r in rows])
assert len(sites) == len(alternate) == 137
for a, b in zip(sites, alternate, strict=True):
    assert a["mark"] != b["mark"]
    assert all(a[k] == b[k] for k in a if k not in ("actual", "mark", "text", "before"))
with (here/"choices.tsv").open() as stream:
    audit = list(csv.DictReader(stream, delimiter="\t"))
assert len(audit) == 37
for row in audit:
    original = sites[int(row["order"])]
    assert all(row[k] == str(v) for k, v in original.items())
    assert row["text"].split()[int(row["index"])-1] == row["actual"]
    assert int(row["correct"]) == (row["prediction"] == row["actual"])
assert Counter((x["page"], x["actual"]) for x in audit) == Counter((x["page"], x["prediction"]) for x in audit)
print("All 137 target flips preserve every input. All 37 test records and matched quotas agree.")
