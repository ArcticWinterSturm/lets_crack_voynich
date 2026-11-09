"""
The envelope catalogue (RemoteFox, 1 Nov 2026: "převést těch pár přepsaných stránek voynichštiny kde máme delší text
na všechny-varianty-katalog ... vypíšeme každý řádek textu pod sebou v různých variantách"): every word of the pages
he has read decomposed into pieces that physically stand on rings 1 to 4 of f57v, every decomposition of every
variant, with where every piece stands. A data product for finding the rules a word decomposes by
(remotefox/remotefox_analyza_obalka.md), not a measure.

Question  How does every token of f49v, f58r, f85r1 and the text of f66r come apart into pieces of the wheel: which
          decompositions exist, how many pieces, cuts and a-family cuts each costs a human, where every piece stands
          (ring, the ring's own place, item, angle, quarter)? Which words do not come apart at all? How much of it
          stands on ring 2 being an output ring, and how do the readings of a bench gallows compare?
Measure   None: counts of variants and decompositions, the distribution of the fewest pieces per word.
Null      None by design: a catalogue to read, no verdict.
Control   tests/box/wheel/test_envelope.py on real items of the wheel (ytaipom = yt of yty ring 1 place 21 + ...,
          daiin a whole item of ring 3 and d + aiin, ain not a whole item, f only in quarters 1-2 and p in 3-4,
          sh + sh + dar three whole items in the wheel mode, a word with cth not decomposed with cth off the wheel,
          cthor the whole item tchor read as a ligature and the opener on row place 16 in wheel_before_9nov, the
          bench mode reproducing the catalogue of 1 Nov exactly, every decomposition spells its variant, every word
          of the four pages decomposed or listed).
Merged    word and item through the same function (box.wheel.envelope.unit_options) in one of its modes: wheel (the
          default: sh, ch and a bench gallows signs as written, a bench gallows off the wheel), wheel_before_9nov
          (a bench gallows read as the canon, the opener or a ligature, flagged) and bench (the canon before 7 Nov:
          ch = e e, a bench = e + sign + e, sh = the bench with s, r, d or y). A run
          of i outside the a family is one i; the a family is one sign but a piece may end inside it (flagged).
          k/t, f/p and r/s are never merged. No grouping of rings into discs.
Text      f49v, f58r, f85r1: his reading, the text of paragraphs (box.sources.page); f66r: the 32 lines of text from
          his reading on paper of 11 Oct (box.sources.f66r.lines("paper")), without the columns.

Output    in data/results/2026-11-01_envelope_catalog/ the wheel mode, in its bench/ and wheel_before_9nov/ the other
          modes (the readings of benches compared in wheel_before_9nov, where a bench has readings):
          <page>_envelope.tsv   one row per decomposition (the source of truth; joins to the locations by piece)
          <page>_envelope.txt   readable: the lines of the page, under every word its cheapest decompositions,
                                pieces of two letters and more with their places inline, single letters in a legend
          envelope_locations.tsv   every piece of the wheel and every place it stands at
          envelope_summary.json    the numbers remotefox_analyza_obalka.md shows (directive {obalka}); the wheel
                                   mode's also compares the modes, ring 2 left out and the readings of benches
          envelope_catalog_run.txt this printout (the main folder only)

Run from data/:
mkdir -p results/2026-11-01_envelope_catalog && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_catalog.py > results/2026-11-01_envelope_catalog/envelope_catalog_run.txt
"""

from __future__ import annotations

import csv
import json
import statistics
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
BENCH_FOLDER = "bench"
FOLDERS = {"bench": BENCH_FOLDER, envelope.SPLIT_MODE: envelope.SPLIT_MODE}
SHOWN = 12
LARGEST = 10
INPUT_RINGS = tuple(ring for ring in envelope.RINGS if ring != wheel.ROW_RING)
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
    "readings",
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
    "opener",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=OUT, help="the folder of the catalogue")
    parser.add_argument("--pages", nargs="*", default=list(envelope.PAGES), help="pages of the catalogue")
    args = parser.parse_args()

    print(sources.banner(wheel.glyphs(1)))
    totals = {}
    summaries = {}
    for mode in (envelope.MODE, *(mode for mode in envelope.MODES if mode != envelope.MODE)):
        out = args.out if mode == envelope.MODE else args.out / FOLDERS[mode]
        print(f"\nMODE {mode} -> {out}")
        summaries[mode] = write_mode(mode, args.pages, out)
        totals[mode] = summaries[mode]["total"]

    summary = summaries[envelope.MODE]
    summary["modes"] = [{"mode": mode, "default": mode == envelope.MODE, **total} for mode, total in totals.items()]
    summary["ring2_excluded"] = ring2_summary(args.pages)
    summary["benches"] = bench_summary(args.pages)
    write_summary(args.out, summary)
    print_comparison(summary)
    print("files:")
    for folder in (args.out, *(args.out / folder for folder in FOLDERS.values())):
        for path in sorted(folder.glob("*_envelope.*")) + [
            folder / "envelope_locations.tsv",
            folder / "envelope_summary.json",
        ]:
            print(f"  {path.relative_to(args.out)}: {path.stat().st_size:,} bytes")


def write_mode(mode: str, pages: list[str], out: Path) -> dict:
    """The catalogue of one mode in `out`; returns its summary (written as envelope_summary.json there too)."""
    out.mkdir(parents=True, exist_ok=True)
    pieces = envelope.index(mode)
    print(
        f"wheel: rings {', '.join(map(str, envelope.RINGS))}, {len(pieces)} pieces at {sum(map(len, pieces.values()))} places"
    )
    write_locations(out / "envelope_locations.tsv", mode)

    found = []
    for page in pages:
        catalog = envelope.catalog(page, mode)
        print(f"{page}: {catalog.source.describe()}")
        summary = write_page(catalog, out)
        found.append(summary)
        print_page(summary)

    summary = {
        "mode": mode,
        "wheel": wheel_summary(mode),
        "pages": found,
        "total": total_of(found),
        "a_family": a_family_summary(mode),
    }
    write_summary(out, summary)
    print_a_family(summary["a_family"])
    return summary


def write_summary(out: Path, summary: dict) -> None:
    (out / "envelope_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )


def write_locations(path: Path, mode: str) -> None:
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(LOCATION_COLUMNS)
        for piece, found in sorted(envelope.index(mode).items()):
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
        location.opener,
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
                            "why": why_not(word, catalog.mode),
                        }
                    )
                stuck = sum(stuck_variant(variant, catalog.mode) for variant in word.variants)
                if stuck and least is not None:
                    variants_without.append(
                        {
                            "locus": word.locus,
                            "word": word.index,
                            "written": word.written,
                            "variants": stuck,
                            "of": len(word.variants),
                            "why": why_not(word, catalog.mode),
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
        "fewest_pieces": sized(fewest),
        "q_words": {"words": sum(q_fewest.values()), "fewest_pieces": sized(q_fewest)},
        "undecomposable": undecomposable,
        "variants_without": variants_without,
        "largest": [
            {"locus": locus, "word": number, "written": written, "variants": variants, "decompositions": size}
            for size, locus, number, written, variants in largest[:LARGEST]
        ],
    }


def sized(counts: Counter) -> dict[str, int]:
    """Fewest pieces to the number of words, None (no decomposition) last, the keys as strings."""
    return {
        str(size): number for size, number in sorted(counts.items(), key=lambda item: (item[0] is None, item[0] or 0))
    }


def stuck_variant(variant: Variant, mode: str) -> bool:
    """
    A variant without a decomposition that the catalogue lists: any in the bench mode; in the wheel mode only one
    that holds a letter the wheel has not (a ligature with no item of the wheel behind it is a reading, not a gap).
    """
    if variant.fewest() is not None:
        return False
    if mode == "bench":
        return True
    pieces = envelope.index(mode)
    return any((letter,) not in pieces for letter in variant.letters)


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
    if catalog.mode == "wheel":
        text.write(
            "# A bench gallows (ckh cth cph cfh) in three readings, named in {..} at the end of a line: canon (e X e in the\n"
        )
        text.write(
            "# order tee / ete / eet), opener (c = the sign of row place 16, ring 4 place 8 a variant, + X), ligature (X with\n"
        )
        text.write("# ch or e e next to it inside one piece, X-first or X-last).\n")
    text.write(
        "\nLegend: every place of every single letter (whole item = rN:P@angle, else the item with the letter in brackets)\n"
    )
    pieces = envelope.index(catalog.mode)
    used = {letter for word in catalog.words() for variant in word.variants for letter in variant.letters}
    for letter, found in pieces.singles().items():
        if letter in used:
            text.write(f"  {envelope.render(letter)}: {'  '.join(legend_place(location) for location in found)}\n")
    missing = sorted(used - set(pieces.singles()))
    if missing:
        text.write(f"  not on the wheel: {' '.join(missing)}\n")


def legend_place(location: Location) -> str:
    if location.whole:
        return f"r{location.ring}:{location.place}@{location.angle_start:.0f}{location.mark()}"
    return location.shown()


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
                variant.reading,
            )
        )
    for variant in word.variants:
        if variant.fewest() is None:
            writer.writerow(
                (*head, variant.number, variant.spelling, variant.text, "", "", "", "", "", "", "", "", variant.reading)
            )


def write_word(text, page: str, word: Envelope, found: list[tuple[Variant, Decomposition]]) -> None:
    by_size = Counter(decomposition.size for _, decomposition in found)
    shape = " ".join(f"{size}:{number}" for size, number in sorted(by_size.items()))
    mark = "?" if word.uncertain else ""
    if not found:
        text.write(
            f"  {word.written}{mark}  {count(len(word.variants), 'variant')}, no decomposition: {why_not(word, word.variants[0].mode)}\n"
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
        benches = list(dict.fromkeys(member.reading for member, _ in members if member.reading))
        named = f"   {{{' | '.join(benches)}}}" if benches else ""
        text.write(f"    {costs}  {shown}{shown_pieces(decomposition)}{readings}{named}\n")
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


def why_not(word: Envelope, mode: str) -> str:
    """Why a word has no decomposition: the letters of its variants the wheel has not, or the place where it breaks."""
    pieces = envelope.index(mode)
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


def wheel_summary(mode: str) -> dict:
    pieces = envelope.index(mode)
    signs: dict[str, set[tuple[int, int, str]]] = {}
    for ring in envelope.RINGS:
        for item in wheel.glyphs(ring):
            for unit in item.units:
                for reading in unit.readings:
                    for sign in reading:
                        if A_FAMILY.fullmatch(sign):
                            signs.setdefault(sign, set()).add((ring, item.place, item.text))
    out = {
        "rings": list(envelope.RINGS),
        "pieces": len(pieces),
        "places": sum(map(len, pieces.values())),
        "q": [location.shown() for location in pieces.locations(("q",))],
        "a_family_signs": [
            {"sign": sign, "items": [f"r{ring}:{place} {text}" for ring, place, text in sorted(items)]}
            for sign, items in sorted(signs.items())
        ],
    }
    if mode == envelope.SPLIT_MODE:
        out["openers"] = [location.shown() for location in pieces.locations((envelope.OPENER,))]
    return out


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


def ring2_summary(pages: list[str]) -> dict:
    """
    The wheel mode with ring 2 (the row) an input only: its pieces left out, ring 4 place 8 the opener. Per page:
    words decomposed, decompositions, the fewest pieces, and the cheapest decomposition of every word (pieces, then
    cuts, a-family cuts, whole items) with and without ring 2: its mean cuts and whole items, the words it costs more.
    """
    rows = []
    for page in pages:
        with_row = envelope.catalog(page)
        without = envelope.catalog(page, envelope.MODE, INPUT_RINGS)
        before = [cheapest(word) for word in with_row.words()]
        after = [cheapest(word) for word in without.words()]
        dearer = [
            {
                "locus": word.locus,
                "word": word.index,
                "written": word.written,
                "with": shown_cost(old),
                "without": shown_cost(new),
            }
            for word, old, new in zip(without.words(), before, after, strict=True)
            if old != new
        ]
        rows.append(
            {
                "page": page,
                "words": len(before),
                "decomposable": {
                    "with": sum(cost is not None for cost in before),
                    "without": sum(cost is not None for cost in after),
                },
                "decompositions": {
                    "with": sum(word.count() for word in with_row.words()),
                    "without": sum(word.count() for word in without.words()),
                },
                "fewest_pieces": {
                    "with": sized(Counter(cost and cost[0] for cost in before)),
                    "without": sized(Counter(cost and cost[0] for cost in after)),
                },
                "mean_fewest": {"with": mean_of(part(before, 0)), "without": mean_of(part(after, 0))},
                "mean_cuts": {"with": mean_of(part(before, 1)), "without": mean_of(part(after, 1))},
                "mean_wholes": {"with": mean_of(part(before, 3)), "without": mean_of(part(after, 3))},
                "dearer": len(dearer),
                "dearest": dearer[:LARGEST],
            }
        )
    return {"rings": list(INPUT_RINGS), "pages": rows}


def cheapest(word: Envelope) -> tuple[int, int, int, int] | None:
    """The cost of the word's cheapest decomposition (pieces, cuts, a-family cuts, whole items), None without one."""
    found = word.decompositions()
    if not found:
        return None
    size, cuts, a_cuts, wholes = found[0][1].cost
    return (size, cuts, a_cuts, -wholes)


def part(costs: list[tuple[int, int, int, int] | None], at: int) -> list[int | None]:
    return [cost[at] if cost is not None else None for cost in costs]


def shown_cost(cost: tuple[int, int, int, int] | None) -> str:
    return "none" if cost is None else f"{cost[0]}p {cost[1]}c {cost[2]}a {cost[3]}w"


def mean_of(values: list[int | None]) -> float | None:
    found = [value for value in values if value is not None]
    return round(statistics.fmean(found), 3) if found else None


def bench_summary(pages: list[str]) -> dict:
    """
    Words with a bench gallows in wheel_before_9nov (the wheel mode has no reading of a bench): per reading (canon, opener, ligature X-first, X-last) how many
    decompose with every bench of the word in that reading and with how few pieces, which reading reaches the
    word's fewest pieces; with ring 2 an output and an input only.
    """
    out = {}
    for label, rings in (("with ring 2", envelope.RINGS), ("ring 2 input only", INPUT_RINGS)):
        words = [
            word
            for page in pages
            for word in envelope.catalog(page, envelope.SPLIT_MODE, rings).words()
            if any(variant.readings for variant in word.variants)
        ]
        rows = []
        for reading in envelope.READINGS:
            costs = [reading_cost(word, reading) for word in words]
            fewest = part(costs, 0)
            cheapest_found = sum(
                least is not None and least == word.fewest() for word, least in zip(words, fewest, strict=True)
            )
            rows.append(
                {
                    "reading": reading,
                    "decomposable": sum(least is not None for least in fewest),
                    "fewest_pieces": sized(Counter(fewest)),
                    "mean_fewest": mean_of(fewest),
                    "mean_cuts": mean_of(part(costs, 1)),
                    "cheapest": cheapest_found,
                }
            )
        out[label] = {"rings": list(rings), "words": len(words), "readings": rows}
    return out


def reading_cost(word: Envelope, reading: str) -> tuple[int, int, int, int] | None:
    """The cheapest decomposition of the word with every bench read as `reading` (the canon in any order)."""
    found = [
        decompositions[0].cost
        for variant in word.variants
        if variant.readings and all(envelope.reading_class(found) == reading for found in variant.readings)
        if (decompositions := variant.decompositions())
    ]
    if not found:
        return None
    size, cuts, a_cuts, wholes = min(found)
    return (size, cuts, a_cuts, -wholes)


def a_family_summary(mode: str) -> list[dict]:
    """The a-family words remotefox_analyza_obalka.md cites: counts in ZL, places on the wheel, cheapest decompositions."""
    paragraphs = Counter(word.written for word in sources.pages(reading="zl").words())
    every_locus = Counter(word.written for word in sources.pages(reading="zl", kind="PLCR").words())
    catalog = Counter(word.written for page in envelope.PAGES for word in envelope.catalog(page, mode).words())
    out = []
    for form in A_FAMILY_FORMS:
        variant = envelope.decompose_spellings((form,), mode)[0]
        found = variant.decompositions()
        whole = [location.shown() for location in envelope.index(mode).locations(variant.letters) if location.whole]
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


def print_comparison(summary: dict) -> None:
    print("\nMODES (the four pages):")
    for row in summary["modes"]:
        print(
            f"  {row['mode']}{' (default)' if row['default'] else ''}: {row['words']} words, {row['variants']} variants, {row['decompositions']:,} decompositions, {row['decomposable']} decomposed, fewest pieces {row['fewest_pieces']}"
        )
    print(f"\nRING 2 AN INPUT ONLY (wheel mode, output rings {summary['ring2_excluded']['rings']}):")
    for row in summary["ring2_excluded"]["pages"]:
        print(
            f"  {row['page']}: decomposed {row['decomposable']['with']} -> {row['decomposable']['without']} of {row['words']}, decompositions {row['decompositions']['with']:,} -> {row['decompositions']['without']:,}, cheapest: mean pieces {row['mean_fewest']['with']} -> {row['mean_fewest']['without']}, cuts {row['mean_cuts']['with']} -> {row['mean_cuts']['without']}, whole items {row['mean_wholes']['with']} -> {row['mean_wholes']['without']}; {row['dearer']} words dearer"
        )
        for word in row["dearest"][:5]:
            print(f"    {word['locus']} #{word['word']} {word['written']}: {word['with']} -> {word['without']}")
    print("\nBENCH GALLOWS (wheel mode, words with ckh cth cph cfh):")
    for label, found in summary["benches"].items():
        print(f"  {label} (output rings {found['rings']}), {found['words']} words:")
        for row in found["readings"]:
            print(
                f"    {row['reading']:18} decomposed {row['decomposable']:3}, reaches the word's fewest {row['cheapest']:3}, mean fewest {row['mean_fewest']}, mean cuts {row['mean_cuts']}, fewest pieces {row['fewest_pieces']}"
            )


if __name__ == "__main__":
    main()
