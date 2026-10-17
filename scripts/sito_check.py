"""
Does the sieve (lamac_sito.py, measures v3: both sides in the alphabet of the wheel) know the right program when it
sees one? Test 2 of the audit (docs/studie/e_audit_testu_lamacu.md); RemoteFox, 16 Oct 2026.

Unseen     the reference is the cipher of the program P (k2 below proj_below, cuts 2/3) of one window of the
           held-out Old French (plain seed 1) under a random key; its ranges from the text and its two halves, as the
           manuscript's come from B, B1 and B2. The sieve runs on another window (plain seed 2) with its own keys
           (two random and the one by use) and its own turns of every paragraph, over P and N random programs of
           the v1 list. P must come first by measures in range, MARGIN measures ahead of the next program and
           MARGIN over its null.
Shuffled   the same reference with its glyphs shuffled over the whole text (word lengths, lines and paragraphs
           kept): no program may be MARGIN over its null.
Manuscript the reference is half the manuscript, the even pages of B in the alphabet of the wheel, ranges from
           even, q0 and q2 (metrics.HELD_OUT). Control: the odd pages against it must fall in nearly everywhere.
           Then P and the same programs on Old French (plain seed 2): the measures in range against the null's.
Same       a program that writes exactly what P writes for every item and turn is P under another name: reported,
           and left out of the margin.
Prediction (written before the run): unseen, P near 30 of 36 and its null under 10, every other program under 15;
           shuffled, no gain of 3 or more; manuscript, odd pages 30 and more, P and the programs at their nulls
           (the sieve cannot see the manuscript, since a wheel cipher of Old French is not the manuscript).

Run from data/: PYTHONPATH=../scripts python ../scripts/sito_check.py > sito_check_run.txt
"""

from __future__ import annotations

import os
import json
import time
import random
import metrics
import argparse
import lamac_kolo as kolo
import lamac_sito as sito
import wheel_programs as wp
import canon_alphabet as canon
from pathlib import Path
from multiprocessing import get_context
from language_model import Language

PLANT = "k2 below proj_below"
CUTS = "23"
WORDS = 3000
MARGIN = 3
WORKERS = 3
PROGRAMS = 200
LIST = Path(os.environ.get("VOYNICH_PROGRAMS", Path.home() / "voynich_tables" / "wheel_programs_list.jsonl")).with_name("wheel_programs_list.jsonl")
SIEVE_ARGS = argparse.Namespace(cuts=CUTS, keys=2, homophones=1, choose="cycle", ratio=2.0, min_ratio=0.2)

SHARED: dict = {}


def main() -> None:
    args = parse_args()
    started = time.time()
    wheel = wp.Wheel(kolo.load_rings())
    lang = Language("ofr", "medieval")
    plant = sito.parse_program(PLANT)
    programs = [plant, *random_programs(args.programs, args.seed)]
    same = same_as(wheel, plant, programs[1:])
    plain = sito.plain_words(lang, WORDS, random.Random(2))
    print(f"{len(programs) - 1} random programs of {LIST.name} beside P = {PLANT}; writing what P writes: {', '.join(same) or 'none'}", flush=True)

    reference = cipher_reference(wheel, plant, lang, 1)
    unseen = sieve_all(wheel, programs, plain, reference)
    print_verdict("unseen text, reference = P's cipher of plain seed 1", unseen, same)

    shuffled = shuffled_reference(reference.text, random.Random(5))
    print_verdict("shuffled reference (glyphs of P's cipher shuffled over the text)", sieve_all(wheel, programs, plain, shuffled), same)

    even, control = manuscript_half()
    print(f"\nmanuscript half: even pages of B, {even.counts['words']} words counted, {len(even.bounds)} measures ranged; odd pages against it {control}/{len(even.bounds)} in range", flush=True)
    print_verdict("manuscript (even pages of B) as the reference", sieve_all(wheel, programs, plain, even), same)
    print(f"\nruntime {time.time() - started:.0f} s")


def random_programs(n: int, seed: int) -> list[wp.Program]:
    with LIST.open() as f:
        lines = f.readlines()
    out = []
    for line in random.Random(seed).sample(lines, n):
        d = json.loads(line)
        out.append(wp.Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d.get("path2") is not None else None, d.get("emit2"), d.get("join", "cat")))
    return [p for p in out if str(p) != PLANT]


def same_as(wheel: wp.Wheel, plant: wp.Program, programs: list[wp.Program]) -> set[str]:
    """The programs that write P's piece for every item of its start ring and every turn of the cut 2/3."""
    def table(prog: wp.Program) -> tuple:
        pieces = sito.Pieces(wheel, prog)
        return tuple(pieces.glyphs(i, t) for i in range(len(wheel.rings[prog.start])) for t in range(kolo.TURNS))

    mine = table(plant)
    return {str(p) for p in programs if p.start == plant.start and table(p) == mine}


def cipher_reference(wheel: wp.Wheel, prog: wp.Program, lang: Language, seed: int) -> sito.Reference:
    """P's cipher of the plain window of `seed` under a random key, as a reference (whole and halves)."""
    rng = random.Random(seed)
    plain = sito.plain_words(lang, WORDS, rng)
    key = sito.keys_for(wheel, prog, plain, 1, rng)[0]
    return reference_with_halves(sito.encipher(wheel, prog, sito.CUTS[CUTS], plain, key, rng))


def reference_with_halves(text: metrics.Text) -> sito.Reference:
    middle = len(text) // 2
    return sito.reference_of(text, [text, text[:middle], text[middle:]], WORDS)


def shuffled_reference(text: metrics.Text, rng: random.Random) -> sito.Reference:
    """The glyphs of the text shuffled over all of it, every word keeping its length and place."""
    glyphs = [g for paragraph in text for line in paragraph for w in line for g in w]
    rng.shuffle(glyphs)
    at = iter(glyphs)
    mixed = [[[tuple(next(at) for _ in w) for w in line] for line in paragraph] for paragraph in text]
    return reference_with_halves(mixed)


def manuscript_half() -> tuple[sito.Reference, int]:
    """The even pages of B as the reference (ranges from even, q0, q2), and how many measures of the odd pages fall in."""
    sample, pieces = metrics.HELD_OUT["even pages of B against the range of the odd pages"][0], ("even", "q0", "q2")
    texts = {piece: canon.text_to_wheel(metrics.sample_text(sito.STACK, piece, merged=False)) for piece in (*pieces, "odd")}
    reference = sito.reference_of(texts[sample], [texts[p] for p in pieces], WORDS)
    odd = metrics.measured(texts["odd"], reference.known)
    return reference, len(metrics.inside(odd, reference.bounds))


def sieve_all(wheel: wp.Wheel, programs: list[wp.Program], plain: list[str], reference: sito.Reference) -> list[dict]:
    """Every program through lamac_sito.sieve against `reference`, each with its own rng (the index of the program)."""
    jobs = list(enumerate(programs))
    # forkserver, not fork: a fork of the threaded pytest process inherited a held lock and the worker hung for ever (Pi, Python 3.13).
    with get_context("forkserver").Pool(WORKERS, initializer=share, initargs=(wheel, plain, reference)) as pool:
        return pool.map(sieve_one, jobs, chunksize=4)


def share(wheel: wp.Wheel, plain: list[str], reference: sito.Reference) -> None:
    SHARED.update(wheel=wheel, plain=plain, reference=reference)


def sieve_one(job: tuple[int, wp.Program]) -> dict:
    k, prog = job
    ref = SHARED["reference"]
    line = sito.sieve(SHARED["wheel"], prog, sito.CUTS[CUTS], SHARED["plain"], ref.counts, ref.bounds, ref.known, SIEVE_ARGS, random.Random(1000 + k))
    line["program"] = str(prog)
    return line


def verdict(records: list[dict], same: set[str]) -> dict:
    """P's place by measures in range among the programs with a verdict, its lead over the next one, and who is MARGIN over the null."""
    judged = [r for r in records if r.get("gain") is not None]
    mine = next(r for r in records if r["program"] == PLANT)
    others = [r for r in judged if r["program"] != PLANT and r["program"] not in same]
    best_other = max(others, key=lambda r: (r["inside"], r["gain"]), default=None)
    over = [r["program"] for r in judged if r["gain"] >= MARGIN and r["program"] not in same]
    return {
        "plant": mine,
        "rank": 1 + sum(1 for r in others if r["inside"] >= mine.get("inside", -1)) if mine.get("gain") is not None else None,
        "lead": mine["inside"] - best_other["inside"] if best_other and mine.get("gain") is not None else None,
        "best_other": best_other,
        "judged": len(judged),
        "over_null": over,
    }


def print_verdict(title: str, records: list[dict], same: set[str]) -> dict:
    v = verdict(records, same)
    p, b = v["plant"], v["best_other"]
    print(f"\n{title}: {v['judged']} of {len(records)} programs with a verdict", flush=True)
    print(f"  P {PLANT}: " + sito.describe(p) + (f" | rank {v['rank']}, lead {v['lead']:+d} measures over the next" if v["rank"] else ""))
    if b:
        print(f"  next best {b['program']}: " + sito.describe(b))
    gains = sorted((r["gain"] for r in records if r.get("gain") is not None), reverse=True)
    print(f"  gains over the null, highest ten: {gains[:10]}; programs {MARGIN} or more over their null: {len(v['over_null'])} ({', '.join(v['over_null'][:6])})")
    return v


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--programs", type=int, default=PROGRAMS)
    p.add_argument("--seed", type=int, default=0)
    return p.parse_args()


if __name__ == "__main__":
    main()
