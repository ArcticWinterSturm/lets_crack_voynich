"""
RemoteFox's own readings of chosen pages from the scan (remotefox/cteni/<page>.txt, written by
reading_templates.py and corrected by him) loaded into the units of the canon, with their alternatives.

Question: none; this is the loader. The pages he has read are a gold standard and replace the ZL transcription of
those pages; every other page (and every unfilled template) stays ZL. Which pages are read is an explicit list,
READ_BY_REMOTEFOX (RemoteFox 23 Oct 2026: f49v read, "ten zbytek udělám někdy jindy"; 31 Oct: f58r and f85r1 read); a test holds every other
template equal to a fresh one from ZL, so a page he fills fails loud until it is added here.

The notation (header of every file, docstring of reading_templates.py), and what it is loaded as:

    ch sh                the signs ch and sh, one unit each, read through the canon as EVA ch and sh are (signs of
                         the wheel by default, e e and the bench with s, r or d under BENCH_BEFORE_7NOV)
    ee                   two e (two units)
    ckh cth cph cfh      a bench with a gallows, one unit as written (a sign the wheel has no item for; the bench
                         in its three orders under BENCH_BEFORE_9NOV)
    ck ct cp cf          a bare c before a gallows, one unit as written (the begun bench under BENCH_BEFORE_9NOV)
                         A bare c or h is no letter of the notation. The benches were written as their readings in
                         braces until 8 Nov 2026 ({ee}, {e[s|r|d]e}, {kee|eke|eek}, {et|tee|ete|eet}), the hypothesis
                         of October; those forms are refused (RemoteFox 8 Nov 2026: "hele ten stary prepis {e[s|r|d]e}
                         bych dal do pryc a nahradil ho za sh, to samy ch a cth a tak dal").
    {a|b} {sa|so|a}      alternatives (his doubt or ZL's): every alternative kept, the first is the main one
                         ("nic" = nothing); an alternative may hold braces of its own
    {i|_} {_|k|el}       on a page he read, every `_` inside an alternative of braces is his "?" (RemoteFox 2 Nov
                         2026: "je to buď jeden zesraný znak, nebo typo, nebo dva slité znaky vedle sebe"), loaded
                         by the switch `unsure` (UNSURE): "defined" (the default; "prvně bych to zkoušel na
                         definovaných") drops every alternative with `_` where the braces hold another one (f58r.24
                         ta{_|k|el|ol}ain = takain, taelain, taolain); "wildcard": every such `_` is nothing to two
                         unknown units, the spellings "?", "" and "??" (a reader takes `?` as a wildcard of one unit
                         of the wheel); in a ZL template `_` is ZL's unread glyph, one "?"
    (169)                a numbered sign, one unit
    _                    a glyph ZL could not read (outside braces)
    word?                an uncertain word (kept, marked)
    , / ' / ' and space  an uncertain space, a break by a drawing, a space (kept as the separators of the line)
    # ...                a note (comment lines and the tail of a line)

A locus left of the tab pairs the line with the ZL locus; its kind (P paragraph text, L label: on f49v the
column of signs left of the paragraph) is taken from ZL, so the column stays what it is today (outside the text of
paragraphs, a label for the code that reads labels). Every ZL locus of the page must be in the file and no other.

Every word is translated back to the EVA it stands for (the inverse of reading_templates, exact on the templates:
tests/test_page_readings.py), and its units are canon_alphabet.unit_readings of that EVA, so a word of his
reading goes through the canon exactly as a ZL word does (orders, sh_bench, merge_pf, rs_hook, bench_split and any
later switch pass through). corpus.py puts the read pages into its table this way (corpus.use_reading).

The pool gets only scripts/*.py and scripts/*.json, not remotefox/: the read pages travel as
scripts/page_readings.json (the text of every read file and its sha256), read through lamac.bundle_file where
remotefox/cteni/ is not there. Where the file is there, its hash must match the bundle; a reading changed or a page
added without a new bundle is an error, never a silent old state.

Run from data/ (the difference of every read page against ZL, word by word):
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/page_readings.py > page_readings_run.txt
After a reading changes or a page is added to READ_BY_REMOTEFOX, the bundle for the pool:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/page_readings.py bundle
"""

from __future__ import annotations

import re
import sys
import json
import difflib
import hashlib
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

from box import job
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_HEADER
from canon_alphabet import unit_readings

READ_BY_REMOTEFOX = ("f49v", "f66r", "f58r", "f85r1")
TEMPLATE_PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2", "f111r", "f76r", "f80r")
READINGS_DIR = Path("../remotefox/cteni")
ZL = Path("ZL3b-n.txt")
BUNDLE = "page_readings.json"
REGENERATE = "PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/page_readings.py bundle (from data/)"
GALLOWS = "ktpf"
DRAWING = "<->"
NOTHING = "nic"
UNSURE = ("defined", "wildcard")
PLAIN = re.compile(r"[a-z]")
BENCH = re.compile(r"c[ktpf]h|c[ktpf]|ch|sh")
NOT_PLAIN = set("chgjbu")

Word = tuple[str, ...]


@dataclass(frozen=True)
class ReadWord:
    """One word of a reading: as he wrote it, the EVA of every alternative (the first the main one), uncertain if marked ?."""

    written: str
    variants: tuple[str, ...]
    uncertain: bool

    @property
    def eva(self) -> str:
        return self.variants[0]

    def units(self, **canon) -> list[tuple[Word, ...]]:
        """The units of the main variant with their readings (canon_alphabet.unit_readings, options passed on)."""
        return unit_readings(self.eva, **canon)

    def all_units(self, **canon) -> list[list[tuple[Word, ...]]]:
        """The units of every variant."""
        return [unit_readings(v, **canon) for v in self.variants]


@dataclass(frozen=True)
class ReadLine:
    """One locus: its name (f49v.12), its ZL kind (P, L ...), its words and the separators around them (one more than the words: edges "|", " ", ",", "/")."""

    locus: str
    kind: str
    words: tuple[ReadWord, ...]
    spaces: tuple[str, ...]
    note: str

    @property
    def page(self) -> str:
        return self.locus.split(".")[0]

    @property
    def number(self) -> str:
        return self.locus.split(".")[1]

    def zl_text(self) -> str:
        """The line in ZL notation (main variants, . space, , uncertain space, <-> drawing), for corpus.py."""
        out = []
        for word, space in zip(self.words, self.spaces[1:]):
            out.append(word.eva)
            if space != "|":
                out.append({" ": ".", ",": ",", "/": DRAWING}[space])
        return "".join(out)


def is_read(page: str) -> bool:
    return page in READ_BY_REMOTEFOX


def load(page: str, reading: str = "remotefox", unsure: str = "defined") -> list[ReadLine]:
    """
    The lines of a page: reading "remotefox" takes his file when he has read the page and the ZL rendering
    otherwise; "zl" always the ZL rendering (the template as reading_templates writes it, made here in memory);
    "file" his file whatever its state (for tests). unsure: how his `_` in braces is read (UNSURE, the notation).

    Raises:
        ValueError: An unknown switch.
    """
    if unsure not in UNSURE:
        raise ValueError(f"unsure is one of {UNSURE}, not {unsure!r}")
    return parse_page(page, page_text(page, reading), zl_kinds(page), unsure if is_read(page) and reading != "zl" else "zl")


def page_text(page: str, reading: str = "remotefox") -> str:
    """The text of the page in the notation of the reading files (his file or the ZL rendering, as load chooses)."""
    if reading not in ("remotefox", "zl", "file"):
        raise ValueError(f"unknown reading {reading!r}: remotefox, zl or file")
    if reading == "file":
        return (READINGS_DIR / f"{page}.txt").read_text(encoding="utf-8")
    if reading == "remotefox" and is_read(page):
        return read_text(page)
    return zl_template(page)


def read_text(page: str) -> str:
    """His reading of a read page: the file where remotefox/cteni/ is (checked against the bundle), the bundle elsewhere."""
    local = READINGS_DIR / f"{page}.txt"
    entry = bundled().get(page)
    if local.exists():
        text = local.read_text(encoding="utf-8")
        if entry is None or entry["sha256"] != sha256(text):
            raise ValueError(f"{BUNDLE} does not hold the current {local}; regenerate: {REGENERATE}")
        return text
    if entry is None:
        raise ValueError(f"no {local} here and {page} not in {BUNDLE}")
    if entry["sha256"] != sha256(entry["text"]):
        raise ValueError(f"{BUNDLE}: the text of {page} does not match its hash")
    return entry["text"]


def bundled() -> dict[str, dict[str, str]]:
    try:
        path = job.bundle_file(BUNDLE)
    except FileNotFoundError:
        return {}
    return json.loads(path.read_text(encoding="utf-8"))["pages"]


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_bundle() -> None:
    """scripts/page_readings.json from the read files (beside this module, where lamac.bundle_file finds it)."""
    pages = {}
    for page in READ_BY_REMOTEFOX:
        text = (READINGS_DIR / f"{page}.txt").read_text(encoding="utf-8")
        parse_page(page, text, zl_kinds(page), "wildcard")
        pages[page] = {"sha256": sha256(text), "text": text}
    path = Path(__file__).resolve().parent / BUNDLE
    path.write_text(json.dumps({"source": "remotefox/cteni", "pages": pages}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{path}: " + ", ".join(f"{page} {entry['sha256'][:12]}" for page, entry in pages.items()))


def zl_template(page: str) -> str:
    """The template of the page from ZL as reading_templates.py writes it (no header)."""
    from reading_templates import read_pages
    from reading_templates import render_page

    return render_page(read_pages({page})[page])


def zl_kinds(page: str) -> dict[str, str]:
    """The ZL kind of every locus of the page (P, L, C ...), in order."""
    out: dict[str, str] = {}
    for raw in ZL.read_text(encoding="latin-1").splitlines():
        if PAGE_HEADER.match(raw):
            continue
        locus = LOCUS.match(raw)
        if locus and locus.group(1) == page:
            out[f"{page}.{locus.group(2)}"] = locus.group(4)
    if not out:
        raise ValueError(f"page {page} is not in {ZL}")
    return out


def parse_page(page: str, text: str, kinds: dict[str, str], unsure: str) -> list[ReadLine]:
    lines = []
    for number, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.startswith("#"):
            continue
        if "\t" not in raw:
            raise ValueError(f"{page} line {number}: no tab between the locus and the text: {raw!r}")
        locus, rest = raw.split("\t", 1)
        if locus not in kinds:
            raise ValueError(f"{page} line {number}: locus {locus} is not a ZL locus of the page")
        body, _, note = rest.partition("#")
        try:
            words, spaces = parse_line(body, unsure)
        except ValueError as error:
            raise ValueError(f"{locus}: {error}") from None
        lines.append(ReadLine(locus, kinds[locus], words, spaces, note.strip()))
    seen = [line.locus for line in lines]
    if seen != list(kinds):
        missing = [k for k in kinds if k not in seen]
        twice = [k for k, n in Counter(seen).items() if n > 1]
        raise ValueError(f"{page}: loci do not match ZL (missing {missing}, twice {twice}, or out of order)")
    return lines


def parse_line(body: str, unsure: str = "zl") -> tuple[tuple[ReadWord, ...], tuple[str, ...]]:
    """The words of a line and its separators: | at both edges, then " ", "," or "/" between words."""
    body = body.strip()
    pieces = re.split(r"( */ *| *, *| +)", body)
    words: list[ReadWord] = []
    spaces = ["|"]
    for k, piece in enumerate(pieces):
        if k % 2:
            spaces.append("/" if "/" in piece else "," if "," in piece else " ")
        elif piece:
            words.append(parse_word(piece, unsure))
        else:
            raise ValueError(f"an empty word in {body!r}")
    spaces.append("|")
    return tuple(words), tuple(spaces)


def parse_word(written: str, unsure: str = "zl") -> ReadWord:
    uncertain = written.endswith("?")
    core = written[:-1] if uncertain else written
    if not core:
        raise ValueError(f"an empty word {written!r}")
    refuse_old_benches(core)
    variants = tuple(dict.fromkeys(eva_variants(core, unsure)))
    return ReadWord(written, variants, uncertain)


def eva_variants(text: str, unsure: str = "zl", braced: bool = False) -> list[str]:
    """Every EVA spelling of a stretch of his notation, the main one first; unsure: "zl", or UNSURE (the notation)."""
    parts: list[list[str]] = []
    k = 0
    while k < len(text):
        c = text[k]
        if c == "{":
            end = closing(text, k)
            parts.append(brace(text[k + 1 : end], unsure))
            k = end + 1
        elif c == "(":
            end = text.index(")", k)
            number = text[k + 1 : end]
            if not number.isdigit():
                raise ValueError(f"a numbered sign is ({number})?")
            parts.append([f"@{number};"])
            k = end + 1
        elif c == "_":
            parts.append(["?", "", "??"] if braced and unsure == "wildcard" else ["?"])
            k += 1
        elif bench := BENCH.match(text, k):
            parts.append([bench.group()])
            k = bench.end()
        elif PLAIN.fullmatch(c) and c not in NOT_PLAIN:
            parts.append([c])
            k += 1
        else:
            raise ValueError(f"{c!r} in {text!r} is not of the notation (a c or h stands only in ch, sh, ckh ..., ck ...)")
    return ["".join(p) for p in itertools.product(*parts)]


def closing(text: str, start: int) -> int:
    depth = 0
    for k in range(start, len(text)):
        depth += {"{": 1, "}": -1}.get(text[k], 0)
        if depth == 0:
            return k
    raise ValueError(f"an unclosed brace in {text!r}")


def refuse_old_benches(text: str) -> None:
    """
    Every brace of a word, nested ones too, checked whatever `unsure` later drops.

    Raises:
        ValueError: When a brace holds a bench form of the notation before 8 Nov 2026 (old_bench).
    """
    for start in (k for k, c in enumerate(text) if c == "{"):
        inside = text[start + 1 : closing(text, start)]
        if old := old_bench(inside, split_top(inside)):
            raise ValueError(f"{{{inside}}} is the bench notation before 8 Nov 2026; write {old}")


def brace(inside: str, unsure: str = "zl") -> list[str]:
    """Braced alternatives as EVA, each parsed again."""
    alternatives = split_top(inside)
    if unsure == "defined":
        alternatives = [a for a in alternatives if "_" not in a] or alternatives
    out: list[str] = []
    for alternative in alternatives:
        if alternative == NOTHING:
            out.append("")
        else:
            out += eva_variants(alternative, unsure, braced=True)
    return out


def old_bench(inside: str, alternatives: list[str]) -> str:
    """The EVA a braced bench form of the old notation stood for ({ee}, {e[s|r|d]e}, {kee|eke|eek} ...), or ""."""
    if inside == "ee":
        return "ch"
    if inside == "e[s|r|d]e":
        return "sh"

    for found in (set(alternatives), {a for a in alternatives if "_" not in a}):
        for g in GALLOWS:
            if found == {g + "ee", "e" + g + "e", "ee" + g}:
                return f"c{g}h"
            if found == {"e" + g, g + "ee", "e" + g + "e", "ee" + g}:
                return f"c{g}"
    return ""


def split_top(inside: str) -> list[str]:
    parts, depth, current = [], 0, ""
    for c in inside:
        depth += {"{": 1, "}": -1}.get(c, 0)
        if c == "|" and depth == 0:
            parts.append(current)
            current = ""
        else:
            current += c
    return parts + [current]


def main() -> None:
    if sys.argv[1:] == ["bundle"]:
        write_bundle()
        return
    print("RemoteFox's readings against ZL, word by word (units of the canon, main variants; page_readings.py)")
    print(f"read by him: {', '.join(READ_BY_REMOTEFOX)}; still ZL: {', '.join(p for p in TEMPLATE_PAGES if not is_read(p))}")
    for page in READ_BY_REMOTEFOX:
        report(page)


def report(page: str) -> None:
    zl, his = load(page, "zl"), load(page, "remotefox")
    kinds = Counter()
    zl_words = sum(len(line.words) for line in zl if line.kind == "P")
    his_words = sum(len(line.words) for line in his if line.kind == "P")
    zl_units = sum(len(w.units()) for line in zl if line.kind == "P" for w in line.words)
    his_units = sum(len(w.units()) for line in his if line.kind == "P" for w in line.words)
    print(f"\n== {page}: text of paragraphs {zl_words} words / {zl_units} units in ZL, {his_words} words / {his_units} units in his reading")
    print(f"   column signs (ZL kind L): {sum(1 for l in zl if l.kind != 'P')} loci, changed {sum(1 for a, b in zip(zl, his) if a.kind != 'P' and a.zl_text() != b.zl_text())}")
    print(f"   uncertain words (?) {sum(w.uncertain for l in his for w in l.words)}; words with alternatives: ZL {sum(len(w.variants) > 1 for l in zl for w in l.words)}, his {sum(len(w.variants) > 1 for l in his for w in l.words)}")
    print("\n   locus     change            ZL -> his")
    for a, b in zip(zl, his):
        if a.kind != "P":
            continue
        for change, before, after in line_changes(a, b):
            kinds[change] += 1
            print(f"   {a.locus:9} {change:34} {before} -> {after}")
    print(f"\n   changes by type: {', '.join(f'{k} {n}' for k, n in kinds.most_common())}")
    changed_units = sum(unit_distance(a, b) for a, b in zip(zl, his) if a.kind == "P")
    print(f"   units changed (edit distance on the main readings' units, spaces aside): {changed_units} of {zl_units}")


def line_changes(a: ReadLine, b: ReadLine) -> list[tuple[str, str, str]]:
    """
    The differences of one line on its main EVA spelling: glyph changes (with the words around them), and every
    word boundary of either side mapped through the alignment of the glyphs: a boundary gone (joined: ZL wrote a
    space or an uncertain space), new (split), or of another kind (an uncertain space settled as a space ...).
    """
    x, xb = flat(a)
    y, yb = flat(b)
    out = []
    matcher = difflib.SequenceMatcher(a=x, b=y, autojunk=False)
    mapped: dict[int, int] = {}
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            mapped.update({i1 + d: j1 + d for d in range(i2 - i1 + 1)})
        else:
            out.append(("glyphs", around(a, xb, i1, i2), around(b, yb, j1, j2)))
    names = {" ": "space", ",": "uncertain space", "/": "drawing"}
    for offset, kind in xb.items():
        there = yb.get(mapped.get(offset, -1))
        if there is None:
            out.append((f"joined ({names[kind]})", around(a, xb, offset, offset), around(b, yb, mapped.get(offset, 0), mapped.get(offset, 0))))
        elif there != kind:
            out.append((f"{names[kind]} -> {names[there]}", around(a, xb, offset, offset), around(b, yb, mapped[offset], mapped[offset])))
    back = set(mapped.get(o, -1) for o in xb)
    for offset, kind in yb.items():
        if offset not in back:
            out.append((f"split ({names[kind]})", "", around(b, yb, offset, offset)))
    return out


def flat(line: ReadLine) -> tuple[str, dict[int, str]]:
    """The line's main EVA without separators, and the separators by their offset in it."""
    text, bounds = "", {}
    for word, space in zip(line.words, line.spaces[1:]):
        text += word.eva
        if space != "|":
            bounds[len(text)] = space
    return text, bounds


def around(line: ReadLine, bounds: dict[int, str], i1: int, i2: int) -> str:
    """The words of the line that the stretch i1..i2 of its flat EVA touches, as he or the template writes them."""
    starts = [0] + sorted(bounds)
    first = max(k for k, s in enumerate(starts) if s <= i1)
    last = max(k for k, s in enumerate(starts) if s <= max(i1, i2 - 1)) if i2 > i1 else first
    if i2 == i1 and i1 in bounds and first > 0:
        first -= 1
    return render(line, first, last + 1)


def render(line: ReadLine, i1: int, i2: int) -> str:
    out = line.words[i1].written
    for k in range(i1 + 1, i2):
        out += {" ": " ", ",": ",", "/": " / "}[line.spaces[k]] + line.words[k].written
    return out


def unit_distance(a: ReadLine, b: ReadLine) -> int:
    x = [u for w in a.words for u in w.units()]
    y = [u for w in b.words for u in w.units()]
    matcher = difflib.SequenceMatcher(a=x, b=y, autojunk=False)
    return sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in matcher.get_opcodes() if op != "equal")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
