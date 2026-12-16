"""Read the three original files directly and check all 26 rows without the project parser."""
import csv
import re
from pathlib import Path

here = Path(__file__).resolve().parent
with (here/"rows.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
assert len(rows) == 26
for arm, source in [("remotefox", "../remotefox/cteni/f49v.txt"), ("zl", "ZL3b-n.txt"), ("it", "IT2a-n.txt")]:
    raw = Path(source).read_text()
    if arm == "remotefox":
        loci = {int(n): w.split("#")[0].strip() for n, w in re.findall(r"^f49v\.(\d+)\t(.+)$", raw, re.MULTILINE)}
    else:
        loci = {int(n): w for n, w in re.findall(r"^<f49v\.(\d+),.[PL]0>[ \t]+(.+)$", raw, re.MULTILINE)}
    assert sorted(loci) == list(range(1, 53))
    for j, row in enumerate(rows, 1):
        assert [int(row[k]) for k in ("row", "margin_locus", "text_locus")] == [j, 2*j-1, 2*j]
        mark = re.sub(r"^\((\d+)\)$", r"@\1;", loci[2*j-1])
        assert mark == row[arm+"_margin"]
        for sign in ("ckh", "cth", "cph", "cfh"):
            assert loci[2*j].count(sign) == int(row[arm+"_"+sign]) == row[arm+"_text"].count(sign)
    print(arm, "all 26 margin readings and 104 text counts match the individual source records")
