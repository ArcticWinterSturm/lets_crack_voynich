"""
Where does the transliteration write `b`, and is it a sign of its own? (RemoteFox, 9 Oct 2026: on f4v the
`b` of line 8 is the stroke that ends `otaiin` and `shtaiin` a few lines lower, that is `n`.)

Printed   Every word of the transliteration that holds `b`: its locus, its place in the line, the hand, what
          stands before the `b` and whether the transcriber doubted the reading. Then, for every word that
          ends in a run of `e` and one more sign, which sign that is: if `b` is the `n` that closes a run of
          `e`, an `n` after a run of `e` should be rare. The same for runs of `i`, to compare.
Picture   The three words of f4v cut from the scan (WORDS, boxes in the points of the scan, read by eye):
          the word of line 8 the transliteration ends with `b`, and `otaiin` and `shtaiin`.
Reading   All loci; of an uncertain reading the first is taken; a word is what stands between spaces,
          certain or not, and marks in angle brackets. Nothing is merged.

Nothing is tested here: it is a list and a picture, for a reader to judge the shapes.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/sign_b.py > sign_b_run.txt
"""

from __future__ import annotations

import re
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter
from dataclasses import dataclass

TRANSLITERATION = Path("ZL3b-n.txt")
SCAN = Path("scans/f4v.jpg")
PICTURE = Path("../images/pismo/znak_b_f4v.png")
WORDS = (("f4v.8, v přepisu oleeeb", (720, 1068, 885, 1138)), ("f4v.10, otaiin", (715, 1203, 904, 1282)), ("f4v.11, shtaiin", (1277, 1280, 1537, 1356)))
ENLARGED = 4
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
HEAD = re.compile(r"<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"<((f\w+)\.\d+),[^>]*>\s+(.*)")
BREAK = re.compile(r"<[^>]*>|[.,\s]+")
GLYPH = re.compile(r"cfh|ckh|cth|cph|ch|sh|i+|e+|@\d+;|.")


def main() -> None:
    words = read_words()
    with_b = [word for word in words if "b" in word.signs]
    print(f"words of the transliteration: {len(words)}; with b: {len(with_b)}")
    print("\nlocus      word          place in line  hand  before b  after b  doubted")
    for word in with_b:
        at = word.signs.index("b")
        after = word.signs[at + 1] if at + 1 < len(word.signs) else "end"
        print(f"{word.locus:10} {''.join(word.signs):13} {word.place:>2} of {word.of:<2}       {word.hand:4}  {word.signs[at - 1]:8}  {after:7}  {'yes' if word.doubted else ''}")

    print(f"\nb by hand: {dict(Counter(word.hand for word in with_b))}")
    for run in ("e", "i"):
        closed = Counter(word.signs[-1] for word in words if len(word.signs) > 1 and set(word.signs[-2]) == {run} and len(word.signs[-2]) > 1)
        print(f"\nwords that end in a run of two or more {run} and one more sign, by that sign: {closed.most_common()}")

    draw_words()
    print(f"\nwritten: {PICTURE}")


def read_words() -> list[Word]:
    hands: dict[str, str] = {}
    words = []
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        head = HEAD.match(raw)
        if head:
            hands[head[1]] = dict(pair.split("=") for pair in head[2].split() if "=" in pair).get("$H", "?")

        locus = LOCUS.match(raw)
        if locus:
            written = [piece for piece in BREAK.split(locus[3]) if piece]
            for place, piece in enumerate(written, 1):
                plain = re.sub(r"[{}'?!*]", "", re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", piece))
                if plain:
                    words.append(Word(locus[1], place, len(written), hands[locus[2]], GLYPH.findall(plain), "[" in piece or "?" in piece))
    return words


def draw_words() -> None:
    scan = Image.open(SCAN).convert("RGB")
    font = ImageFont.truetype(BOLD, 22)
    cuts = [scan.crop(box).resize(((box[2] - box[0]) * ENLARGED, (box[3] - box[1]) * ENLARGED), Image.LANCZOS) for _, box in WORDS]
    sheet = Image.new("RGB", (max(cut.width for cut in cuts) + 20, sum(cut.height + 44 for cut in cuts) + 10), "white")
    pen = ImageDraw.Draw(sheet)
    down = 10
    for (name, _), cut in zip(WORDS, cuts):
        pen.text((10, down), name, fill="black", font=font)
        sheet.paste(cut, (10, down + 30))
        down += cut.height + 44

    sheet.save(PICTURE)


@dataclass
class Word:
    locus: str
    place: int
    of: int
    hand: str
    signs: list[str]
    doubted: bool


if __name__ == "__main__":
    main()
