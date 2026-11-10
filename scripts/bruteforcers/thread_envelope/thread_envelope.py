"""
The envelope under a thread for the whole manuscript (RemoteFox 8 Nov 2026: "reverzni constrain solver nad vsema
slovama ... kdyz pocitas s tim ze je tam nejaky kolo a lita v tom nit", "nebo aspon nejak vytezis co nejvic pravidel
jsme schopni delat"; "kdyz navrhnes algoritmus ze to nejak otocis, nekam das nit, tak proste to samy musi platit i o
radek niz; neni to cely algoritmus, je to posledni layer"). Data for the last layer, no verdict: tables per page that
the extraction (scripts/analysis/kolo/thread_extract.py) reads locally.

Text      every page of box.sources in its default reading (his where he read it), the text of paragraphs (P) and
          beside it labels (L), circles (C) and radii (R), each locus kind marked; f66r's paragraphs from paper
          (box.sources.f66r.lines("paper")), as the envelope catalogue. Every variant of the canon (decompose).
Pieces    box.wheel.thread over rings 1, 2 (the row), 3, 4, the centre and dairal; cuts whole / left / right, sign and
          inner as axes; the variants of cuts: wlr (whole, left, right, as Fable's prototype), wlri (+ inner), all
          (+ sign).
Per type  (once per word type, cached across pages of a part): the fewest pieces per variant of cuts; for 12|34 the
          exact turns delta at which the word is spelled from one thread (1+ pieces and 2+ pieces, every variant of
          cuts: merged arcs, "any" = every turn); the number of one-thread compositions; the fewest positions of the
          thread that spell the word at every whole degree of delta (-180..179) for wlr and wlri; for the groupings
          with two turning discs (1|2|34, 1|23|4, 12|3|4) the number of points of a 2-degree grid of (delta1, delta2)
          at which the word comes from one thread.
Per line  12|34, per variant wlr / wlri: the exact profile of one-thread words over delta ([from, to, count]); per
          whole degree the pairs of neighbours sharing one thread (a hex mask over the 360 degrees per pair) and the
          longest run of words sharing one thread; two turning discs: the most one-thread words over the 2-degree grid
          and the points that reach it.
Per page  the same profile summed over the lines and the paragraphs (one turn held), two turning discs the grid summed.
No null and no measure: the null (lines in shuffled order) and the hypotheses run locally on the tables.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/thread_envelope/thread_envelope.py run --part 0 --parts 40 --checkpoint thread_envelope_0000.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/thread_envelope/thread_envelope.py run --pages f66r,f58r --checkpoint probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/thread_envelope/thread_envelope.py jobs --parts 40
"""

from __future__ import annotations

import sys
import gzip
import time
import resource
import json
import hashlib
import argparse
from pathlib import Path

import numpy as np
from box import job
from box import report
from box import sources
from box.sources import f66r
from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope

KINDS = ("P", "L", "C", "R")
PAPER_PAGE = "f66r"
LINE_VARIANTS = ("wlr", "wlri")
TYPE_VARIANTS = ("wlr", "wlri", "all")
STEP_TURNS = tuple(float(d) for d in range(-180, 180))
TWO_TURNS = thread.TWO_TURN_GROUPINGS
JOB = "thread_envelope"
FORMAT = "thread_envelope/1"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "jobs", "list"))
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--parts", type=int, default=1)
    p.add_argument("--pages", default="", help="only these pages (comma separated), all kinds")
    p.add_argument("--limit", type=int, default=0, help="probe: only the first N entries of the part")
    p.add_argument("--checkpoint")
    p.add_argument("--job")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    if args.command == "list":
        for page, kind, words in entries():
            print(page, kind, words)
        return
    if args.command == "jobs":
        for k in range(args.parts):
            print(f"{JOB}: run --part {k} --parts {args.parts} --job {JOB}_{k:04d}")
        return
    run(args)


def texts() -> list[tuple[str, str, list[list[sources.Word]], str]]:
    """(page, kind, lines, source) of every page and kind, f66r's paragraphs from paper."""
    out = []
    for kind in KINDS:
        for page in sources.pages(kind=kind):
            lines = page.lines()
            if page.name == PAPER_PAGE and kind == "P":
                lines = f66r.lines("paper")
            out.append((page.name, kind, lines, lines[0][0].source.name))
    return out


def entries() -> list[tuple[str, str, int]]:
    return [(page, kind, sum(len(line) for line in lines)) for page, kind, lines, _ in texts()]


def part_of(found: list, part: int, parts: int) -> list:
    """Entries dealt into parts of about equal words (largest first, each to the lightest part)."""
    loads = [0] * parts
    owner = {}
    for k in sorted(range(len(found)), key=lambda k: -found[k][1]):
        lightest = min(range(parts), key=lambda p: loads[p])
        loads[lightest] += found[k][1]
        owner[k] = lightest
    return [found[k][0] for k in range(len(found)) if owner[k] == part]


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (thread, envelope)) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def type_key(word: sources.Word) -> str:
    return "|".join(word.variants)


class Types:
    """Per word type: the record for the table and, in memory, what the lines need (pairs, regions)."""

    def __init__(self) -> None:
        self.records: dict[str, dict] = {}
        self.pairs: dict[str, dict[str, list]] = {}
        self.rasters: dict[str, dict[tuple[str, str], np.ndarray]] = {}

    def of(self, word: sources.Word) -> str:
        key = type_key(word)
        if key not in self.pairs:
            self.build(key, word)
        return key

    def build(self, key: str, word: sources.Word) -> None:
        found = envelope.decompose(word)
        variants = found.variants
        comps = [c for v in variants for c in thread.compositions(v, thread.ALL_CUTS, groupings=("12|34", *TWO_TURNS))]
        record: dict = {"written": word.written, "variants": list(word.variants), "fewest": {}, "one12": {}, "n12": {}, "steps12": {}, "two": {}}
        pairs = {}
        for name in TYPE_VARIANTS:
            cuts = thread.VARIANTS[name]
            record["fewest"][name] = fewest_pieces(variants, cuts)
            pairs[name] = thread.disc_pairs(comps, cuts)
            record["n12"][name] = sum(1 for c in comps if c.cuts <= cuts and c.discs("12|34") is not None)
            for least in (1, 2):
                chosen = pairs[name] if least == 1 else thread.disc_pairs(comps, cuts, least=2)
                record["one12"][f"{name}/{least}"] = arcs_out(thread.turn_arcs(chosen))
        for name in LINE_VARIANTS:
            cuts = thread.VARIANTS[name]
            one = thread.turn_arcs(pairs[name])
            steps = (1 if thread.holds_at(one, delta) else readers.fewest_positions(variants, turns=(delta,), cuts=cuts) for delta in STEP_TURNS)
            record["steps12"][name] = "".join("-" if s is None else digit(s) for s in steps)
        rasters = {}
        for grouping in TWO_TURNS:
            record["two"][grouping] = {}
            for name in LINE_VARIANTS:
                cuts = thread.VARIANTS[name]
                regions = {d for c in comps if c.cuts <= cuts and (d := c.discs(grouping)) is not None}
                grid = thread.two_turn_raster(sorted(regions, key=repr))
                rasters[(grouping, name)] = np.packbits(grid)
                record["two"][grouping][name] = int(grid.sum())
        self.records[key] = record
        self.pairs[key] = pairs
        self.rasters[key] = rasters


def fewest_pieces(variants, cuts: frozenset[str]) -> int | None:
    best = None
    for variant in variants:
        size = len(variant.letters)
        least: list[int | None] = [None] * (size + 1)
        least[size] = 0
        for start in range(size - 1, -1, -1):
            options = [least[end] + 1 for end in variant.edges[start] if least[end] is not None and thread.spots(variant.letters[start:end], cuts)]
            least[start] = min(options) if options else None
        if least[0] is not None and (best is None or least[0] < best):
            best = least[0]
    return best


def digit(n: int) -> str:
    return "0123456789abcdefghijklmnopqrstuvwxyz"[n] if n < 36 else "z"


def arcs_out(arcs) -> str | list:
    if arcs is True:
        return "any"
    return [[round(thread.signed(lo), 2), round(thread.signed(lo) + hi - lo, 2)] for lo, hi in arcs]


def turn_sets(types: Types, keys: list[str], name: str) -> list:
    return [thread.turn_arcs(types.pairs[key][name]) for key in keys]


def line_record(types: Types, keys: list[str]) -> dict:
    out: dict = {"12|34": {}, "two": {}}
    for name in LINE_VARIANTS:
        sets = turn_sets(types, keys, name)
        pairs = [0] * max(0, len(keys) - 1)
        runs = []
        for k, delta in enumerate(STEP_TURNS):
            theta = [thread.thread_arcs(types.pairs[key][name], delta) for key in keys]
            for p in range(len(keys) - 1):
                if theta[p] and theta[p + 1] and thread.arcs_meet(theta[p], theta[p + 1]):
                    pairs[p] |= 1 << k
            runs.append(thread.longest_run(theta)[0])
        out["12|34"][name] = {
            "one": [[round(lo, 2), round(hi, 2), count] for lo, hi, count in thread.count_profile(sets)],
            "pairs": [format(mask, "090x") for mask in pairs],
            "run": "".join(digit(r) for r in runs),
        }
    for grouping in TWO_TURNS:
        out["two"][grouping] = {}
        for name in LINE_VARIANTS:
            grid = sum((unpacked(types.rasters[key][(grouping, name)]).astype(np.uint8) for key in keys), np.zeros((180, 180), dtype=np.uint8))
            out["two"][grouping][name] = grid_best(grid)
    return out


def unpacked(bits: np.ndarray) -> np.ndarray:
    return np.unpackbits(bits)[: 180 * 180].reshape(180, 180).astype(bool)


def grid_best(grid: np.ndarray) -> dict:
    """The most and the points of the 2-degree grid that reach it, as [delta1, delta2] in degrees (at most 200)."""
    best = int(grid.max())
    points = np.argwhere(grid == best)
    return {"max": best, "points": int(len(points)), "at": [[-180 + 2 * int(a), -180 + 2 * int(b)] for a, b in points[:200]]}


def entry_record(types: Types, page: str, kind: str, lines: list[list[sources.Word]], source: str, progress: report.Progress) -> dict:
    keyed = []
    for line in lines:
        keys = []
        for word in line:
            keys.append(types.of(word))
            progress.advance(1, f"{page} {kind} {word.written}")
        keyed.append(keys)
    out_lines = []
    for line, keys in zip(lines, keyed):
        out_lines.append({"locus": line[0].locus, "paragraph": None, "words": keys, **line_record(types, keys)})
    paragraphs = paragraph_of(page, kind, lines)
    for record, para in zip(out_lines, paragraphs):
        record["paragraph"] = para
    summed = {}
    for name in LINE_VARIANTS:
        all_sets = [s for keys in keyed for s in turn_sets(types, keys, name)]
        summed[name] = {"page": [[round(lo, 2), round(hi, 2), c] for lo, hi, c in thread.count_profile(all_sets)]}
        for para in sorted(set(paragraphs)):
            sets = [s for keys, p in zip(keyed, paragraphs) if p == para for s in turn_sets(types, keys, name)]
            summed[name][f"paragraph {para}"] = [[round(lo, 2), round(hi, 2), c] for lo, hi, c in thread.count_profile(sets)]
    two = {}
    for grouping in TWO_TURNS:
        two[grouping] = {}
        for name in LINE_VARIANTS:
            grid = sum((unpacked(types.rasters[k][(grouping, name)]).astype(np.uint16) for keys in keyed for k in keys), np.zeros((180, 180), dtype=np.uint16))
            two[grouping][name] = grid_best(grid)
    return {"page": page, "kind": kind, "source": source, "lines": out_lines, "summed12": summed, "two_summed": two}


def paragraph_of(page: str, kind: str, lines: list[list[sources.Word]]) -> list[int]:
    """The paragraph of every line (box.sources paragraphs; f66r from paper by its loci in his reading)."""
    try:
        text = sources.page(page, kind=kind)[0]
    except ValueError:
        return [0] * len(lines)
    by_locus = {line[0].locus: k for k, par in enumerate(text.paragraphs) for line in par if line}
    out, current = [], 0
    for line in lines:
        current = by_locus.get(line[0].locus, current)
        out.append(current)
    return out


def load(path: Path | None, reg: str, name: str | None) -> dict | None:
    if path is not None and name is not None:
        job.pull_checkpoint(path)
    if path is None or not path.exists():
        return None
    raw = path.read_bytes()
    record = json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)
    if record.get("registration") != reg:
        print(f"{path}: registration {str(record.get('registration'))[:12]}, not {reg[:12]}: starts afresh", file=sys.stderr, flush=True)
        return None
    return record


def run(args: argparse.Namespace) -> None:
    reg = registration()
    found = texts()
    if args.pages:
        wanted = set(args.pages.split(","))
        chosen = [(page, kind) for page, kind, _, _ in found if page in wanted]
    else:
        chosen = part_of([((page, kind), sum(len(l) for l in lines)) for page, kind, lines, _ in found], args.part, args.parts)
    if args.limit:
        chosen = chosen[: args.limit]
    by_key = {(page, kind): (lines, source) for page, kind, lines, source in found}
    print(f"{JOB} {FORMAT} registration {reg[:16]}; {sources.banner(sources.page('f58r'))}", flush=True)
    print(f"part {args.part}/{args.parts}: {len(chosen)} entries, {sum(len(w) for e in chosen for w in by_key[e][0])} words", flush=True)

    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {"registration": reg, "format": FORMAT, "part": args.part, "parts": args.parts, "entries": [], "types": {}, "finished": False}

    def checkpoint() -> None:
        if path is None:
            return
        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    done_keys = {(e["page"], e["kind"]) for e in record["entries"]}
    total = sum(len(w) for e in chosen for w in by_key[e][0])
    done = sum(len(w) for e in chosen if e in done_keys for w in by_key[e][0])
    progress = report.Progress(report.job_name(path) if path else report.job_name(), total=total, part="pages", unit="word", done=done, checkpoint=checkpoint)
    types = Types()
    started = time.time()
    for page, kind in chosen:
        if (page, kind) in done_keys:
            continue
        lines, source = by_key[(page, kind)]
        entry = entry_record(types, page, kind, lines, source, progress)
        record["entries"].append(entry)
        for key in {k for line in entry["lines"] for k in line["words"]}:
            record["types"].setdefault(key, types.records[key])
        progress.put(f"{page} {kind} done", force=True)
        print(f"{page} {kind}: {len(lines)} lines, {sum(len(l) for l in lines)} words, types so far {len(types.records)}, {time.time() - started:.0f} s, peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    if path is not None:
        print(f"checkpoint {path} {path.stat().st_size} bytes", flush=True)


if __name__ == "__main__":
    main()
