"""
Opponent O7: the transliteration of f66r as the scripts read it: every locus with its type and words, and
the raw lines of the file for the page (to see the marks of paragraphs and the two columns).
"""
import re
from pathlib import Path
from q_marker import read_lines

lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r"]
for line in lines:
    print(line.number, line.locus_type, " ".join(line.words))
print()
raw = Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines()
for row in raw:
    if row.startswith("<f66r"):
        print(row)
