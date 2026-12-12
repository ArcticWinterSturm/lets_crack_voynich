"""
Does ZL count the minims (the i strokes) as RemoteFox reads them from the page? Word by word on f49v and f66r.

Asked after I220 (the number of i in the a family goes by the page in hands 2 and 3): if ZL miscounted the i strokes,
a page effect in the number of i could be the transcriber's, not the scribe's. A description, no null: under 5 % of the
words with a different number of i = ZL counts the strokes reliably and the page effect is not the transcription; over
10 % = to be checked on the scan.

Text     box.sources.page(p, "zl") against box.sources.page(p) (his own reading of the page), paragraph text, the main
         written form; his {a|b} alternatives beyond the first are listed when one of them would agree with ZL.
Align    line by line (the same locus on both sides); inside a line difflib over the written words; a replaced block
         of equal length pairs word by word, of unequal length (a word joined or split) is one unit; a word on one
         side only is listed apart and not counted.
Count    the number of i in the written word (every i, not only in the a family); beside it the units with a run
         a + i + n on either side (I220's family).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/minim_agreement.py > minim_agreement_run.txt
"""

from __future__ import annotations

import argparse
import difflib
from box.language import i_tokens

from box import result
from box import sources
from dataclasses import dataclass

COST = "light"
ALPHABET_AWARE = False
PAGES = ("f49v", "f66r")
LOW, HIGH = 0.05, 0.10


@dataclass(frozen=True)
class Unit:
    locus: str
    zl: tuple[str, ...]
    his: tuple[str, ...]
    alternatives: tuple[str, ...]

    @property
    def zl_i(self) -> int:
        return sum(w.count("i") for w in self.zl)

    @property
    def his_i(self) -> int:
        return sum(w.count("i") for w in self.his)

    @property
    def differs(self) -> bool:
        return self.zl_i != self.his_i

    @property
    def family(self) -> bool:
        return any(i_tokens.FAMILY.search(w) for w in self.zl + self.his)

    @property
    def has_i(self) -> bool:
        return self.zl_i > 0 or self.his_i > 0

    @property
    def rescued(self) -> bool:
        """One of his alternatives has ZL's number of i (only for a single word on his side)."""
        return len(self.his) == 1 and any(a.count("i") == self.zl_i for a in self.alternatives)


def align(zl_line, his_line) -> tuple[list[Unit], list[tuple[str, str, str]]]:
    zl = [w.written for w in zl_line]
    his = [w.written for w in his_line]
    alts = [tuple(w.variants[1:]) for w in his_line]
    locus = his_line[0].locus if his_line else zl_line[0].locus
    units, alone = [], []
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(a=zl, b=his, autojunk=False).get_opcodes():
        if op in ("equal", "replace") and a1 - a0 == b1 - b0:
            units += [Unit(locus, (zl[a0 + k],), (his[b0 + k],), alts[b0 + k]) for k in range(a1 - a0)]
        elif op == "replace":
            units.append(Unit(locus, tuple(zl[a0:a1]), tuple(his[b0:b1]), ()))
        elif op == "delete":
            alone += [(locus, "ZL only", w) for w in zl[a0:a1]]
        elif op == "insert":
            alone += [(locus, "his only", w) for w in his[b0:b1]]
    return units, alone


def page_units(name: str, setting: sources.Sources) -> tuple[list[Unit], list[tuple[str, str, str]]]:
    zl_lines, his_lines = sources.page(name, "zl").lines(), setting.page(name).lines()
    if [line[0].locus for line in zl_lines] != [line[0].locus for line in his_lines]:
        raise ValueError(f"{name}: the lines of ZL and his reading do not pair by locus")

    units, alone = [], []
    for a, b in zip(zl_lines, his_lines):
        u, s = align(a, b)
        units += u
        alone += s
    return units, alone


def share(part: int, whole: int) -> str:
    return f"{part} / {whole} = {part / whole:.3f}" if whole else f"{part} / 0"


def report(name: str, units: list[Unit], alone: list) -> None:
    diff = [u for u in units if u.differs]
    joined = [u for u in units if len(u.zl) != 1 or len(u.his) != 1]
    print(f"\n{name}: {len(units)} units ({len(joined)} joined or split), {len(alone)} words on one side only")
    print(f"  number of i differs: all units {share(len(diff), len(units))}; units with an i {share(len(diff), sum(u.has_i for u in units))}; units with a + i + n {share(sum(u.differs for u in units if u.family), sum(u.family for u in units))}")
    print(f"  i strokes: ZL {sum(u.zl_i for u in units)}, his {sum(u.his_i for u in units)}; of the differing units one of his alternatives has ZL's count: {sum(u.rescued for u in diff)}")
    print("  the differing units (locus, ZL -> his, i ZL -> his):")
    for u in diff:
        alts = f"  his alternatives {'|'.join(u.alternatives)}" if u.alternatives else ""
        print(f"    {u.locus:9} {' '.join(u.zl):18} -> {' '.join(u.his):18} i {u.zl_i} -> {u.his_i}{'  a+i+n' if u.family else ''}{alts}")
    if alone:
        print("  on one side only: " + "  ".join(f"{locus} {side} {w}" for locus, side, w in alone))


def verdict(units: list[Unit]) -> str:
    x = sum(u.differs for u in units) / len(units)
    if x < LOW:
        return f"{x:.3f} under {LOW}: ZL counts the strokes reliably on these pages; the page effect is not the transcription"
    if x > HIGH:
        return f"{x:.3f} over {HIGH}: to be checked on the scan"
    return f"{x:.3f} between {LOW} and {HIGH}: in between, no word"


def main() -> None:
    parse_args()
    compare(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: the transcription it is given against ZL on f49v and f66r (under zl the comparison is empty)."""
    pages, every = compare(setting)
    differ = sum(u.differs for u in every)
    share_of = differ / len(every) if every else float("nan")
    numbers = [result.Number("units", len(every), "", "dvojic slov"), result.Number("differ", differ, "", "s jiným počtem `i`"), result.Number("share", share_of, "", "podíl")]
    for name, units in pages.items():
        numbers.append(result.Number(f"share {name}", sum(u.differs for u in units) / len(units), "", f"podíl na {name}"))
    with_i = sum(u.has_i for u in every)
    word = "ZL počítá tahy `i` spolehlivě" if share_of < LOW else "je to k ověření na skenu" if share_of > HIGH else "mezi prahy, bez závěru"
    sentence = (
        f"Na f49v a f66r má {differ} z {len(every)} dvojic slov ({result.czech(share_of)}; ze slov s `i` {differ} z {with_i}) jiný počet `i` v přepisu "
        f"{setting.transcription} než v ZL: {word} (prahy {result.czech(LOW)} a {result.czech(HIGH)})."
    )
    if setting.transcription == "zl":
        sentence = "Pod přepisem ZL se ZL srovnává samo se sebou: 0 rozdílů, bez výpovědi; měření má smysl jen nad jeho čtením."
    return result.Result(
        name="minim_agreement",
        title="Počítá ZL tahy `i` jako jeho čtení?",
        question="Liší se počet `i` ve slovech jeho čtení f49v a f66r od ZL natolik, že by efekt stránky v počtu `i` (I220) mohl být přepisovatelův?",
        sentence=sentence,
        numbers=tuple(numbers),
        null="žádná, popis (prahy 5 % a 10 % stanovené předem)",
        check=result.Check(None, "žádná, popis dvou přepisů slovo po slově."),
        verdict=result.DESCRIPTION,
        facts=("I220",),
        reads="zapsané EVA hlavní podoby slova (abeceda se neuplatní), text odstavců f49v a f66r",
        banner=sources.banner(*(setting.page(p) for p in PAGES), *(sources.page(p, "zl") for p in PAGES)),
    )


def compare(setting: sources.Sources) -> tuple[dict[str, list[Unit]], list[Unit]]:
    print(sources.banner(*(setting.page(p) for p in PAGES), *(sources.page(p, "zl") for p in PAGES)))
    print(__doc__.split("\n\n")[1])
    pages, every = {}, []
    for name in PAGES:
        units, alone = page_units(name, setting)
        report(name, units, alone)
        pages[name] = units
        every += units
    print(f"\nBOTH PAGES: {verdict(every)}")
    print(f"  units with an i: {share(sum(u.differs for u in every), sum(u.has_i for u in every))}; units with a + i + n: {share(sum(u.differs for u in every if u.family), sum(u.family for u in every))}")
    return pages, every


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    return parser.parse_args()


if __name__ == "__main__":
    main()
