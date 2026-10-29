"""
Does the place of a word's last unit on a ring of f57v tell the first unit of the next word, read in the wheel's
alphabet? I75 and I81 again in the canon, and the key-free side of a rule of turns whose input is a ring other than
the row (RemoteFox 22 Oct 2026: s and the a family are on the wheel; "prevword does not turn after them" is our
model, input and output on the row of seventeen, not the wheel).

Why     38 % of the seam pairs end in a unit the row of seventeen does not hold (aiin, ar, ain, al, s, air ...),
        and three of the six strongest cells of the seam table (I145: -s > aiin 7.5x, -air > al, -ar > am) are in
        those rows. The rule prevword cannot turn the wheel after them. s and aiin, ar stand on rings 1, 3 and 4,
        the a family also inside the words of rings 1 and 3.
Input   where the last unit is looked up (a unit on several places: every place an alternative):
        row        the row of ring 2, its place 0 to 16 (r on 3 only, as lamac_hruba.row_places);
        row_r2     the same with r on both of its places (3 and 11);
        row_hookN  the row with a bare s read as the hook r (RemoteFox 22 Oct: place 12 of the row, our 11, is read
                   r? and the transcription mixes r and s): s on 3, on 11, or on both;
        ringR_sign ring R alone (1, 3, 4), its items of one unit;
        ringR_any  ring R alone, every unit of every item (a word of the ring spread over its arc, unit k of n at
                   the k-th n-th of it);
        row+ringR_sign / _any  the row for its signs, ring R for the rest;
        row+afamR  the row, and every unit of the a family at every place of any a-family unit of ring R (the
                   family as one sign).
        A place on ring 1, 3 or 4 is a click of the row: the item of ring 2 nearest by angle (centres, as drawn),
        its index mod 17. The drawing's alignment of the rings is kept (lamac_hruba then frees one offset only).
Test B  (the rule with a key) under a rule "turn = click of the last unit (+ K, either sense)" every word
        after a unit at click c is written at one turn, so the next word's first unit has one distribution Q_c
        per click whatever the key, K and sense: P(first | last u) = mean over the clicks of u of Q_c (a unit
        on several places: the scribe takes any). Fitted by EM (weighted pairs); the statistic is the
        log-likelihood per pair. The free model (every last unit its own row) bounds it from above. A
        map that puts each unit on its own click is not testable (equal to the free model) and is said so.
Null B  the items of the ring the variant moves (ring R, or the row for the row alone) dealt anew among that
        ring's slots, DEALS times (the units and the text kept); p = share of dealt wheels at or above the
        real one. For row_hook: the s placed on every other click (or pair of clicks a step apart), the rank.
        Units placed: of each newly placed unit (not on the row) the rank of its own click among all 17 by
        the likelihood when it alone moves (17 = its click fits worst); 'alone' when no other unit stands on
        its clicks (an empty click, e.g. 9 = @169;v or 11 = the second r, gives a unit its own row for free:
        rank 1 by construction; the first run of 22 Oct 2026 read s on 11, ar on 9 as 1/17 that way).
Test A  I81 in the canon (deterministic, no key): a last unit found on ring R among its items of one unit, the
        first unit of the next word is the first unit of the item STEP slots on (either way round); score =
        (hits - expected) / sqrt(expected), expected from the row and column sums; the greatest over the
        steps, so the choice of the step is paid for; null the items of ring R dealt anew (DEALS); p.
Reading canon_alphabet.unit_readings through seam_table_canon.Reader (the a family one unit, ch = e e, benches
        e + X + e in three orders, sh the bench with s, r or d, k and t apart, f and p apart; alternatives
        per occurrence by weight 1 / combinations), without and with rs_hook. The wheel's items are read
        in their canonical reading (lamac_hruba.word_readings), sh of ring 1 as s e e.
Text    pairs of neighbouring words in a line, both of more than one glyph as written (seam_table_canon); the
        six stacks of metrics.STACKS; hands 2+3 (the main, as the seam figure), 1, and 1 to 3.
Control none planted here: lamac_hruba's control (a planted program of the rule, the manuscript's shape) is
        the control of the rule; this script only says which inputs the seam favours, before any key.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/seam_ring_place.py > seam_ring_place_run.txt
"""

from __future__ import annotations

import math
import random
import corpus
import metrics
import numpy as np
import canon_alphabet as canon
import lamac_kolo as kolo
import lamac_hruba as hruba
import seam_table_canon as seam

HANDS = ("23", "1", "123")
MAIN_HANDS = "23"
MAIN_STACK = "bucket"
DEALS = 1000
DEALS_OTHER = 200
EM_ROUNDS = 60
SEED = 7
ROWS = 17
RINGS = (1, 3, 4)


def main() -> None:
    corpus.reading_from_argv()
    rings = kolo.load_rings()
    geometry = Geometry(rings)
    print("Seam by the place of the last unit on a ring of f57v, wheel's alphabet (canon_alphabet.unit_readings)")
    print(f"clicks of ring items: nearest ring 2 item by centre angle, index mod {ROWS} (lamac_hruba.input_places); every unit of every item:")
    for ring in RINGS:
        print(f"  ring {ring}: " + "  ".join(f"{show(u)}{list(c)}" for u, c in sorted(hruba.ring_unit_places(rings, ring, True).items(), key=lambda x: show(x[0]))))
    variants = geometry.variants()
    print("\nInputs (unit -> clicks) for the units that end words:")
    for name, places in variants.items():
        off_row = {u: c for u, c in places.items() if u not in variants["row"]}
        print(f"  {name:16} {len(places):3} units; off the row: " + " ".join(f"{show(u)}{list(c)}" for u, c in sorted(off_row.items(), key=lambda x: show(x[0]))[:20]))
    for hook in (False, True):
        reader = seam.Reader(hook)
        print(f"\n\n################ rs_hook {hook} ################")
        main_text = None
        summary: dict[str, list] = {}
        tables = {(stack, hands): SeamTable(seam.Text(corpus.paragraphs(metrics.LAYERS[stack], hands=hands), reader)) for stack in metrics.STACKS for hands in HANDS}
        for stack in metrics.STACKS:
            for hands in HANDS:
                table = tables[stack, hands]
                main = stack == MAIN_STACK and hands == MAIN_HANDS
                if main:
                    main_text = table
                deals = DEALS if main else DEALS_OTHER
                for name, places in variants.items():
                    result = test_b(table, geometry, name, places, deals, random.Random(SEED))
                    summary.setdefault((name, hands), []).append(result)
        print_coverage(main_text, variants)
        print(
            f"\n== Test B (rule with a key: one first-unit distribution per click), log-likelihood per pair above the free-row bound; p against dealt wheels (main: {MAIN_STACK}, hands {MAIN_HANDS}, {DEALS} deals; other stacks {DEALS_OTHER})"
        )
        print(f"   {'input':16} {'hands':5} {'pairs on':>8} {'ll - free':>10} {'dealt mean':>10}   p per stack ({', '.join(metrics.STACKS)})   mean p")
        for (name, hands), results in summary.items():
            ps = [r["p"] for r in results]
            m = results[list(metrics.STACKS).index(MAIN_STACK)]
            pstr = " ".join("  -  " if p is None else f"{p:5.3f}" for p in ps)
            mean_p = "untestable" if any(p is None for p in ps) else f"{np.mean(ps):.3f}"
            print(f"   {name:16} {hands:5} {m['pairs']:8.0f} {m['ll'] - m['free']:+10.4f} {m['null_mean'] - m['free']:+10.4f}   {pstr}   {mean_p}")
        print(
            f"\n== Units placed off the row ({MAIN_STACK}, hands {MAIN_HANDS}): rank of its own click(s) among the 17 (or the 17 shifts of its set), 1 = best fit, by log-likelihood when it alone moves"
        )
        for name, places in variants.items():
            ranks = unit_ranks(main_text, places, variants["row"])
            if ranks:
                print(f"   {name:16} " + "  ".join(f"{show(u)} {'alone' if r is None else f'{r}/{ROWS}'} ({n:.0f})" for u, r, n in ranks))
        print("\n== Test A (I81 in the canon: first unit = first unit of the item STEP slots on, ring items of one unit as input); z max over steps, p against dealt rings")
        for ring in RINGS:
            for hands in HANDS:
                row = []
                for stack in metrics.STACKS:
                    deals = DEALS if stack == MAIN_STACK and hands == MAIN_HANDS else DEALS_OTHER
                    row.append(test_a(tables[stack, hands], geometry, ring, deals, random.Random(SEED)))
                main_r = row[list(metrics.STACKS).index(MAIN_STACK)]
                print(
                    f"   ring {ring} hands {hands:4} {MAIN_STACK}: z {main_r['z']:+5.2f} at step {main_r['step']:+3d} (hits {main_r['hits']:.0f} vs {main_r['expected']:.0f}); p per stack "
                    + " ".join(f"{r['p']:.3f}" for r in row)
                    + f"   mean p {np.mean([r['p'] for r in row]):.3f}"
                )


class Geometry:
    """The rings of f57v as units on clicks of the row; the input maps are lamac_hruba.input_places, the pool's own."""

    def __init__(self, rings: dict[int, list[tuple[str, float, float]]]) -> None:
        self.rings = rings
        self.units = {ring: [hruba.word_readings(text, hruba.Reading())[0] for text, _, _ in rings[ring]] for ring in rings}

    def row(self) -> dict[str, tuple[int, ...]]:
        return {u: (c,) for u, c in hruba.row_places(self.rings).items()}

    def variant(self, name: str, ring: int, order: list[int]) -> dict[str, tuple[int, ...]]:
        """One variant with the items of ring `ring` dealt by `order`."""
        return hruba.input_places(self.rings, name, order)

    def variants(self) -> dict[str, dict[str, tuple[int, ...]]]:
        row = self.row()
        return {"row": row, "row_r2": row | {"r": (3, 11)}} | {name: hruba.input_places(self.rings, name) for name in hruba.IN_RING_NAMES}


class SeamTable:
    """Weighted pairs (last unit, first unit of the next word) of a text."""

    def __init__(self, text: seam.Text) -> None:
        self.rows = text.values["last"]
        self.columns = text.values["first"]
        self.counts = text.counts("first", text.ids, text.valid)
        self.index = {u: i for i, u in enumerate(self.rows)}


def em_loglik(table: SeamTable, places: dict[str, tuple[int, ...]]) -> tuple[float, float, float]:
    """Log-likelihood (nats) per pair of the click model on the pairs whose last unit has a place, the free-row bound, and those pairs."""
    rows = [(table.index[u], c) for u, c in places.items() if u in table.index and table.counts[table.index[u]].sum() > 0]
    if not rows:
        return 0.0, 0.0, 0.0
    m = np.array([table.counts[i] for i, _ in rows]) + 1e-12
    n = m.sum()
    member = np.zeros((len(rows), ROWS))
    for r, (_, clicks) in enumerate(rows):
        member[r, list(clicks)] = 1.0 / len(clicks)
    q = np.full((ROWS, m.shape[1]), 1.0 / m.shape[1])
    for _ in range(EM_ROUNDS):
        mix = member @ q
        resp_num = m / mix
        q_new = q * (member.T @ resp_num)
        q = q_new / np.maximum(q_new.sum(axis=1, keepdims=True), 1e-300)
    mix = member @ q
    ll = float((m * np.log(np.maximum(mix, 1e-300))).sum()) / n
    free = float((m * np.log(m / m.sum(axis=1, keepdims=True))).sum()) / n
    return ll, free, float(n)


def test_b(table: SeamTable, geometry: Geometry, name: str, places: dict[str, tuple[int, ...]], deals: int, rng: random.Random) -> dict:
    ll, free, n = em_loglik(table, places)
    nulls = []
    moving = moving_ring(name)
    if name.startswith("row_hook"):
        clicks = places["s"]
        for shift in range(1, ROWS):
            nulls.append(em_loglik(table, places | {"s": tuple(sorted({(c + shift) % ROWS for c in clicks}))})[0])
    else:
        for _ in range(deals):
            order = list(range(len(geometry.rings[moving]) if moving != 2 else ROWS))
            rng.shuffle(order)
            if moving == 2:
                row = {u: (order[c[0]],) for u, c in geometry.row().items()}
                null_places = dealt_row_variant(name, row)
            else:
                null_places = geometry.variant(name, moving, order)
            nulls.append(em_loglik(table, null_places)[0])
    testable = any(abs(x - ll) > 1e-9 for x in nulls)
    p = (1 + sum(x >= ll - 1e-12 for x in nulls)) / (1 + len(nulls)) if testable else None
    return {"ll": ll, "free": free, "pairs": n, "null_mean": float(np.mean(nulls)) if nulls else ll, "p": p}


def moving_ring(name: str) -> int:
    for ring in RINGS:
        if f"ring{ring}" in name or f"afam{ring}" in name:
            return ring
    return 2


def dealt_row_variant(name: str, row: dict[str, tuple[int, ...]]) -> dict[str, tuple[int, ...]]:
    if name == "row_r2":
        return row | {"r": tuple(sorted({row["r"][0], (row["r"][0] + 8) % ROWS}))}
    return row


def unit_ranks(table: SeamTable, places: dict[str, tuple[int, ...]], row: dict[str, tuple[int, ...]]) -> list[tuple[str, int | None, float]]:
    """
    Per unit placed off the row: the rank of its own clicks among the 17 shifts of them, or None when no other
    placed unit with pairs shares any of its clicks (alone at its clicks it gets its own row for free: rank 1 by
    construction, untestable).
    """
    out = []
    for u, clicks in places.items():
        if u in row or u not in table.index:
            continue
        n = table.counts[table.index[u]].sum()
        if n < 20:
            continue
        others = {c for v, cs in places.items() if v != u and v in table.index and table.counts[table.index[v]].sum() > 0 for c in cs}
        if not set(clicks) & others:
            out.append((u, None, n))
            continue
        lls = []
        for shift in range(ROWS):
            moved = tuple(sorted({(c + shift) % ROWS for c in clicks}))
            lls.append(em_loglik(table, places | {u: moved})[0])
        rank = 1 + sum(x > lls[0] + 1e-12 for x in lls[1:])
        out.append((u, rank, n))
    return sorted(out, key=lambda x: -x[2])


def test_a(table: SeamTable, geometry: Geometry, ring: int, deals: int, rng: random.Random) -> dict:
    items = geometry.units[ring]
    real = step_score(table, items)
    nulls = []
    for _ in range(deals):
        order = list(range(len(items)))
        rng.shuffle(order)
        nulls.append(step_score(table, [items[i] for i in order])["z"])
    real["p"] = (1 + sum(z >= real["z"] for z in nulls)) / (1 + deals)
    return real


def step_score(table: SeamTable, items: list[tuple[str, ...]]) -> dict:
    col = {u: i for i, u in enumerate(table.columns)}
    total = table.counts.sum()
    col_share = table.counts.sum(axis=0) / total
    n = len(items)
    best = {"z": -math.inf}
    for step in [s for s in range(-(n - 1), n) if s]:
        hits = expected = 0.0
        for u, i in table.index.items():
            slots = [k for k, units in enumerate(items) if units == (u,)]
            if not slots:
                continue
            targets = {items[(k + step) % n][0] for k in slots}
            cols = [col[t] for t in targets if t in col]
            row_n = table.counts[i].sum()
            hits += table.counts[i, cols].sum()
            expected += row_n * col_share[cols].sum()
        z = (hits - expected) / math.sqrt(expected) if expected > 0 else -math.inf
        if z > best["z"]:
            best = {"z": z, "step": step, "hits": hits, "expected": expected}
    return best


def print_coverage(table: SeamTable, variants: dict[str, dict[str, tuple[int, ...]]]) -> None:
    row_sums = table.counts.sum(axis=1)
    total = row_sums.sum()
    row = variants["row"]
    off = {u: row_sums[i] for u, i in table.index.items() if u not in row}
    off_total = sum(off.values())
    print(
        f"\n== Coverage ({MAIN_STACK}, hands {MAIN_HANDS}): {total:.0f} pairs, last unit off the row {off_total:.0f} ({off_total / total:.1%}): "
        + ", ".join(f"{show(u)} {n:.0f}" for u, n in sorted(off.items(), key=lambda x: -x[1])[:12])
    )
    print(f"   {'input':16} {'pairs with a place':>18} {'of the off-row':>15} {'mean clicks per placed pair':>28}")
    for name, places in variants.items():
        on = sum(row_sums[i] for u, i in table.index.items() if u in places)
        off_on = sum(n for u, n in off.items() if u in places)
        alt = sum(row_sums[table.index[u]] * len(c) for u, c in places.items() if u in table.index) / max(1, on)
        print(f"   {name:16} {on / total:18.1%} {off_on / max(1, off_total):15.1%} {alt:28.2f}")


def centre(a: float, b: float) -> float:
    return (a + ((b - a) % 360) / 2) % 360


def arc(x: float, y: float) -> float:
    d = abs(x - y) % 360
    return min(d, 360 - d)


def show(u: str) -> str:
    return "".join(f"@{ord(ch) - canon.PRIVATE_USE}" if ord(ch) >= canon.PRIVATE_USE else ch for ch in u)


if __name__ == "__main__":
    main()
