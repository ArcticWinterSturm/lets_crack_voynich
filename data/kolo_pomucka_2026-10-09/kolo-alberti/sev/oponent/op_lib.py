"""
Opponent's own reader of the transliteration and own table of the seam, independent of corpus.py and of
f57v_seam_on_wheel.Seam, which the seeker used.

Text      ZL3b-n.txt (IVTFF, EVA). A locus of kind P is a line of a paragraph; `<%>` opens a paragraph.
          `[a:b]` takes the first reading, `@123;` makes the word unreadable (dropped), `{}` and `'` go.
          A certain space is `.`, an uncertain one `,`: words are cut on both (joined=False) or only on the
          certain one (joined=True).
Glyphs    ckh cth cph cfh, ch, sh, a run of i, else one sign. Nothing is merged.
Seam      For two words side by side on a line: the last glyph of the first and the first glyph of the second.
          times() is how many times more often the pair stands than the counts of the two glyphs give; None
          when fewer than LEAST are expected.

Run from data/.
"""
from __future__ import annotations
import re
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

SOURCE = Path("ZL3b-n.txt")
GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
PAGE = re.compile(r"^<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"^<(f\w+)\.(\d+),(.)(.)(.)>\s*(.*)$")
VARIABLE = re.compile(r"\$(\w)=(\w)")
LEAST = 5


@dataclass(frozen=True)
class Row:
    page: str
    number: int
    kind: str
    language: str
    hand: str
    section: str
    opens: bool
    words: tuple[str, ...]


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPH.findall(word))


def cut(text: str, joined: bool) -> tuple[str, ...]:
    text = re.sub(r"<![^>]*>", "", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"\[([^:\]]*)(?::[^\]]*)*\]", r"\1", text)
    text = re.sub(r"@\d+;", "?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    if joined:
        text = text.replace(",", "")
    return tuple(word for word in re.split(r"[.,]", text) if word.strip())


def rows(joined: bool = False) -> list[Row]:
    out = []
    variables: dict[str, str] = {}
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        if raw.startswith("#"):
            continue
        header = PAGE.match(raw)
        if header:
            variables = dict(VARIABLE.findall(header.group(2)))
            continue
        locus = LOCUS.match(raw)
        if not locus:
            continue
        page, number, _, kind, _, text = locus.groups()
        out.append(Row(page, int(number), kind, variables.get("L", "?"), variables.get("H", "?"), variables.get("I", "?"), "<%>" in text, cut(text, joined)))
    return out


def lines_of(found: list[Row], language: str | None = None, hands: str | None = None, pages: tuple[str, ...] | None = None) -> list[Row]:
    return [row for row in found if row.kind == "P" and (language is None or row.language == language) and (hands is None or row.hand in hands) and (pages is None or row.page in pages)]


class Seam:
    def __init__(self, lines: list[tuple[tuple[str, ...], ...]]) -> None:
        """
        lines: every line a tuple of words, every word a tuple of glyphs.
        """
        self.pairs: Counter[tuple[str, str]] = Counter()
        self.lasts: Counter[str] = Counter()
        self.firsts: Counter[str] = Counter()
        for line in lines:
            for one, other in zip(line, line[1:]):
                self.pairs[one[-1], other[0]] += 1
                self.lasts[one[-1]] += 1
                self.firsts[other[0]] += 1
        self.total = sum(self.pairs.values())

    def times(self, last: str, first: str, least: float = LEAST) -> float | None:
        if not self.total:
            return None
        expected = self.lasts[last] * self.firsts[first] / self.total
        return self.pairs[last, first] / expected if expected >= least else None

    def share(self, last: str, first: str) -> float:
        return self.pairs[last, first] / self.lasts[last] * 100 if self.lasts[last] else 0.0


def seam_of(found: list[Row], **chosen) -> Seam:
    kept = lines_of(found, **chosen)
    return Seam([tuple(glyphs(word) for word in row.words if "?" not in word) for row in kept])


def mark(times: float | None, liked: float = 1.3, avoided: float = 0.7) -> str:
    if times is None:
        return "?"
    if times >= liked:
        return "+"
    if times <= avoided:
        return "-"
    return "="
