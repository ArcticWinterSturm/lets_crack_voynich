"""
The sieve with state (RemoteFox, 16 Oct 2026): can a wheel that TURNS while the scribe writes make Old French into
a text of the manuscript's shape, where the stateless sieve could not (data/sito_check_run.txt: the planted
stateless cipher 5 of 36 measures against the manuscript half, its null 9, the best of 200 programs 8)?

Question  For the 200 programs of the sito_check sample, every turning rule of the Stateful Wheel
          (f66r_stateful_wheel.rules_for("words"): static, +k clicks after every letter, +k after every unit,
          the input walking a quarter of its ring after every letter or unit, +/- item, row place of the glyph
          written, length of the piece, alphabet index of the letter), three plaintext units and five rewrites
          of the word ends: how many of the 36 measures fall in the manuscript's ranges, and how far over the null?
Device    wheel_programs.Wheel, cut 2/3 only, the full circle of 68 clicks (the stateless sieve uses 17). A line
          starts at its paragraph's random offset plus one click per line, input walk 0; the rule moves the turn
          (and the walk) letter by letter inside the line; every line starts again (KARTA: the state starts anew
          on every line).
Units     word: one Old French word = one Voynich word (today's sieve). syllable: one syllable (vowel groups, a
          cluster of consonants split after its first) = one Voynich word. chunk: the letters of the line run on,
          cut into pieces of 2 or 3 letters at random = one Voynich word (the cipher sets the spaces). Always
          WORDS units, shaped into the lines of language B.
Key       letter -> item of the start ring: two random keys and one by use (items that write at the most of the
          68 turns get the commonest letters); the key whose kinds of frames come closest to the manuscript's
          counts (lamac_sito.sieve). A letter whose piece is empty writes nothing; the state still moves.
Rewrites  of the last glyph of every word, applied to the cipher and to its null alike:
          none       the cipher as the wheel writes it;
          seam_next  from the wheel (I90, rings 1 and 3): a group of marks and the word after it read as "after
                     the last mark comes this start", inverted: a word whose NEXT word has that start ends in
                     that mark (majority where starts repeat);
          end_fwd    the pairs of marks of a group as rewrites of the end: first mark -> last mark;
          end_rev    the same pairs the other way round;
          free       an upper bound: a table of at most FREE_RULES rules (last glyph, next start or any) -> glyph,
                     learned greedily on the EVEN pages (the joint of last glyph and next start, line ends as a
                     start of their own), measured against the ODD pages: held out. Learned anew for the null.
Measures  metrics.measured on the stack "careful", both sides in the alphabet of the wheel
          (canon_alphabet.to_wheel), against the ranges of the ODD pages of B (ranges from odd, q1, q3:
          metrics.HELD_OUT), book words = words of the odd pages. Control: the even pages fall into them.
Null      the same program, rule, unit, key and rewrite on the wheel with every ring's text shuffled among its
          arcs (lamac_sito.shuffled_wheel); the verdict is gain = inside - null_inside, never the bare count.
Gate      as lamac_sito: more than 2x the manuscript's kinds of endings or frames, under 30 % of the text written,
          or under a fifth of the kinds: out, before measuring (the null through the same gate).
Control   (--control) a planted stateful cipher (PLANT_PROGRAM under PLANT_RULE, unit word) of plain window 1 is
          the reference (ranges from it and its halves, as sito_check); the sieve runs plain window 2 over the
          plant program under every rule and the 200 programs under the plant rule: the plant must come first,
          MARGIN measures ahead and MARGIN over its null; printed beside: its rank by book words over the null
          (lamac_sito.ranking_key), the plant program among the programs under the plant rule, the plant rule
          among the rules of the plant program. --plant-program / --plant-rule plant another configuration
          (static = the stateless control: the harness must find that one). Then the same planted cipher
          against the manuscript (odd pages), every unit and rewrite: the main number.
Merges    alphabet of the wheel on both sides (ch -> e e, bench gallows -> gallows e e, t -> k, f -> p, runs of
          i -> i, g -> m, sh kept); nothing else.

Queue     `sito_stateful: --shard K --shards N` (lamac_queue.SCRIPTS; job sitostav_<K>of<N>_<lang>, the control
          sitostav_control_<lang>): every N-th configuration (program x rule x unit) from the K-th, all rewrites
          and nulls inside; checkpoint after every configuration, status for the overview, summary at the end.
          `--report checkpoints/sitostav_*.json` merges the shards into the family table.

Fingerprints (--measure fingerprints, version FP_VERSION in the job name: sitostav_fp1_<K>of<N>_<lang>, with --fixed-start sitostav_fp1_fs_...): the
          same encipherment scored by scripts/fingerprints.py instead of the 36 measures: the distance of the
          cipher from the manuscript in units of the manuscript's own spread over ten fingerprints of the
          mechanism (seam, q after -y, tall after -y/-n, seam across the line end, the drifts A and t along the
          line, the fine counter, the colour of a paragraph), against its null (the same program, rule, unit and
          rewrite on the shuffled wheel) and against the same program without state (rule static, merged from
          the shards by --report). The lamac_sito gate (kinds of endings and frames, cover) only puts out a
          degenerate text, it does not score. Unit word only; every key of keys_for for the real and for the null
          wheel, the closest kept. Control (--control --measure fingerprints): the planted cipher in FP_WINDOWS
          plain windows is the reference (mean and spread), a window it has not seen is scored under every rule of
          the plant program; the plant rule must come first and closer than its null and than static; then the
          same with a stateless plant, where no rule with state may come out ahead of static.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --control --workers 3 > sito_stateful_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --shard 0 --shards 600 --workers 3 >> sito_stateful_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --report checkpoints/sitostav_*.json
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --write-sample   (data/sito_stateful_programs.jsonl)
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --write-jobs     (data/sito_stateful_jobs.txt)
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --measure fingerprints --control --workers 3 > fingerprints_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --measure fingerprints --write-jobs   (data/fingerprint_jobs.txt)
PYTHONPATH=../scripts uv run --project .. python ../scripts/sito_stateful.py --measure fingerprints --report checkpoints/sitostav_fp1_*.json
"""

from __future__ import annotations

import sys
import gzip
import json
import hashlib
import math
import time
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter
from multiprocessing import get_context

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import metrics  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import wheel_programs as wp  # noqa: E402
import fingerprints as fp  # noqa: E402
import canon_alphabet as canon  # noqa: E402
import f66r_stateful_wheel as sw  # noqa: E402
import f57v_mark_readings as marks  # noqa: E402
from word_parts import parts  # noqa: E402
from language_model import Language  # noqa: E402

WORDS = 3000
MARGIN = 3
TURNS = 68
SHARDS = 600
FREE_RULES = 5
PROGRAMS = 200
LINE_END = "$"
UNITS = ("word", "syllable", "chunk")
VOWELS = frozenset("aeiouy")
REWRITES = ("none", "seam_next", "end_fwd", "end_rev", "free")
PLANT_PROGRAM = "k2 below whole"
PLANT_RULE = "char+17"
DATA = Path(__file__).resolve().parent.parent / "data"
SAMPLE = DATA / "sito_stateful_programs.jsonl"
JOBS = DATA / "sito_stateful_jobs.txt"
FP_JOBS = DATA / "fingerprint_jobs.txt"
FP_VERSION = "fp1"
FP_SHARDS = 8
FP_PLANT_RULE = "word+2"
FP_UNITS = ("word",)
FP_WINDOWS = 8
SAMPLE_SOURCE = "wheel_programs_list.jsonl"
SIEVE_ARGS = argparse.Namespace(ratio=2.0, min_ratio=0.2)
RULE_KINDS = {r.name: r.kind for r in sw.rules_for("words")}
PLACE = {}
for _glyph, _place in sorted(sw.ROW_PLACE.items(), key=lambda kv: kv[1]):
    PLACE.setdefault(canon.wheel_glyphs(_glyph)[0], _place)
    PLACE.setdefault(fp.piece_glyphs(_glyph)[0], _place)

SHARED: dict = {}


def main() -> None:
    args = parse_args()
    if args.write_sample:
        write_sample()
        return
    if args.write_jobs:
        write_jobs(args)
        return
    if args.report:
        records = [r for path in args.report for r in json.loads(Path(path).read_text()).get("records", [])]
        if args.measure == "fingerprints":
            print_fingerprint_report(records)
            return
        print_report(records)
        return

    lamac.install_stop()
    setup(args)
    if args.control and args.measure == "fingerprints":
        run_fingerprint_control(args)
        return
    if args.control:
        run_control(args)
        return
    run_shard(args)


def setup(args: argparse.Namespace) -> None:
    """The wheel, the plain units, the manuscript references, the wheel's rewrites; shared with the workers."""
    started = time.time()
    lang = Language(args.lang, "medieval")
    plain = sito.plain_words(lang, WORDS, random.Random(2))
    texts = {p: canon.text_to_wheel(metrics.sample_text(sito.STACK, p, merged=False)) for p in ("odd", "q1", "q3", "even")}
    reference = sito.reference_of(texts["odd"], [texts[p] for p in ("odd", "q1", "q3")], WORDS)
    even = metrics.measured(texts["even"], reference.known)
    SHARED.update(
        wheel=wp.Wheel(kolo.load_rings()),
        lang=lang,
        units={unit: plain_units(plain, unit, random.Random(3)) for unit in UNITS},
        reference=reference,
        even_inside=len(metrics.inside(even, reference.bounds)),
        target=seam_joint(texts["even"]),
        tables=wheel_tables(),
        rules={r.name: r for r in sw.rules_for("words")},
        programs=read_sample(),
        pieces={},
        fp_pieces={},
        fixed_start=args.fixed_start,
    )
    if args.measure == "fingerprints":
        SHARED["fp_reference"] = fp.manuscript_reference()
        print_reference("manuscript (B, careful, pages in 8 groups by stride)", SHARED["fp_reference"])
    print(f"reference: odd pages of B, {reference.counts['words']} words counted, {len(reference.bounds)} measures ranged; even pages against it {SHARED['even_inside']}/{len(reference.bounds)} in range", flush=True)
    for name in ("seam_next", "end_fwd", "end_rev"):
        print(f"wheel rewrite {name}: " + ", ".join(f"{k}->{v}" for k, v in SHARED["tables"][name].items()), flush=True)
    print(f"programs {len(SHARED['programs'])}, rules {len(SHARED['rules'])}, units {', '.join(UNITS)}, rewrites {', '.join(REWRITES)}; set up in {time.time() - started:.0f} s", flush=True)


def plain_units(plain: list[str], unit: str, rng: random.Random) -> list[str]:
    """WORDS plaintext units: words, syllables of the words, or 2-3 letter chunks of the run-on letters."""
    if unit == "word":
        out = list(plain)
    elif unit == "syllable":
        out = [s for word in plain for s in syllables(word)]
    else:
        letters, out, at = "".join(plain), [], 0
        while at < len(letters):
            size = rng.choice((2, 3))
            out.append(letters[at : at + size])
            at += size
    return out[:WORDS]


def syllables(word: str) -> list[str]:
    """Cut before the consonant that opens the next vowel group (of a cluster, after its first consonant)."""
    runs = [(is_vowel, "".join(g)) for is_vowel, g in itertools.groupby(word, key=lambda c: c in VOWELS)]
    out, current = [], ""
    for k, (is_vowel, chunk) in enumerate(runs):
        between = not is_vowel and any(v for v, _ in runs[:k]) and any(v for v, _ in runs[k + 1 :])
        if not between:
            current += chunk
            continue

        cut = 0 if len(chunk) == 1 else 1
        out.append(current + chunk[:cut])
        current = chunk[cut:]
    out.append(current)
    return out


def seam_joint(text: metrics.Text) -> Counter:
    """(last glyph, start of the next word in the line, or LINE_END) over all words: what the free table fits."""
    joint: Counter = Counter()
    for paragraph in text:
        for line in paragraph:
            for k, word in enumerate(line):
                if word:
                    joint[word[-1], parts(line[k + 1])[0] if k + 1 < len(line) else LINE_END] += 1
    return joint


def wheel_tables() -> dict[str, dict]:
    """The rewrites read off rings 1 and 3 (I90): start of the word after a group -> its last mark; first mark -> last mark."""
    examples = [e for ring, written in (("1", marks.RING1), ("3", marks.RING3)) for e in marks.groups(ring, written)]
    by_start: dict[str, Counter] = {}
    forward: dict[str, Counter] = {}
    backward: dict[str, Counter] = {}
    for e in examples:
        glyphs = [canon.wheel_glyphs(f"@{m};" if m.isdigit() else m) for m in e.marks]
        last = glyphs[-1][-1]
        by_start.setdefault(parts(canon.wheel_glyphs(e.after))[0], Counter())[last] += 1
        first = glyphs[0][-1] if len(glyphs) > 1 else glyphs[0][0]
        if len(glyphs[0]) + len(glyphs) - 1 < 2 or first == last:
            continue
        forward.setdefault(first, Counter())[last] += 1
        backward.setdefault(last, Counter())[first] += 1
    return {"seam_next": majority(by_start), "end_fwd": majority(forward), "end_rev": majority(backward)}


def majority(table: dict[str, Counter]) -> dict[str, str]:
    return {k: c.most_common(1)[0][0] for k, c in table.items()}


def read_sample() -> list[wp.Program]:
    return [sito.parse_program(json.loads(line)["program"]) for line in sito.programs_file(SAMPLE.name).read_text().splitlines()]


def print_reference(title: str, reference: fp.Reference) -> None:
    print(f"fingerprints of the {title}: mean, spread over the groups", flush=True)
    for name in fp.NAMES:
        print(f"   {name:<26} {reference.mean[name]:+.4f}  sd {reference.spread[name]:.4f}", flush=True)


def run_shard(args: argparse.Namespace) -> None:
    fingerprints = args.measure == "fingerprints"
    configs = all_configs(FP_UNITS if fingerprints else UNITS)
    mine = [c for k, c in enumerate(configs) if k % args.shards == args.shard]
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    records = load(args, started_at)
    done = {r["config"] for r in records}
    todo = [c for c in mine if c[3] not in done]
    print(f"shard {args.shard}/{args.shards}: {len(mine)} of {len(configs)} configurations, {len(todo)} to do", flush=True)

    run_started, run_done = time.time(), 0
    for record in imap(fingerprint_config if fingerprints else sieve_config, todo, args.workers):
        records.append(record)
        run_done += 1
        print("   " + (describe_fingerprints(record) if fingerprints else describe(record)), flush=True)
        if args.checkpoint:
            write_status(args, len(records), len(mine), record["config"], run_started, run_done, records)
            save(args.checkpoint, records, False, started_at)
        if lamac.stop_requested():
            if args.checkpoint:
                save(args.checkpoint, records, False, started_at, force=True)
            print("   stopped on request, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
    if args.checkpoint:
        write_status(args, len(records), len(mine), "done", run_started, run_done, records)
        save(args.checkpoint, records, True, started_at, force=True)
    if fingerprints:
        print_fingerprint_report(records)
        return
    print_report(records)


def all_configs(units: tuple[str, ...] = UNITS) -> list[tuple[int, str, str, str]]:
    """(index, program, rule, name) in a fixed order: programs x rules x units; the name ends in the unit."""
    product = itertools.product((str(p) for p in SHARED["programs"]), SHARED["rules"], units)
    return [(k, prog, rule, f"{prog} | {rule} | {unit}") for k, (prog, rule, unit) in enumerate(product)]


def imap(function, items: list, workers: int):
    if workers <= 1:
        yield from map(function, items)
        return
    # forkserver, not fork: a fork of the threaded pytest process inherited a held lock and the worker hung for ever (Pi, Python 3.13).
    with get_context("forkserver").Pool(workers, initializer=share, initargs=(SHARED,)) as pool:
        yield from pool.imap(function, items, chunksize=1)


def share(state: dict) -> None:
    SHARED.update(state)


def sieve_config(config: tuple[int, str, str, str]) -> dict:
    """One configuration through encipher, gate, the five rewrites, the measures and the null."""
    t = time.time()
    index, prog_code, rule_name, name = config
    unit = name.rsplit(" | ", 1)[1]
    record = sieve_one(sito.parse_program(prog_code), SHARED["rules"][rule_name], unit, SHARED["units"][unit], SHARED["reference"], random.Random(1000 + index), REWRITES)
    record.update(config=name, program=prog_code, rule=rule_name, unit=unit, seconds=round(time.time() - t, 1), v=1)
    return record


def fingerprint_config(config: tuple[int, str, str, str]) -> dict:
    """One configuration scored by the fingerprints, every rewrite, with its null."""
    t = time.time()
    index, prog_code, rule_name, name = config
    unit = name.rsplit(" | ", 1)[1]
    record = fingerprint_one(sito.parse_program(prog_code), SHARED["rules"][rule_name], SHARED["units"][unit], SHARED["fp_reference"], random.Random(1000 + index), REWRITES)
    record.update(config=name, program=prog_code, rule=rule_name, unit=unit, seconds=round(time.time() - t, 2), v=FP_VERSION)
    return record


def fingerprint_one(prog: wp.Program, rule: sw.Rule, units: list[str], reference: fp.Reference, rng: random.Random, rewrites: tuple[str, ...]) -> dict:
    """
    Every key of keys_for on the real wheel and on its shuffled null; per rewrite the distance of the closest key
    (fingerprints.distance), its z, and the gain = null distance - distance (positive: the wheel beats its null).
    A text the lamac_sito gate puts out (counted in the sieve's alphabet) is not scored.
    """
    wheel = SHARED["wheel"]
    pieces = fingerprint_pieces(wheel, prog)
    keys = keys_for(wheel, prog, units, rng, pieces)
    null_wheel = sito.shuffled_wheel(wheel, rng)
    null_pieces = sito.Pieces(null_wheel, prog)
    null_pieces.cut = fp.piece_glyphs
    seeds = [rng.random() for _ in keys]
    fixed = SHARED.get("fixed_start", False)
    real = [encipher(wheel, prog, rule, units, key, random.Random(s), pieces, fixed) for key, s in zip(keys, seeds)]
    null = [encipher(null_wheel, prog, rule, units, key, random.Random(s), null_pieces, fixed) for key, s in zip(keys, seeds)]
    lines = [kinds_line(fp.as_wheel(text), SHARED["reference"], len(units)) for text in real]
    best_line = min(lines, key=lambda line: abs(line["frames_ratio"] - 1))
    record = {"frames_ratio": round(best_line["frames_ratio"], 3), "endings_ratio": round(best_line["endings_ratio"], 3), "cover": round(best_line["cover"], 3)}
    real = [text for text, line in zip(real, lines) if not sito.gate(line, SIEVE_ARGS.ratio, SIEVE_ARGS.min_ratio)]
    null = [text for text in null if not sito.gate(kinds_line(fp.as_wheel(text), SHARED["reference"], len(units)), SIEVE_ARGS.ratio, SIEVE_ARGS.min_ratio)]
    if not real:
        return record | {"out": sito.gate(best_line, SIEVE_ARGS.ratio, SIEVE_ARGS.min_ratio)}

    record["variants"] = {}
    for rewrite in rewrites:
        d, z = closest(real, rewrite, reference)
        v = {"distance": round(d, 3), "z": {n: round(x, 2) for n, x in z.items()}}
        if null:
            v["null_distance"] = round(closest(null, rewrite, reference)[0], 3)
            v["gain"] = round(v["null_distance"] - v["distance"], 3)
        record["variants"][rewrite] = v
    return record


def closest(texts: list[metrics.Text], rewrite: str, reference: fp.Reference) -> tuple[float, dict[str, float]]:
    return min((fp.distance(fp.measure(rewritten(t, rewrite)), reference) for t in texts), key=lambda dz: dz[0])


def fingerprint_pieces(wheel: wp.Wheel, prog: wp.Program) -> sito.Pieces:
    """As pieces_of, the pieces in the alphabet of the fingerprints (t and f kept)."""
    key = str(prog)
    if key not in SHARED["fp_pieces"]:
        pieces = sito.Pieces(wheel, prog)
        pieces.cut = fp.piece_glyphs
        SHARED["fp_pieces"][key] = pieces
    return SHARED["fp_pieces"][key]


def sieve_one(prog: wp.Program, rule: sw.Rule, unit: str, units: list[str], reference: sito.Reference, rng: random.Random, rewrites: tuple[str, ...]) -> dict:
    wheel = SHARED["wheel"]
    pieces = pieces_of(wheel, prog)
    best = None
    for key in keys_for(wheel, prog, units, rng, pieces):
        text = encipher(wheel, prog, rule, units, key, random.Random(rng.random()), pieces)
        line = kinds_line(text, reference, len(units))
        if best is None or abs(line["frames_ratio"] - 1) < abs(best[0]["frames_ratio"] - 1):
            best = (line, text, key)
    line, text, key = best
    record = {"frames_ratio": round(line["frames_ratio"], 3), "endings_ratio": round(line["endings_ratio"], 3), "cover": round(line["cover"], 3)}
    out = sito.gate(line, SIEVE_ARGS.ratio, SIEVE_ARGS.min_ratio)
    if out:
        return record | {"out": out}

    null_text = encipher(sito.shuffled_wheel(wheel, rng), prog, rule, units, key, random.Random(rng.random()))
    null_out = sito.gate(kinds_line(null_text, reference, len(units)), SIEVE_ARGS.ratio, SIEVE_ARGS.min_ratio)
    record["variants"] = {}
    for rewrite in rewrites:
        real = sito.measure(rewritten(text, rewrite), reference.known)
        null = sito.measure(rewritten(null_text, rewrite), reference.known) if not null_out else None
        if real is None:
            record["variants"][rewrite] = {"failed": True}
            continue
        v = {"inside": len(metrics.inside(real, reference.bounds)), "known": round(float(real.get("words found in B", 0.0)), 4)}
        if null is not None:
            v |= {"null_inside": len(metrics.inside(null, reference.bounds)), "null_known": round(float(null.get("words found in B", 0.0)), 4)}
            v["gain"] = v["inside"] - v["null_inside"]
        record["variants"][rewrite] = v
    return record


def pieces_of(wheel: wp.Wheel, prog: wp.Program) -> sito.Pieces:
    """One memo per program in a process (the real wheel only)."""
    key = str(prog)
    if key not in SHARED["pieces"]:
        SHARED["pieces"][key] = sito.Pieces(wheel, prog)
    return SHARED["pieces"][key]


def kinds_line(text: metrics.Text, reference: sito.Reference, n_units: int) -> dict:
    counts = sito.count_kinds(text)
    book = reference.counts
    return {"endings_ratio": counts["endings"] / max(1, book["endings"]), "frames_ratio": counts["frames"] / max(1, book["frames"]), "cover": counts["words"] / max(1, n_units)}


def keys_for(wheel: wp.Wheel, prog: wp.Program, units: list[str], rng: random.Random, pieces: sito.Pieces) -> list[dict[str, int]]:
    """Two random keys and one by use over the 68 turns."""
    letters = [l for l, _ in Counter(c for u in units for c in u).most_common()]
    use = {i: sum(1 for t in range(TURNS) if pieces.glyphs(i, t) is not None) for i in range(len(wheel.rings[prog.start]))}
    writing = [i for i in use if use[i]]
    keys = []
    for _ in range(2):
        shuffled = list(writing)
        rng.shuffle(shuffled)
        keys.append(dict(zip(letters, shuffled)))
    keys.append(dict(zip(letters, sorted(writing, key=lambda i: -use[i]))))
    return keys


def encipher(wheel: wp.Wheel, prog: wp.Program, rule: sw.Rule, units: list[str], key: dict[str, int], rng: random.Random, pieces: sito.Pieces | None = None, fixed_start: bool = False) -> metrics.Text:
    """
    Every unit as the pieces of its letters, in the lines of B; a line starts at its paragraph's offset plus one
    click per line, input walk 0, and the rule moves turn and walk after every letter (a letter without an item
    in the key is skipped and moves nothing; one whose piece is empty writes nothing and moves the state).
    `fixed_start`: every line starts at turn 0 instead (the start line of the wheel), no offset, no line click.
    """
    pieces = pieces or sito.Pieces(wheel, prog)
    quarter = quarter_map(wheel, prog.start)
    text: metrics.Text = []
    at = 0
    for paragraph in metrics.shape_of_b():
        offset = rng.randrange(TURNS)
        lines_out = []
        for k, size in enumerate(paragraph):
            if at >= len(units):
                break
            turn, walk = (0 if fixed_start else (offset + k) % TURNS), 0
            words = []
            for unit in units[at : at + size]:
                glyphs: list[str] = []
                for j, letter in enumerate(unit):
                    if letter not in key:
                        continue
                    item = key[letter]
                    for _ in range(walk % 4):
                        item = quarter[item]
                    piece = pieces.glyphs(item, turn) or ()
                    glyphs.extend(piece)
                    turn, walk = advance(rule, turn, walk, letter, item, piece, j == len(unit) - 1)
                if glyphs:
                    words.append(tuple(glyphs))
            at += size
            if words:
                lines_out.append(words)
        if lines_out:
            text.append(lines_out)
        if at >= len(units):
            break
    return text


def quarter_map(wheel: wp.Wheel, ring: int) -> list[int]:
    """Item -> the item a quarter of the ring further (the nearest by angle)."""
    return [wheel.move((ring, i), "quarter", 0)[1] for i in range(len(wheel.rings[ring]))]


def advance(rule: sw.Rule, turn: int, walk: int, letter: str, item: int, piece: tuple[str, ...], unit_end: bool) -> tuple[int, int]:
    """Stateful Wheel's rule, with the row place read in the alphabet of the wheel (pieces here are converted)."""
    if rule.kind == "glyph":
        return (turn + rule.step * PLACE.get(piece[-1] if piece else "", 0)) % TURNS, walk
    return rule.advance(turn, walk, letter, item, piece, unit_end)


def rewritten(text: metrics.Text, rewrite: str) -> metrics.Text:
    if rewrite == "none":
        return text
    if rewrite == "free":
        return apply_rules(text, learn_free_table(text, SHARED["target"]))
    table = SHARED["tables"][rewrite]
    if rewrite == "seam_next":
        return apply_rules(text, [(None, start, glyph) for start, glyph in table.items()])
    return apply_rules(text, [(end, None, glyph) for end, glyph in table.items()])


def apply_rules(text: metrics.Text, rules: list[tuple[str | None, str | None, str]]) -> metrics.Text:
    """
    Every word's last glyph through the first rule that matches it: (last glyph or any, next start or any, new
    last glyph); the next start is read before the line is rewritten, LINE_END after the last word.
    """
    out = []
    for paragraph in text:
        new_paragraph = []
        for line in paragraph:
            nexts = [parts(line[k + 1])[0] if k + 1 < len(line) else LINE_END for k in range(len(line))]
            new_line = []
            for word, after in zip(line, nexts):
                for end, start, glyph in rules:
                    if (end is None or word[-1] == end) and (start is None or start == after):
                        word = (*word[:-1], glyph)
                        break
                new_line.append(word)
            new_paragraph.append(new_line)
        out.append(new_paragraph)
    return out


def learn_free_table(text: metrics.Text, target: Counter) -> list[tuple[str, str | None, str]]:
    """
    Up to FREE_RULES rules (last glyph, next start or any, new glyph), each greedily the one that brings the
    text's joint of last glyph and next start closest (L1 of the shares) to `target` (the even pages).
    """
    joint = seam_joint(text)
    total, target_total = sum(joint.values()), sum(target.values())
    want = {k: v / target_total for k, v in target.items()}
    ends = [e for e, _ in Counter({e: n for (e, _), n in joint.items()}).most_common(10)]
    news = [e for e, _ in Counter({e: n for (e, _), n in target.items()}).most_common(10)]
    starts = [None, *sorted({s for _, s in target})]
    rules = []
    for _ in range(FREE_RULES):
        now = distance(joint, total, want)
        best = None
        for end, start, glyph in itertools.product(ends, starts, news):
            if glyph == end:
                continue
            moved = moved_joint(joint, end, start, glyph)
            d = distance(moved, total, want)
            if d < now - 1e-9 and (best is None or d < best[0]):
                best = (d, (end, start, glyph), moved)
        if best is None:
            break
        rules.append(best[1])
        joint = best[2]
    return rules


def moved_joint(joint: Counter, end: str, start: str | None, glyph: str) -> Counter:
    out = Counter(joint)
    for (e, s), n in joint.items():
        if e == end and (start is None or s == start):
            out[e, s] -= n
            out[glyph, s] += n
    return out


def distance(joint: Counter, total: int, want: dict) -> float:
    keys = set(joint) | set(want)
    return sum(abs(joint.get(k, 0) / total - want.get(k, 0.0)) for k in keys)


def run_fingerprint_control(args: argparse.Namespace) -> None:
    """The planted cipher as the manuscript, once with state (args.plant_rule) and once without (static)."""
    results = {}
    for plant_rule in dict.fromkeys((args.plant_rule, "static")):
        results[plant_rule] = fingerprint_control(args.plant_program, plant_rule, args.workers, args.control_rules)
    if args.checkpoint:
        save(args.checkpoint, [results], True, time.strftime("%Y-%m-%dT%H:%M:%S"), force=True)


def fingerprint_control(plant_program: str, plant_rule: str, workers: int, sample: int = 0) -> dict:
    """
    Reference: the plant (key by use) on FP_WINDOWS plain windows drawn from the held-out text after the first
    WORDS words; candidates: the first WORDS words (never in the reference) under every rule of the plant
    program (or static, PLANT_RULE, the plant rule and `sample` others), each against its null. Verdict printed: the rank of the plant rule by distance, its lead, its gain
    over its null and over static; for a stateless plant, the best rule with state against static.
    """
    plant = sito.parse_program(plant_program)
    words = list(SHARED["lang"].held_out)
    candidate, rest = words[:WORDS], words[WORDS:]
    rng = random.Random(11)
    pieces = fingerprint_pieces(SHARED["wheel"], plant)
    key = keys_for(SHARED["wheel"], plant, candidate, rng, pieces)[-1]
    windows = []
    for _ in range(FP_WINDOWS):
        start = rng.randrange(len(rest) - WORDS)
        windows.append(encipher(SHARED["wheel"], plant, SHARED["rules"][plant_rule], rest[start : start + WORDS], key, random.Random(rng.random()), pieces, SHARED["fixed_start"]))
    SHARED["fp_plant_reference"] = fp.reference_of(windows)
    SHARED["fp_candidate"] = candidate
    jobs = [(k, plant_program, rule) for k, rule in enumerate(SHARED["rules"])]
    if sample:
        kept = {"static", PLANT_RULE, plant_rule, *random.Random(4).sample([r for r in SHARED["rules"] if r not in ("static", PLANT_RULE, plant_rule)], sample)}
        jobs = [job for job in jobs if job[2] in kept]
    print(f"\ncontrol: the planted cipher {plant_program} under {plant_rule} (unit word, key by use{', every line from turn 0' if SHARED['fixed_start'] else ''}) in {FP_WINDOWS} windows is the reference; a window it has not seen under {len(jobs)} rules of {plant_program}, each against its null", flush=True)
    print_reference(f"plant {plant_program} | {plant_rule}", SHARED["fp_plant_reference"])

    records = {r["rule"]: r for r in imap(fingerprint_plant_candidate, jobs, workers)}
    scored = sorted((r for r in records.values() if "distance" in r), key=lambda r: r["distance"])
    for r in scored[:8]:
        print(f"   {r['rule']:<14} distance {r['distance']:6.2f}  null {r.get('null_distance', math.nan):6.2f}  gain {r.get('gain', math.nan):+6.2f}", flush=True)
    mine, static = records[plant_rule], records["static"]
    rank = 1 + sum(1 for r in scored if r["rule"] != plant_rule and r["distance"] <= mine.get("distance", math.inf))
    best_other = next(r for r in scored if r["rule"] != plant_rule)
    print(f"   put out by the gate: {sum(1 for r in records.values() if 'distance' not in r)} rules", flush=True)
    print(f"   plant rule {plant_rule}: distance {mine.get('distance', math.nan):.2f}, null {mine.get('null_distance', math.nan):.2f} (gain {mine.get('gain', math.nan):+.2f}), static {static.get('distance', math.nan):.2f}; rank {rank} of {len(scored)}, lead {best_other['distance'] - mine.get('distance', math.inf):+.2f} over {best_other['rule']}", flush=True)
    print("   z of the plant rule: " + ", ".join(f"{n} {x:+.1f}" for n, x in mine.get("z", {}).items()), flush=True)
    print("   z of static:         " + ", ".join(f"{n} {x:+.1f}" for n, x in static.get("z", {}).items()), flush=True)
    stateful = [r for r in scored if r["rule"] != "static"]
    others = [r for r in stateful if r["rule"] != plant_rule]
    print("   by fingerprint, z: plant rule / static / mean of the other rules with state (a fingerprint that sees the plant's state keeps the plant near 0 and the others away)", flush=True)
    for name in fp.NAMES:
        print(f"      {name:<26} {mine.get('z', {}).get(name, math.nan):+6.1f} {static.get('z', {}).get(name, math.nan):+6.1f} {statistics.fmean(r['z'][name] for r in others):+6.1f}", flush=True)
    if plant_rule == "static":
        print(f"   stateless plant: the closest rule with state {stateful[0]['rule']} at {stateful[0]['distance']:.2f} against static {static.get('distance', math.nan):.2f} (static must be closer)", flush=True)
    return {"records": records, "rank": rank, "of": len(scored)}


def fingerprint_plant_candidate(job: tuple[int, str, str]) -> dict:
    k, prog_code, rule_name = job
    record = fingerprint_one(sito.parse_program(prog_code), SHARED["rules"][rule_name], SHARED["fp_candidate"], SHARED["fp_plant_reference"], random.Random(5000 + k), ("none",))
    return record.get("variants", {}).get("none", {}) | {"rule": rule_name, "out": record.get("out")}


def run_control(args: argparse.Namespace) -> None:
    """The planted stateful cipher: found on unseen text among programs and rules, then held against the manuscript."""
    plant_program, plant_rule = args.plant_program, args.plant_rule
    plant, rule = sito.parse_program(plant_program), SHARED["rules"][plant_rule]
    rng = random.Random(1)
    first_units = plain_units(sito.plain_words(SHARED["lang"], WORDS, rng), "word", rng)
    key = keys_for(SHARED["wheel"], plant, first_units, rng, pieces_of(SHARED["wheel"], plant))[-1]
    planted = encipher(SHARED["wheel"], plant, rule, first_units, key, rng)
    middle = len(planted) // 2
    SHARED["plant_reference"] = sito.reference_of(planted, [planted, planted[:middle], planted[middle:]], WORDS)
    rules = list(SHARED["rules"])
    programs = [str(p) for p in SHARED["programs"] if str(p) != plant_program]
    if args.control_rules:
        rules = ["static", plant_rule, *random.Random(4).sample([r for r in rules if r not in ("static", plant_rule)], args.control_rules)]
    rules = list(dict.fromkeys(rules))
    if args.control_programs:
        programs = programs[: args.control_programs]
    candidates = [(plant_program, r) for r in rules] + [(p, plant_rule) for p in programs]
    print(f"\ncontrol (i): reference = {plant_program} under {plant_rule} on plain window 1 (unit word, key by use); sieve on window 2 over {len(candidates)} configurations (the plant program under every rule, the programs under the plant rule)", flush=True)
    records = list(imap(sieve_plant_candidate, list(enumerate(candidates)), args.workers))
    v = plant_verdict(records, f"{plant_program} | {plant_rule}")
    print(f"  plant {plant_program} | {plant_rule}: {describe_variant(v['plant'])} | rank {v['rank']}, lead {v['lead']:+d} over the next ({v['next']['config']}: {describe_variant(v['next'])})", flush=True)
    print(f"  the plant program among the programs under {plant_rule}: rank {v['program_rank'][0]} of {v['program_rank'][1]}; the plant rule among the rules of {plant_program}: rank {v['rule_rank']} (by measures in range)", flush=True)
    static = next(r for r in records if r["config"] == f"{plant_program} | static")
    print(f"  the plant program without state (static): {describe_variant(static)}", flush=True)
    gains = sorted((r["gain"] for r in records if r.get("gain") is not None), reverse=True)
    print(f"  gains over the null, highest ten: {gains[:10]}; {MARGIN} or more over the null: {sum(g >= MARGIN for g in gains)} of {len(gains)}; rank by book words over the null {v['known_rank']}; verdict by measures: {'FOUND' if v['rank'] == 1 and v['lead'] >= MARGIN and (v['plant'].get('gain') or 0) >= MARGIN else 'MISSED'}, by book words: {'FOUND' if v['known_rank'] == 1 else 'MISSED'}", flush=True)

    print(f"\ncontrol (ii): the same planted cipher (window 2, same program and rule) against the manuscript (odd pages of B); even pages against the same ranges {SHARED['even_inside']}/36", flush=True)
    manuscript = []
    for unit in UNITS:
        for rule_name in dict.fromkeys(("static", plant_rule)):
            record = sieve_one(plant, SHARED["rules"][rule_name], unit, SHARED["units"][unit], SHARED["reference"], random.Random(77), REWRITES)
            record.update(config=f"{plant_program} | {rule_name} | {unit}", program=plant_program, rule=rule_name, unit=unit)
            manuscript.append(record)
            print("   " + describe(record), flush=True)
    if args.checkpoint:
        result = {"unseen": records, "verdict": {"rank": v["rank"], "lead": v["lead"], "known_rank": v["known_rank"], "program_rank": v["program_rank"], "rule_rank": v["rule_rank"], "plant": v["plant"]}, "manuscript": manuscript}
        save(args.checkpoint, [result], True, time.strftime("%Y-%m-%dT%H:%M:%S"), force=True)


def sieve_plant_candidate(job: tuple[int, tuple[str, str]]) -> dict:
    k, (prog_code, rule_name) = job
    record = sieve_one(sito.parse_program(prog_code), SHARED["rules"][rule_name], "word", SHARED["units"]["word"], SHARED["plant_reference"], random.Random(5000 + k), ("none",))
    return record.get("variants", {}).get("none", {}) | {"config": f"{prog_code} | {rule_name}", "out": record.get("out")}


def plant_verdict(records: list[dict], planted: str) -> dict:
    """
    The plant's rank by measures in range and its lead over the next; and its rank by book words over the null
    first, gain second (lamac_sito.ranking_key, the order the sieve ranks programs in).
    """
    mine = next(r for r in records if r["config"] == planted)
    judged = [r for r in records if r.get("gain") is not None and r is not mine]
    best = max(judged, key=lambda r: (r["inside"], r["gain"]), default={"config": "-", "inside": 0})
    rank = 1 + sum(1 for r in judged if r["inside"] >= mine.get("inside", -1))
    known_rank = None
    if mine.get("gain") is not None:
        known_rank = 1 + sum(1 for r in judged if known_key(r) >= known_key(mine))
    rule = planted.split(" | ")[1]
    same_rule = [r for r in judged if r["config"].split(" | ")[1] == rule]
    program_rank = 1 + sum(1 for r in same_rule if r["inside"] >= mine.get("inside", -1))
    rule_rank = 1 + sum(1 for r in judged if r["config"].split(" | ")[0] == planted.split(" | ")[0] and r["inside"] >= mine.get("inside", -1))
    return {"plant": mine, "rank": rank, "lead": mine.get("inside", 0) - best["inside"], "next": best, "known_rank": known_rank, "program_rank": (program_rank, 1 + len(same_rule)), "rule_rank": rule_rank}


def known_key(r: dict) -> tuple[float, int]:
    return r["known"] - r["null_known"], r["gain"]


def describe_variant(v: dict) -> str:
    if v.get("out"):
        return f"out ({v['out']})"
    if "inside" not in v:
        return "measuring failed"
    if v.get("gain") is None:
        return f"in range {v['inside']}/36, null failed"
    return f"in range {v['inside']}/36 (null {v['null_inside']}, gain {v['gain']:+d}), book words {v['known']:.1%} (null {v['null_known']:.1%})"


def describe(record: dict) -> str:
    head = f"{record['config']:<58}"
    if record.get("out"):
        return head + f" out ({record['out']}: endings x{record['endings_ratio']:.2f}, frames x{record['frames_ratio']:.2f}, cover {record['cover']:.0%})"
    return head + " | " + "  ".join(f"{name} {v['inside']}/{v.get('null_inside', '?')}" if "inside" in v else f"{name} failed" for name, v in record["variants"].items()) + (f" | {record['seconds']} s" if "seconds" in record else "")


def describe_fingerprints(record: dict) -> str:
    head = f"{record['config']:<58}"
    if record.get("out"):
        return head + f" out ({record['out']}: endings x{record['endings_ratio']:.2f}, frames x{record['frames_ratio']:.2f}, cover {record['cover']:.0%})"
    return head + " | " + "  ".join(f"{name} {v['distance']:.2f}/{v.get('null_distance', math.nan):.2f}" for name, v in record["variants"].items()) + f" | {record['seconds']} s"


def print_fingerprint_report(records: list[dict]) -> None:
    """
    Per rewrite and kind of rule: the closest configuration, the mean gain over the null and the mean gain over the
    same program, unit and rewrite under static (when the merged shards hold it).
    """
    rows = [(r, name, v) for r in records if "variants" in r for name, v in r["variants"].items()]
    static = {(r["program"], r["unit"], name): v["distance"] for r, name, v in rows if r["rule"] == "static"}
    print(f"\nconfigurations {len(records)}, put out by the gate {sum(1 for r in records if r.get('out'))}, scored {len({r['config'] for r, _, _ in rows})}")
    print(f"{'kind of rule / rewrite':<34} {'n':>6} {'closest':>8} {'mean gain':>10} {'mean vs static':>15}  closest configuration")
    for rewrite in REWRITES:
        for kind in dict.fromkeys(RULE_KINDS.values()):
            picked = [(r, v) for r, name, v in rows if name == rewrite and RULE_KINDS[r["rule"]] == kind]
            if not picked:
                continue

            best = min(picked, key=lambda x: x[1]["distance"])
            gains = [v["gain"] for _, v in picked if "gain" in v]
            versus = [static[r["program"], r["unit"], rewrite] - v["distance"] for r, v in picked if (r["program"], r["unit"], rewrite) in static]
            mean_gain = f"{statistics.fmean(gains):+.2f}" if gains else "-"
            mean_versus = f"{statistics.fmean(versus):+.2f}" if versus and kind != "static" else "-"
            print(f"{kind + ' / ' + rewrite:<34} {len(picked):>6} {best[1]['distance']:>8.2f} {mean_gain:>10} {mean_versus:>15}  {best[0]['config']}")


def print_report(records: list[dict]) -> None:
    """Family -> measures in range (max), gain over the null (max, mean, how many MARGIN or more), the best configuration."""
    rows = [(r, name, v) for r in records if "variants" in r for name, v in r["variants"].items() if v.get("gain") is not None]
    print(f"\nconfigurations {len(records)}, put out by the counts {sum(1 for r in records if r.get('out'))}, measured with a null {len({r['config'] for r, _, _ in rows})}")
    families = [("no state (static), no rewrite", lambda r, n: r["rule"] == "static" and n == "none")]
    for kind in ("char", "word", "quarter_char", "quarter_word", "item", "glyph", "length", "letter"):
        families.append((f"state {kind}, no rewrite", lambda r, n, kind=kind: RULE_KINDS[r["rule"]] == kind and n == "none"))
    for rewrite in REWRITES[1:]:
        families.append((f"{rewrite}, no state", lambda r, n, rewrite=rewrite: r["rule"] == "static" and n == rewrite))
        families.append((f"{rewrite}, with state", lambda r, n, rewrite=rewrite: r["rule"] != "static" and n == rewrite))
    for unit in UNITS:
        families.append((f"unit {unit}, any rule and rewrite", lambda r, n, unit=unit: r["unit"] == unit))
    print(f"{'family':<40} {'n':>6} {'max in':>7} {'max gain':>9} {'mean gain':>10} {'gain>=' + str(MARGIN):>8}  best")
    for title, chosen in families:
        picked = [(r, n, v) for r, n, v in rows if chosen(r, n)]
        if not picked:
            print(f"{title:<40} {0:>6}")
            continue
        best = max(picked, key=lambda x: (x[2]["gain"], x[2]["inside"]))
        gains = [v["gain"] for _, _, v in picked]
        print(f"{title:<40} {len(picked):>6} {max(v['inside'] for _, _, v in picked):>7} {max(gains):>+9d} {sum(gains) / len(gains):>+10.2f} {sum(g >= MARGIN for g in gains):>8}  {best[0]['config']} / {best[1]}: {best[2]['inside']}/36, null {best[2]['null_inside']}")


def load(args: argparse.Namespace, started_at: str) -> list[dict]:
    if not args.checkpoint:
        return []
    lamac.pull_checkpoint(args.checkpoint)
    lamac.yield_to_holder(args.checkpoint, started_at)
    return json.loads(args.checkpoint.read_text()).get("records", []) if args.checkpoint.exists() else []


def save(path: Path, records: list[dict], finished: bool, started_at: str, force: bool = False) -> None:
    """As lamac_sito.save: into the store at most once a minute, onto the disk at the end, on a stop, or without a store."""
    force = force or finished or lamac.remote_store() is None
    if not lamac.push_due(path.stem, force):
        return
    lamac.yield_to_holder(path, started_at)
    data = json.dumps({"records": records, "finished": finished}, ensure_ascii=False).encode()
    tmp = path.with_suffix(".tmp")
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_bytes(data)
    tmp.replace(path)
    lamac.push_checkpoint_bytes(path.stem, data, force=True)


def write_status(args: argparse.Namespace, k: int, n: int, current: str, run_started: float, run_done: int, records: list[dict]) -> None:
    """lamac_status/<job>.txt in the head form the overview reads, and the best gain so far."""
    now = time.time()
    speed = run_done / max(1e-9, now - run_started)
    left = f"{(n - k) / speed / 60:.0f} min" if run_done else "?"
    head = f"{args.checkpoint.stem} @{lamac.machine_name()}  sitostav {k}/{n} {current}  {100 * k / max(1, n):.0f}%  {speed:,.3f} conf/s  left {left}  running {(now - run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    gains = [(v["gain"], r["config"], name) for r in records for name, v in r.get("variants", {}).items() if v.get("gain") is not None]
    best = max(gains, default=None)
    verdict = "nothing judged yet"
    if best:
        gain = f"{best[0]:+d} measures" if isinstance(best[0], int) else f"{best[0]:+.2f} in distance"
        verdict = f"best so far: {best[1]} / {best[2]}, gain {gain} over the null"
    lamac.put_status(args.checkpoint.stem, f"{head}\n{verdict}\n", args.status_dir, force=k >= n)


def write_sample() -> None:
    """The 200 programs of sito_check (random.Random(0).sample of the v1 list, the plant left out), one per line."""
    path = sito.programs_file(SAMPLE_SOURCE)
    lines = path.read_text().splitlines()
    picked = []
    for line in random.Random(0).sample(lines, PROGRAMS):
        d = json.loads(line)
        prog = wp.Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d.get("path2") is not None else None, d.get("emit2"), d.get("join", "cat"))
        if str(prog) != "k2 below proj_below":
            picked.append(str(prog))
    if PLANT_PROGRAM not in picked:
        picked.append(PLANT_PROGRAM)
    data = "".join(json.dumps({"program": p}) + "\n" for p in picked).encode()
    SAMPLE.write_bytes(data)
    print(f"{len(picked)} programs into {SAMPLE}")
    api = lamac.remote_store()
    if api is not None:
        api.kv_put_bytes(f"{sito.STORE_PROGRAMS}/{SAMPLE.name}.gz", gzip.compress(data), "application/gzip")
        api.kv_put(f"{sito.STORE_PROGRAMS}/{SAMPLE.stem}.meta", {"sha256": hashlib.sha256(data).hexdigest(), "programs": len(picked)})
        print(f"   uploaded to {sito.STORE_PROGRAMS}/{SAMPLE.name}.gz")


def write_jobs(args: argparse.Namespace) -> None:
    if args.measure == "fingerprints":
        shards = args.shards if args.shards != SHARDS else FP_SHARDS
        head = f"sito_stateful: --measure fingerprints{' --fixed-start' if args.fixed_start else ''} --lang {args.lang}"
        lines = [f"{head} --control --plant-rule {FP_PLANT_RULE}"] + [f"{head} --shard {k} --shards {shards}" for k in range(shards)]
        FP_JOBS.write_text(f"# sito_stateful.py --measure fingerprints ({FP_VERSION}): the control first, then the shards (programs x rules, unit word, all rewrites and nulls inside)\n" + "\n".join(lines) + "\n")
        print(f"{len(lines)} job lines into {FP_JOBS}")
        return

    lines = [f"sito_stateful: --control --lang {args.lang}"] + [f"sito_stateful: --shard {k} --shards {args.shards} --lang {args.lang}" for k in range(args.shards)]
    JOBS.write_text("# sito_stateful.py: the control and the shards (programs x rules x units, all rewrites and nulls inside)\n" + "\n".join(lines) + "\n")
    print(f"{len(lines)} job lines into {JOBS}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=SHARDS)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--measure", choices=("sieve", "fingerprints"), default="sieve", help="score by the 36 measures (sieve) or by the fingerprints of the mechanism")
    p.add_argument("--fixed-start", action="store_true", help="fingerprints: every line starts at turn 0 (the start line of the wheel), not at its paragraph's offset plus a click per line")
    p.add_argument("--control", action="store_true", help="the planted stateful cipher: found among programs and rules, then against the manuscript")
    p.add_argument("--plant-program", default=PLANT_PROGRAM)
    p.add_argument("--plant-rule", default=PLANT_RULE)
    p.add_argument("--control-programs", type=int, default=0, help="a smaller control: this many programs under the plant rule (0 = all)")
    p.add_argument("--control-rules", type=int, default=0, help="a smaller control: static, the plant rule and this many other rules for the plant program (0 = all)")
    p.add_argument("--report", nargs="+", default=None, metavar="CHECKPOINT")
    p.add_argument("--write-sample", action="store_true")
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


if __name__ == "__main__":
    main()
