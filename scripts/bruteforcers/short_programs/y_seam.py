"""
The seam -y -> qo- from the wheel? (RemoteFox 3 Nov 2026, an intuition: "někde skončíš tak že nit nebo rotace je na y a pak
se nějak dostaneš na q v dalším kroku".) On the wheel: the row's y in quarter 3 (place 49 from 1, 206.25-208.0 degrees)
lies under okeey (r1:37, a word ending in y); two items on, qokar (r1:39) starts quarter 4. One place can be chance.

Question  Does "from the ring 1 item over the row sign of the previous word's last letter, k items on" give the first
          letter of the next word more often than chance?
Step      For a last letter X on the row (its four places; f and p apart as the row has them), the item of ring 1 over each
          place (the item whose arc holds the sign's middle, else the next item round; ring 1 turns with the row under
          every setting), then k items on (k = -3 .. 3, 0 = over it); the prediction is the set of first letters of those
          items (up to four). Pairs: neighbouring words of a line in the whole manuscript (box.sources, his reading where
          there is one), letters in the wheel profile (envelope, first variant); a pair whose first word ends in a letter
          the row has not (n, i, a ...) is counted apart.
Measure   hits = pairs whose second word starts with a predicted letter; expected = the same sum of the first-letter
          shares under independence.
Null      (a) ring 1's items dealt anew among its places, (b) ring 1 turned against the row by a random angle; DRAWS each,
          the same pairs and code. z of hits.
Control   none for a verdict (a count); the q of -y -> qo- is shown apart.

Run from data/: PYTHONPATH=../scripts python3 ../scripts/bruteforcers/short_programs/y_seam.py --out DIR
"""

from __future__ import annotations

import random
import argparse
import functools
from pathlib import Path
from collections import Counter

import numpy as np

from box import sources
from box.sources import wheel
from box.wheel import envelope

OFFSETS = tuple(range(-3, 4))
DRAWS = 1000
SEED = 20261103

Letters = tuple[str, ...]


@functools.cache
def ring1() -> list[tuple[float, float, str, str]]:
    """Ring 1 items: start, end, text, first letter."""
    return [
        (it.glyphs[0].start, it.glyphs[-1].end, it.text, envelope.item_readings(it)[0].letters[0])
        for it in wheel.glyphs(1)
    ]


@functools.cache
def row() -> list[tuple[str, float]]:
    """The row's 68 signs (wheel profile letters) and their middle angles."""
    out = []
    for it in wheel.glyphs(2):
        out.append((envelope.item_readings(it)[0].letters[0], envelope.middle(it.glyphs[0].start, it.glyphs[-1].end)))
    return out


def over(angle: float, items: list[tuple[float, float, str, str]], turn: float = 0.0) -> int:
    """The item whose arc holds the angle, else the next item round (ring turned by `turn`)."""
    for k, (start, end, _, _) in enumerate(items):
        if (angle - start - turn) % 360 <= (end - start) % 360:
            return k
    return min(range(len(items)), key=lambda k: (items[k][0] + turn - angle) % 360)


def predictions(items: list[tuple[float, float, str, str]], turn: float = 0.0) -> dict[tuple[str, int], frozenset[str]]:
    places: dict[str, list[float]] = {}
    for letter, angle in row():
        places.setdefault(letter, []).append(angle)
    n = len(items)
    return {
        (letter, k): frozenset(items[(over(a, items, turn) + k) % n][3] for a in angles)
        for letter, angles in places.items()
        for k in OFFSETS
    }


@functools.cache
def letters_of(spellings: tuple[str, ...]) -> Letters:
    variants = envelope.decompose_spellings(spellings, envelope.MODE)
    return variants[0].letters if variants else ()


def pairs_of_book() -> tuple[list[tuple[str, str]], int]:
    out, off_row = [], 0
    row_letters = {x for x, _ in row()}
    for line in sources.pages().lines():
        words = [letters_of(tuple(w.variants)) for w in line]
        for a, b in zip(words, words[1:]):
            if not a or not b:
                continue
            if a[-1] not in row_letters:
                off_row += 1
                continue
            out.append((a[-1], b[0]))
    return out, off_row


def hits(pairs: list[tuple[str, str]], pred: dict, k: int) -> int:
    return sum(b in pred[(a, k)] for a, b in pairs)


def expected(pairs: list[tuple[str, str]], pred: dict, k: int, share: dict[str, float]) -> float:
    return sum(sum(share.get(x, 0.0) for x in pred[(a, k)]) for a, _ in pairs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--draws", type=int, default=DRAWS)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    out = [sources.banner(sources.pages()), f"profile {envelope.MODE}, draws {args.draws}, seed {SEED}"]
    out.append(
        "Prediction (written before the run): one place (y under okeey, qokar two on) is likely chance; over all last "
        "letters and offsets the hits will sit near the null; if the seam came from this step, one offset k would stand "
        "out above both nulls."
    )
    items = ring1()
    out.append("\n## 1) The row's y and ring 1")
    for p, (letter, angle) in enumerate(row()):
        if letter != "y":
            continue
        k = over(angle, items)
        around = ", ".join(f"{d:+d} r1:{(k + d) % len(items)} `{items[(k + d) % len(items)][2]}`" for d in OFFSETS)
        out.append(
            f"- row place {p + 1} y at {angle:.2f}: over it r1:{k} `{items[k][2]}` {items[k][0]:.2f}-{items[k][1]:.2f}; {around}"
        )
    print("\n".join(out), flush=True)

    pairs, off_row = pairs_of_book()
    firsts = Counter(b for _, b in pairs)
    share = {x: c / len(pairs) for x, c in firsts.items()}
    pred = predictions(items)
    rng = random.Random(SEED)
    dealt_preds, turned_preds = [], []
    for _ in range(args.draws):
        shuffled = list(items)
        texts = [(t, f) for _, _, t, f in shuffled]
        rng.shuffle(texts)
        dealt_preds.append(predictions([(s, e, t, f) for (s, e, _, _), (t, f) in zip(items, texts)]))
        turned_preds.append(predictions(items, rng.uniform(0, 360)))
    out.append(
        f"\n## 2) Next word's first letter from ring 1, k items on ({len(pairs)} pairs; {off_row} pairs whose first word ends off the row)"
    )
    out.append("| k | hits | expected (independence) | dealt items: mean, z | turned ring: mean, z |")
    out.append("|---|---|---|---|---|")
    for k in OFFSETS:
        h = hits(pairs, pred, k)
        d = [hits(pairs, p, k) for p in dealt_preds]
        t = [hits(pairs, p, k) for p in turned_preds]
        out.append(
            f"| {k:+d} | {h} | {expected(pairs, pred, k, share):.0f} | {np.mean(d):.0f}, {(h - np.mean(d)) / np.std(d):+.2f} "
            f"| {np.mean(t):.0f}, {(h - np.mean(t)) / np.std(t):+.2f} |"
        )
    y_pairs = [(a, b) for a, b in pairs if a == "y"]
    out.append(
        f"\n-y pairs: {len(y_pairs)}; next word starts with q: {sum(b == 'q' for _, b in y_pairs)} ({sum(b == 'q' for _, b in y_pairs) / max(1, len(y_pairs)):.3f}), q overall {share.get('q', 0):.3f}"
    )
    out.append("| k | predicted after y | hits after y | dealt mean, z | turned mean, z |")
    out.append("|---|---|---|---|---|")
    for k in OFFSETS:
        h = hits(y_pairs, pred, k)
        d = [hits(y_pairs, p, k) for p in dealt_preds]
        t = [hits(y_pairs, p, k) for p in turned_preds]
        out.append(
            f"| {k:+d} | {', '.join(sorted(pred[('y', k)]))} | {h} | {np.mean(d):.0f}, {(h - np.mean(d)) / np.std(d):+.2f} | {np.mean(t):.0f}, {(h - np.mean(t)) / np.std(t):+.2f} |"
        )
    q_dealt = [sum("q" in p[("y", 2)] for _ in [0]) for p in dealt_preds]
    out.append(
        f"\nq predicted after y at k = +2 on the wheel: {'q' in pred[('y', 2)]}; on dealt wheels {np.mean(q_dealt):.3f} of draws (ring 1 has one item starting with q)"
    )
    clicks(out, pairs, y_pairs, items)
    every_y(out, args.draws)
    (args.out / "y_seam_run.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[-40:]), flush=True)


def clicks(out: list[str], pairs: list[tuple[str, str]], y_pairs: list[tuple[str, str]], items: list) -> None:
    """
    The axis of a ring 1 turning against the row (a cut 1|234, not among today's settings): ring 1 turned so that row
    place 1 stands where row place 1 + c stood, c = 0 .. 67 (0 = as drawn); per offset k the hits of all pairs and of
    the -y pairs on q, and where the drawn position ranks among the 68.
    """
    angles = [a for _, a in row()]
    turns = [(angles[c] - angles[0]) % 360 for c in range(len(angles))]
    preds = [predictions(items, t) for t in turns]
    out.append("\n## Axis: ring 1 turned against the row by clicks (68 positions, 0 = as drawn)")
    out.append(
        "| k | all pairs: hits as drawn, rank of drawn among 68 (1 = most), best click | -y -> q: hits as drawn, rank, clicks with q predicted after y |"
    )
    out.append("|---|---|---|")
    for k in OFFSETS:
        h = [hits(pairs, p, k) for p in preds]
        yq = [sum(b == "q" and "q" in p[("y", k)] for _, b in y_pairs) for p in preds]
        rank = 1 + sum(x > h[0] for x in h)
        rank_q = 1 + sum(x > yq[0] for x in yq)
        out.append(
            f"| {k:+d} | {h[0]}, {rank}/68, click {int(np.argmax(h))} ({max(h)}) | {yq[0]}, {rank_q}/68, {sum(x > 0 for x in yq)} clicks |"
        )


def y_places() -> list[tuple[int, int, str, float]]:
    """Every y on the wheel: ring, place, item, the y glyph's middle angle as drawn (rings 1 to 4)."""
    out = []
    for ring in (1, 2, 3, 4):
        for it in wheel.glyphs(ring):
            for g in it.glyphs:
                if g.text == "y":
                    out.append((ring, it.place, it.text, envelope.middle(g.start, g.end)))
    return out


def ring1_distance(hit: int, target: int, n: int) -> int:
    """Items along ring 1 from hit to target, either way."""
    d = (target - hit) % n
    return min(d, n - d)


def every_y(out: list[str], draws: int) -> None:
    """
    From every y of the wheel to qokar (r1:39): on ring 1 along the ring, or across the centre (`opposite`, one step) and
    along; from rings 2, 3, 4 the thread up to ring 1 (one step) and along, rings 3 and 4 under every setting. Steps
    along ring 1 count one each. Null: ring 1's items dealt, qokar at a random place, the same y places.
    """
    from bruteforcers.short_programs import steps as st

    items = ring1()
    n = len(items)
    target = next(k for k, (_, _, t, _) in enumerate(items) if t == "qokar")
    settings = st.settings()

    def distances(q: int, angle: float, ring: int, place: int) -> list[int]:
        if ring == 1:
            opp = over((angle + 180) % 360, items)
            return [min(ring1_distance(place, q, n), 1 + ring1_distance(opp, q, n))]
        if ring == 2:
            return [1 + ring1_distance(over(angle, items), q, n)]
        return [1 + ring1_distance(over((angle + s.rotation.relative(ring, 1)) % 360, items), q, n) for s in settings]

    ys = y_places()
    out.append(
        f"\n## Every y of the wheel ({len(ys)}) to qokar r1:{target}: fewest steps (thread / opposite one, each item along ring 1 one)"
    )
    out.append("| y | item | angle | fewest steps | share of settings with <= 2 |")
    out.append("|---|---|---|---|---|")
    real = []
    for ring, place, text, angle in ys:
        d = distances(target, angle, ring, place)
        real.append(min(d))
        out.append(f"| r{ring}:{place} | `{text}` | {angle:.1f} | {min(d)} | {np.mean([x <= 2 for x in d]):.2f} |")
    rng = random.Random(SEED + 1)
    null_close = []
    for _ in range(max(100, draws // 5)):
        q = rng.randrange(n)
        null_close.append(sum(min(distances(q, a, r, p)) <= 2 for r, p, _, a in ys))
    close = sum(x <= 2 for x in real)
    out.append(
        f"y places within 2 steps of qokar: {close} of {len(ys)}; qokar at a random place of ring 1: mean {np.mean(null_close):.1f}, "
        f"z {(close - np.mean(null_close)) / (np.std(null_close) or float('nan')):+.2f}"
    )


if __name__ == "__main__":
    main()
