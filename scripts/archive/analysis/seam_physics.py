"""
The seam as a physical property of the wheel: can the place where the wheel stands after the last piece of a word
predict, from the wheel alone (no key, no language), which unit the next word starts with? (RemoteFox, 22 Oct 2026:
"the seam will surely be some physical property of how it is used"; then the first unit of a word is, at least in
part, an imprint of the wheel's position, a state marker at word_first, and the seam table is predictable from the
wheel.)

Done before, not repeated: I75 / I81 (EVA) and seam_ring_place.py (canon): test A = the first unit of the item STEP
slots on along the SAME ring (rings 1, 3, 4, input the items of one unit, the best step paid for), test B = one
distribution of first units per click (with a key). Same-ring opposite, quarter and facing by angle are steps on
that ring (test A), left out here.
New rules  the last unit X of a word is looked up on the wheel, the next word starts with the FIRST unit of an item
          related to it; a rule = source ring (1, 2 = the row of 68 items, 3, 4) x input x relation:
          input  sign: items of one unit equal to X (as test A); end: items whose last unit is X (the piece was
                 the item or its tail); any: items that hold X anywhere (the piece ended inside the item);
          relation  ray to ring R': the item of ring R' that covers the source item's centre angle (else the
                 nearest by centre), R' every other ring: the neighbouring ring and the far ones, the row
                 included; quarter of ring R': every item of ring R' whose centre lies in the source item's
                 quarter (a set; R' may be the source ring); next / prev: the neighbouring item of the same ring
                 (new for the end and any inputs and for the row; sign on rings 1, 3, 4 is test A and left out).
          The predicted table is the support: for each X the set of first units the rule allows.
Measure   as seam_ring_place.step_score: hits = weighted pairs whose first unit is in X's predicted set, expected
          from the row and column sums, z = (hits - expected) / sqrt(expected); no step is chosen, so nothing is
          paid inside a rule; across the rules the count of rules at p <= 0.01 is printed against its chance count.
Nulls     (1) seam_ring_place's: the items of the rings the rule touches (source and target) dealt anew among their
          slots, DEALS times, p = share at or above; (2) the WHOLE wheel shuffled as solver_kolo.Wheel.shuffled:
          one permutation of the 17 places in every quarter of the row, the texts of rings 1, 3, 4 dealt among
          their arcs; WHEELS = 19 such wheels (numpy seed solver_kolo.SEED), the real wheel's rank (how many
          shuffled wheels score at or above it).
Reading   the canon through seam_table_canon.Reader (canon_alphabet.unit_readings: a family one unit, ch = e e,
          benches e + X + e in three orders, sh with s, r or d, k and t apart, f and p apart; alternatives per
          occurrence weighted 1 / combinations), without and with rs_hook; the wheel's items by
          seam_ring_place.Geometry (lamac_hruba.word_readings, canonical reading). Pairs of neighbouring words in a
          line, both of more than one glyph as written (seam_table_canon).
Merged    hands pooled (1 to 3) and the five pages pooled, allowed here: the seam is the mechanism, the same wheel
          for every scribe, not the key; the hands are printed apart too on the book.
Text      the whole book (stack bucket hands 123, 23 and 1; every stack hands 123) and the five pages f66r, f49v,
          f58r, f85r1, f85r2 together (every stack).
Check     planted seam tables of the size of the book's main table: with probability G the first unit is drawn
          from the planted rule's set for X on the real wheel, otherwise from the column sums; then multinomial
          noise and 3 % of the pairs given a random first unit. The planted rule must have the greatest z of all
          rules, beat all 19 shuffled wheels and the dealt rings at p <= 0.01; a table with G = 0 must give no more
          rules at p <= 0.01 than chance.
What RemoteFox said vs what the agent added: RemoteFox said the seam is a physical property of the use of the wheel.
The controller named the families (nearest, ray, same quarter, neighbouring ring, the whole table against 19
shuffled wheels). The agent chose the inputs sign / end / any, first unit of the target item as the output, the
support score, G and the error rate of the plant.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/seam_physics.py > seam_physics_run.txt
"""

from __future__ import annotations

import sys
import math
import random
from pathlib import Path
from dataclasses import dataclass

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import solver_kolo as sk  # noqa: E402
import seam_table_canon as seam  # noqa: E402
import seam_ring_place as srp  # noqa: E402

RING_IDS = (1, 2, 3, 4)
INPUTS = ("sign", "end", "any")
WHEELS = 19
DEALS = srp.DEALS_OTHER
PAGES = frozenset({"f66r", "f49v", "f58r", "f85r1", "f85r2"})
PLACES = 17
G_PLANT = 0.2
PLANT_ERRORS = 0.03
P_CUT = 0.01
SEED = 17


@dataclass(frozen=True)
class Rule:
    ring: int
    input: str
    relation: str
    target: int

    def __str__(self) -> str:
        return f"ring{self.ring} {self.input:4} {self.relation:7} ring{self.target}"


def main() -> None:
    corpus.reading_from_argv()
    rings = kolo.load_rings()
    geometry = srp.Geometry(rings)
    units = {r: list(geometry.units[r]) for r in RING_IDS}
    arcs = {r: [(s, e) for _, s, e in rings[r]] for r in RING_IDS}
    real = Wheel(units, arcs)
    gen = np.random.default_rng(sk.SEED)
    shuffled = [real.shuffled(gen) for _ in range(WHEELS)]
    all_rules = rules()
    print("THE SEAM FROM THE WHEEL ALONE: after the last unit X of a word the wheel stands at an item holding X; the next word")
    print("  starts with the first unit of an item related to it. Rules new against seam_ring_place.py (test A same-ring steps,")
    print(f"  test B with a key): {len(all_rules)} rules = source ring x input (sign / end / any) x relation (ray to another ring,")
    print("  quarter of a ring, next / prev on the same ring for the new inputs). z of the hits on the predicted cells; nulls: the")
    print(f"  touched rings dealt ({DEALS}) and {WHEELS} shuffled wheels (solver_kolo.Wheel.shuffled).")
    print("PREDICTION (written before the numbers): the check finds every planted rule (top z, 0 of 19 shuffled wheels above,")
    print("  dealt p <= 0.01) and the G = 0 table gives about the chance count. On the manuscript at most a few rules pass the")
    print("  dealt null at p <= 0.01 (about the chance count of 1), the strongest a ray from ring 4 (the old trace of I81) on")
    print("  hand 1 only; no rule beats all 19 shuffled wheels on the book and the five pages both: the seam table is not")
    print("  a fixed geometric relation of the wheel.")

    print("\nCHECK (planted tables, size of the book's bucket hands 1-3 table, G 0.2, 3 % errors):")
    book = table_of(corpus.paragraphs(metrics.LAYERS["bucket"], hands="123"), False)
    ok = True
    for planted in (Rule(3, "end", "ray", 1), Rule(4, "any", "quarter", 2), Rule(1, "sign", "ray", 2), None):
        table = plant(book, real, planted, random.Random(SEED))
        res = evaluate(table, real, shuffled, all_rules, random.Random(SEED))
        best = max(res, key=lambda r: res[r]["z"])
        n_cut = sum(res[r]["p"] <= P_CUT for r in all_rules)
        if planted is None:
            good = n_cut <= max(3, 3 * P_CUT * len(all_rules))
            print(f"  G = 0: rules at p <= {P_CUT}: {n_cut} (chance {P_CUT * len(all_rules):.1f})  {'ok' if good else 'FAIL'}")
        else:
            r = res[planted]
            good = best == planted and r["rank"] == 0 and r["p"] <= P_CUT
            print(f"  planted {planted}: z {r['z']:+.1f}, shuffled at or above {r['rank']}/{WHEELS}, dealt p {r['p']:.3f}; top rule {best} (z {res[best]['z']:+.1f}); rules at p <= {P_CUT}: {n_cut}  {'ok' if good else 'FAIL'}")
        ok &= good
    print(f"  CHECK {'PASSED' if ok else 'FAILED'}")

    for hook in (False, True):
        print(f"\n################ rs_hook {hook} ################")
        texts = [("book bucket hands 123", corpus.paragraphs(metrics.LAYERS["bucket"], hands="123")), ("book bucket hands 23", corpus.paragraphs(metrics.LAYERS["bucket"], hands="23")), ("book bucket hands 1", corpus.paragraphs(metrics.LAYERS["bucket"], hands="1"))]
        texts += [(f"book {stack} hands 123", corpus.paragraphs(metrics.LAYERS[stack], hands="123")) for stack in metrics.STACKS if stack != "bucket"]
        texts += [(f"five pages {stack}", corpus.paragraphs(metrics.LAYERS[stack], pages=PAGES)) for stack in metrics.STACKS]
        passing: dict[Rule, list[str]] = {}
        for label, paragraphs in texts:
            table = table_of(paragraphs, hook)
            res = evaluate(table, real, shuffled, all_rules, random.Random(SEED))
            cut = [r for r in all_rules if res[r]["p"] <= P_CUT]
            beat = [r for r in cut if res[r]["rank"] == 0]
            print(f"\n  {label}: {table.counts.sum():.0f} pairs; rules at dealt p <= {P_CUT}: {len(cut)} (chance {P_CUT * len(all_rules):.1f}); of them above all {WHEELS} shuffled wheels: {len(beat)}")
            for r in sorted(all_rules, key=lambda r: -res[r]["z"])[:8]:
                x = res[r]
                print(f"    {str(r):32} z {x['z']:+6.2f}  hits {x['hits']:7.0f} vs {x['expected']:7.0f}  shuffled >= {x['rank']:2}/{WHEELS}  dealt p {x['p']:.3f}")
            for r in beat:
                passing.setdefault(r, []).append(label)
        print(f"\n  rules at dealt p <= {P_CUT} AND above all {WHEELS} shuffled wheels, and on which texts ({len(texts)} texts):")
        for r, labels in sorted(passing.items(), key=lambda x: -len(x[1])):
            print(f"    {str(r):32} {len(labels):2}: {', '.join(labels)}")
        if not passing:
            print("    none")


def rules() -> list[Rule]:
    out = []
    for ring in RING_IDS:
        for inp in INPUTS:
            for target in RING_IDS:
                if target != ring:
                    out.append(Rule(ring, inp, "ray", target))
                out.append(Rule(ring, inp, "quarter", target))
            for rel in ("next", "prev"):
                if inp == "sign" and ring != 2:
                    continue
                out.append(Rule(ring, inp, rel, ring))
    return out


class Wheel:
    """Units of every item by ring and the items' arcs (fixed: shuffling moves the texts, not the arcs)."""

    def __init__(self, units: dict[int, list[tuple[str, ...]]], arcs: dict[int, list[tuple[float, float]]]) -> None:
        self.units, self.arcs = units, arcs
        self.centres = {r: [srp.centre(s, e) for s, e in arcs[r]] for r in arcs}
        self.cache: dict[Rule, dict[str, frozenset[str]]] = {}

    def shuffled(self, gen: np.random.Generator) -> Wheel:
        """As solver_kolo.Wheel.shuffled: one permutation of the 17 places in every quarter of the row; rings 1, 3, 4 dealt."""
        order = gen.permutation(PLACES)
        units = {2: [self.units[2][q * PLACES + order[p]] for q in range(4) for p in range(PLACES)]}
        for r in (1, 3, 4):
            units[r] = [self.units[r][i] for i in gen.permutation(len(self.units[r]))]
        return Wheel(units, self.arcs)

    def dealt(self, rule: Rule, rng: random.Random) -> Wheel:
        units = dict(self.units)
        for r in {rule.ring, rule.target}:
            items = list(units[r])
            rng.shuffle(items)
            units[r] = items
        return Wheel(units, self.arcs)

    def support(self, rule: Rule) -> dict[str, frozenset[str]]:
        """For every last unit X the first units the rule allows after it."""
        if rule not in self.cache:
            out: dict[str, set[str]] = {}
            for i, us in enumerate(self.units[rule.ring]):
                if not us:
                    continue
                if rule.input == "sign":
                    xs = [us[0]] if len(us) == 1 else []
                elif rule.input == "end":
                    xs = [us[-1]]
                else:
                    xs = list(set(us))
                if not xs:
                    continue
                firsts = {self.units[rule.target][j][0] for j in self.targets(rule, i) if self.units[rule.target][j]}
                for x in xs:
                    out.setdefault(x, set()).update(firsts)
            self.cache[rule] = {x: frozenset(v) for x, v in out.items()}
        return self.cache[rule]

    def targets(self, rule: Rule, i: int) -> list[int]:
        n = len(self.units[rule.target])
        if rule.relation == "next":
            return [(i + 1) % n]
        if rule.relation == "prev":
            return [(i - 1) % n]
        a = self.centres[rule.ring][i]
        if rule.relation == "quarter":
            return [j for j, c in enumerate(self.centres[rule.target]) if int(c // 90) == int(a // 90)]
        for j, (s, e) in enumerate(self.arcs[rule.target]):
            if (a - s) % 360 <= (e - s) % 360:
                return [j]
        return [min(range(n), key=lambda j: srp.arc(a, self.centres[rule.target][j]))]


def table_of(paragraphs: list, hook: bool) -> srp.SeamTable:
    return srp.SeamTable(seam.Text(paragraphs, seam.Reader(hook)))


def score(table: srp.SeamTable, support: dict[str, frozenset[str]]) -> dict:
    col = {u: i for i, u in enumerate(table.columns)}
    total = table.counts.sum()
    col_share = table.counts.sum(axis=0) / total
    hits = expected = 0.0
    for u, i in table.index.items():
        cols = [col[t] for t in support.get(u, ()) if t in col]
        if not cols:
            continue
        hits += table.counts[i, cols].sum()
        expected += table.counts[i].sum() * col_share[cols].sum()
    z = (hits - expected) / math.sqrt(expected) if expected > 0 else 0.0
    return {"z": z, "hits": hits, "expected": expected}


def evaluate(table: srp.SeamTable, real: Wheel, shuffled: list[Wheel], all_rules: list[Rule], rng: random.Random) -> dict[Rule, dict]:
    out = {}
    for rule in all_rules:
        r = score(table, real.support(rule))
        r["rank"] = sum(score(table, w.support(rule))["z"] >= r["z"] for w in shuffled)
        nulls = [score(table, real.dealt(rule, rng).support(rule))["z"] for _ in range(DEALS)]
        r["p"] = (1 + sum(z >= r["z"] for z in nulls)) / (1 + DEALS)
        out[rule] = r
    return out


class PlantedTable:
    """A seam table with the shape of srp.SeamTable (rows, columns, counts, index)."""

    def __init__(self, rows: list[str], columns: list[str], counts: np.ndarray) -> None:
        self.rows, self.columns, self.counts = rows, columns, counts
        self.index = {u: i for i, u in enumerate(rows)}


def plant(table: srp.SeamTable, wheel: Wheel, rule: Rule | None, rng: random.Random) -> PlantedTable:
    """With probability G the first unit from the rule's set for X, else from the column sums; multinomial noise; errors."""
    gen = np.random.default_rng(rng.randrange(2**31))
    col = {u: i for i, u in enumerate(table.columns)}
    marginal = table.counts.sum(axis=0) / table.counts.sum()
    support = wheel.support(rule) if rule else {}
    counts = np.zeros_like(table.counts)
    for u, i in table.index.items():
        n = int(round(table.counts[i].sum()))
        if n == 0:
            continue
        p = marginal.copy()
        cols = [col[t] for t in support.get(u, ()) if t in col]
        if cols:
            p = (1 - G_PLANT) * p
            p[cols] += G_PLANT / len(cols)
        p = (1 - PLANT_ERRORS) * p + PLANT_ERRORS / len(p)
        counts[i] = gen.multinomial(n, p / p.sum())
    return PlantedTable(table.rows, table.columns, counts.astype(float))


if __name__ == "__main__":
    main()
