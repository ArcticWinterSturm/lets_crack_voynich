"""
The labels as the second witness of wave 1 (RemoteFox 26 Oct 2026: "my theory is that the first letter of a label
dictates the setting of the wheel ... it stands alone, so you set it by its first letter as if it were a line of
its own; this can make the deciphering simpler"): the machines of geo_readback read the labels of a hand back
into Latin with the key read off every label's own first glyph by the same rule sign -> setting as on f66r.

Labels    box.sources.pages(kind="L"), his reading where he read the page; f49v and f66r left out (their column
          signs are labels of kind L in ZL), labels under MIN_GLYPHS glyphs left out (single signs); hands with
          at least MIN_LABELS labels, each hand one Page of geo_readback: a label is a line of one word, its
          first glyph the sign of its row (ch, sh and q count as one glyph; p as f, as geo_readback compares
          signs), the body the rest of the label (--body whole: the whole label, the first glyph both the sign
          and the first unit, the "copied from the start line" reading). A sign the rule does not know (a-family,
          q, ch, sh ...) leaves the state as it is, as on f66r.
Machines  geo_readback.MACHINES unchanged (10 368: unit, shape, piece, step, setting, rule, lone o, discs,
          direction). A label's block is its row twice ([k, k]: geo_readback's block needs two rows), so the
          setting "line" = the first glyph sets the beak, "block" = it sets the beak and the origin of the
          alphabet too (the one sign read twice).
Measure   geo_readback.measure: G = the best machine's z against the dealt wheels, excess = the smallest margin
          of G over the null G of every family.
Nulls     signs = the first glyphs dealt among the labels (the set of settings kept, the tie label <-> setting
          broken); wheel = the items of rings 1, 3, 4 dealt among the slots of their ring. Each draw the whole
          search. "lines" of geo_readback is the same as "signs" here and is not run.
Control   plant = geo_readback.make_text("plant"): Latin in the labels' shape (one cipher word per label, cut at
          the label's length, under its own drawn signs), the letter unit, half after, no step, rule place, F 0.1,
          4 % slips: its machine must be first against the dealt wheels and read back; timm = self-citation on
          the labels' slots: must stay inside the nulls. Rule registered first through box.control.
Prediction (written before any run) the plant's machine first and above its dealt wheels (as on f66r); timm
          inside; the labels of every hand inside the nulls unless the sign rule is the right one, in which case
          hand 1 (his hand, 270 labels) shows it first; the share of labels whose first glyph is a row sign
          (o k t ...) is over 0.8 (D9: lone words begin ok 92 %), so the signs null will barely move for them:
          the wheel null decides.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/label_readback/label_readback.py check --hands 2 --size 60 --nulls 1 --texts manuscript   (a local probe)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/label_readback/label_readback.py jobs                                                  (label_readback_jobs.txt, not queued)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/label_readback/label_readback.py run --hands 1 --texts plant --searches real wheel:1 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/label_readback/label_readback.py merge lamac_results/label_readback_*.json > label_readback_run.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import numpy as np
from box.report import legacy
from box.score import search_result
from box.wheel import readback
from pathlib import Path
from collections import Counter

from box import control
from box import sources
from box.sources import wheel as wheel_data
from box.sources.manuscript import Word

HANDS = ("1", "2", "4")
MAP = "fRos"
FROS_READINGS = {
    "fRos.3": (("ofain",), ("ain",)),
    "fRos.5": (("ydekam",),),
    "fRos.6": (("darshedy", "darchedy"),),
    "fRos.7": (("otochedy",), ("sy",)),
    "fRos.8": (("doy", "day", "soeedoy"), ("olal",)),
    "fRos.9": (("dchor",), ("orasy", "orary")),
    "fRos.10": (("sairodam",),),
    "fRos.13": (("ytedar",),),
    "fRos.14": (("ddssshx",),),
    "fRos.15": (("daldas",),),
    "fRos.112": (("opashefchdy",),),
    "fRos.113": (("sar",), ("odaiin",), ("or",)),
    "fRos.114": (("o",), ("d",), ("ar",), ("aiind", "aiird", "aiisd")),
    "fRos.115": (("oteoly",),),
}
MIN_GLYPHS = 3
MIN_LABELS = 100
LEFT_OUT = frozenset({"f49v", "f66r"})
BODIES = ("rest", "whole")
TEXTS = ("plant", "timm", "manuscript")
NULL_PLAN = {"manuscript": (("signs", 20), ("wheel", 20)), "plant": (("wheel", 10),), "timm": (("wheel", 10),)}
RULE = control.Rule(
    holds="excess > 0",
    checks=(
        control.Check("plant above the dealt wheels", "plant", "excess > 0", "every"),
        control.Check("plant's machine first", "plant", "true rank <= 1", "every"),
        control.Check("plant reads back above chance", "plant", "read back >= 0.15", "every"),
        control.Check("timm not found", "timm", "excess <= 0", "every"),
    ),
    power=None,
    show=("G", "excess", "rank", "true rank", "read back", "read", "best"),
    prediction=__doc__.split("Prediction (written before any run) ")[1].split("\n\nRun from")[0],
    changes="none",
)


def main() -> None:
    args = parse_args()
    if args.mode == "check":
        check(args)
    elif args.mode == "run":
        run(args)
    elif args.mode == "jobs":
        jobs(args)
    elif args.mode == "merge":
        merge(args)


def check(args: argparse.Namespace) -> None:
    """Every text of every hand against its null families in one process (a local probe with --size and --nulls)."""
    pages = label_pages(args.body, args.hands, args.size)
    run_box = control.Control("label_readback", RULE, readback.measure, seed=readback.SEED, script=__file__)
    print(run_box.header(sources.banner(*(p.provenance for p in pages.values()))))
    print(describe(pages, args))
    world = readback.World.build()
    plans = {name: [(family, args.nulls or draws) for family, draws in NULL_PLAN[name]] for name in args.texts}
    progress = legacy.Progress(args.job, len(pages) * sum(1 + sum(draws for _, draws in plan) for plan in plans.values()) * len(readback.BATCHES))
    reader = readback.Reader(world, args.tol, progress)
    for hand, page in pages.items():
        for name in args.texts:
            text, truth = readback.make_text(name, page, world)
            found = {"real": reader.search(text, world.real, f"{hand} {name}")}
            for family, draws in plans[name]:
                found[family] = [reader.search(*readback.null_draw(family, text, world.real, k), f"{hand} {name} {family} {k}") for k in range(1, draws + 1)]
            data = (found, text, truth, reader)
            row = run_box.manuscript(hand, data) if name == "manuscript" else run_box.candidate(name, hand, data)
            print(f"\n{hand} {name}" + (f" (true machine: {truth.machine.describe()})" if truth else "") + ": " + ", ".join(f"{k} {search_result.fmt(v) if isinstance(v, float) else v}" for k, v in row.values.items()))
            print(readback.top_table(found, text, truth, reader), flush=True)
            if name == "manuscript":
                print(readback.reading_report(found, text, reader, hand), flush=True)
    progress.finish()
    print(run_box.report())


def run(args: argparse.Namespace) -> None:
    """A pool piece: some searches of one text of one hand, scores and read shares into the checkpoint."""
    hand = args.hands[0]
    page = label_pages(args.body, (hand,), args.size)[hand]
    run_box = control.Control("label_readback", RULE, readback.measure, seed=readback.SEED, script=__file__)
    print(run_box.header(sources.banner(page.provenance)))
    world = readback.World.build()
    text, _ = readback.make_text(args.texts[0], page, world)
    progress = legacy.Progress(args.job, len(args.searches) * len(readback.BATCHES))
    reader = readback.Reader(world, args.tol, progress)
    record = {"hand": hand, "text": args.texts[0], "body": args.body, "registration": run_box.sha, "searches": {}}
    for search in args.searches:
        family, _, draw = search.partition(":")
        unit, table = (text, world.real) if family == "real" else readback.null_draw(family, text, world.real, int(draw))
        result = reader.search(unit, table, f"{hand} {args.texts[0]} {search}")
        record["searches"][search] = {"scores": readback.encode(result.scores), "read": readback.encode(result.read), "seconds": round(result.seconds, 1), "languages": result.languages}
        print(f"{search}: best {result.scores.max():.1f} ({readback.MACHINES[int(result.scores.argmax())].describe()}), {result.seconds:.0f} s", flush=True)
    progress.finish()
    record["finished"] = True
    if args.checkpoint:
        search_result.save(Path(args.checkpoint), record, push=args.job is not None)


def jobs(args: argparse.Namespace) -> None:
    """The job file (not queued): plant and timm first (their rank must be in), then the labels of every hand."""
    out = []
    for hand in args.hands:
        for name in TEXTS:
            searches = ["real"] + [f"{family}:{k}" for family, draws in NULL_PLAN[name] for k in range(1, (args.nulls or draws) + 1)]
            for part, k in enumerate(range(0, len(searches), args.per_job)):
                chunk = searches[k : k + args.per_job]
                out.append(f"label_readback: run --hands {hand} --texts {name} --body {args.body} --searches {' '.join(chunk)} --job label_readback_{hand}_{name}_{part:02d}")
    Path(args.out).write_text("\n".join(out) + "\n")
    print(f"{len(out)} jobs -> {args.out}")


def merge(args: argparse.Namespace) -> None:
    """The verdict from the pieces' checkpoints, text by text and hand by hand."""
    pages = label_pages(args.body, args.hands, args.size)
    run_box = control.Control("label_readback", RULE, readback.measure, seed=readback.SEED, script=__file__)
    print(run_box.header(sources.banner(*(p.provenance for p in pages.values()))))
    world = readback.World.build()
    reader = readback.Reader(world, args.tol, legacy.Progress(None, 0))
    found: dict[tuple[str, str], dict] = {}
    for path in args.checkpoints:
        record = json.loads(Path(path).read_text())
        if record.get("registration") != run_box.sha:
            raise ValueError(f"{path}: another registration ({record.get('registration')}) than this header ({run_box.sha})")
        for search, got in record["searches"].items():
            family, _, _ = search.partition(":")
            result = search_result.SearchResult(search, readback.decode_array(got["scores"]), readback.decode_array(got["read"]), got["seconds"], got.get("languages", []))
            slot = found.setdefault((record["hand"], record["text"]), {})
            if family == "real":
                slot["real"] = result
            else:
                slot.setdefault(family, []).append(result)
    for (hand, name), got in sorted(found.items()):
        page = pages[hand]
        text, truth = readback.make_text(name, page, world)
        data = (got, text, truth, reader)
        row = run_box.manuscript(hand, data) if name == "manuscript" else run_box.candidate(name, hand, data)
        print(f"\n{hand} {name}: " + ", ".join(f"{k} {search_result.fmt(v) if isinstance(v, float) else v}" for k, v in row.values.items()))
        print(readback.top_table(got, text, truth, reader))
        if name == "manuscript":
            print(readback.reading_report(got, text, reader, hand))
    print(run_box.report())


def label_pages(body: str, hands: tuple[str, ...], size: int | None) -> dict[str, readback.Page]:
    """
    One Page per hand: every label a line of one word with its first glyph as the sign of its row.

    Raises:
        ValueError: A hand with fewer than MIN_LABELS labels, or an unknown body.
    """
    if body not in BODIES:
        raise ValueError(f"body {body!r}: one of {BODIES}")
    text = sources.pages("remotefox", kind="L", layers=("noise",))
    by_hand: dict[str, list[Word]] = {}
    for word in text.words():
        if word.page == MAP and MAP in hands:
            by_hand.setdefault(MAP, []).append(word)
        if word.page in LEFT_OUT or len(word.written) < MIN_GLYPHS or word.hand not in hands:
            continue
        by_hand.setdefault(word.hand, []).append(word)
    if MAP in by_hand:
        by_hand[MAP] = [w for w in map_labels(by_hand[MAP]) if len(w.written) >= MIN_GLYPHS]
    pages = {}
    for hand in hands:
        words = by_hand.get(hand, [])
        if len(words) < MIN_LABELS:
            raise ValueError(f"hand {hand}: {len(words)} labels, under {MIN_LABELS}")
        words = words[:size] if size else words
        lines, signs = [], []
        for word in words:
            sign = first_glyph(word.written)
            shown = word if body == "whole" else body_of(word, sign)
            lines.append([frozenset(shown.readings())])
            signs.append(readback.mark_key(sign))
        n = len(words)
        pages[hand] = readback.Page(lines, list(range(n)), signs, [[k, k] for k in range(n)], (words[0], wheel_data.glyphs(1)))
    return pages


def map_labels(zl: list[Word]) -> list[Word]:
    """
    The labels of the rosettes map: RemoteFox's readings from the scan (FROS_READINGS, the copy of
    data/fRos_remotefox_readings.tsv; a word's alternatives in his order, his first) in place of ZL's at their loci,
    ZL's elsewhere, in the loci order.
    """
    out: list[Word] = []
    done: set[str] = set()
    for word in zl:
        if word.locus not in FROS_READINGS:
            out.append(word)
            continue
        if word.locus in done:
            continue
        done.add(word.locus)
        for index, variants in enumerate(FROS_READINGS[word.locus]):
            out.append(Word(variants[0], variants, word.page, word.locus, word.kind, word.hand, word.language, index, False, word.source, word.alphabet))
    for locus, words in FROS_READINGS.items():
        if locus not in done:
            template = zl[0]
            out += [Word(v[0], v, template.page, locus, template.kind, template.hand, template.language, k, False, template.source, template.alphabet) for k, v in enumerate(words)]
    return out


def fros_readings_of(table: Path) -> dict[str, tuple[tuple[str, ...], ...]]:
    """FROS_READINGS as the table says it (tests keep the constant in step with the file)."""
    out: dict[str, tuple[tuple[str, ...], ...]] = {}
    for line in table.read_text().splitlines():
        if line.startswith("#") or line.startswith("locus\t") or not line.strip():
            continue
        locus, _, _, his, _, _ = line.split("\t")
        if not his:
            continue
        alternatives = [alt.replace("{", "").replace("}", "").split() for alt in his.split("|")]
        if len({len(a) for a in alternatives}) != 1:
            raise ValueError(f"{locus}: alternatives of different word counts: {his}")
        out[locus] = tuple(tuple(dict.fromkeys(words)) for words in zip(*alternatives))
    return out


def first_glyph(written: str) -> str:
    for glyph in ("ch", "sh", "@"):
        if written.startswith(glyph):
            return written[: written.index(";") + 1] if glyph == "@" else glyph
    return written[0]


def body_of(word: Word, sign: str) -> Word:
    """The label without its first glyph, as a word of the same place (the first glyph is the setting, not output)."""
    body = word.written[len(sign):]
    return Word(body, (body,), word.page, word.locus, word.kind, word.hand, word.language, word.index, word.uncertain, word.source, word.alphabet)


def describe(pages: dict[str, readback.Page], args: argparse.Namespace) -> str:
    out = [f"labels as lines of one word, body {args.body}, tol {args.tol}; hands: " + ", ".join(f"{h} {p.size} labels" for h, p in pages.items())]
    for hand, page in pages.items():
        signs = Counter(page.row_sign)
        known = sum(n for s, n in signs.items() if readback.WheelTable.real().place_of(s) is not None)
        out.append(f"  hand {hand}: first glyph a row sign in {known / page.size:.0%} ({', '.join(f'{s} {n}' for s, n in signs.most_common(8))})")
    return "\n".join(out)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("mode", choices=("check", "run", "jobs", "merge"))
    parser.add_argument("checkpoints", nargs="*", help="merge: the checkpoints of the pieces")
    parser.add_argument("--hands", nargs="+", default=list(HANDS))
    parser.add_argument("--texts", nargs="+", default=list(TEXTS), choices=TEXTS)
    parser.add_argument("--searches", nargs="+", default=["real"], help="run: real, signs:k, wheel:k")
    parser.add_argument("--body", default="rest", choices=BODIES)
    parser.add_argument("--size", type=int, default=None, help="the first n labels of a hand (a local probe)")
    parser.add_argument("--nulls", type=int, default=None, help="draws per null family instead of NULL_PLAN")
    parser.add_argument("--tol", type=float, default=search_result.TOL)
    parser.add_argument("--per-job", type=int, default=3)
    parser.add_argument("--out", default="label_readback_jobs.txt")
    parser.add_argument("--checkpoint", default=None)
    parser.add_argument("--job", default=None, help="the pool job's name (the status line)")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
