"""
The wheel of f57v as RemoteFox reads it (7 Oct 2026), where that differs from the transliteration: one place
for every drawing of the wheel (f57v_drawing.py, theory_page_figures.py). The table of angles
(data/f57v_prstence.tsv) keeps the items of the transliteration; the readings are laid over it by joined().

Words     JOINED: neighbours read as one word where the transliteration has an uncertain space (`s,aiin` at the
          end of ring 1, read `saiin`, and `dy,das`, read `dydas`; on the scan the gap inside `dydas` is 0.75
          degrees, the gaps round it 1.8 and 2.25; inside `saiin` 0.15). `sal,y` at the start of ring 1 is
          read `saly` (RemoteFox, 8 Oct 2026; till then `sa` and the marks `l` and `y`): the word stands in
          the column of words of f66r, the other leaf of the sheet. It is written wide.
Pieces    PIECES: the three pieces of `saly` between its gaps, for the scripts that measure those gaps
          (in_pieces). The gap between sa and l is 0.85 degrees and that between l and y 1.05, the gaps
          round the word 1.55 and 2.5; in the height of the bodies of the letters that is 17 and 20 points of
          the scan, between s and a 7.
Read      READ: `I` on the sixteenth place of the first quarter of the row is read `c`, as in the other three
          quarters (a slip of the pen, written once in the whole manuscript); `{ch'}` in ring 3, written once
          in the whole manuscript, is read as a `sh` whose hook came out as a short stroke.
          CENTRE: the same for the centre: `ara?arar` of the transliteration, read `aralarar`; the fourth
          sign is whole on the scan, and after `ar` the script writes `al` twice as often as `ar`.
Marks     RED: items of two glyphs read as marks, not words (`vs` and `ar` at the start of ring 1, `yf` and
          `vo` in ring 3); they are drawn as the single marks are, in MARKED.
Signs     A rare sign of the transliteration with no letter of its own is shown by its number (169v, 170,
          171, 172), in the pictures in a colour of its own (NUMBERED).
"""

from __future__ import annotations

MARKED = "#b00000"
NUMBERED = "#7b1fa2"
JOINED = {"prstenec1": [("sal", "y"), ("dy", "das"), ("s", "aiin")]}
PIECES = {("prstenec1", "saly"): (("sa", 311.60, 315.35), ("l", 316.20, 318.20), ("y", 319.25, 321.00))}
READ = {("prstenec3", "ch'"): "sh", ("prstenec2", "I"): "c"}
CENTRE = {"ara?arar": "aralarar"}
RED = {("prstenec1", "vs"), ("prstenec1", "ar"), ("prstenec3", "yf"), ("prstenec3", "vo")}

Item = tuple[str, float, float]


def joined(items: dict[str, list[Item]]) -> dict[str, list[Item]]:
    """
    The items of the rings as RemoteFox reads them: the neighbours of JOINED made one item each, the signs of
    READ replaced.
    """
    out = {}
    for name, found in items.items():
        made: list[Item] = []
        for item in found:
            if made and (made[-1][0], item[0]) in JOINED.get(name, []):
                made[-1] = (made[-1][0] + item[0], made[-1][1], item[2])
            else:
                made.append((READ.get((name, item[0]), item[0]), item[1], item[2]))
        out[name] = made
    return out


def in_pieces(items: dict[str, list[Item]]) -> dict[str, list[Item]]:
    """
    The items of joined() with the words of PIECES written out as their pieces.
    """
    return {name: [piece for item in found for piece in PIECES.get((name, item[0]), (item,))] for name, found in items.items()}
