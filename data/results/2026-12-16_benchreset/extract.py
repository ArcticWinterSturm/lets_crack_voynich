"""Rebuild the transfer layout from the same exp04 filter as I529."""
from pathlib import Path
import subprocess
import sys
import paired
from reset import read

src = Path(sys.argv[1]).resolve()
rev = "695b2a4eb6bd04c2026e54ae8028bcd301228eb8"
assert subprocess.check_output(["git","-C",str(src),"rev-parse","HEAD"],text=True).strip() == rev
assert (src/"LICENSE").read_bytes() == (paired.SOURCE.parent/"LICENSE-JF10R.txt").read_bytes()
sys.path.insert(0,str(src))
from experiments.exp04_bimodal_scribe_benchmark import load_ivtff, extract_subcorpus_layout

corpus = load_ivtff(Path("ZL3b-n.txt"))


def layout(arm):
    panels = extract_subcorpus_layout(corpus,arm)
    rows = []
    for i in range(sum(map(len,panels))):
        pg = panels[i%2][i//2]
        for j, r in enumerate(pg["lines"]):
            rows.append(dict(page=pg["page"],odd=str(i%2),line=str(j+1),hand=r["hand"],
                             start=str(int(r["is_para_start"])),end=str(int(r["is_para_end"])),
                             breaks=",".join(map(str,r["break_after"])) or "-",real=" ".join(r["words"])))
    return rows


b = layout("B")
archive = read(paired.SOURCE)
assert len(b) == len(archive) == 2478
assert all(x == {k:y[k] for k in x} for x,y in zip(b,archive))
a = layout("A")
assert set(x["page"] for x in a).isdisjoint(x["page"] for x in b)
print("B exact matches",len(b),"A pages",len({x["page"] for x in a}),"A lines",len(a))
paired.write(Path(sys.argv[2])/"A.tsv",a)
