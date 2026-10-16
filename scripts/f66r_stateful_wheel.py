"""
A STATEFUL wheel cipher tried on the inscription of f66r, where Latin letters stand under a Voynich inscription
(RemoteFox, 16 Oct 2026). The sieve, the theory breaker, the homophone sieve and the reverse solver all ran the
stateless model (a letter is one item, the wheel turned once per page or line); that model cannot write this
inscription (docs/studie/f66r_a_latinsky_napis.md: `e` would have to write both the end of `daiin` and a piece
inside `otcheo` and `chty`). Here the wheel may turn WHILE the scribe writes.

Question  Under which configurations (input ring x start turn x turning rule x program) does the Latin `u en mue
          clef` encipher to the inscription `otcheodaiin chty ykeeschem` (ZL <f66r.82,@Lx>, `g` = `m`; the last word
          is uncertain, `ykeischem` is the second target), and do more configurations do so on the wheel of f57v
          than on a shuffled wheel or for a random target? For the configurations that compose it, does the key
          they force decode the 32 lines of f66r into a language?
Canon     everything is compared in the alphabet of the wheel (remotefox/remotefox_abeceda.md): `ch`, `sh` -> `e e`
          (sh is ch's free variant), `cth ckh cph cfh` -> e + gallows + e, the family of `a` (`aiin ain air aiir
          ar al am`) is one glyph each, `g` -> `m`, bare `h`, `c`, `I` -> `e`, numbered signs (@169; ...) one glyph.
          The same canon is applied to the wheel's items, the inscription, the manuscript lines and the nulls.
Device    wheel_programs.Wheel (rings of f57v_prstence.tsv); the inner wheel (rings 3, 4) turns at the cut 2/3 by
          clicks of 360/68 degrees. A rotating device needs the full circle: 68 turns, not the 17 of the stateless
          sieve. --cuts 23+12 / 23+34 adds a second cut whose setting is fixed for the run (--second-turn,
          0..67): the parameter of the second round; this run uses cut 2/3 only.
Program   a start ring (2 or 4: the ring the Latin letters sit on), a path of 0 to 5 moves (below above opposite
          quarter facing next prev twin) and one emit (whole half1 half2 sign first2/3 last2/3 proj_above/below).
          Paths are enumerated breadth first and merged by where they lead (start item x turn -> position);
          programs are merged by what they write (start item x turn -> piece). Two-branch programs (cat, or) are
          not in this family: their pairs over five-move branches are ~10^11 (see the space section of the run).
Rules     the turn and the input position evolve letter by letter, each rule a deterministic sequence given the
          text: static (stateless control); +k clicks after every letter (k = 1..67); +k after every Latin word
          (k = 1..67, word mode only); the input walks a quarter of its ring after every letter or every word
          (the wheel set once per line, then round ring 2 by 90 degrees); +/- (index of the item just used + 1);
          +/- the row place (1..17) of the last glyph written, 0 off the row; +/- the length of the piece just
          written; +/- the alphabet index of the plaintext letter (autokey).
Key       never enumerated: step 1 is a constraint search. Letters are taken in order; a letter already keyed must
          write, at the current turn, the next piece of the target; a new letter tries every free item whose piece
          at that turn is the next piece of the target (pieces up to the length of the rest). Same letter = same
          item (--homophones 2: up to two items per letter); different letters = different items. --mute: a letter
          may write nothing (its item is empty at that turn), as lamac_sito.encipher drops it.
Input     `uenmueclef` merged (no word rules), and `u en mue clef` by words: the target's word boundaries
          (otcheodaiin | chty | ykeeschem) must fall on Latin word boundaries and no piece may cross them.
Nulls     (wheel) the same programs (by start, path, emit) on lamac_sito.shuffled_wheel, 3 seeds; (target) the
          real wheel against targets of five manuscript words (paragraph text, careful layer, canon) with the
          canonical lengths of the inscription's five words, grouped 2 + 1 + 2 like it. The verdict of step 1 is
          the manuscript's count against the nulls', never the bare count.
Control   (plant) a known configuration enciphers the Latin into a synthetic target and a short French text into
          lines; step 1 must list the planted configuration, steps 2 and 3 must decode French. tests/ checks it.
Step 2    for a composing configuration: the key of `u e n m c l f` is known, the rest of the alphabet is free.
          Every line (canon, spaces dropped, its start turn free) is parsed into items (capped); the free items get
          letters by annealing under Language(lang).bits on the best parse of each line.
Step 3    bits per letter of the decoded text under ofr, frm, latin against the same decoding on the nulls.
Merges    sh -> ch, the canon above; nothing else (no t/k, p/f merge: the target and the wheel are read as written).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_stateful_wheel.py space > f66r_stateful_wheel_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_stateful_wheel.py plant >> f66r_stateful_wheel_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_stateful_wheel.py step1 --every 400 >> f66r_stateful_wheel_run.txt
Shard of the full step 1 (queue): step1 --every 1 --shard K --shards N --ring 2 [--cuts 23+12 --second-turn T]
"""

from __future__ import annotations

import re
import sys
import math
import time
import random
import hashlib
import argparse
import itertools
import numpy as np
from pathlib import Path
from dataclasses import field
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import lamac_sito  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import wheel_programs as wp  # noqa: E402
from language_model import Language  # noqa: E402

LATIN = "u en mue clef"
TARGETS = {"ykeeschem": "otcheodaiin chty ykeeschem", "ykeischem": "otcheodaiin chty ykeischem"}
INSCRIPTION_WORDS = ("otcheo", "daiin", "chty", "ykees", "chem")
DROPPED = frozenset({"q"})
PAPER = Path(__file__).resolve().parent.parent / "remotefox" / "remotefox_f66r_alt_prepis.md"
FULL_TURNS = 68
MAX_MOVES = 5
INPUT_RINGS = (2, 4)
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "@169;", "t", "r", "@170;", "@171;", "y", "e", "@172;")
ROW_PLACE = {g: i + 1 for i, g in reversed(list(enumerate(ROW)))} | {"p": 9}
CANON_TOKEN = re.compile(r"@\d+;|a(?:i+[nr]|[rlm])|.")
SOLUTIONS_CAP = 20
ANNEAL_STEPS = 5000
LANGS = ("ofr", "frm", "latin")
PLANT = {"ring": 2, "path": ("below",), "emit": "whole", "rule": "char+17", "seed": 3}
PLANT_FRENCH = "li rois a son castel vint et dist a ses barons que la terre est sa"

Word = tuple[str, ...]


def main() -> None:
    global DROPPED, SOLUTIONS_CAP
    args = parse_args()
    DROPPED = frozenset() if args.keep_q else frozenset({"q"})
    SOLUTIONS_CAP = args.keys_cap
    started = time.time()
    if args.command == "space":
        report_space(args)
    elif args.command == "plant":
        report_plant(args)
    elif args.command == "rosetta":
        report_rosetta(args)
    elif args.command == "parallel":
        report_parallel(args)
    else:
        report_page_key(args)
    print(f"\nruntime {time.time() - started:.0f} s", flush=True)


def report_space(args) -> None:
    """The size of the space: programs (distinct tables), rules, starts, input rings; nothing is solved."""
    grid = Grid(wp.Wheel(kolo.load_rings()), args.cuts, args.second_turn)
    print(f"== space: cut {args.cuts}, {FULL_TURNS} turns, paths up to {args.max_moves} moves")
    total_programs = 0
    for ring in INPUT_RINGS:
        started = time.time()
        paths = grid.paths(ring, args.max_moves)
        programs = grid.programs(ring, args.max_moves)
        alive = {t: sum(1 for path, emit in programs if grid.program(ring, path, emit).writes(t)) for t in TARGETS}
        total_programs += len(programs)
        print(
            f"ring {ring}: {len(grid.ring_items(ring))} items, {len(paths)} distinct paths, {len(paths) * len(wp.EMITS)} path x emit,"
            f" {len(programs)} distinct tables; writing a first piece of the target at some turn: " + ", ".join(f"{t} {a}" for t, a in alive.items()) + f" ({time.time() - started:.0f} s)"
        )
    for mode in ("merged", "words"):
        rules = rules_for(mode)
        print(f"rules ({mode}): {len(rules)}: {', '.join(r.name for r in rules[:3])} ... {', '.join(r.name for r in rules[-6:])}")
        print(f"configurations ({mode}) = programs {total_programs} x rules {len(rules)} x starts {FULL_TURNS} = {total_programs * len(rules) * FULL_TURNS:.3g} per target")
    pairs = total_programs * total_programs
    print(f"two-branch programs over these branches (cat, or): ~{2 * pairs / 2:.2g}: not enumerated")
    if args.cuts != "23":
        print(f"second cut {args.cuts}: x {FULL_TURNS} settings of the second cut (--second-turn), one shard each")


def report_plant(args) -> None:
    """The planted control: steps 1, 2 and 3 on a configuration we chose."""
    wheel = wp.Wheel(kolo.load_rings())
    grid = Grid(wheel, "23", 0)
    lang = Language("ofr", "medieval")
    plant = make_plant(grid, lang, PLANT)
    print(f"== plant: ring {plant.ring}, program {plant.program.code}, rule {plant.rule.name}, start {plant.start}")
    print(f"key {format_key(plant.key)}")
    print(f"synthetic target {' '.join(''.join(w) for w in plant.target_groups)}")
    rng = random.Random(PLANT["seed"])
    others = [grid.program(plant.ring, path, emit) for path, emit in rng.sample(grid.programs(plant.ring, 2), 40)]
    programs = [plant.program] + [p for p in others if p.code != plant.program.code]
    rules = rules_for("merged")
    hits = search(grid, programs, rules, LATIN, plant.target_groups, "merged", args)
    found = [h for h in hits if h.program.code == plant.program.code and h.rule.name == plant.rule.name and h.start == plant.start]
    print(f"step 1 over {len(programs)} programs x {len(rules)} rules x {FULL_TURNS} starts: {len(hits)} composing configurations; planted {'FOUND' if found else 'MISSED'}")
    if not found:
        return

    hit = found[0]
    known = [k for k in hit.keys if all(k[l] == plant.key[l] for l in k)]
    print(f"keys of the planted configuration: {len(hit.keys)}, the planted one among them: {bool(known)}")
    decoded = decode(hit.program, hit.rule, known[0] if known else hit.keys[0], plant.lines, lang, random.Random(1), args.anneal)
    print_decoded(decoded, plant.plain_lines, lang)


def report_rosetta(args) -> None:
    """Step 1 on a sample of programs: the manuscript against the shuffled wheels and the random targets."""
    wheel = wp.Wheel(kolo.load_rings())
    grid = Grid(wheel, args.cuts, args.second_turn)
    rings = (args.ring,) if args.ring else INPUT_RINGS
    print(f"== step 1: cut {args.cuts} (second cut at {args.second_turn}), every {args.every}th program, shard {args.shard}/{args.shards}, mute {args.mute}, homophones {args.homophones}")
    print("prediction (written before the run): the stateful rules compose the inscription under some configurations on the wheel,")
    print("  but as often on the shuffled wheels and for random targets of the same lengths: the count does not separate them.")
    samples = {ring: sample_programs(grid, ring, args) for ring in rings}
    null_grids = [Grid(lamac_sito.shuffled_wheel(wheel, random.Random(seed)), args.cuts, args.second_turn) for seed in range(1, args.null_wheels + 1)]
    random_targets = random_target_groups(args.null_targets, random.Random(args.seed))
    for mode in ("merged", "words"):
        rules = rules_for(mode)
        for ring, programs in samples.items():
            rows = []
            for name, groups in [(n, target_groups(t)) for n, t in TARGETS.items()]:
                started = time.time()
                hits = search(grid, programs, rules, LATIN, groups, mode, args)
                rows.append((f"manuscript {name}", hits, time.time() - started))
                for k, null_grid in enumerate(null_grids, start=1):
                    null_programs = [null_grid.program(p.ring, p.path, p.emit) for p in programs]
                    rows.append((f"  shuffled wheel {k}", search(null_grid, null_programs, rules, LATIN, groups, mode, args), None))
            for k, groups in enumerate(random_targets, start=1):
                rows.append((f"random target {k} {' '.join(''.join(w) for w in groups)}", search(grid, programs, rules, LATIN, groups, mode, args), None))
            n_configs = len(programs) * len(rules) * FULL_TURNS
            print(f"\n-- {mode}, input ring {ring}: {len(programs)} programs x {len(rules)} rules x {FULL_TURNS} starts = {n_configs:,} configurations per target")
            for label, hits, seconds in rows:
                print(
                    f"{label:<60} {len(hits):>6} configs {len({h.program.code for h in hits}):>5} programs {len({h.rule.name for h in hits}):>4} rules"
                    + (f"  ({seconds:.0f} s, {seconds / n_configs * 1e6:.1f} us/config)" if seconds else "")
                )
            for label, hits, _ in rows[:1] + rows[1 + args.null_wheels : 2 + args.null_wheels]:
                for h in hits[: args.show]:
                    print(f"   {label.split()[1]}: {h.program.code:<40} {h.rule.name:<10} start {h.start:>2} keys {len(h.keys)}: {format_key(h.keys[0])}")
            print_rule_table(rows, args.null_wheels)
            manuscript_hits = [h for label, hits, _ in rows if label.startswith("manuscript") for h in hits]
            if manuscript_hits:
                price_step2(manuscript_hits, args)


def report_parallel(args) -> None:
    """
    Parallel Line Hypothesis: the two lines of a block are one sentence enciphered from two start turns. A pair
    passes a program and rule when ONE sequence of key items writes line A from some start and line B from some
    other start (no key, no language). Pairs whose word counts differ by more than 1 and the short lines of
    2 to 3 words are left out; the null pairs come from different blocks with the same word-count difference.
    """
    wheel = wp.Wheel(kolo.load_rings())
    grid = Grid(wheel, args.cuts, args.second_turn)
    blocks = paper_blocks()
    pairs, null_pairs, by_difference = parallel_pairs(blocks, random.Random(args.seed))
    rules = [r for r in rules_for("merged") if r.kind != "letter"]
    print(f"== Parallel Line Hypothesis: {len(blocks)} blocks, {sum(len(b) for _, b in blocks)} lines (paper transcription)")
    print(
        "pairs inside blocks by difference of word counts: "
        + ", ".join(f"{d}: {n}" for d, n in sorted(by_difference.items()))
        + f"; kept (difference <= 1, both lines over 3 words): {len(pairs)}; null pairs: {len(null_pairs)}"
    )
    print("prediction: one item sequence for both lines is strict (study b: ~15 bits a column); the manuscript passes as rarely as the null.")

    lang = Language("ofr", "medieval")
    plant = make_plant(grid, lang, PLANT)
    sentence = plant.plain_lines[0] + plant.plain_lines[1]
    starts = [s for s in range(FULL_TURNS) if s % 17 == plant.start % 17][:2]
    twice = [line_of(encipher(grid, plant.program, plant.rule, plant.key, sentence, s, frozenset())) for s in starts]
    started = time.time()
    passed = shared_sequence(plant.program, plant.rule, twice[0], twice[1])
    print(f"plant: '{sentence}' under {plant.program.code}, {plant.rule.name}, starts {starts}: {'PASSED' if passed else 'FAILED'} ({time.time() - started:.1f} s)")

    null_grid = Grid(lamac_sito.shuffled_wheel(wheel, random.Random(1)), args.cuts, args.second_turn)
    for ring in (args.ring,) if args.ring else INPUT_RINGS:
        progs = sample_programs(grid, ring, args)
        started = time.time()
        counts: Counter[str] = Counter()
        n = 0
        for prog in progs:
            null_prog = null_grid.program(prog.ring, prog.path, prog.emit)
            for rule in rules[:: args.rule_every]:
                n += 1
                counts["manuscript"] += sum(shared_sequence(prog, rule, a, b) for a, b in pairs)
                counts["null pairs"] += sum(shared_sequence(prog, rule, a, b) for a, b in null_pairs)
                counts["shuffled wheel"] += sum(shared_sequence(null_prog, rule, a, b) for a, b in pairs)
        seconds = time.time() - started
        print(
            f"input ring {ring}: {len(progs)} programs x {len(rules[:: args.rule_every])} rules = {n} (program, rule); passing pairs: "
            + ", ".join(f"{k} {v}" for k, v in counts.items())
            + f"  ({seconds:.0f} s, {seconds / max(n, 1) / 3 * 1000:.1f} ms per (program, rule) and text of {len(pairs)} pairs)"
        )


def report_page_key(args) -> None:
    """
    Page Key Hypothesis: one program, one rule and one key for all 32 lines of f66r, every line its own start
    turn. The gate (no key): how many lines can be written at all; the judge: the plant decoded with a free key
    against the same plant with its letters shuffled before enciphering (the null of the judge).
    """
    wheel = wp.Wheel(kolo.load_rings())
    grid = Grid(wheel, args.cuts, args.second_turn)
    lines = [line for _, block in paper_blocks() for line in block]
    canon_lines = [line_canon(line) for line in lines]
    rules = [r for r in rules_for("merged") if r.kind != "letter"]
    print(f"== Page Key Hypothesis: {len(lines)} lines, {sum(map(len, lines))} words, {sum(map(len, canon_lines))} glyphs in the canon (paper transcription)")
    print("prediction: the gate (every line writable from some start) passes as often on the shuffled wheel and on lines of shuffled words;")
    print("  the judge decodes the plant only when it is long enough (unicity ~75-85 letters a key; the page holds ~350 to 600 letters).")

    rng = random.Random(args.seed)
    words = [w for line in lines for w in line]
    rng.shuffle(words)
    shuffled_lines, at = [], 0
    for line in lines:
        shuffled_lines.append(line_canon(words[at : at + len(line)]))
        at += len(line)
    null_grid = Grid(lamac_sito.shuffled_wheel(wheel, random.Random(1)), args.cuts, args.second_turn)
    for ring in (args.ring,) if args.ring else INPUT_RINGS:
        progs = sample_programs(grid, ring, args)
        started = time.time()
        full: Counter[str] = Counter()
        most: Counter[str] = Counter()
        n = 0
        for prog in progs:
            null_prog = null_grid.program(prog.ring, prog.path, prog.emit)
            for rule in rules[:: args.rule_every]:
                n += 1
                for label, program, text in (("manuscript", prog, canon_lines), ("shuffled words", prog, shuffled_lines), ("shuffled wheel", null_prog, canon_lines)):
                    ok = writable_lines(program, rule, text)
                    full[label] += ok == len(text)
                    most[label] = max(most[label], ok)
        seconds = time.time() - started
        print(
            f"input ring {ring}: {len(progs)} programs x {len(rules[:: args.rule_every])} rules = {n}; all {len(lines)} lines writable: "
            + ", ".join(f"{k} {v}" for k, v in full.items())
            + "; most lines: "
            + ", ".join(f"{k} {v}" for k, v in most.items())
            + f"  ({seconds:.0f} s, {seconds / max(n, 1) / 3 * 1000:.0f} ms per (program, rule) and text)"
        )

    lang = Language("ofr", "medieval")
    for n_letters in args.judge_letters:
        report_judge(grid, lang, n_letters, args)


def report_judge(grid: Grid, lang: Language, n_letters: int, args) -> None:
    """The plant of n letters in lines of 8 to 12, decoded with a free key; null = its letters shuffled first."""
    rng = random.Random(args.seed)
    text = "".join(lang.control(n_letters, rng))
    shuffled = list(text)
    rng.shuffle(shuffled)
    for label, plain in (("plant", text), ("plant, letters shuffled", "".join(shuffled))):
        plant = make_plant(grid, lang, dict(PLANT, text=plain))
        started = time.time()
        decoded = decode(plant.program, plant.rule, {}, plant.lines, lang, random.Random(1), args.anneal)
        seconds = time.time() - started
        right = sum(a == b for t, s in zip(decoded.texts, plant.plain_lines) for a, b in zip(t, s))
        print(
            f"judge, {label}, {len(plant.lines)} lines, {sum(map(len, plant.plain_lines))} letters: decoded {decoded.bits:.2f} bits a letter (plain {lang.bits(list(plain)):.2f}),"
            f" letters right {right}; {args.anneal} annealing steps in {seconds:.0f} s ({seconds / max(args.anneal, 1) * 1000:.0f} ms a step)"
        )


def paper_blocks() -> list[tuple[str, list[list[str]]]]:
    """The blocks of f66r from RemoteFox's paper transcription: (word of the left column, lines as EVA words)."""
    body = PAPER.read_text().split("```", 2)[1]
    blocks: list[tuple[str, list[list[str]]]] = []
    for raw in body.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        tokens = raw.split()
        if not raw[0].isspace():
            blocks.append((tokens[0], []))
            tokens = tokens[1:]
        words = [w for t in tokens[1:] for w in paper_word(t).split(",") if w]
        if words:
            blocks[-1][1].append(words)
    return blocks


def paper_word(token: str) -> str:
    """`(ch)` -> ch, `{a/b}` -> a (the first reading), `|p|` dropped; commas stay (uncertain spaces)."""
    token = token.replace("|p|", "")
    token = re.sub(r"\{([^/}]*)/[^}]*\}", r"\1", token)
    return token.replace("(", "").replace(")", "")


def parallel_pairs(blocks: list, rng: random.Random) -> tuple[list[tuple[Word, Word]], list[tuple[Word, Word]], Counter]:
    """Pairs inside blocks (word counts within 1, lines over 3 words); null pairs across blocks with the same difference."""
    by_difference = Counter(abs(len(a) - len(b)) for _, block in blocks for a, b in itertools.combinations(block, 2))
    pairs, differences = [], []
    for _, block in blocks:
        for a, b in itertools.combinations(block, 2):
            if abs(len(a) - len(b)) <= 1 and min(len(a), len(b)) > 3:
                pairs.append((line_canon(a), line_canon(b)))
                differences.append(abs(len(a) - len(b)))

    lines = [(k, line) for k, (_, block) in enumerate(blocks) for line in block if len(line) > 3]
    across = [(a, b) for (ka, a), (kb, b) in itertools.combinations(lines, 2) if ka != kb]
    nulls = []
    for d in differences:
        a, b = rng.choice([pair for pair in across if abs(len(pair[0]) - len(pair[1])) == d])
        nulls.append((line_canon(a), line_canon(b)))
    return pairs, nulls, by_difference


def line_canon(words: list[str]) -> Word:
    """A line of the page in the canon, `q` dropped unless --keep-q (the canon does not reduce it; on the wheel it
    stands only inside `qokar`, so a line with `qo` could not be written by any program)."""
    return tuple(g for w in words for g in canon(w) if g not in DROPPED)


def line_of(pieces: list[Word]) -> Word:
    return tuple(g for piece in pieces for g in piece)


def shared_sequence(prog: Program, rule: Rule, a: Word, b: Word) -> bool:
    """One sequence of key items writes `a` from some start and `b` from another (search over the product)."""
    by_turn = prog.by_turn()
    longest = prog.longest()
    frontier = [(0, sa, 0, 0, sb, 0) for sa in range(FULL_TURNS) for sb in range(FULL_TURNS) if sa != sb]
    seen = set(frontier)
    while frontier:
        pa, ta, qa, pb, tb, qb = frontier.pop()
        if pa == len(a) and pb == len(b):
            return True
        if pa == len(a) or pb == len(b):
            continue

        row_b = prog.table[tb]
        for length in range(1, min(longest, len(a) - pa) + 1):
            piece_a = a[pa : pa + length]
            for used_a in by_turn[ta].get(piece_a, ()):
                for k_item in prog.key_items(used_a, qa):
                    used_b = prog.shifted(k_item, qb)
                    pid = row_b[used_b]
                    if pid < 0:
                        continue
                    piece_b = prog.grid.pieces[pid]
                    if b[pb : pb + len(piece_b)] != piece_b:
                        continue
                    ta2, qa2 = rule.advance(ta, qa, "", used_a, piece_a, False)
                    tb2, qb2 = rule.advance(tb, qb, "", used_b, piece_b, False)
                    to = (pa + length, ta2, qa2 % 4, pb + len(piece_b), tb2, qb2 % 4)
                    if to not in seen:
                        seen.add(to)
                        frontier.append(to)
    return False


def writable_lines(prog: Program, rule: Rule, lines: list[Word]) -> int:
    """Lines of the page that the program can write from some start under the rule (any key)."""
    return sum(1 for line in lines if line_lattice(prog, rule, line))


def price_step2(hits: list[Hit], args) -> None:
    """Step 2 timed on the first decodable hit: lattices of the 32 lines and a few annealing steps, then the price
    of ANNEAL_STEPS for every hit and every key it carries."""
    decodable = [h for h in hits if h.rule.kind != "letter"]
    if not decodable:
        return

    hit = decodable[0]
    lines = [line_canon(line) for _, block in paper_blocks() for line in block]
    lang = Language("ofr", "medieval")
    started = time.time()
    decoded = decode(hit.program, hit.rule, hit.keys[0], lines, lang, random.Random(1), args.decode_steps)
    seconds = time.time() - started
    per_step = seconds / max(args.decode_steps, 1)
    keys = sum(len(h.keys) for h in decodable)
    print(
        f"   step 2 timed on {hit.program.code} {hit.rule.name}: {seconds:.0f} s for lattices + {args.decode_steps} steps;"
        f" lines with a lettered path {sum(1 for t in decoded.texts if t)}/{len(lines)}; {len(decodable)} hits x keys = {keys} decodings"
        f" x {ANNEAL_STEPS} steps = {keys * ANNEAL_STEPS * per_step / 3600:.0f} core hours on this sample"
    )


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=("space", "plant", "rosetta", "parallel", "pagekey"))
    p.add_argument("--cuts", default="23", choices=tuple(lamac_sito.CUTS))
    p.add_argument("--second-turn", type=int, default=0)
    p.add_argument("--max-moves", type=int, default=MAX_MOVES)
    p.add_argument("--every", type=int, default=400)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--ring", type=int, default=0, choices=(0, 2, 4))
    p.add_argument("--mute", action="store_true")
    p.add_argument("--homophones", type=int, default=1, choices=(1, 2))
    p.add_argument("--null-wheels", type=int, default=3)
    p.add_argument("--null-targets", type=int, default=5)
    p.add_argument("--anneal", type=int, default=4000)
    p.add_argument("--show", type=int, default=5)
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--rule-every", type=int, default=1)
    p.add_argument("--keep-q", action="store_true")
    p.add_argument("--decode-steps", type=int, default=20)
    p.add_argument("--keys-cap", type=int, default=SOLUTIONS_CAP)
    p.add_argument("--judge-letters", type=int, nargs="*", default=[120, 400])
    return p.parse_args()


def canon(eva: str) -> Word:
    """An EVA string in the alphabet of the wheel (see the module docstring)."""
    text = eva.replace("g", "m")
    text = re.sub(r"c([ktpf])h", r"e\1e", text)
    text = text.replace("ch", "ee").replace("sh", "ee").replace("I", "e")
    text = re.sub(r"(?<!@)h", "e", text).replace("c", "e")
    return tuple(CANON_TOKEN.findall(text))


def target_groups(target: str) -> list[Word]:
    return [canon(w) for w in target.split()]


def random_target_groups(n: int, rng: random.Random) -> list[list[Word]]:
    """Five manuscript words with the canonical lengths of the inscription's five, grouped 2 + 1 + 2 like it."""
    lengths = [len(canon(w)) for w in INSCRIPTION_WORDS]
    by_length: dict[int, list[Word]] = {}
    for line in corpus.lines(("noise", "letters", "careful"), kind="P"):
        for w in line:
            c = canon("".join(w))
            by_length.setdefault(len(c), []).append(c)
    out = []
    for _ in range(n):
        words = [rng.choice(by_length[k]) for k in lengths]
        out.append([words[0] + words[1], words[2], words[3] + words[4]])
    return out


def sample_programs(grid: Grid, ring: int, args) -> list[Program]:
    codes = grid.programs(ring, args.max_moves)
    return [grid.program(ring, path, emit) for k, (path, emit) in enumerate(codes) if k % args.every == 0 and (k // args.every) % args.shards == args.shard]


def search(grid: Grid, programs: list[Program], rules: list[Rule], latin: str, groups: list[Word], mode: str, args) -> list[Hit]:
    """Every composing configuration (program x rule x start) with up to SOLUTIONS_CAP keys each."""
    letters = latin.replace(" ", "")
    word_ends = latin_word_ends(latin) if mode == "words" else frozenset()
    target = tuple(g for w in groups for g in w)
    bounds = frozenset(itertools.accumulate(len(w) for w in groups[:-1])) if mode == "words" else frozenset()
    pieces = target_pieces(target)
    hits = []
    for prog in programs:
        matches = prog.matches(target, pieces)
        if matches is None:
            continue
        for rule in rules:
            problem = Problem(prog, rule, letters, word_ends, target, bounds, matches, args.mute, args.homophones)
            for start in range(FULL_TURNS):
                if not matches[start][0] and not args.mute:
                    continue
                keys = problem.solve(start)
                if keys:
                    hits.append(Hit(prog, rule, start, keys))
    return hits


def latin_word_ends(latin: str) -> frozenset[int]:
    """Indices (in the merged letters) of the last letter of every Latin word."""
    return frozenset(itertools.accumulate(len(w) for w in latin.split())) - {0} if latin else frozenset()


def target_pieces(target: Word) -> dict[Word, list[int]]:
    """Every substring of the target with the positions where it starts."""
    out: dict[Word, list[int]] = {}
    for a in range(len(target)):
        for b in range(a + 1, len(target) + 1):
            out.setdefault(target[a:b], []).append(a)
    return out


def rules_for(mode: str) -> list[Rule]:
    rules = [Rule("static", "static", 0)]
    rules += [Rule(f"char+{k}", "char", k) for k in range(1, FULL_TURNS)]
    if mode == "words":
        rules += [Rule(f"word+{k}", "word", k) for k in range(1, FULL_TURNS)]
        rules.append(Rule("quarter/word", "quarter_word", 1))
    rules.append(Rule("quarter/char", "quarter_char", 1))
    for kind in ("item", "glyph", "length", "letter"):
        rules += [Rule(f"{kind}{'+' if sign > 0 else '-'}", kind, sign) for sign in (1, -1)]
    return rules


def make_plant(grid: Grid, lang: Language, spec: dict) -> Plant:
    """
    A configuration of our choosing: the program and rule of `spec` (a rule that cycles through few turns: ring 3
    has gaps, so a key writing every letter at every turn does not exist), the start class whose turns the most
    items write at, a random key on those items, the Latin enciphered into the synthetic target (one group per
    Latin word, `u en` together) and a French text cut into lines of 8 to 12 letters, every line with its own
    start turn drawn from the class.
    """
    rng = random.Random(spec["seed"])
    prog = grid.program(spec["ring"], spec["path"], spec["emit"])
    rule = next(r for r in rules_for("words") if r.name == spec["rule"])
    french = "".join(lang.fold_text(spec.get("text", PLANT_FRENCH)))
    letters = sorted(set(LATIN.replace(" ", "")) | set(french))
    cycle = FULL_TURNS // math.gcd(rule.step, FULL_TURNS)
    classes = {s: [i for i in range(prog.n_items) if all(prog.table[(s + k * rule.step) % FULL_TURNS][i] >= 0 for k in range(cycle))] for s in range(FULL_TURNS)}
    start = max(classes, key=lambda s: len(classes[s]))
    writing = classes[start]
    if len(writing) < len(letters):
        raise ValueError(f"{prog.code} under {rule.name} writes on {len(writing)} items at most, {len(letters)} letters needed")
    same_class = [s for s in range(FULL_TURNS) if classes[s] == writing]
    words = LATIN.split()
    sizes, at = [], 0
    while at < len(french):
        sizes.append(rng.randint(8, 12))
        at += sizes[-1]
    plain_lines = [french[a : a + n] for a, n in zip(itertools.accumulate([0] + sizes[:-1]), sizes)]
    starts = [rng.choice(same_class) for _ in plain_lines]
    key = {letter: (item,) for letter, item in zip(letters, rng.sample(writing, len(letters)))}
    pieces = encipher(grid, prog, rule, key, "".join(words), start, latin_word_ends(LATIN))
    lines = [encipher(grid, prog, rule, key, chunk, s, frozenset()) for chunk, s in zip(plain_lines, starts)]

    cuts = list(itertools.accumulate(len(w) for w in words))
    groups_by_word = [tuple(g for p in pieces[a:b] for g in p) for a, b in zip([0] + cuts[:-1], cuts)]
    groups = [groups_by_word[0] + groups_by_word[1], *groups_by_word[2:]]
    cipher_lines = [tuple(g for p in line for g in p) for line in lines]
    return Plant(spec["ring"], prog, rule, start, key, groups, plain_lines, cipher_lines)


def encipher(grid: Grid, prog: Program, rule: Rule, key: dict[str, tuple[int, ...]], letters: str, start: int, word_ends: frozenset[int]) -> list[Word]:
    """The pieces the configuration writes for `letters` (first item of every slot); () where it writes nothing."""
    turn, q, out = start, 0, []
    for t, letter in enumerate(letters):
        used = prog.shifted(key[letter][0], q)
        pid = prog.table[turn][used]
        piece = grid.pieces[pid] if pid >= 0 else ()
        out.append(piece)
        turn, q = rule.advance(turn, q, letter, used, piece, t + 1 in word_ends)
    return out


def decode(prog: Program, rule: Rule, known: dict[str, tuple[int, ...]], lines: list[Word], lang: Language, rng: random.Random, steps: int) -> Decoded:
    """
    Step 2: every line becomes a lattice of nodes (position in the line, turn, input walk) from any start turn,
    an edge per key item whose piece at the node's turn is the next stretch of the line, pruned to the nodes that
    reach the line's end. The known letters keep their items; every other item of the lattices carries one of the
    free letters (several items may carry the same letter: the homophonic relaxation of the one-item key, which
    otherwise leaves most lines without a lettered path), annealed by re-lettering or swapping items; the score is
    the Viterbi bits (bigram on the letter before) of the best path of every line, rescored only on the lines
    whose lattices hold a changed item; a line without a lettered path costs 8 bits a symbol of the line.
    """
    if rule.kind == "letter":
        raise ValueError("the autokey rule needs the letter of a free item before it can turn: not decodable here")

    lattices = [line_lattice(prog, rule, line) for line in lines]
    fixed = {item: letter for letter, items in known.items() for item in items}
    use = Counter(item for lat in lattices for edges in lat.values() for _, item in edges if item not in fixed)
    free_items = sorted(use)
    free_letters = sorted((c for c in lang.alphabet if c not in known), key=lambda c: -lang.uni[c])
    assign = {item: free_letters[k % len(free_letters)] for k, item in enumerate(sorted(free_items, key=lambda i: -use[i]))}
    lines_of: dict[int, set[int]] = {}
    for k, lat in enumerate(lattices):
        for edges in lat.values():
            for _, item in edges:
                lines_of.setdefault(item, set()).add(k)
    cost = Viterbi(lang)
    scored = [cost.best(lat, fixed | assign, len(line)) for line, lat in zip(lines, lattices)]
    current = sum(bits for bits, _ in scored)
    temperature = 3.0
    for step in range(steps if free_items else 0):
        proposal = dict(assign)
        a, b = rng.choice(free_items), rng.choice(free_items)
        if rng.random() < 0.5:
            proposal[a] = rng.choice(free_letters)
        else:
            proposal[a], proposal[b] = proposal[b], proposal[a]
        touched = lines_of.get(a, set()) | lines_of.get(b, set())
        letter_of = fixed | proposal
        rescored = {k: cost.best(lattices[k], letter_of, len(lines[k])) for k in touched}
        new = current + sum(rescored[k][0] - scored[k][0] for k in touched)
        if new <= current or rng.random() < math.exp((current - new) / max(temperature, 1e-3)):
            assign, current = proposal, new
            for k, value in rescored.items():
                scored[k] = value
        temperature = 3.0 * (1 - step / steps)
    texts = [text for _, text in scored]
    n_letters = sum(len(t) for t in texts)
    return Decoded(texts, current / max(n_letters, 1), [sum(len(e) for e in lat.values()) for lat in lattices])


def line_lattice(prog: Program, rule: Rule, line: Word) -> dict[tuple[int, int, int], list[tuple[tuple[int, int, int], int]]]:
    """Node (p, turn, q mod 4) -> edges (next node, key item); only nodes that reach the end of the line."""
    by_turn = prog.by_turn()
    longest = prog.longest()
    edges: dict[tuple[int, int, int], list[tuple[tuple[int, int, int], int]]] = {}
    frontier = [(0, s, 0) for s in range(FULL_TURNS)]
    seen = set(frontier)
    while frontier:
        node = frontier.pop()
        p, turn, q = node
        out = []
        for length in range(1, min(longest, len(line) - p) + 1):
            piece = line[p : p + length]
            for used in by_turn[turn].get(piece, ()):
                next_turn, next_q = rule.advance(turn, q, "", used, piece, False)
                to = (p + length, next_turn, next_q % 4)
                for k_item in prog.key_items(used, q):
                    out.append((to, k_item))
                if to not in seen:
                    seen.add(to)
                    frontier.append(to)
        edges[node] = out

    alive = {node for node in edges if node[0] == len(line)}
    changed = True
    while changed:
        changed = False
        for node, out in edges.items():
            if node not in alive and any(to in alive for to, _ in out):
                alive.add(node)
                changed = True
    return {node: [(to, k) for to, k in out if to in alive] for node, out in edges.items() if node in alive and node[0] < len(line)}


class Viterbi:
    """The best lettered path through a line lattice under the language's letter bigram."""

    def __init__(self, lang: Language):
        self.lang = lang
        self.bits: dict[tuple[str | None, str], float] = {}

    def cost(self, prev: str | None, letter: str) -> float:
        key = (prev, letter)
        if key not in self.bits:
            self.bits[key] = -math.log2(self.lang.prob(None, prev, letter))
        return self.bits[key]

    def best(self, lattice: dict, letter_of: dict[int, str], n_symbols: int) -> tuple[float, str]:
        if not lattice:
            return 8.0 * n_symbols, ""

        table: dict[tuple, dict[str | None, tuple[float, str]]] = {node: {None: (0.0, "")} for node in lattice if node[0] == 0}
        best = (8.0 * n_symbols, "")
        for node in sorted(lattice, key=lambda nd: nd[0]):
            here = table.get(node)
            if not here:
                continue
            for to, k_item in lattice[node]:
                letter = letter_of.get(k_item)
                if letter is None:
                    continue
                there = table.setdefault(to, {})
                for prev, (bits, text) in here.items():
                    new = bits + self.cost(prev, letter)
                    if letter not in there or new < there[letter][0]:
                        there[letter] = (new, text + letter)
        for node, cells in table.items():
            if node[0] != n_symbols:
                continue
            for bits, text in cells.values():
                if bits < best[0]:
                    best = (bits, text)
        return best


def print_decoded(decoded: Decoded, plain_lines: list[str] | None, lang: Language) -> None:
    print(f"step 2: lattice edges per line {decoded.parses}; decoded bits per letter (ofr, annealed objective) {decoded.bits:.2f}")
    for k, text in enumerate(decoded.texts):
        truth = f"   plain {plain_lines[k]}" if plain_lines else ""
        print(f"   {text or '(no parse)':<16}{truth}")
    stream = [c for t in decoded.texts for c in t]
    print("step 3: " + ", ".join(f"{g} {Language(g, 'medieval').bits(stream):.2f}" for g in LANGS) + " bits per letter of the decoded text")
    if plain_lines:
        plain = [c for t in plain_lines for c in t]
        hit = sum(a == b for t, s in zip(decoded.texts, plain_lines) for a, b in zip(t, s))
        print(f"   plain text: ofr {lang.bits(plain):.2f}; letters right {hit}/{len(plain)}")


def print_rule_table(rows: list, null_wheels: int) -> None:
    """Hits by rule family, manuscript (both targets) against the mean of the nulls."""
    families = ("static", "char", "word", "quarter_char", "quarter_word", "item", "glyph", "length", "letter")
    book = Counter(h.rule.kind for label, hits, _ in rows if label.startswith("manuscript") for h in hits)
    nulls = [label for label, _, _ in rows if not label.startswith("manuscript")]
    null = Counter(h.rule.kind for label, hits, _ in rows if not label.startswith("manuscript") for h in hits)
    print(
        "   by rule family (manuscript, both targets | mean of " + f"{len(nulls)} nulls): " + ", ".join(f"{f} {book[f]}|{null[f] / max(len(nulls), 1) * 2:.1f}" for f in families if book[f] or null[f])
    )


def format_key(key: dict[str, tuple[int, ...]]) -> str:
    return " ".join(f"{letter}={'/'.join(map(str, items))}" for letter, items in sorted(key.items()))


class Grid:
    """
    The wheel as tables over FULL_TURNS turns: every position (ring, item) is one index; a move is a table
    turn x position -> position, an emit a table turn x position -> piece id (canonical); -1 / `n` mean nothing.
    """

    def __init__(self, wheel: wp.Wheel, cuts: str, second_turn: int):
        self.wheel = wheel
        self.offset: dict[int, int] = {}
        self.positions: list[tuple[int, int]] = []
        for r in (1, 2, 3, 4):
            self.offset[r] = len(self.positions)
            self.positions += [(r, i) for i in range(len(wheel.rings[r]))]
        self.n = len(self.positions)
        self.turns = [turn_of(cuts, t, second_turn) for t in range(FULL_TURNS)]
        self.pieces: list[Word] = []
        self.piece_id: dict[Word, int] = {}
        self.moves = {m: self.move_table(m) for m in wp.MOVES}
        self.emits = {e: self.emit_table(e) for e in wp.EMITS}
        self._paths: dict[tuple[int, int], list[tuple[str, ...]]] = {}
        self._programs: dict[tuple[int, int], list] = {}
        self._walks: dict[tuple[int, int], tuple[list[int], dict[int, list[int]]]] = {}

    def ring_items(self, ring: int) -> range:
        return range(self.offset[ring], self.offset[ring] + len(self.wheel.rings[ring]))

    def move_table(self, name: str) -> np.ndarray:
        table = np.full((FULL_TURNS, self.n + 1), self.n, dtype=np.int64)
        for t, turn in enumerate(self.turns):
            for g, pos in enumerate(self.positions):
                to = self.wheel.move(pos, name, turn)
                if to is not None:
                    table[t, g] = self.offset[to[0]] + to[1]
        return table

    def emit_table(self, name: str) -> np.ndarray:
        table = np.full((FULL_TURNS, self.n + 1), -1, dtype=np.int64)
        for t, turn in enumerate(self.turns):
            for g, pos in enumerate(self.positions):
                text = self.wheel.emit(pos, name, turn)
                if text:
                    table[t, g] = self.intern(canon(text))
        return table

    def intern(self, piece: Word) -> int:
        if piece not in self.piece_id:
            self.piece_id[piece] = len(self.pieces)
            self.pieces.append(piece)
        return self.piece_id[piece]

    def paths(self, ring: int, max_moves: int) -> list[tuple[str, ...]]:
        """Distinct paths from the start ring, breadth first, merged by their map turn x start item -> position."""
        if (ring, max_moves) in self._paths:
            return self._paths[(ring, max_moves)]

        base = self.start_map(ring)
        seen = {digest(base)}
        out: list[tuple[str, ...]] = [()]
        frontier = [((), base)]
        for _ in range(max_moves):
            new = []
            for path, at in frontier:
                for m in wp.MOVES:
                    to = np.take_along_axis(self.moves[m], at, axis=1)
                    if (to == self.n).all():
                        continue
                    key = digest(to)
                    if key not in seen:
                        seen.add(key)
                        out.append(path + (m,))
                        new.append((path + (m,), to))
            frontier = new
        self._paths[(ring, max_moves)] = out
        return out

    def programs(self, ring: int, max_moves: int) -> list[tuple[str, ...] | str]:
        """Codes (path, emit) of the distinct tables of path x emit, in the order of the breadth first paths."""
        if (ring, max_moves) in self._programs:
            return self._programs[(ring, max_moves)]

        seen: set[bytes] = set()
        out = []
        for path in self.paths(ring, max_moves):
            at = self.path_map(ring, path)
            for emit in wp.EMITS:
                table = np.take_along_axis(self.emits[emit], at, axis=1)
                if (table < 0).all():
                    continue
                key = digest(table)
                if key not in seen:
                    seen.add(key)
                    out.append((path, emit))
        self._programs[(ring, max_moves)] = out
        return out

    def start_map(self, ring: int) -> np.ndarray:
        return np.tile(np.array(self.ring_items(ring), dtype=np.int64), (FULL_TURNS, 1))

    def path_map(self, ring: int, path: tuple[str, ...]) -> np.ndarray:
        at = self.start_map(ring)
        for m in path:
            at = np.take_along_axis(self.moves[m], at, axis=1)
        return at

    def program(self, ring: int, path: tuple[str, ...], emit: str) -> Program:
        """One program by its code, on this wheel (the null wheels run the codes sampled on the real one)."""
        table = np.take_along_axis(self.emits[emit], self.path_map(ring, path), axis=1)
        return Program(self, ring, path, emit, table.tolist())

    def walk(self, ring: int, q: int) -> tuple[list[int], dict[int, list[int]]]:
        """The input walk of q quarters on the start ring (ring 2: 17 items on; ring 4: the `quarter` move q times)
        as item -> item, with its inverse item -> key items."""
        key = (ring, q % 4)
        if key not in self._walks:
            n = len(self.wheel.rings[ring])
            forward = []
            for item in range(n):
                to = item
                for _ in range(q % 4):
                    to = (to + 17) % n if ring == 2 else self.wheel.move((ring, to), "quarter", 0)[1]
                forward.append(to)
            back: dict[int, list[int]] = {}
            for item, to in enumerate(forward):
                back.setdefault(to, []).append(item)
            self._walks[key] = (forward, back)
        return self._walks[key]


def digest(a: np.ndarray) -> bytes:
    return hashlib.blake2b(a.tobytes(), digest_size=16).digest()


def turn_of(cuts: str, t: int, second_turn: int):
    """The `turn` wheel_programs takes: an int at the cut 2/3 alone, a dict for a device cut twice."""
    if cuts == "23":
        return t
    return {(2, 3): t, lamac_sito.CUTS[cuts][1]: second_turn}


@dataclass
class Program:
    grid: Grid
    ring: int
    path: tuple[str, ...]
    emit: str
    table: list[list[int]]
    _matches: dict = field(default_factory=dict)

    @property
    def code(self) -> str:
        return f"k{self.ring} {' '.join(self.path) or '.'} {self.emit}"

    @property
    def n_items(self) -> int:
        return len(self.table[0])

    def writes(self, target: str) -> bool:
        first = target_groups(TARGETS[target])[0][0]
        return any(self.grid.pieces[pid][:1] == (first,) for pid in {pid for row in self.table for pid in row} if pid >= 0)

    def shifted(self, item: int, q: int) -> int:
        """The item the input walk of q quarters of the start ring reaches from key item `item`."""
        return self.grid.walk(self.ring, q)[0][item] if q % 4 else item

    def key_items(self, used: int, q: int) -> list[int]:
        """The key items whose walk of q quarters reaches `used` (one on ring 2; the nearest-item quarter of ring 4
        is not a bijection)."""
        return self.grid.walk(self.ring, q)[1].get(used, []) if q % 4 else [used]

    def matches(self, target: Word, pieces: dict[Word, list[int]]) -> list[list[list[tuple[int, int]]]] | None:
        """matches[turn][p] = (item, length) of every item whose piece at that turn is target[p:p + length]."""
        if target in self._matches:
            return self._matches[target]

        out = [[[] for _ in range(len(target) + 1)] for _ in range(FULL_TURNS)]
        any_match = False
        for turn in range(FULL_TURNS):
            row = self.table[turn]
            for item in range(self.n_items):
                pid = row[item]
                if pid < 0:
                    continue
                piece = self.grid.pieces[pid]
                for p in pieces.get(piece, ()):
                    out[turn][p].append((item, len(piece)))
                    any_match = True
        self._matches[target] = out if any_match else None
        return self._matches[target]

    def by_turn(self) -> list[dict[Word, list[int]]]:
        """For every turn, piece -> the items that write it."""
        if "by_turn" not in self._matches:
            rows = []
            for row in self.table:
                out: dict[Word, list[int]] = {}
                for item, pid in enumerate(row):
                    if pid >= 0:
                        out.setdefault(self.grid.pieces[pid], []).append(item)
                rows.append(out)
            self._matches["by_turn"] = rows
        return self._matches["by_turn"]

    def longest(self) -> int:
        return max((len(piece) for row in self.by_turn() for piece in row), default=1)


@dataclass(frozen=True)
class Rule:
    name: str
    kind: str
    step: int

    def advance(self, turn: int, q: int, letter: str, item: int, piece: Word, word_end: bool) -> tuple[int, int]:
        """The turn and the input walk after a letter that used `item` and wrote `piece`."""
        kind = self.kind
        if kind == "static":
            return turn, q
        if kind == "char":
            return (turn + self.step) % FULL_TURNS, q
        if kind == "word":
            return ((turn + self.step) % FULL_TURNS if word_end else turn), q
        if kind == "quarter_char":
            return turn, q + 1
        if kind == "quarter_word":
            return turn, q + (1 if word_end else 0)
        if kind == "item":
            return (turn + self.step * (item + 1)) % FULL_TURNS, q
        if kind == "glyph":
            return (turn + self.step * ROW_PLACE.get(piece[-1] if piece else "", 0)) % FULL_TURNS, q
        if kind == "length":
            return (turn + self.step * len(piece)) % FULL_TURNS, q
        if kind == "letter":
            return (turn + self.step * (ord(letter) - ord("a") + 1)) % FULL_TURNS, q
        raise ValueError(kind)


@dataclass
class Problem:
    """The constraint search of step 1 for one program and rule, from one start turn."""

    prog: Program
    rule: Rule
    letters: str
    word_ends: frozenset[int]
    target: Word
    bounds: frozenset[int]
    matches: list
    mute: bool
    homophones: int

    def solve(self, start: int) -> list[dict[str, tuple[int, ...]]]:
        self.found: list[dict[str, tuple[int, ...]]] = []
        self.step(0, 0, start, 0, {}, set())
        return self.found

    def step(self, t: int, p: int, turn: int, q: int, key: dict[str, tuple[int, ...]], used: set[int]) -> None:
        if len(self.found) >= SOLUTIONS_CAP:
            return
        if t == len(self.letters):
            if p == len(self.target):
                self.found.append(dict(key))
            return
        if p in self.bounds and t not in self.word_ends and t != 0:
            return

        letter = self.letters[t]
        word_end = t + 1 in self.word_ends
        own = key.get(letter, ())
        row = self.prog.table[turn]
        for k_item in own:
            used_item = self.prog.shifted(k_item, q)
            pid = row[used_item]
            if pid < 0:
                if self.mute:
                    self.go(t, p, turn, q, used_item, key, used, letter, word_end, None)
                continue
            piece = self.prog.grid.pieces[pid]
            if self.target[p : p + len(piece)] == piece and self.inside_group(p, len(piece)):
                self.go(t, p + len(piece), turn, q, used_item, key, used, letter, word_end, None)
        if len(own) >= self.homophones:
            return

        for used_item, length in self.matches[turn][p]:
            if not self.inside_group(p, length):
                continue
            for k_item in self.prog.key_items(used_item, q):
                if k_item not in used:
                    self.go(t, p + length, turn, q, used_item, key, used, letter, word_end, k_item)
        if self.mute:
            for used_item, pid in enumerate(row):
                if pid >= 0:
                    continue
                for k_item in self.prog.key_items(used_item, q):
                    if k_item not in used:
                        self.go(t, p, turn, q, used_item, key, used, letter, word_end, k_item)

    def inside_group(self, p: int, length: int) -> bool:
        """No piece crosses a word boundary of the target (word mode)."""
        return not self.bounds or not any(b in self.bounds for b in range(p + 1, p + length))

    def go(self, t: int, p: int, turn: int, q: int, item: int, key: dict, used: set[int], letter: str, word_end: bool, new_item: int | None) -> None:
        pid = self.prog.table[turn][item]
        piece = self.prog.grid.pieces[pid] if pid >= 0 else ()
        next_turn, next_q = self.rule.advance(turn, q, letter, item, piece, word_end)
        if new_item is None:
            self.step(t + 1, p, next_turn, next_q, key, used)
            return
        key[letter] = key.get(letter, ()) + (new_item,)
        used.add(new_item)
        self.step(t + 1, p, next_turn, next_q, key, used)
        used.discard(new_item)
        key[letter] = key[letter][:-1]
        if not key[letter]:
            del key[letter]


@dataclass
class Hit:
    program: Program
    rule: Rule
    start: int
    keys: list[dict[str, tuple[int, ...]]]


@dataclass
class Plant:
    ring: int
    program: Program
    rule: Rule
    start: int
    key: dict[str, tuple[int, ...]]
    target_groups: list[Word]
    plain_lines: list[str]
    lines: list[Word]


@dataclass
class Decoded:
    texts: list[str]
    bits: float
    parses: list[int]


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
