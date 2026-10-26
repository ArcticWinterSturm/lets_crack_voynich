"""
The command line of box.sources: look at the data the scripts get, from anywhere (the paths do not depend on the
working directory). scripts/ must be on sys.path, as for any script of the project:

    PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources words f66r          (from the root of the repo)
    PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.sources words f66r       (from data/)

    words PAGE [--reading zl] [--alts] [--rs-hook] [--kind L]   the words of a page in the letters of the wheel
    pages [--hand 1] [--language B] [--reading zl]              every page: hand, language, source, words
    diff PAGE                                                   his reading against ZL
    wheel rings [--ring 2] [--reading transliteration]          the items of the wheel with their arcs
    wheel geometry | wheel centre
    wheel glyphs [--ring 1]                                     the measured arc of every glyph and unit
    wheel ruler 202.3 | wheel thread 202.3 [--discs 12|34] [--stacked] [--turn 1=5.3]
                                                                what a ruler (theta and theta + 180) or a thread
                                                                crosses on every ring (box.wheel)
    f66r blocks [--by height] | f66r column | f66r forms       the leaf f66r; forms: the three forms of his reading
    f66r copy                                                  renew the copy of papir_prepis.txt in the code bundle
    corpora list | corpora words LANGUAGE [--limit 50] [--tokenizer model]
    where                                                       every raw source: file, sha256, the door to it

The first line of every printout is the banner: the sources with their sha256 and the alphabet.
"""

from __future__ import annotations

import sys
import argparse
import itertools

from box import sources
from box.sources import CANON
from box.sources import paths
from box.sources import RS_HOOK
from box.sources.provenance import file_source

SHOWN_READINGS = 9


def main() -> None:
    args = parse_args()
    args.run(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="python -m box.sources", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(required=True)

    words = commands.add_parser("words", help="the words of a page")
    words.add_argument("page")
    words.add_argument("--reading", choices=("remotefox", "zl"), default="remotefox")
    words.add_argument("--kind", default="P", help="P text of paragraphs, L labels, C R circles and radii")
    words.add_argument("--alts", action="store_true", help="every reading of a word, not only the canonical")
    words.add_argument("--rs-hook", action="store_true", help="a bare r or s read as either (canon point 6)")
    words.set_defaults(run=show_words)

    pages = commands.add_parser("pages", help="every page with its hand, language and source")
    pages.add_argument("--hand")
    pages.add_argument("--language")
    pages.add_argument("--reading", choices=("remotefox", "zl"), default="remotefox")
    pages.set_defaults(run=show_pages)

    diff = commands.add_parser("diff", help="his reading of a page against ZL")
    diff.add_argument("page")
    diff.set_defaults(run=show_diff)

    wheel = commands.add_parser("wheel", help="the wheel of f57v")
    wheel.add_argument("what", choices=("rings", "geometry", "centre", "glyphs", "ruler", "thread"))
    wheel.add_argument("theta", type=float, nargs="?", help="ruler and thread: the angle, degrees clockwise from the top")
    wheel.add_argument("--ring", type=int)
    wheel.add_argument("--reading", choices=("remotefox", "transliteration"), default="remotefox")
    wheel.add_argument("--discs", default="12|34", help="ruler and thread: the layout of the discs (box.wheel.LAYOUTS)")
    wheel.add_argument("--stacked", action="store_true", help="ruler and thread: turning a disc turns the discs inside it")
    wheel.add_argument("--turn", action="append", default=[], metavar="D=DEG", help="ruler and thread: the own turn of disc D")
    wheel.set_defaults(run=show_wheel)

    leaf = commands.add_parser("f66r", help="the leaf f66r")
    leaf.add_argument("what", choices=("blocks", "column", "forms", "copy"))
    leaf.add_argument("--by", choices=("paper", "height"), default="paper")
    leaf.set_defaults(run=show_f66r)

    corpora = commands.add_parser("corpora", help="the period corpora")
    corpora.add_argument("what", choices=("list", "words"))
    corpora.add_argument("language", nargs="?")
    corpora.add_argument("--limit", type=int, default=50)
    corpora.add_argument("--tokenizer", choices=("metrics", "model"), default="metrics")
    corpora.set_defaults(run=show_corpora)

    where = commands.add_parser("where", help="every raw source with its file and sha256")
    where.set_defaults(run=show_where)
    return parser.parse_args()


def show_words(args: argparse.Namespace) -> None:
    text = sources.page(args.page, args.reading, kind=args.kind, alphabet=RS_HOOK if args.rs_hook else CANON)
    print(sources.banner(text))
    print(text.describe())
    print("each word in the letters of the wheel, canonical reading" + (f"; [a|b] every reading (at most {SHOWN_READINGS} shown, then the count)" if args.alts else ""))
    for line in text.lines():
        print(f"{line[0].locus:<10}" + " ".join(shown(word, args.alts) for word in line))


def shown(word: sources.Word, alts: bool) -> str:
    readings = ["".join(reading) for reading in word.readings()]
    mark = "?" if word.uncertain else ""
    if not alts or len(readings) == 1:
        return readings[0] + mark
    more = f"|+{len(readings) - SHOWN_READINGS}" if len(readings) > SHOWN_READINGS else ""
    return "[" + "|".join(readings[:SHOWN_READINGS]) + more + "]" + mark


def show_pages(args: argparse.Namespace) -> None:
    text = sources.pages(args.reading, hands=args.hand, language=args.language)
    print(sources.banner(text))
    print(text.describe())
    print(f"{'page':<8}{'hand':<6}{'lang':<6}{'lines':>6}{'words':>7}  source")
    for page in text:
        print(f"{page.name:<8}{page.hand:<6}{page.language:<6}{len(page.lines()):>6}{len(page.words()):>7}  {page.source.reading}{'; ' + page.source.note if page.source.note else ''}")


def show_diff(args: argparse.Namespace) -> None:
    print(sources.banner(sources.page(args.page)))
    changes = sources.diff(args.page)
    print(f"{args.page}: {len(changes)} changes of his reading against ZL (text of paragraphs, main spellings)")
    for change in changes:
        print(f"{change.locus:<10}{change.change:<34}{change.zl} -> {change.his}")


def show_wheel(args: argparse.Namespace) -> None:
    if args.what == "geometry":
        geometry = sources.wheel.geometry(args.reading)
        print(sources.banner(geometry))
        print(f"click {geometry.click:.4f} degrees, row of {geometry.row_places} places, quarters start at " + ", ".join(f"{angle:.2f}" for angle in geometry.quarters) + "; items per ring " + ", ".join(f"{ring}: {n}" for ring, n in geometry.items.items()))
        return

    if args.what in ("ruler", "thread"):
        show_line(args)
        return

    if args.what == "glyphs":
        show_glyphs(args)
        return

    if args.what == "centre":
        found = sources.wheel.centre()
        print(sources.banner(found))
        print(" ".join(item.text for item in found))
        return

    rings = sources.wheel.rings(args.reading)
    chosen = [args.ring] if args.ring else list(rings)
    print(sources.banner([item for ring in chosen for item in rings[ring]]))
    for ring in chosen:
        print(f"ring {ring}: {len(rings[ring])} items")
        for item in rings[ring]:
            flags = "".join(flag for flag, on in (("doubted ", item.doubted), ("red ", item.red)) if on)
            print(f"  {item.place:>3}  {item.text:<12}{item.start:>8.2f}{item.end:>8.2f}  {item.kind:<5} {flags}")


def show_line(args: argparse.Namespace) -> None:
    from box import wheel

    if args.theta is None:
        raise ValueError(f"wheel {args.what} needs an angle: wheel {args.what} 202.3")
    state = wheel.Wheel(args.discs, args.stacked)
    for turn in args.turn:
        disc, degrees = turn.split("=")
        state = state.rotate(int(disc), float(degrees))
    print(sources.banner([item for found in sources.wheel.glyph_rings().values() for item in found]))
    print(state.describe())
    print((state.ruler if args.what == "ruler" else state.thread)(args.theta).describe())


def show_glyphs(args: argparse.Namespace) -> None:
    rings = sources.wheel.glyph_rings()
    chosen = [args.ring] if args.ring is not None else list(rings)
    print(sources.banner([item for ring in chosen for item in rings[ring]]))
    for ring in chosen:
        print(f"ring {sources.wheel.RING_LABELS[ring]}: {len(rings[ring])} items")
        for item in rings[ring]:
            units = "  ".join(f"{unit.eva} {unit.start:.2f}" for unit in item.units)
            print(f"  {item.place:>3}  {item.text:<12}{item.start:>8.2f}{item.end:>8.2f}  {item.layout:<6}{units}")


def show_f66r(args: argparse.Namespace) -> None:
    if args.what == "copy":
        copy = sources.f66r.write_paper_copy()
        print(f"wrote {paths.relative(copy)}: {sources.f66r.paper_text()[1].describe()}")
        return

    if args.what == "forms":
        found = sources.f66r.forms()
        print(sources.banner(file_source(paths.READINGS / "f66r.txt", "remotefox"), file_source(paths.PAPER, "remotefox-paper"), file_source(paths.PAPER_PAGE, "remotefox-paper")))
        print(f"the three forms of his f66r, word by word: {len(found)} differences")
        for difference in found:
            print(f"{difference.forms:<12}{difference.where:<12}{difference.what:<12}{difference.first!r} | {difference.second!r}")
        return

    if args.what == "column":
        found = sources.f66r.column()
        print(sources.banner(found))
        for sign in found:
            print(f"{sign.kind:<5}{sign.order:>3}  {sign.word.locus:<9}{sign.word.written:<8}table {sign.table:<8}height {sign.middle:>5} ({sign.top}-{sign.bottom})  nearest line {sign.line}")
        return

    found = sources.f66r.blocks(args.by)
    print(sources.banner(found))
    print(f"blocks by {args.by}: word of the column, the signs beside it, the lines beside it")
    for block in found:
        print(f"{block.word.word.written:<8}{' '.join(sign.word.written for sign in block.signs):<14}{' '.join(block.lines)}")


def show_corpora(args: argparse.Namespace) -> None:
    if args.what == "list":
        print("language  texts")
        for language in sources.corpora.languages():
            print(f"{language:<10}{len(sources.corpora.texts(language))}")
        return

    if not args.language:
        raise ValueError("corpora words needs a language (corpora list)")
    found = sources.corpora.texts(args.language)
    print(sources.banner([text.source for text in found]))
    flat = itertools.chain.from_iterable(sources.corpora.words(args.language, tokenizer=args.tokenizer))
    print(" ".join(itertools.islice(flat, args.limit)))


def show_where(args: argparse.Namespace) -> None:
    rows = [
        (paths.ZL, "zl", "box.sources.pages(reading='zl') through corpus/tokens.tsv"),
        (paths.TOKENS, "zl", "box.sources.pages, page, lines, words"),
        (paths.READINGS_BUNDLE, "remotefox", "the same readings for the pool (page_readings bundle)"),
        (paths.PAPER, "remotefox-paper", "box.sources.f66r.lines(reading='paper'), blocks()"),
        (paths.PAPER_COPY, "remotefox-paper", "box.sources.f66r where papir_prepis.txt is not (the pool); exact copy, same sha256 inside"),
        (paths.PAPER_PAGE, "remotefox-paper", "box.sources.f66r.forms() (a copy of the paper file)"),
        (paths.RINGS, "remotefox", "box.sources.wheel.rings, row, geometry, device"),
        (paths.F66R_COLUMNS, "scan", "box.sources.f66r.column, blocks"),
        (paths.GLYPH_ANGLES, "remotefox", "box.sources.wheel.glyphs, glyph_rings; box.wheel"),
        (paths.F57V_SCAN, "scan", "scripts/f57v_glyph_angles.py (measures glyph angles on it)"),
    ]
    rows += [(path, "remotefox", "box.sources.pages (default reading)") for path in sorted(paths.READINGS.glob("*.txt"))]
    print(f"{'source':<44}{'sha256':<14}{'reading':<17}door")
    for path, reading, door in rows:
        print(f"{paths.relative(path):<44}{file_source(path, reading).sha256[:12]:<14}{reading:<17}{door}")
    print(f"{paths.relative(paths.PERIOD) + '/*.txt':<44}{len(list(paths.PERIOD.glob('*.txt'))):<14}{'period':<17}box.sources.corpora.languages, texts, words")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
