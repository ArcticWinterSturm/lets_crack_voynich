"""
Templates for RemoteFox's own reading of chosen pages from the scan: a gold standard on a few pages instead of
correcting the whole ZL transcription. One file per page, remotefox/cteni/<page>.txt, one line per ZL locus:

    <locus>\t<the line in the alphabet of the wheel>[\t# <notes>]

Question: none; this writes a starting point for a human reading, not a measure. No null, no check.

The reading of every word goes through canon_alphabet.unit_readings with the benches of the reading before 7 Nov
2026 (sh_bench, ch_bench: the notation of his files, which page_readings turns back into EVA, so a template stays
what it was; the canon of today reads {ee} as the sign ch and {e[s|r|d]e} as the sign sh), the alternatives kept
per unit and written compactly:

    ch -> {ee} (a bench, one unit; a bare ee is two e); bench gallows (ckh, cth, cph, cfh) -> {kee|eke|eek} etc.; sh -> {e[s|r|d]e} (nine readings: s, r or d,
    any order in the bench); bare c before a gallows -> {et|tee|ete|eet}; the a family (aiin, ain, air, ar, al, am)
    as written, one sign; runs of i -> i; g -> m, j -> d, b -> in, u -> an, bare h and c -> e

ZL markup: [a:b] -> {a|b} on the units where the variants differ; ch' -> sh (the wheel's transcription writes ch'
where the scan has sh, remotefox_abeceda.md); ligature braces and apostrophes dropped, noted; ? (a glyph ZL could
not read) -> _; @169; -> (169); a comma stays a comma (an uncertain space); a break by a drawing -> " / "; inline
comments go to the notes; a blank line before a new unit of text (@ in the locus) and after a paragraph end. Words
are cut as corpus.separated cuts them (checked against q_marker.tokenize), so that a later reading layer can align
his lines word by word on (page, locus, word).

Nothing merges r and s (rs_hook off) and nothing merges f and p: those are for him to read. An existing template
is never overwritten (it may hold his corrections).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/reading_templates.py f66r f49v f58r f85r1 f85r2
"""

from __future__ import annotations

import re
import sys
import itertools
from pathlib import Path

from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_HEADER
from canon_alphabet import ORDERS
from canon_alphabet import bench_with
from canon_alphabet import SH_LETTERS
from canon_alphabet import PRIVATE_USE
from canon_alphabet import unit_readings

SOURCE = Path("ZL3b-n.txt")
OUT = Path("../remotefox/cteni")
PIECE = re.compile(r"<![^>]*>|<[-~]>|<[^>]*>|[.,]|[^.,<]+")
ZL_ALTERNATIVE = re.compile(r"\[([^\]]*)\]")
SH_SET = frozenset(r for x in SH_LETTERS for r in bench_with(x, ORDERS))
DRAWING = " / "
COMMENTS = {"N": "sever růžice", "E": "východ růžice", "S": "jih růžice", "W": "západ růžice", "raised": "ZL: zvednuté nad řádek", "corr?": "ZL: možná opravené", "rare 'ed' in A language": "ZL: e+d je v jazyce A vzácné", "cf f57v seq.": "ZL: srovnej s řadou na f57v", "cf f57v?": "ZL: srovnej s f57v?"}
CLOCK = re.compile(r"\d\d:\d\d")
KINDS = {"L": "popisek (v ZL mimo odstavec)", "C": "text v kruhu"}
PAGE_KINDS = {("f49v", "L"): "znak ve sloupci nalevo od řádku odstavce (tabulková data; ZL ho vede jako popisek)"}

GALLERY = "http://kitakitsune.org/sync/tmp/voynich/site/g/i/data/scans/"
SCANS = {
    "f49v": ["f49v.jpg", "f49v_full.jpg"],
    "f58r": ["f58r.jpg"],
    "f66r": ["f66r.jpg", "f66r_full.jpg"],
    "f85r1": ["c_85r_part_part_of_85_86_foldout.jpg"],
    "f85r2": ["c_85r_part_86v_part_part_of_85_86_foldout.jpg"],
    "f111r": ["f111r.jpg"],
    "f76r": ["f76r.jpg"],
    "f80r": ["f80r.jpg"],
}

HEADER = """\
# Čtení {page} ze skenu: tvoje čtení, zlatý standard. Výchozí text je strojový převod přepisu ZL do abecedy kola, ne pravda. Nic se odsud nepřepisuje automaticky; soubor se načte, až to řekneš.
{scan}# Oprava = přepiš text řádku za tabulátorem (lokátor vlevo nech). {{kee|eke|eek}} = víc čtení: nech jedno, nebo napiš vlastní. ? za slovem = nejisté. Prázdné řádky (hranice odstavců) nemaž. # na konci řádku = poznámka, smíš ji smazat nebo připsat svoji.
# Zápis: {{ee}} = v ZL ch, čteno jako lavice ee (HYPOTÉZA: ch = ee, ne jisté); ee bez závorek = dvě samostatná e; {{e[s|r|d]e}} = lavice se s, r nebo d v libovolném pořadí (see, ese, ees, ree … 9 čtení); {{kee|eke|eek}} = lavice s k ve třech pořadích (stejně t, p, f); a s čárkami a koncem (aiin, ain, air, ar, al, am) je jeden znak.
# Dál: běh čárek mimo rodinu a = i; m místo g, d místo j, in místo b, an místo u, e místo holého h a c; r a s, f a p drženo zvlášť, jak píše ZL (r/s ověř podle skenu).
# Mezera = mezera mezi slovy, čárka = nejistá mezera (jako v ZL), / = přerušení kresbou, _ = znak, který ZL nepřečetl, (169) = očíslovaný znak jako na kole.
"""


def main() -> None:
    pages = sys.argv[1:]
    if not pages:
        raise ValueError("name the pages, e.g. f58r f66r")

    loci = read_pages(set(pages))
    OUT.mkdir(parents=True, exist_ok=True)
    for page in pages:
        if page not in loci:
            raise ValueError(f"page {page} is not in {SOURCE}")
        path = OUT / f"{page}.txt"
        if path.exists():
            raise ValueError(f"{path} exists and may hold his corrections; move it away by hand first")
        path.write_text(HEADER.format(page=page, scan=scan_line(page)) + "\n" + render_page(loci[page]), encoding="utf-8")
        print(f"{path}: {sum(1 for _ in loci[page])} lines")


def scan_line(page: str) -> str:
    """The header line with the links to the page's scans in the project's gallery."""
    if page not in SCANS:
        raise ValueError(f"no scan of {page} in SCANS; find it in data/scans and add it")
    return "# Sken: " + " · ".join(GALLERY + name + ".html" for name in SCANS[page]) + "\n"


def read_pages(pages: set[str]) -> dict[str, list[tuple[str, str, str, str]]]:
    """The loci of the pages: (locus, unit mark, kind, text), in the order of the file."""
    out: dict[str, list[tuple[str, str, str, str]]] = {}
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        if PAGE_HEADER.match(raw):
            continue
        locus = LOCUS.match(raw)
        if locus and locus.group(1) in pages:
            out.setdefault(locus.group(1), []).append((f"{locus.group(1)}.{locus.group(2)}", locus.group(3), locus.group(4), locus.group(6)))
    return out


def render_page(loci: list[tuple[str, str, str, str]]) -> str:
    out: list[str] = []
    previous_kind = ""
    for k, (name, mark, kind, text) in enumerate(loci):
        if k and mark == "@" and out[-1] != "":
            out.append("")
        reading, notes = render_line(name, text)
        if kind in KINDS and (mark == "@" or kind != previous_kind):
            notes.insert(0, PAGE_KINDS.get((name.split(".")[0], kind), KINDS[kind]))
        previous_kind = kind
        out.append(f"{name}\t{reading}" + (f"\t# {'; '.join(notes)}" if notes else ""))
        if "<$>" in text:
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def render_line(name: str, text: str) -> tuple[str, list[str]]:
    """One locus in the alphabet of the wheel, and the notes on it (ZL comments, doubts, ligatures)."""
    parts: list[str] = []
    notes: list[str] = []
    words = 0
    for piece in PIECE.findall(text):
        if piece.startswith("<!"):
            notes.append(describe_comment(piece[2:-1], words))
        elif piece in ("<->", "<~>"):
            parts.append(DRAWING)
        elif piece.startswith("<"):
            continue
        elif piece == ".":
            parts.append(" ")
        elif piece == ",":
            parts.append(",")
        else:
            words += 1
            reading, word_notes = render_word(piece)
            parts.append(reading)
            notes += [f"slovo {words}: {note}" for note in word_notes]

    if words != len(tokenize(text)):
        raise ValueError(f"{name}: {words} words, q_marker.tokenize reads {len(tokenize(text))}")
    line = re.sub(r" *([,/]) *", lambda m: m.group(1) if m.group(1) == "," else DRAWING, "".join(parts)).strip()
    return line, notes


def describe_comment(comment: str, after_words: int) -> str:
    if comment in COMMENTS:
        return COMMENTS[comment]
    if CLOCK.fullmatch(comment):
        return f"kruh začíná na {comment}"
    return f"ZL pozn. po {after_words}. slově: {comment}"


def render_word(written: str) -> tuple[str, list[str]]:
    """A ZL word in the alphabet of the wheel: units joined, alternatives braced on the units where they differ."""
    notes: list[str] = []
    if "{" in written:
        notes.append("v ZL spojené tahy")
    if "ch'" in written:
        notes.append("v ZL lavice s čárkou, čteno jako {e[s|r|d]e}")
    elif "'" in written:
        notes.append("v ZL čárka nad znakem, vynechána")
    written = written.replace("ch'", "sh")
    choices = [m.split(":") for m in ZL_ALTERNATIVE.findall(written)]
    pattern = ZL_ALTERNATIVE.sub("\0", written).replace("{", "").replace("}", "").replace("'", "")
    variants = []
    for picked in itertools.product(*choices):
        variant = pattern
        for choice in picked:
            variant = variant.replace("\0", choice, 1)
        variants.append([render_unit(unit) for unit in unit_readings(variant, sh_bench=True, ch_bench=True)])
    reading = join_variants(variants)
    if len({"".join(v) for v in variants}) > 1:
        notes.append("ZL váhá")
    return reading, notes


def join_variants(variants: list[list[str]]) -> str:
    """The units common to all variants as they are, the stretch where they differ as {a|b}."""
    if len(variants) == 1:
        return "".join(variants[0])
    head = 0
    while all(len(v) > head and v[head] == variants[0][head] for v in variants):
        head += 1
    tail = 0
    while all(len(v) - tail > head and v[-1 - tail] == variants[0][-1 - tail] for v in variants):
        tail += 1
    middles = list(dict.fromkeys("".join(v[head : len(v) - tail]) for v in variants))
    middle = middles[0] if len(middles) == 1 else "{" + "|".join(m or "nic" for m in middles) + "}"
    return "".join(variants[0][:head]) + middle + "".join(variants[0][len(variants[0]) - tail :])


def render_unit(readings: tuple[tuple[str, ...], ...]) -> str:
    if frozenset(readings) == SH_SET:
        return "{e[s|r|d]e}"
    if readings == (("e", "e"),):
        return "{ee}"
    shown = ["".join(render_glyph(g) for g in reading) for reading in readings]
    return shown[0] if len(shown) == 1 else "{" + "|".join(shown) + "}"


def render_glyph(glyph: str) -> str:
    if glyph == "?":
        return "_"
    if len(glyph) == 1 and ord(glyph) >= PRIVATE_USE:
        return f"({ord(glyph) - PRIVATE_USE})"
    return glyph


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
