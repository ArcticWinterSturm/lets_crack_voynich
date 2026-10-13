"""
The wheel as a table of rules read by angle (RemoteFox, 13 Oct 2026, looking at the first quarter: "ol = daiin,
dr = otey, vx = ofchey, km = shes, f169v = od ... tohle testujeme?"): every item of ring 3 (and of ring 1) with
the places of the row of seventeen that stand over it, taken as a rewrite rule in both directions.

Table     item of the ring (a word or a sign) <-> the signs of the row whose middle lies within the item's arc
          (lamac_kolo.load_rings, f57v_reading.joined). Items with no place over them are left out.
Hypotheses  (--hypotheses, RemoteFox: not only ring 3, every possibility, maybe alternating, let it try itself)
          r3, r1, r4, r31, r314: the table from those rings for every word;
          alt_parity: odd words ring 3, even words ring 1; alt_class: words with e ring 3, with the family of a
          ring 1, both ring 4, neither untouched; alt_quarter: the quarter of the line picks ring 3, 1, 4, 3.
Rewrite   A  word -> signs: a word of the book equal to an item is replaced by the row signs over the item
          B  signs -> word: inside a word, a run of glyphs equal to the row signs over an item (two or more signs)
             is replaced by the item's glyphs; longest runs first
Measure   coverage: how many words (A) or runs (B) of the sample are touched; then the language score of the
          text under one free key (lamac.Job.anneal with one state, MOVES moves), as the breaker measures it:
          bits per sign, lower is more like the language. Compared: the text as written, after A, after B,
          and after A and B with the pairing of the table shuffled (items permuted among the arcs, DRAWS draws).
          A rule table the text "knows" should make the text easier for the language than a shuffled table.
Control   none beyond the shuffled table; the language model is the one of lamac.py.
Text      250 lines of hands 2 and 3 as in lamac.py (sample 11), signs as lamac.signs_of with benches as signs.

Run from data/ (the checkpoint and status are named table_<hypotheses>_<lang>):
PYTHONPATH=../scripts python ../scripts/wheel_table_rules.py --lang ofr --hypotheses r3 --checkpoint checkpoints/table_r3_ofr.json > wheel_table_rules_r3_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
from quarter_walk import klass  # noqa: E402
from lines import GLYPHS  # noqa: E402
from language_model import Language  # noqa: E402


def main() -> None:
    args = parse_args()
    rings = kolo.load_rings()
    tables = {ring: read_table(rings, str(ring)) for ring in (1, 3, 4)}
    for ring, table in tables.items():
        print(f"tabulka prstence {ring}: {len(table)} pravidel: " + ", ".join(f"{item}↔{''.join(signs)}" for item, signs in table))
    rng = random.Random(11)
    lines = lamac.lines_of("23")
    rng.shuffle(lines)
    lines = lines[:args.sample]
    lang = Language(args.lang, "medieval")
    job = lamac.Job(fake_args(args), lang, lamac.unigram_entropy(lang))
    floor = lang.bits(lang.control(20000, random.Random(1)))
    print(f"\n{args.lang}: {len(lines)} řádků; čistý text jazyka {floor:.2f} bitu na písmeno; jeden klíč, {args.moves} tahů\n")
    base = score(job, lines, "psan", floor)
    print(f"   jak je psán: {base:.3f}")
    summary = []
    for name in args.hypotheses.split(","):
        for direction in ("A", "B"):
            rewritten, touched = rewrite(lines, tables, name, direction)
            real = score(job, rewritten, f"{name}{direction}", floor)
            nulls = []
            for k in range(args.draws):
                shuffled = {ring: shuffle_table(table, random.Random(100 + k)) for ring, table in tables.items()}
                rewritten_null, _ = rewrite(lines, shuffled, name, direction)
                nulls.append(score(job, rewritten_null, f"{name}{direction}null{k}", floor))
            null = sum(nulls) / len(nulls)
            summary.append((real - null, name, direction, touched, real, null))
            print(f"   {name:<12} směr {direction}: zasaženo {touched:>5}, bity {real:.3f}, zpřeházená tabulka {null:.3f}, rozdíl {real - null:+.3f}, proti psanému {real - base:+.3f}")
            sys.stdout.flush()
    print("\n== pořadí (záporný rozdíl = tabulka kola dělá text jazyku bližší než zpřeházená)")
    for diff, name, direction, touched, real, null in sorted(summary):
        print(f"   {diff:+.3f}  {name:<12} směr {direction}  zasaženo {touched}  bity {real:.3f} / zpřeházená {null:.3f}")
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hypotheses", default="r3,r1,r4,r31,r314,alt_parity,alt_class,alt_quarter")
    p.add_argument("--sample", type=int, default=250)
    p.add_argument("--moves", type=int, default=150000)
    p.add_argument("--draws", type=int, default=2)
    p.add_argument("--checkpoint", type=Path, default=None)
    return p.parse_args()


def fake_args(args: argparse.Namespace) -> argparse.Namespace:
    return argparse.Namespace(variant="table_" + args.hypotheses.replace(",", "-"), lang=args.lang, bench="sign", hand="23", sample=args.sample, moves=args.moves,
                              restarts=1, draws=args.draws, control_draws=0, part="rukopis", checkpoint=args.checkpoint,
                              status_dir=Path("lamac_status"), cap=2, freq_cost=0.0, tie_cost=0.5, control_deviation=0.4, null="random")


def read_table(rings: dict, which: str) -> list[tuple[str, list[str]]]:
    mid = kolo.middle
    row = sorted(rings[2], key=lambda i: mid(i[1], i[2]))
    table = []
    for ring in (int(r) for r in which.split(",")):
        for text, s, e in sorted(rings[ring], key=lambda i: mid(i[1], i[2])):
            if any(ch.isdigit() for ch in text):
                continue
            over = [t for t, rs, re_ in row if (mid(rs, re_) - s) % 360 <= (e - s) % 360]
            over = [t for t in over if not any(ch.isdigit() for ch in t)]
            if over:
                table.append((text, over))
    return table


def shuffle_table(table: list[tuple[str, list[str]]], rng: random.Random) -> list[tuple[str, list[str]]]:
    items = [item for item, _ in table]
    rng.shuffle(items)
    return [(item, signs) for item, (_, signs) in zip(items, table)]


def ring_for(name: str, i: int, w: str, place: int, n: int) -> int | None:
    """Which ring's table applies to the i-th word of a line under a hypothesis; None = untouched."""
    if name.startswith("r"):
        return int(name[1])
    if name == "alt_parity":
        return 3 if i % 2 == 0 else 1
    if name == "alt_class":
        cls = klass(w, False)
        return {"E": 3, "A": 1, "EA": 4}.get(cls)
    if name == "alt_quarter":
        return (3, 1, 4, 3)[min(3, place * 4 // n)]
    raise ValueError(name)


def tables_for(name: str, tables: dict, i: int, w: str, n: int) -> list[tuple[str, list[str]]]:
    if name in ("r31", "r314"):
        return [rule for ring in (3, 1, 4)[: len(name) - 1] for rule in tables[ring]]
    ring = ring_for(name, i, w, i, n)
    return tables[ring] if ring else []


def rewrite(lines: list[list[str]], tables: dict, name: str, direction: str) -> tuple[list[list[str]], int]:
    touched = 0
    out = []
    for words in lines:
        new = []
        for i, w in enumerate(words):
            table = tables_for(name, tables, i, w, len(words))
            if direction == "A":
                by_word = {item: "".join(signs) for item, signs in table}
                if w in by_word:
                    touched += 1
                    new.append(by_word[w])
                else:
                    new.append(w)
                continue
            runs = sorted(((tuple(signs), item) for item, signs in table if len(signs) >= 2), key=lambda r: -len(r[0]))
            glyphs = GLYPHS.findall(w)
            j, pieces = 0, []
            while j < len(glyphs):
                for run, item in runs:
                    if tuple(glyphs[j:j + len(run)]) == run:
                        pieces.append(item)
                        j += len(run)
                        touched += 1
                        break
                else:
                    pieces.append(glyphs[j])
                    j += 1
            new.append("".join(pieces))
        out.append(new)
    return out, touched


def score(job: lamac.Job, lines: list[list[str]], tag: str, floor: float) -> float:
    items, _ = lamac.prepare(lines, "states64", "sign")
    single = [[(0, xs) for _, xs in row] for row in items]
    big = {x for row in single for _, xs in row for x in xs if lamac.is_big(x)}
    bits, _, _ = job.anneal(f"rukopis:{tag}", single, 1, big, floor)
    return bits


if __name__ == "__main__":
    main()
