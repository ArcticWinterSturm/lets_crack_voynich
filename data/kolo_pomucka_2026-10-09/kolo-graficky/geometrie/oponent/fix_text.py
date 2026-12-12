"""
One-off: wording fixes in the opponent's own oponentura.md (gender of the seeker, script range, two numbers).
"""
from pathlib import Path

path = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent/oponentura.md")
text = path.read_text(encoding="utf-8")
changes = [
    ("(`o01` to `o21` in this folder); I did not copy his printouts. I wrote nothing into the repository or into his folder.", "(`o01` to `o24` in this folder); I did not copy the finder's printouts. I wrote nothing into the repository or into her folder."),
    ("Both can be seen on `p03_wheel_gutter_*.jpg`", "It can be seen on `p03_wheel_gutter_*.jpg`"),
    ("- **The positions of 15 words and 34 signs he read off well** (mine and his differ by at most 15 points;", "- **The positions of 15 words and 34 signs the finder read off well** (mine and hers differ by at most 15 points;"),
    ("(wheel 279 to 2,639, text 330 to 2,600)", "(wheel roughly 275 to 2,640, text 330 to 2,600)"),
    ("Twins at mirror places 4 pairs out of 6, the same as with him.", "Twins at mirror places 4 pairs out of 6, the same as with her."),
    ("`fary` has no counterpart, `saiin` is extra. He admitted it.", "`fary` has no counterpart, `saiin` is extra. She admitted it."),
    ("(centre at the seventh to ninth word, from some word half a word elsewhere)", "(centre between the seventh and the ninth word, from some word half a word elsewhere)"),
    ("(he has that too in `s3_run.txt`)", "(she has that too in `s3_run.txt`)"),
    ("According to his step 2 (\"as long as the thread lies on an item, the paragraph lasts\")", "According to her step 2 (\"as long as the thread lies on an item, the paragraph lasts\")"),
    ("In his own printout `s6_run.txt` the first ring also gives five out of five when the thread is led to the column of words; he tried three rings", "In her own printout `s6_run.txt` the first ring also gives five out of five when the thread is led to the column of words; she tried three rings"),
    ("Because he tried three rings, this cost belongs to it too", "Because she tried three rings, this cost belongs to it too"),
    ("(6 out of 32, with shifted threads 0 to 7) he tried himself;", "(6 out of 32, with shifted threads 0 to 7) she tried herself;"),
    ("His three patterns were chosen after looking", "Her three patterns were chosen after looking"),
    ("the first ring alternates words and pairs of marks, so it is locally symmetric around every second pair of marks. Two of those ten places are the axes of the upper and lower quarter.", "the first ring alternates words and groups of marks, so it is locally symmetric around five of the eleven groups of marks and at five other places. Two of those ten places are the axes of the upper and lower quarter."),
    ("but the mirror of that quarter is placed by him himself 14° elsewhere.", "but the mirror of that quarter is placed by her herself 14° elsewhere."),
    ("Two-sign marks of the first ring stand at the top and at the bottom under the `x k` of the row and under 170 (at the bottom one place further).", "Pairs of marks of the first ring stand before the axis at the top and at the bottom under the `x k` of the row, after the axis at the top under the twelfth place and at the bottom one place further (under 170 and 171)."),
    ("The stroke of the row is, by his own numbers, exactly the ray", "The stroke of the row is, by her own numbers, exactly the ray"),
    ("- The procedure does not say what is done with the sign. He admitted it.", "- The procedure does not say what is done with the sign. She admitted it."),
    ("- **The hands he read off well** (my positions differ by at most 4°)", "- **The hands she read off well** (my positions differ by at most 4°)"),
    ("- The paragraph breaks of the folio lie at the gaps of the third ring of the quarter turned toward the folio (4 to 5 out of 5); the paragraph under", "- The paragraph breaks of the folio lie at the gaps of the third ring of the quarter turned toward the folio (4 to 5 out of 5) and 24 lines out of 34 lie with the thread on an item of their paragraph; the paragraph under"),
    ("`o20_k7_breaks.py` (`o20_run.txt`), `o21_fig_k7.py`, `o22_limits.py` (`o22_run.txt`, limits of K6 and K7 from edge to edge of the pages).", "`o20_k7_breaks.py` (`o20_run.txt`), `o21_fig_k7.py`, `o22_limits.py` (`o22_run.txt`, limits of K6 and K7 from edge to edge of the pages), `o23_k7_lines.py` (`o23_run.txt`, lines on an item of their paragraph), `o24_k7_robust.py` (`o24_run.txt`, the same with another composition of the sheet and with the best of three rings)."),
]
for old, new in changes:
    if text.count(old) != 1:
        raise ValueError(f"{text.count(old)} times: {old[:60]}")
    text = text.replace(old, new)
path.write_text(text, encoding="utf-8")
print("changed", len(changes))
