"""
The envelope catalogue (RemoteFox, 1 Nov 2026: "převést těch pár přepsaných stránek voynichštiny kde máme delší text
na všechny-varianty-katalog ... vypíšeme každý řádek textu pod sebou v různých variantách"): every word of the pages
he has read decomposed into pieces that physically stand on rings 1 to 4 of f57v, every decomposition of every
variant, with where every piece stands. A data product for finding the rules a word decomposes by
(remotefox/remotefox_analyza_obalka.md), not a measure.

Question  How does every token of f49v, f58r, f85r1 and the text of f66r come apart into pieces of the wheel: which
          decompositions exist, how many pieces, cuts and a-family cuts each costs a human, where every piece stands
          (ring, the ring's own place, item, angle, quarter)? Which words do not come apart at all?
Measure   None: counts of variants and decompositions, the distribution of the fewest pieces per word.
Null      None by design: a catalogue to read, no verdict.
Control   tests/box/wheel/test_envelope.py on real items of the wheel (ytaipom = yt of yty ring 1 place 21 + ...,
          daiin a whole item of ring 3 and d + aiin, ain not a whole item, f only in quarters 1-2 and p in 3-4,
          every decomposition spells its variant, every word of the four pages decomposed or listed).
Merged    word and item through the same canon (box.wheel.envelope): ch = e e, a bench = e + sign + e in the orders
          tee / ete / eet, sh = the bench with s, r, d or y, a run of i outside the a family one i; the a family is
          one sign but a piece may end inside it (flagged). k/t, f/p and r/s are never merged. No grouping of rings
          into discs.
Text      f49v, f58r, f85r1: his reading, the text of paragraphs (box.sources.page); f66r: the 32 lines of text from
          his reading on paper of 11 Oct (box.sources.f66r.lines("paper")), without the columns.

Output    in data/results/2026-11-01_envelope_catalog/:
          <page>_envelope.tsv   one row per decomposition (the source of truth; joins to the locations by piece)
          <page>_envelope.txt   readable: the lines of the page, under every word its cheapest decompositions,
                                pieces of two letters and more with their places inline, single letters in a legend
          envelope_locations.tsv   every piece of the wheel and every place it stands at
          envelope_summary.json    the numbers remotefox_analyza_obalka.md shows (directive {obalka})
          envelope_catalog_run.txt this printout

Run from data/:
mkdir -p results/2026-11-01_envelope_catalog && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_catalog.py > results/2026-11-01_envelope_catalog/envelope_catalog_run.txt
"""

from __future__ import annotations

import csv
import json
import argparse
from pathlib import Path
from collections import Counter

from box import sources
from box.sources import f66r
from box.sources import wheel
from box.wheel import envelope
from canon_alphabet import A_FAMILY
from box.wheel.envelope import Variant
from box.wheel.envelope import Envelope
from box.wheel.envelope import Location
from box.wheel.envelope import PageEnvelope
from box.wheel.envelope import Decomposition

OUT = Path("results/2026-11-01_envelope_catalog")
SHOWN = 12
LARGEST = 10
A_FAMILY_FORMS = ("daiin", "dain", "raiin", "rain", "aiin", "ain", "aiiin", "daiiin")
DECOMPOSITION_COLUMNS = (
    "page",
    "locus",
    "word",
    "written",
    "uncertain",
    "variant",
    "spelling",
    "letters",
    "decomposition",
    "pieces",
    "cuts",
    "a_cuts",
    "wholes",
    "word_a_cuts",
    "split",
    "kinds",
)
LOCATION_COLUMNS = (
    "piece",
    "ring",
    "place",
    "item",
    "item_readings",
    "start",
    "end",
    "glyph_start",
    "glyph_end",
    "whole",
    "a_cut",
    "sign",
    "angle_start",
    "angle_end",
    "quarter",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=OUT, help="the folder of the catalogue")
    parser.add_argument("--pages", nargs="*", default=list(envelope.PAGES), help="pages of the catalogue")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    print(sources.banner(wheel.glyphs(1)))
    pieces = envelope.index()
    print(
        f"wheel: rings {', '.join(map(str, envelope.RINGS))}, {len(pieces)} pieces at {sum(map(len, pieces.values()))} places"
    )
    write_locations(args.out / "envelope_locations.tsv")

    summaries = []
    for page in args.pages:
        catalog = envelope.catalog(page)
        print(f"{page}: {catalog.source.describe()}")
        summary = write_page(catalog, args.out)
        summaries.append(summary)
        print_page(summary)

    summary = {
        "wheel": wheel_summary(),
        "pages": summaries,
        "total": total_of(summaries),
        "a_family": a_family_summary(),
    }
    (args.out / "envelope_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print_a_family(summary["a_family"])
    print("files:")
    for path in sorted(args.out.glob("*_envelope.*")) + [
        args.out / "envelope_locations.tsv",
        args.out / "envelope_summary.json",
    ]:
        print(f"  {path.name}: {path.stat().st_size:,} bytes")


def write_locations(path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(LOCATION_COLUMNS)
        for piece, found in sorted(envelope.index().items()):
            for location in found:
                writer.writerow(location_row(envelope.render(piece), location))


def location_row(piece: str, location: Location) -> tuple:
    angles = (f"{location.angle_start:.2f}", f"{location.angle_end:.2f}")
    flags = (int(location.whole), int(location.a_cut), int(location.sign))
    return (
        piece,
        location.ring,
        location.place,
        location.item,
        "|".join(location.item_readings),
        location.start,
        location.end,
        location.glyph_start,
        location.glyph_end,
        *flags,
        *angles,
        location.quarter,
    )


def write_page(catalog: PageEnvelope, out: Path) -> dict:
    """The TSV and the readable file of a page; returns its summary."""
    counts = Counter()
    fewest: Counter = Counter()
    q_fewest: Counter = Counter()
    undecomposable = []
    variants_without = []
    largest = []
    with (
        (out / f"{catalog.page}_envelope.tsv").open("w", encoding="utf-8", newline="") as table,
        (out / f"{catalog.page}_envelope.txt").open("w", encoding="utf-8") as text,
    ):
        writer = csv.writer(table, delimiter="\t", lineterminator="\n")
        writer.writerow(DECOMPOSITION_COLUMNS)
        write_head(catalog, text)
        for line, words in zip(page_loci(catalog), catalog.lines, strict=True):
            text.write(f"\n{line}\n")
            for word in words:
                found = word.decompositions()
                write_rows(writer, catalog.page, word, found)
                write_word(text, catalog.page, word, found)
                counts.update(words=1, variants=len(word.variants), decompositions=len(found))
                least = min((decomposition.size for _, decomposition in found), default=None)
                fewest[least] += 1
                if "q" in word.written:
                    q_fewest[least] += 1
                if least is None:
                    undecomposable.append(
                        {
                            "locus": word.locus,
                            "word": word.index,
                            "written": word.written,
                            "q": "q" in word.written,
                            "why": why_not(word),
                        }
                    )
                stuck = sum(variant.fewest() is None for variant in word.variants)
                if stuck and least is not None:
                    variants_without.append(
                        {
                            "locus": word.locus,
                            "word": word.index,
                            "written": word.written,
                            "variants": stuck,
                            "of": len(word.variants),
                            "why": why_not(word),
                        }
                    )
                largest.append((len(found), word.locus, word.index, word.written, len(word.variants)))

    largest.sort(key=lambda item: (-item[0], item[1], item[2]))
    source = catalog.source
    return {
        "page": catalog.page,
        "source": source.name,
        "sha256": source.sha256,
        "reading": source.reading,
        "lines": len(catalog.lines),
        **counts,
        "decomposable": counts["words"] - len(undecomposable),
        "fewest_pieces": {
            str(size): number
            for size, number in sorted(fewest.items(), key=lambda item: (item[0] is None, item[0] or 0))
        },
        "q_words": {
            "words": sum(q_fewest.values()),
            "fewest_pieces": {
                str(size): number
                for size, number in sorted(q_fewest.items(), key=lambda item: (item[0] is None, item[0] or 0))
            },
        },
        "undecomposable": undecomposable,
        "variants_without": variants_without,
        "largest": [
            {"locus": locus, "word": number, "written": written, "variants": variants, "decompositions": size}
            for size, locus, number, written, variants in largest[:LARGEST]
        ],
    }


def page_loci(catalog: PageEnvelope) -> list[str]:
    """The header of every line: its locus, and on f66r the block of the column it stands beside."""
    loci = [line[0].locus for line in catalog.lines]
    if catalog.page != envelope.PAPER_PAGE:
        return loci

    beside = {}
    for number, block in enumerate(f66r.blocks(by="paper"), 1):
        signs = " ".join(sign.word.written for sign in block.signs)
        for k, locus in enumerate(block.lines):
            beside[locus] = (
                f"   (block {number}: column word {block.word.word.written}, signs {signs})" if k == 0 else ""
            )
    return [locus + beside.get(locus, "") for locus in loci]


def write_head(catalog: PageEnvelope, text) -> None:
    text.write(f"# Envelope catalogue {catalog.page}: every word decomposed into pieces of rings 1-4 of f57v\n")
    text.write(f"# {sources.banner(catalog.source)}\n")
    text.write(
        "# rN:P = ring N, its own place P from 0; [..] the piece inside the item, in letters of the wheel; @ the angle in the\n"
    )
    text.write(
        "# drawn position (an aid, rings are not grouped into discs); ~a = a-family cut. A decomposition: pieces, cuts\n"
    )
    text.write(
        "# (pieces only inside an item), a-family cuts, whole items; cheapest first. Readings of benches that take the same\n"
    )
    text.write(
        f"# places of the wheel are one line (xN readings). At most {SHOWN} lines a word; the rest are in {catalog.page}_envelope.tsv.\n"
    )
    text.write(
        "\nLegend: every place of every single letter (whole item = rN:P@angle, else the item with the letter in brackets)\n"
    )
    used = {letter for word in catalog.words() for variant in word.variants for letter in variant.letters}
    for letter, found in envelope.index().singles().items():
        if letter in used:
            text.write(f"  {envelope.render(letter)}: {'  '.join(legend_place(location) for location in found)}\n")
    missing = sorted(used - set(envelope.index().singles()))
    if missing:
        text.write(f"  not on the wheel: {' '.join(missing)}\n")


def legend_place(location: Location) -> str:
    return f"r{location.ring}:{location.place}@{location.angle_start:.0f}" if location.whole else location.shown()


def write_rows(writer, page: str, word: Envelope, found: list[tuple[Variant, Decomposition]]) -> None:
    head = (page, word.locus, word.index, word.written, int(word.uncertain))
    for rank, (variant, decomposition) in enumerate(found):
        costs = (decomposition.size, decomposition.cuts, decomposition.a_cuts, decomposition.wholes)
        cut_at = ",".join(map(str, decomposition.word_a_cuts))
        writer.writerow(
            (
                *head,
                variant.number,
                variant.spelling,
                variant.text,
                rank,
                *costs,
                cut_at,
                decomposition.text,
                decomposition.kinds,
            )
        )
    for variant in word.variants:
        if variant.fewest() is None:
            writer.writerow((*head, variant.number, variant.spelling, variant.text, "", "", "", "", "", "", "", ""))


def write_word(text, page: str, word: Envelope, found: list[tuple[Variant, Decomposition]]) -> None:
    by_size = Counter(decomposition.size for _, decomposition in found)
    shape = " ".join(f"{size}:{number}" for size, number in sorted(by_size.items()))
    mark = "?" if word.uncertain else ""
    if not found:
        text.write(
            f"  {word.written}{mark}  {count(len(word.variants), 'variant')}, no decomposition: {why_not(word)}\n"
        )
        return

    groups: dict[tuple, list[tuple[Variant, Decomposition]]] = {}
    for variant, decomposition in found:
        groups.setdefault(decomposition.places(), []).append((variant, decomposition))
    text.write(
        f"  {word.written}{mark}  {count(len(word.variants), 'variant')}, {count(len(found), 'decomposition')}, fewest {min(by_size)} pieces (by pieces {shape})\n"
    )
    for members in list(groups.values())[:SHOWN]:
        variant, decomposition = members[0]
        costs = f"{decomposition.size}p {decomposition.cuts}c {decomposition.a_cuts}a {decomposition.wholes}w"
        shown = f"[{variant.text}] " if len(word.variants) > 1 else ""
        readings = f"   x{len(members)} readings" if len(members) > 1 else ""
        text.write(f"    {costs}  {shown}{shown_pieces(decomposition)}{readings}\n")
    if len(groups) > SHOWN:
        rest = sum(len(members) for members in list(groups.values())[SHOWN:])
        text.write(f"    ... {rest} more decompositions in {len(groups) - SHOWN} more lines: {page}_envelope.tsv\n")


def count(number: int, noun: str) -> str:
    return f"{number} {noun}" + ("" if number == 1 else "s")


def shown_pieces(decomposition: Decomposition) -> str:
    parts = []
    for piece, word_cut in zip(decomposition.pieces, word_cut_marks(decomposition), strict=True):
        if len(piece.letters) == 1:
            parts.append(piece.text + word_cut)
            continue
        parts.append(f"{piece.text}{word_cut}({'; '.join(location.shown() for location in piece.locations)})")
    return " + ".join(parts)


def word_cut_marks(decomposition: Decomposition) -> list[str]:
    """~ after a piece that ends inside an a-family sign of the word."""
    return ["~" if piece.end in decomposition.word_a_cuts else "" for piece in decomposition.pieces]


def why_not(word: Envelope) -> str:
    """Why a word has no decomposition: the letters of its variants the wheel has not, or the place where it breaks."""
    pieces = envelope.index()
    missing = sorted(
        {envelope.render(letter) for variant in word.variants for letter in variant.letters if (letter,) not in pieces}
    )
    if missing:
        return f"letters not on the wheel: {' '.join(missing)}"
    return "every letter stands on the wheel but no run of pieces spells it"


def print_page(summary: dict) -> None:
    print(
        f"  {summary['lines']} lines, {summary['words']} words, {summary['variants']} variants, {summary['decompositions']:,} decompositions, {summary['decomposable']} words decomposed"
    )
    print(f"  fewest pieces per word: {summary['fewest_pieces']}")
    print(f"  words with q: {summary['q_words']}")
    for word in summary["undecomposable"]:
        print(f"  no decomposition: {word['locus']} #{word['word']} {word['written']}: {word['why']}")
    for word in summary["variants_without"]:
        print(
            f"  {word['variants']} of {word['of']} variants without a decomposition: {word['locus']} #{word['word']} {word['written']}: {word['why']}"
        )
    print(
        "  most decompositions: "
        + ", ".join(
            f"{word['written']} ({word['locus']}) {word['decompositions']:,} over {word['variants']} variants"
            for word in summary["largest"][:5]
        )
    )


def wheel_summary() -> dict:
    pieces = envelope.index()
    signs: dict[str, set[tuple[int, int, str]]] = {}
    for ring in envelope.RINGS:
        for item in wheel.glyphs(ring):
            for unit in item.units:
                for reading in unit.readings:
                    for sign in reading:
                        if A_FAMILY.fullmatch(sign):
                            signs.setdefault(sign, set()).add((ring, item.place, item.text))
    return {
        "rings": list(envelope.RINGS),
        "pieces": len(pieces),
        "places": sum(map(len, pieces.values())),
        "q": [location.shown() for location in pieces.locations(("q",))],
        "a_family_signs": [
            {"sign": sign, "items": [f"r{ring}:{place} {text}" for ring, place, text in sorted(items)]}
            for sign, items in sorted(signs.items())
        ],
    }


def total_of(summaries: list[dict]) -> dict:
    total = Counter()
    fewest = Counter()
    for summary in summaries:
        total.update({key: summary[key] for key in ("lines", "words", "variants", "decompositions", "decomposable")})
        fewest.update(summary["fewest_pieces"])
    return {
        **total,
        "fewest_pieces": dict(
            sorted(fewest.items(), key=lambda item: (item[0] == "None", int(item[0]) if item[0] != "None" else 0))
        ),
        "undecomposable": sum(len(summary["undecomposable"]) for summary in summaries),
    }


def a_family_summary() -> list[dict]:
    """The a-family words remotefox_analyza_obalka.md cites: counts in ZL, places on the wheel, cheapest decompositions."""
    paragraphs = Counter(word.written for word in sources.pages(reading="zl").words())
    every_locus = Counter(word.written for word in sources.pages(reading="zl", kind="PLCR").words())
    catalog = Counter(word.written for page in envelope.PAGES for word in envelope.catalog(page).words())
    out = []
    for form in A_FAMILY_FORMS:
        variant = envelope.decompose_spellings((form,))[0]
        found = variant.decompositions()
        whole = [location.shown() for location in envelope.index().locations(variant.letters) if location.whole]
        without_a_cut = [decomposition for decomposition in found if decomposition.a_cuts == 0]
        best = found[0] if found else None
        out.append(
            {
                "form": form,
                "zl_paragraphs": paragraphs[form],
                "zl_every_locus": every_locus[form],
                "catalog_pages": catalog[form],
                "whole_items": whole,
                "decompositions": len(found),
                "fewest_pieces": best.size if best else None,
                "cheapest": best.text if best else None,
                "cheapest_kinds": best.kinds if best else None,
                "cheapest_a_cuts": best.a_cuts if best else None,
                "fewest_pieces_without_a_cut": without_a_cut[0].size if without_a_cut else None,
            }
        )
    return out


def print_a_family(rows: list[dict]) -> None:
    print("a family (ZL paragraphs / every locus / the four pages; whole items; cheapest):")
    for row in rows:
        whole = ", ".join(row["whole_items"]) or "not a whole item"
        print(
            f"  {row['form']}: {row['zl_paragraphs']} / {row['zl_every_locus']} / {row['catalog_pages']}; {whole}; {row['cheapest']} ({row['cheapest_kinds']}, {row['cheapest_a_cuts']} a-cuts), without an a-cut {row['fewest_pieces_without_a_cut']} pieces"
        )


if __name__ == "__main__":
    main()
