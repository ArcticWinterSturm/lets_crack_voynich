"""
The normalized corpus: one table of the words of the manuscript with their place and with layers (RemoteFox, 4 Oct 2026)

The transliteration is kept as it is. Every word gets a row in corpus/tokens.tsv with where it stands and with
what each normalization makes of it, so that a script asks for the text with the layers it wants and nothing is
ever overwritten. The layers, in the order they are applied:

noise     A word with an unreadable or rare glyph (? g x v b j z u, a broken ligature c or h) is marked; the
          layer leaves the word out. The layer "unreadable" leaves out only the words with ?, as the old
          readers of the transliteration do.
letters   The glyph in front of the first word of a line or of a paragraph. A glyph counts when it starts the
          first word of the line (of the paragraph) at least ENRICHED times as often as a word inside the line.
          It is taken off when the rest of the word stands inside lines at least REST_FLOOR times and at least
          RATIO times as often as the whole word does. The same rule on the second word of the line shows how
          often it fires where there is no such glyph.
careful   The glued words cut apart by the careful rule of scripts/unglued.py (only pieces the manuscript also
loose     writes apart), or by the loose rule (every cut into two words of the pattern).
ends      The m that ends the last word of a line, read as r or l. A word is marked when it is the last of a line
          of the text of paragraphs, ends in m, and its forms in r and in l together stand before the last two
          words of lines at least REST_FLOOR times and at least RATIO times as often as the word itself. Which
          of the two m stands for cannot be read from the text (hidden on words inside lines it is guessed right
          six times in ten, scripts/line_end_m.py), so the mark says "m>r" or "m>l" only when one form is RATIO
          times as common as the other, and the layer changes only those words. Otherwise the mark carries both
          glyphs, the commoner first ("m>lr"), and the word stays as written. The layer replaces a glyph, so it
          has its own columns (end, restored and the two cuts of the restored word) and the columns of the
          other layers do not know about it. The same rule on the word before the last shows how often it
          fires where the habit is not.
pieces    Every word that is not one word of the pattern (scripts/slot_rings.py) cut into words of the pattern
standing  to the end: the fewest pieces, ties by the commonest pieces (the rule of scripts/words_once.py,
          PatternCut; the careful and the loose cut stop at two). The pattern is read on the word with the free
          variants merged and the cut is stored on the word as written. It is an upper bound of what gluing
          explains: it stands on one pattern and takes words in l- and forms like cheky for glued words
          (docs/pozorovani/slova_jednou.md). The layer "standing" is the cautious end: a word outside the
          pattern is cut only when it is wholly a chain of written words that stand COMMON times and more in
          the text of paragraphs, and stays whole otherwise. The truth lies between the two. Control printed by
          build: words of the pattern that stand next to each other, glued by two and by three and cut again.
merged    The free variants merged as lines.voynich_paragraphs does (t->k, f->p, sh->ch, ii/iii->i...). Not
          stored, applied on reading.

Every row also says whether its line is broken by a drawing (broken: <-> between two words of the locus) and
where the word stands in its piece of writing, which is the line or the part of a line on one side of a drawing
(part, part_place, part_length; docs/FAKTA.md A35: the scribe starts again behind a drawing).

Modes:
build   Write the table and print the rules: the glyphs of the line and of the paragraph, how often the rule
        fires, the control on the second word, examples.
table   Vocabulary and the words written once after every layer, on the whole text, on the text of paragraphs
        and on the first SIZE paragraph words of language B (the sample the machines are measured against).

Reading: tokens() gives the rows, words_of(token, layers) the words of one row, lines(layers, ...) the text by
lines and paragraphs(layers, ...) by paragraphs, cut the way lines.voynich_paragraphs cuts them;
paragraph_tokens(...) gives the same paragraphs as rows and in_layers(rows, layers) their words. letters_off(text)
is the rule of the letters for a text that is not in the table (a machine).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/corpus.py build > corpus/build_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import functools
from pathlib import Path
from lines import GLYPHS
from slot_rings import cut
from q_marker import LOCUS
from variants import merge
from unglued import fits
from unglued import cut_by
from q_marker import tokenize
from q_marker import PAGE_VAR
from q_marker import INLINE_TAG
from q_marker import RARE_GLYPH
from lines import FREE_VARIANTS
from collections import Counter
from q_marker import ALTERNATIVE
from q_marker import PAGE_HEADER
from dataclasses import fields
from dataclasses import dataclass
from q_marker import INLINE_COMMENT
from unglued import manuscript_cutter

SOURCE = Path("ZL3b-n.txt")
TABLE = Path("corpus/tokens.tsv")
LAYERS = ("unreadable", "noise", "letters", "careful", "loose", "pieces", "standing", "ends", "merged")
CUTS = ("careful", "loose", "pieces", "standing")
RARE = set("gxvbjzuch")
ENRICHED = 1.5
GLYPH_FLOOR = 20
REST_FLOOR = 5
RATIO = 10
COMMON = 10
GLUED = (2, 3)
END = "m"
STANDS_FOR = ("r", "l")
SIZE = 20000
SHOWN = 12
BREAK = "/"
EDGE = "|"
STACKS = (
    ("as written", ()),
    ("without noise", ("noise",)),
    ("and without the letters", ("noise", "letters")),
    ("and cut carefully", ("noise", "letters", "careful")),
    ("and cut loosely", ("noise", "letters", "loose")),
    ("and cut into standing words", ("noise", "letters", "standing")),
    ("and cut to the end", ("noise", "letters", "pieces")),
    ("cut carefully only", ("careful",)),
    ("cut loosely only", ("loose",)),
)

Word = tuple[str, ...]


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "build"
    if mode == "build":
        build()
    elif mode == "table":
        table()
    else:
        raise ValueError(f"unknown mode {mode}")


def build() -> None:
    rows = read_source()
    mark_letters(rows)
    mark_ends(rows)
    cutter = manuscript_cutter()
    for row in rows:
        row.careful, row.loose = cuts(cutter, row.written, row.noise)
        row.careful_stem, row.loose_stem = cuts(cutter, row.stem, row.noise)
        row.careful_restored, row.loose_restored = cuts(cutter, row.restored, row.noise) if decided(row) else (row.careful, row.loose)

    text = [row for row in rows if row.kind == "P" and row.noise == "-"]
    pattern = PatternCut(Counter(glyphs_of(part, True) for row in text for part in row.loose_stem.split()))
    alone = standing_alone([glyphs_of(row.stem, True) for row in text])
    for row in rows:
        row.pieces, row.standing = cuts_to_the_end(pattern, alone, row.written, row.noise)
        row.pieces_stem, row.standing_stem = cuts_to_the_end(pattern, alone, row.stem, row.noise)

    TABLE.parent.mkdir(exist_ok=True)
    names = [f.name for f in fields(Token)]
    TABLE.write_text("\t".join(names) + "\n" + "".join("\t".join(str(getattr(row, name)) for name in names) + "\n" for row in rows))
    seen = Counter(row.noise for row in rows)
    print(f"{len(rows)} words written to {TABLE}; unreadable {seen['unreadable']}, rare glyph {seen['rare']}")
    print(f"cut carefully {sum(' ' in row.careful for row in rows)}, loosely {sum(' ' in row.loose for row in rows)}")
    print(f"cut to the end {sum(' ' in row.pieces_stem for row in rows)} (in two {sum(row.pieces_stem.count(' ') == 1 for row in rows)}, in three {sum(row.pieces_stem.count(' ') == 2 for row in rows)}, in more {sum(row.pieces_stem.count(' ') > 2 for row in rows)}), into words standing {COMMON} times and more ({len(alone)} words) {sum(' ' in row.standing_stem for row in rows)}")
    lines_of_text = {(row.page, row.locus): row.broken for row in rows if row.kind == "P"}
    print(f"lines of the text of paragraphs {len(lines_of_text)}, broken by a drawing {sum(lines_of_text.values())}; pieces of writing {len({(row.page, row.locus, row.part) for row in rows if row.kind == 'P'})}")
    check_pieces(pattern, alone, text)


def read_source() -> list[Token]:
    out, page, name = [], {}, ""
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            name, page = header.group(1), dict(PAGE_VAR.findall(header.group(2)))
            continue

        locus = LOCUS.match(raw)
        if locus:
            out += locus_tokens(locus, name, page)
    return out


def locus_tokens(locus: re.Match, name: str, page: dict[str, str]) -> list[Token]:
    text = locus.group(6)
    words, spaces = separated(text)
    if words != tokenize(text):
        raise ValueError(f"{name}.{locus.group(2)}: the words do not read as q_marker.tokenize reads them")

    opens, closes = int("<%>" in text), int("<$>" in text)
    broken = int(BREAK in spaces[1:-1])
    parts = [sum(space == BREAK for space in spaces[1 : k + 1]) + 1 for k in range(len(words))]
    sizes = Counter(parts)
    return [
        Token(name, locus.group(2), locus.group(4), locus.group(3), page.get("L", "-"), page.get("H", "-"), page.get("I", "-"), page.get("Q", "-"), k + 1, len(words), opens, closes, spaces[k], spaces[k + 1], word, noise_of(word), broken=broken, part=parts[k], part_place=parts[: k + 1].count(parts[k]), part_length=sizes[parts[k]])
        for k, word in enumerate(words)
    ]


def separated(text: str) -> tuple[list[str], list[str]]:
    """
    The words of a locus as q_marker.tokenize gives them, and the spaces around them: one more than the words,
    with the edge of the line at both ends and a break by a drawing kept apart from a space.
    """
    text = INLINE_COMMENT.sub("", text)
    text = text.replace("<->", BREAK).replace("<~>", BREAK)
    text = INLINE_TAG.sub("", text)
    text = ALTERNATIVE.sub(r"\1", text)
    text = RARE_GLYPH.sub("?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    parts = re.split(rf"([.,{BREAK}])", text)
    words, spaces = [], [EDGE]
    for word, space in zip(parts[0::2], parts[1::2] + [EDGE]):
        if word:
            words.append(word)
            spaces.append(space)
        elif space == BREAK:
            spaces[-1] = BREAK
    spaces[-1] = EDGE
    return words, spaces


def noise_of(word: str) -> str:
    if "?" in word:
        return "unreadable"
    return "rare" if RARE & set(GLYPHS.findall(word)) else "-"


def mark_letters(rows: list[Token]) -> None:
    text = [row for row in rows if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(row.written for row in text if row.place > 1)
    firsts = Counter(first_glyph(row.written) for row in text if row.place > 1)
    places = {
        "paragraph": [row for row in text if row.place == 1 and row.opens],
        "line": [row for row in text if row.place == 1 and not row.opens],
        "second word (control)": [row for row in text if row.place == 2],
    }
    print(f"letters: a glyph is taken off when the rest stands inside lines {REST_FLOOR} times and more and {RATIO} times as often as the whole word")
    for label, group in places.items():
        glyphs = enriched([row.written for row in (group if "control" not in label else places["line"])], firsts)
        hits = [(row, taken) for row in group if (taken := letter_of(row.written, glyphs, inside))]
        seen = Counter(taken for _, taken in hits)
        print(f"\n  {label}: {len(group)} words, glyphs " + " ".join(f"{g} x{ratio:.1f}" for g, ratio in sorted(glyphs.items(), key=lambda item: -item[1])))
        print(f"    taken off {len(hits)} ({len(hits) / len(group):.1%}): " + ", ".join(f"{g} {n}" for g, n in seen.most_common()))
        print("    " + ", ".join(f"{row.written} -> {row.written[len(taken):]} ({inside[row.written[len(taken):]]})" for row, taken in hits[:SHOWN]))
        if "control" in label:
            continue

        for row, taken in hits:
            row.letter, row.stem = f"{label[0].upper()}:{taken}", row.written[len(taken) :]


def first_glyph(word: str) -> str:
    return GLYPHS.match(word).group()


def enriched(group: list[str], firsts: Counter) -> dict[str, float]:
    seen = Counter(first_glyph(word) for word in group)
    whole = sum(firsts.values())
    ratios = {g: (n / len(group)) / max(firsts[g] / whole, 1 / whole) for g, n in seen.items() if n >= GLYPH_FLOOR}
    return {g: ratio for g, ratio in ratios.items() if ratio >= ENRICHED}


def letter_of(word: str, glyphs: dict[str, float], inside: Counter) -> str | None:
    glyph = first_glyph(word)
    rest = word[len(glyph) :]
    if glyph in glyphs and inside[rest] >= REST_FLOOR and inside[rest] >= RATIO * inside[word]:
        return glyph
    return None


def mark_ends(rows: list[Token]) -> None:
    text = [row for row in rows if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(row.stem for row in text if row.place < row.length - 1)
    places = {
        "last word": [row for row in text if row.place == row.length],
        "word before the last (control)": [row for row in text if row.place == row.length - 1 and row.length > 2],
    }
    print(f"\nends: a last word in {END} is marked when its forms in {' and '.join(STANDS_FOR)} stand before the last two words of lines {REST_FLOOR} times and more and {RATIO} times as often as the word itself")
    print(f"      the glyph is decided when one form is {RATIO} times as common as the other")
    for label, group in places.items():
        hits = [(row, found) for row in group if (found := end_of(row.stem, inside))]
        with_end = sum(row.stem.endswith(END) for row in group)
        sure = [(row, found) for row, found in hits if len(found) == 1]
        seen = Counter(found for _, found in sure)
        print(f"\n  {label}: {len(group)} words, {with_end} end in {END} ({with_end / len(group):.1%})")
        print(f"    marked {len(hits)} ({len(hits) / len(group):.1%} of the words, {len(hits) / max(with_end, 1):.0%} of those in {END}); decided {len(sure)}: " + ", ".join(f"{END}>{g} {n}" for g, n in seen.most_common()))
        print("    " + ", ".join(f"{row.stem} {END}>{found} ({' '.join(str(inside[row.stem[:-1] + g]) for g in found)})" for row, found in hits[:SHOWN]))
        if "control" in label:
            continue

        for row, found in hits:
            row.end = f"{END}>{found}"
            if len(found) == 1:
                row.restored = row.stem[: -len(END)] + found


def end_of(word: str, inside: Counter) -> str | None:
    """
    What the m at the end of a word may stand for: one glyph when the family decides, both (the commoner first)
    when it does not, None when the word is not marked.
    """
    if not word.endswith(END):
        return None

    family = sorted(STANDS_FOR, key=lambda glyph: -inside[word[: -len(END)] + glyph])
    often, seldom = (inside[word[: -len(END)] + glyph] for glyph in family)
    if often + seldom < REST_FLOOR or often + seldom < RATIO * inside[word]:
        return None
    return family[0] if often >= REST_FLOOR and often >= RATIO * seldom else "".join(family)


def decided(token: Token) -> bool:
    return token.restored != token.written


def letters_off(text: list[list[list[Word]]]) -> list[list[list[Word]]]:
    """
    The rule of the letters on a text given as paragraphs of lines of words, learned from the text itself.
    """
    spelled = [[["".join(w) for w in line] for line in paragraph] for paragraph in text]
    long = [(k, line) for paragraph in spelled for k, line in enumerate(paragraph) if len(line) > 1]
    inside = Counter(w for _, line in long for w in line[1:])
    firsts = Counter(first_glyph(w) for _, line in long for w in line[1:])
    glyphs = {True: enriched([line[0] for k, line in long if k == 0], firsts), False: enriched([line[0] for k, line in long if k > 0], firsts)}
    out = []
    for paragraph in spelled:
        out.append([])
        for k, line in enumerate(paragraph):
            taken = letter_of(line[0], glyphs[k == 0], inside) if len(line) > 1 else None
            out[-1].append([tuple(GLYPHS.findall(w[len(taken) :] if taken and at == 0 else w)) for at, w in enumerate(line)])
    return out


def cuts(cutter, word: str, noise: str) -> tuple[str, str]:
    if noise == "unreadable":
        return word, word

    glyphs = tuple(GLYPHS.findall(word))
    return tuple(" ".join("".join(part) for part in cut_by(cutter, form, glyphs)) for form in ("careful", "loose"))


def cuts_to_the_end(pattern: PatternCut, alone: frozenset[Word], word: str, noise: str) -> tuple[str, str]:
    """
    The word cut to the end and cut into standing words, both spelled as written: the cut is found on the word
    with the free variants merged, which has a glyph for every glyph of the written word.
    """
    if noise == "unreadable":
        return word, word

    glyphs, merged = tuple(GLYPHS.findall(word)), glyphs_of(word, True)
    if len(glyphs) != len(merged):
        raise ValueError(f"{word}: merging the free variants changes the number of glyphs")
    return tuple(" ".join(spelled_as(glyphs, parts)) for parts in (pattern.to_the_end(merged), pattern.into_words(merged, alone)))


def spelled_as(glyphs: Word, parts: tuple[Word, ...]) -> list[str]:
    out, at = [], 0
    for part in parts:
        out.append("".join(glyphs[at : at + len(part)]))
        at += len(part)
    return out


def standing_alone(words: list[Word]) -> frozenset[Word]:
    return frozenset(word for word, n in Counter(words).items() if n >= COMMON)


def check_pieces(pattern: PatternCut, alone: frozenset[Word], text: list[Token]) -> None:
    """
    The known answer: written words of the pattern that stand next to each other in a line, glued by two and by
    three and cut again. A cut is right when it gives back the words that were glued.
    """
    lines: dict[tuple[str, str], list[Word]] = {}
    for row in text:
        lines.setdefault((row.page, row.locus), []).append(glyphs_of(row.stem, True))

    print("\npieces, standing: neighbours of the pattern glued and cut again (known answer)")
    print(f"  {'glued':<8}{'chains':>8}{'still one word of the pattern':>32}{'to the end: right':>20}{'other cut':>11}{'standing: right':>18}{'other cut':>11}{'left whole':>12}")
    for size in GLUED:
        chains = [tuple(line[at : at + size]) for line in lines.values() for at in range(0, len(line) - size + 1, size) if all(fits(w) for w in line[at : at + size])]
        glued = [sum(chain, ()) for chain in chains]
        hidden = sum(fits(word) for word in glued)
        ended = [pattern.to_the_end(word) for word in glued]
        stood = [pattern.into_words(word, alone) for word in glued]
        right_end = sum(cut == chain for cut, chain in zip(ended, chains))
        right_stood = sum(cut == chain for cut, chain in zip(stood, chains))
        whole = sum(len(cut) == 1 for cut in stood) - hidden
        n = len(chains)
        print(f"  {size:<8}{n:>8}{hidden / n:>32.1%}{right_end / n:>20.1%}{(n - hidden - right_end) / n:>11.1%}{right_stood / n:>18.1%}{(n - hidden - whole - right_stood) / n:>11.1%}{whole / n:>12.1%}")
    outside = [glyphs_of(row.stem, True) for row in text if not fits(glyphs_of(row.stem, True))]
    print(f"  words outside the pattern in the text of paragraphs: {len(outside)} of {len(text)} ({len(outside) / len(text):.1%}); the layer pieces cuts all of them, the layer standing {sum(len(pattern.into_words(w, alone)) > 1 for w in outside)}")


def table() -> None:
    rows = tokens()
    samples = {
        "the whole manuscript": rows,
        "text of paragraphs": [row for row in rows if row.kind == "P"],
        f"language B, first {SIZE} paragraph words": [row for row in rows if row.kind == "P" and row.language == "B"],
    }
    for label, sample in samples.items():
        print(f"\n{label}")
        print(f"  {'':<26} {'as transcribed':^40}   {'free variants merged':^31}")
        print(f"  {'':<26} {'words':>7} {'different':>9} {'once':>5} {'of words':>8} {'outside':>8}   {'different':>9} {'once':>5} {'of words':>8}")
        for name, layers in STACKS:
            limit = SIZE if "first" in label else None
            plain = [w for row in sample for w in words_of(row, layers)][:limit]
            merged = [w for row in sample for w in words_of(row, layers + ("merged",))][:limit]
            outside = sum(1 for w in plain if not cut(w)) / len(plain)
            print(f"  {name:<26} {len(plain):>7} {vocabulary(plain)} {outside:>8.1%}   {vocabulary(merged)}")


def vocabulary(words: list[Word]) -> str:
    seen = Counter(words)
    once = sum(1 for n in seen.values() if n == 1)
    return f"{len(seen):>9} {once / len(seen):>5.0%} {once / len(words):>8.1%}"


@functools.lru_cache
def tokens() -> tuple[Token, ...]:
    lines = TABLE.read_text().splitlines()
    kinds = [f.type for f in fields(Token)]
    return tuple(Token(*(int(value) if kind == "int" else value for kind, value in zip(kinds, line.split("\t")))) for line in lines[1:])


def words_of(token: Token, layers: tuple[str, ...]) -> list[Word]:
    """
    The words one row gives under the layers: none when the noise layer drops it, several when it is cut.
    """
    if "noise" in layers and token.noise != "-":
        return []

    if "unreadable" in layers and token.noise == "unreadable":
        return []

    kept = "restored" if "ends" in layers and decided(token) else "stem" if "letters" in layers else ""
    form = [layer for layer in CUTS if layer in layers]
    if len(form) > 1 or (form and form[0] in ("pieces", "standing") and "ends" in layers):
        raise ValueError(f"layers {layers} do not go together")

    text = getattr(token, f"{form[0]}_{kept}" if kept else form[0]) if form else getattr(token, kept or "written")
    return [glyphs_of(part, "merged" in layers) for part in text.split()]


@functools.lru_cache(maxsize=None)
def glyphs_of(word: str, merged: bool) -> Word:
    return tuple(GLYPHS.findall(merge(word, VARIANTS) if merged else word))


def lines(layers: tuple[str, ...] = (), kind: str = "P", hands: str | None = None, language: str | None = None) -> list[list[Word]]:
    """
    The text as lines of words under the layers; kind is the kind of locus (P text, L labels, C R circles).
    """
    out: dict[tuple[str, str], list[Word]] = {}
    for token in tokens():
        if token.kind not in kind or (hands and token.hand not in hands) or (language and token.language != language):
            continue
        out.setdefault((token.page, token.locus), []).extend(words_of(token, layers))
    return [line for line in out.values() if line]


def paragraphs(layers: tuple[str, ...] = (), language: str | None = None, hands: str | None = None, pages: frozenset[str] | None = None, broken: bool | None = None, pictures: str | None = None) -> list[list[list[Word]]]:
    """
    The text of paragraphs as paragraphs of lines of words, cut the way lines.voynich_paragraphs cuts it.
    broken keeps only the lines broken by a drawing (True) or only the others (False), pictures only the pages
    of the given kinds ($I of the page); a paragraph keeps the lines that are left.
    """
    found = paragraph_tokens(language, hands, pages, broken, pictures)
    return in_layers(found, layers)


def in_layers(found: list[list[list[Token]]], layers: tuple[str, ...]) -> list[list[list[Word]]]:
    out = [[[word for token in line for word in words_of(token, layers)] for line in paragraph] for paragraph in found]
    return [kept for kept in ([line for line in paragraph if line] for paragraph in out) if kept]


def paragraph_tokens(language: str | None = None, hands: str | None = None, pages: frozenset[str] | None = None, broken: bool | None = None, pictures: str | None = None) -> list[list[list[Token]]]:
    """
    The rows of the text of paragraphs as paragraphs of lines, before any layer.
    """
    out: list[list[list[Token]]] = []
    here, open_paragraph, closing = None, False, False
    for token in tokens():
        if token.kind != "P" or (language and token.language != language) or (hands and token.hand not in hands) or (pages is not None and token.page not in pages):
            continue

        if (broken is not None and bool(token.broken) != broken) or (pictures and token.picture not in pictures):
            continue

        if (token.page, token.locus) != here:
            if here is None or token.page != here[0] or closing:
                open_paragraph = False
            if token.opens or token.mark in "@*" or not open_paragraph:
                out.append([])
                open_paragraph = True
            out[-1].append([])
            here, closing = (token.page, token.locus), bool(token.closes)
        out[-1][-1].append(token)
    return out


@dataclass
class Token:
    page: str
    locus: str
    kind: str
    mark: str
    language: str
    hand: str
    picture: str
    quire: str
    place: int
    length: int
    opens: int
    closes: int
    before: str
    after: str
    written: str
    noise: str
    letter: str = "-"
    stem: str = ""
    careful: str = ""
    loose: str = ""
    careful_stem: str = ""
    loose_stem: str = ""
    end: str = "-"
    restored: str = ""
    careful_restored: str = ""
    loose_restored: str = ""
    broken: int = 0
    part: int = 1
    part_place: int = 0
    part_length: int = 0
    pieces: str = ""
    standing: str = ""
    pieces_stem: str = ""
    standing_stem: str = ""

    def __post_init__(self) -> None:
        self.stem = self.stem or self.written
        self.restored = self.restored or self.written


class PatternCut:
    """
    The cut of a word into words of the pattern to the end, and into words of a given set; the rule of
    scripts/words_once.py (tests/test_corpus.py holds the two together). Another test of what one word is
    (belongs) makes the same cut for another script.
    """

    def __init__(self, counts: Counter, belongs=fits) -> None:
        self.counts = counts
        self.fits = belongs
        self.cache: dict[Word, tuple[Word, ...]] = {}

    def to_the_end(self, word: Word) -> tuple[Word, ...]:
        """
        A glyph that the pattern does not know (the rare glyphs of the corpus as written) stays a piece of its own.
        """
        if word in self.cache:
            return self.cache[word]

        if self.fits(word) or len(word) == 1:
            self.cache[word] = (word,)
        else:
            places = [k for k in range(1, len(word)) if self.fits(word[:k])] or [1]
            self.cache[word] = min((self.to_the_end(word[:k]) + self.to_the_end(word[k:]) for k in places), key=self.cost)
        return self.cache[word]

    def into_words(self, word: Word, alone: frozenset[Word]) -> tuple[Word, ...]:
        """
        The fewest words of the set that the word is a chain of; a word of the pattern, and a word that is no
        such chain, stays whole.
        """
        if self.fits(word):
            return (word,)

        best: dict[int, tuple[Word, ...]] = {0: ()}
        for end in range(1, len(word) + 1):
            found = [best[start] + (word[start:end],) for start in best if start < end and word[start:end] in alone]
            if found:
                best[end] = min(found, key=self.cost)
        return best.get(len(word)) or (word,)

    def cost(self, parts: tuple[Word, ...]) -> tuple[int, float]:
        return len(parts), -sum(math.log(self.counts[p] + 0.5) for p in parts)


VARIANTS = dict(FREE_VARIANTS, sh="ch")


if __name__ == "__main__":
    main()
