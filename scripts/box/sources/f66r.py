"""
The leaf f66r: its lines in the three forms RemoteFox's reading exists in, its two columns with the heights
measured on the scan, and the blocks (a word of the column of words with the signs and lines beside it).

Forms     "remotefox" (the default and the truth): remotefox/cteni/f66r.txt, the only file of the leaf he edits
          himself (23 Oct 2026). "paper": papir_prepis.txt in the root of the repo, his reading from paper of
          11 Oct 2026 in its own notation ((ch), (sh), (cth), {a/b}, |p|), read here into the notation of the
          cteni files so that both load through page_readings. Where the root of the repo is not (a machine of
          the pool) it is read from its exact copy in the code bundle, box/sources/data/papir_prepis.json, and
          the Source says so (paper_text). remotefox/remotefox_f66r_alt_prepis.md holds the paper file word for
          word as a page; forms() checks that it does (only where the repo is). "zl": the ZL transliteration.
Columns   data/f66r_sloupce.tsv: 15 words and 34 signs with their heights on the scan and the line nearest to
          each; the text of each is his (cteni loci f66r.1 to f66r.15 the words, f66r.16 to f66r.49 the signs, in
          the order of the table).
Blocks    by="paper": a word has the signs of its row of papir_prepis.txt and of the rows under it down to the
          next word (eleven words two signs, four words three; f66r_wheel_match.groups_on_paper), and the lines
          of those rows. by="height": a word has the signs from the one nearest to it on the scan down to the one
          before the sign nearest to the next word (f66r_wheel_match.groups_of_signs); no lines.
"""

from __future__ import annotations

import re
import csv
import json
import difflib
import hashlib
import page_readings
from pathlib import Path
from typing import Literal
from dataclasses import dataclass

from box.sources import paths
from box.sources import manuscript
from box.sources.alphabet import CANON
from box.sources.manuscript import Word
from box.sources.alphabet import Alphabet
from box.sources.provenance import Source
from box.sources.provenance import file_source

PAGE = "f66r"
PAPER_SIGN = 8
PAPER_TEXT = 14
PAPER_NOTE = "11 Oct 2026, read into the notation of remotefox/cteni"
WORD_LOCI = range(1, 16)
SIGN_LOCI = range(16, 50)
PAPER_BLOCK = re.compile(r"## (?:Přepis|Transcription)\n\n```\n(.*?)\n```", re.DOTALL)
BENCH_GALLOWS = re.compile(r"\(c([ktpf])h\)")
NUMBER = re.compile(r"^(\d+)$")

Form = Literal["remotefox", "paper", "zl"]


def lines(reading: Form = "remotefox", alphabet: Alphabet = CANON) -> list[list[Word]]:
    """The 32 lines of the text of paragraphs in one of the forms (see the module)."""
    if reading == "paper":
        return paper_lines(alphabet)
    return manuscript.page(PAGE, reading, alphabet=alphabet).lines()


def paper_lines(alphabet: Alphabet = CANON) -> list[list[Word]]:
    """
    The lines of papir_prepis.txt as Words, paired in order with the loci of the text of paragraphs of ZL. The paper
    writes a space and an uncertain space (",") but no break by a drawing: its "/" is the bar of {a/b}.

    Raises:
        ValueError: When the paper file has another number of lines than ZL.
    """
    _, source = paper_text()
    text = [row for row in paper_rows() if row.text]
    with paths.in_data():
        kinds = page_readings.zl_kinds(PAGE)
    loci = [locus for locus, kind in kinds.items() if kind == "P"]
    if len(loci) != len(text):
        raise ValueError(f"{paths.relative(paths.PAPER)} has {len(text)} lines of text, ZL {len(loci)}")

    out = []
    for locus, row in zip(loci, text):
        words, spaces = page_readings.parse_line(as_cteni(row.text))
        out.append([Word(w.eva, w.variants, PAGE, locus, "P", "", "", k, w.uncertain, source, alphabet, before=spaces[k]) for k, w in enumerate(words)])
    return out


def paper_rows() -> list[PaperRow]:
    """The rows of papir_prepis.txt that hold something: the word of the first column, the sign, the line."""
    out = []
    text, _ = paper_text()
    for raw in text.splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        out.append(PaperRow(raw[:PAPER_SIGN].strip(), raw[PAPER_SIGN:PAPER_TEXT].strip(), " ".join(raw[PAPER_TEXT:].split())))
    return out


def paper_text() -> tuple[str, Source]:
    """
    The text of papir_prepis.txt and what it was read from: his file in the root of the repo where it is, its exact
    copy in the code bundle (paths.PAPER_COPY) where it is not, as on a machine of the pool. Both carry the sha256
    of the same bytes; the name of the Source says which file was read.

    Raises:
        ValueError: When the copy's text does not hash to the sha256 it carries.
    """
    if paths.PAPER.exists():
        return paths.PAPER.read_text(encoding="utf-8"), file_source(paths.PAPER, "remotefox-paper", PAPER_NOTE)

    copy = json.loads(paths.PAPER_COPY.read_text(encoding="utf-8"))
    if hashlib.sha256(copy["text"].encode("utf-8")).hexdigest() != copy["sha256"]:
        raise ValueError(f"{paths.relative(paths.PAPER_COPY)}: the text does not match its sha256")
    note = f"exact copy of {copy['source']}, which is not on this machine; {PAPER_NOTE}"
    return copy["text"], Source(paths.relative(paths.PAPER_COPY), copy["sha256"], "remotefox-paper", note)


def write_paper_copy() -> Path:
    """paths.PAPER_COPY from papir_prepis.txt: its bytes as text and their sha256 (needs the repo, not the pool)."""
    raw = paths.PAPER.read_bytes()
    copy = {"source": paths.relative(paths.PAPER), "sha256": hashlib.sha256(raw).hexdigest(), "text": raw.decode("utf-8")}
    paths.PAPER_COPY.write_text(json.dumps(copy, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return paths.PAPER_COPY


def as_cteni(paper: str) -> str:
    """A stretch of the paper notation in the notation of remotefox/cteni ((ch) -> ch, (sh) -> sh, (cth) -> cth ...)."""
    text = BENCH_GALLOWS.sub(r"c\1h", paper.replace("|p|", "p"))
    text = text.replace("(ch)", "ch").replace("(sh)", "sh").replace("/", "|")
    return NUMBER.sub(r"(\1)", text)


def paper_eva(written: str) -> str:
    """
    A stretch of the paper notation without alternatives as EVA: the columns and the label, where the paper keeps
    glyphs the notation of remotefox/cteni has no letter for (a bare c, g).

    Raises:
        ValueError: When the stretch holds an alternative.
    """
    if "{" in written:
        raise ValueError(f"{written!r}: an alternative, read it with as_cteni")
    text = BENCH_GALLOWS.sub(r"c\1h", written.replace("|p|", "p")).replace("(ch)", "ch").replace("(sh)", "sh")
    return NUMBER.sub(r"@\1;", text)


def column(alphabet: Alphabet = CANON) -> list[Sign]:
    """The two columns of the leaf, words first, in the order of data/f66r_sloupce.tsv, with his texts."""
    by_locus = {line[0].locus: line[0] for line in manuscript.page(PAGE, kind="L", alphabet=alphabet).lines() if len(line) == 1}
    source = file_source(paths.F66R_COLUMNS, "scan", "heights of the columns on the scan")
    out = []
    with paths.F66R_COLUMNS.open(encoding="utf-8") as table:
        for row in csv.DictReader(table, delimiter="\t"):
            if row["druh"] not in ("slovo", "znak"):
                continue
            order = int(row["poradi"])
            number = WORD_LOCI[order - 1] if row["druh"] == "slovo" else SIGN_LOCI[order - 1]
            word = by_locus[f"{PAGE}.{number}"]
            out.append(Sign("word" if row["druh"] == "slovo" else "sign", order, word, row["text"], int(row["y_stred"]), int(row["y_horni"]), int(row["y_dolni"]), int(row["nejblizsi_radek"]), source))
    return out


def blocks(by: Literal["paper", "height"] = "paper", alphabet: Alphabet = CANON) -> list[Block]:
    """
    The fifteen words of the column with their signs (see the module).

    Raises:
        ValueError: When papir_prepis.txt and the table of the leaf disagree on the number of words or signs.
    """
    signs = column(alphabet)
    words, marks = [s for s in signs if s.kind == "word"], [s for s in signs if s.kind == "sign"]
    if by == "height":
        firsts = [min(range(len(marks)), key=lambda place: abs(marks[place].middle - word.middle)) for word in words]
        return [Block(word, tuple(marks[first:last]), ()) for word, first, last in zip(words, firsts, firsts[1:] + [len(marks)])]

    sizes: list[int] = []
    beside: list[list[str]] = []
    loci = iter(line[0].locus for line in lines("remotefox", alphabet))
    for row in paper_rows():
        if row.word:
            sizes.append(0)
            beside.append([])
        sizes[-1] += bool(row.sign)
        if row.text:
            beside[-1].append(next(loci))
    if len(sizes) != len(words) or sum(sizes) != len(marks):
        raise ValueError(f"{paths.relative(paths.PAPER)}: {len(sizes)} words with {sum(sizes)} signs, the table of the leaf has {len(words)} and {len(marks)}")

    out, at = [], 0
    for word, size, text in zip(words, sizes, beside, strict=True):
        out.append(Block(word, tuple(marks[at : at + size]), tuple(text)))
        at += size
    return out


def forms() -> list[Difference]:
    """
    The three forms of his reading word by word (step 0 of the design): the paper file against the cteni file,
    line by line of the text, word by word of the two columns and the label at the foot; and the page .md
    against the paper file, line by line. Spellings compare as the EVA they load to, so (ch) and ch are one.
    """
    out: list[Difference] = []
    his, paper = lines("remotefox"), paper_lines()
    for mine, theirs in zip(his, paper, strict=True):
        out += line_differences(mine[0].locus, [w.variants for w in mine], [w.variants for w in theirs])

    with paths.in_data():
        spaces = {line.locus: line.spaces for line in page_readings.load(PAGE, "remotefox")}
    for row, line in zip([row for row in paper_rows() if row.text], his, strict=True):
        _, theirs = page_readings.parse_line(as_cteni(row.text))
        if spaces[line[0].locus] != theirs:
            out.append(Difference("cteni/paper", line[0].locus, "separators", "".join(spaces[line[0].locus]), "".join(theirs)))

    rows = paper_rows()
    on_paper = [row.word for row in rows if row.word] + [row.sign for row in rows if row.sign]
    for sign, written in zip(column(), on_paper, strict=True):
        if sign.word.variants != (paper_eva(written),):
            out.append(Difference("cteni/paper", sign.word.locus, f"{sign.kind} {sign.order}", " / ".join(sign.word.variants), paper_eva(written)))
    out += label_differences()
    out += page_differences()
    return out


def line_differences(locus: str, mine: list[tuple[str, ...]], theirs: list[tuple[str, ...]]) -> list[Difference]:
    out = []
    matcher = difflib.SequenceMatcher(a=mine, b=theirs, autojunk=False)
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op != "equal":
            out.append(Difference("cteni/paper", locus, f"words {i1 + 1}-{i2}", " ".join("/".join(v) for v in mine[i1:i2]), " ".join("/".join(v) for v in theirs[j1:j2])))
    return out


def label_differences() -> list[Difference]:
    """The label at the foot: on paper only as a note under the text (# ...), in cteni the last locus."""
    text, _ = paper_text()
    note = [raw[1:].strip() for raw in text.splitlines() if raw.startswith("#")][-1]
    mine = manuscript.page(PAGE, kind="L").lines()[-1]
    return line_differences(mine[0].locus, [w.variants for w in mine], [(paper_eva(w),) for w in re.split(r"[\s,]+", note)])


def page_differences() -> list[Difference]:
    text, _ = paper_text()
    paper = [raw.rstrip() for raw in text.splitlines()]
    block = PAPER_BLOCK.search(paths.PAPER_PAGE.read_text(encoding="utf-8"))
    if block is None:
        raise ValueError(f"{paths.relative(paths.PAPER_PAGE)}: no block under ## Transcription")

    page = [raw.rstrip() for raw in block.group(1).splitlines()]
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=paper, b=page, autojunk=False).get_opcodes():
        if op != "equal":
            out.append(Difference("paper/page", f"rows {i1 + 1}-{i2}", op, " | ".join(paper[i1:i2]), " | ".join(page[j1:j2])))
    return out


@dataclass(frozen=True, slots=True)
class PaperRow:
    word: str
    sign: str
    text: str


@dataclass(frozen=True, slots=True)
class Sign:
    """A word or a sign of the columns: its order in its column, his reading, the text of the table, its height on the scan (middle, top, bottom), the line of text nearest to it and the table it was measured in."""

    kind: str
    order: int
    word: Word
    table: str
    middle: int
    top: int
    bottom: int
    line: int
    heights: Source

    @property
    def provenance(self) -> tuple[Source, ...]:
        return (self.word.source, self.heights)


@dataclass(frozen=True, slots=True)
class Block:
    word: Sign
    signs: tuple[Sign, ...]
    lines: tuple[str, ...]

    @property
    def provenance(self) -> tuple[Source, ...]:
        return self.word.provenance


@dataclass(frozen=True, slots=True)
class Difference:
    """One place where two forms of his reading differ: which two, where, what, the first form and the second."""

    forms: str
    where: str
    what: str
    first: str
    second: str
