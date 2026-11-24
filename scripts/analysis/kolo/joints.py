"""
Joints: what the text writes inside a word that no item of the wheel f57v has.

RemoteFox 19 Nov 2026: from what follows what and what never follows, can the way the wheel is used be read back?
A joint is a pair of neighbouring signs inside a word that no item of rings 1 to 4 has inside it; a ban is a pair
that free joining of the signs would give often and the text (nearly) never writes.

table    the joints and the bans inside words and over the space between words. A description, no null.
turns    a turn of one ring against another that lays the most joints on one ray and breaks the fewest bans
         (the joint's second sign on the ray of its first sign, or on the ray just past it), every pair of rings,
         every turn by 0.5 degrees. Null: the turned ring with its items in a new order (40 wheels), best turn of
         each.
borders  is a joint the border of two neighbouring items along a ring (last sign of one, first of the next)?
         Null: the ring's items in a new order (300). Then the joints of three signs: both pairs stand in items,
         the three in none.
slots    four things taken as free slots of a word (which gallows k t p f; ch or sh; how many e in a run; how
         many i in a run; then a benched gallows read through): what share of pairs, threes and fours of the text
         then lies inside an item, and which joints stay. A description, no null.
after    after l, r, y, d, o, n, s: what follows at a joint inside a word against what follows over the space
         (total variation distance of the two shares). A description, no null.

Signs     a word is cut into the signs of the wheel: ckh, cth, cph, cfh, ch, sh as one sign each, the rest by the
          letter (signs_of). What is merged: in `turns` and `borders` joints with a benched gallows are left out;
          in `slots` the slots named; in `after` the four benches are one sign `bench`.
Words     `pages`: f66r, f58r, f49v, f85r1 in RemoteFox's reading; `A`, `B`: the ZL pages in Currier's language A
          or B, RemoteFox's four pages among them (A and B are not disjoint from `pages`)
          (box.language.bench_seam.manuscript).
Control   no planted text: every "no" here is weak.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py table
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py turns --words A
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py turns --words B
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py borders
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py slots
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py after
"""

from __future__ import annotations

import random
import argparse
import collections

import numpy

from box import sources
from box.wheel import windows
from box.language import bench_seam

RINGS = (1, 2, 3, 4)
UNITS = ("ckh", "cth", "cph", "cfh", "ch", "sh")
BENCHES = UNITS[:4]
STEPS = 720
DRAWS = 40
LEAST_JOINT = 8
LEAST_EXPECTED = 25.0
BAN_SHARE = 0.04
SEEDS = {"turns": 11, "borders": 5}
BORDER_DRAWS = 300
SLOT_STEPS = (
    (),
    ("gallows",),
    ("gallows", "bench"),
    ("gallows", "bench", "e", "i"),
    ("gallows", "bench", "e", "i", "through"),
)
SLOT_SIGNS = {"gallows": {sign: "G" for sign in "ktpf"}, "bench": {"ch": "C", "sh": "C"}}
BENCHED = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
AFTER_SIGNS = ("l", "r", "y", "d", "o", "n", "s")

Sign = str
Signs = tuple[Sign, ...]
Place = tuple[Sign, float, float]
Lines = list[list[Signs]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    parser.add_argument("command", choices=("table", "turns", "borders", "slots", "after"))
    parser.add_argument("--words", default="pages,A,B")
    args = parser.parse_args()
    texts = args.words.split(",")
    if args.command in SEEDS:
        random.seed(SEEDS[args.command])
    {"table": table, "turns": turns, "borders": borders, "slots": slots, "after": after}[args.command](texts)


def signs_of(written: str) -> Signs:
    """A word in the signs of the wheel: the benches, ch and sh as one sign each, the rest letter by letter."""
    out, at = [], 0
    while at < len(written):
        for unit in UNITS:
            if written.startswith(unit, at):
                out.append(unit)
                at += len(unit)
                break
        else:
            out.append(written[at])
            at += 1
    return tuple(out)


def text_of(which: str) -> Lines:
    return [[signs_of(word) for word, _ in line] for line in bench_seam.manuscript(which)]


def wheel_pairs() -> tuple[set, dict[int, set]]:
    """The pairs of signs inside items of the wheel, and by ring the pairs over the border of two neighbours."""
    inside, border = set(), {}
    for ring in RINGS:
        items = windows.ring_items(ring)
        for item in items:
            inside.update(zip(item, item[1:]))
        border[ring] = {(a[-1], b[0]) for a, b in zip(items, items[1:] + items[:1])}
    return inside, border


def counts_of(lines: Lines) -> dict:
    pairs = collections.Counter()
    where = collections.defaultdict(collections.Counter)
    words = collections.defaultdict(collections.Counter)
    firsts, lasts, seams = collections.Counter(), collections.Counter(), collections.Counter()
    left, right = collections.Counter(), collections.Counter()
    for line in lines:
        for word in line:
            for at, pair in enumerate(zip(word, word[1:])):
                pairs[pair] += 1
                where[pair]["start" if at == 0 else "end" if at == len(word) - 2 else "mid"] += 1
                words[pair]["".join(word)] += 1
                left[pair[0]] += 1
                right[pair[1]] += 1
        for a, b in zip(line, line[1:]):
            if a and b:
                seams[(a[-1], b[0])] += 1
                lasts[a[-1]] += 1
                firsts[b[0]] += 1
    return {
        "pairs": pairs,
        "where": where,
        "words": words,
        "seams": seams,
        "left": left,
        "right": right,
        "lasts": lasts,
        "firsts": firsts,
    }


def bans_of(
    seen: collections.Counter, left: collections.Counter, right: collections.Counter
) -> list[tuple[tuple[Sign, Sign], float, int]]:
    """Pairs that free joining would give at least LEAST_EXPECTED times and the text writes at most BAN_SHARE of it."""
    total = sum(seen.values())
    out = []
    for a in left:
        for b in right:
            expected = left[a] * right[b] / total
            if expected >= LEAST_EXPECTED and seen[(a, b)] <= BAN_SHARE * expected:
                out.append(((a, b), expected, seen[(a, b)]))
    return sorted(out, key=lambda row: -row[1])


def table(texts: list[str]) -> None:
    inside, border = wheel_pairs()
    for which in texts:
        counts = counts_of(text_of(which))
        pairs = counts["pairs"]
        total = sum(pairs.values())
        on_wheel = sum(times for pair, times in pairs.items() if pair in inside)
        print(
            f"\n===== {which}: {total} pairs of signs inside words, {len(pairs)} kinds; inside an item of the wheel "
            f"{on_wheel} ({on_wheel / total:.2f}), joints {total - on_wheel} ({1 - on_wheel / total:.2f})"
        )
        print(
            "\njoints (the text writes, no item has): pair, times, start/mid/end of the word, rings where it is a "
            "border of two neighbours, words"
        )
        for pair, times in pairs.most_common():
            if pair in inside or times < (3 if which == "pages" else LEAST_JOINT):
                continue

            spots = counts["where"][pair]
            rings = "".join(str(ring) for ring in RINGS if pair in border[ring]) or "-"
            shown = ", ".join(f"{word} {n}" for word, n in counts["words"][pair].most_common(4))
            print(
                f"  {pair[0]:>3} {pair[1]:<3} {times:5d}  {spots['start']:4d}/{spots['mid']:4d}/{spots['end']:4d}"
                f"  border {rings:<4} {shown}"
            )
        print("\nthe wheel has inside an item, the text never or nearly never writes: pair, times in the text")
        print("  " + ", ".join(f"{a}{b} {pairs[(a, b)]}" for a, b in sorted(inside) if pairs[(a, b)] <= 2))
        print("\nbans inside a word (free joining would give `expected`, the text has `seen`): pair expected seen")
        bans = bans_of(pairs, counts["left"], counts["right"])[:60]
        print("  " + ", ".join(f"{a}·{b} {expected:.0f}/{seen}" for (a, b), expected, seen in bans))
        print("\nbans over the space between words: last sign · first sign expected seen")
        bans = bans_of(counts["seams"], counts["lasts"], counts["firsts"])[:40]
        print("  " + ", ".join(f"{a}·{b} {expected:.0f}/{seen}" for (a, b), expected, seen in bans))


def turns(texts: list[str]) -> None:
    inside, _ = wheel_pairs()
    places = {ring: places_of(ring) for ring in RINGS}
    for which in texts:
        counts = counts_of(text_of(which))
        pairs = counts["pairs"]
        joints = [
            (pair, times)
            for pair, times in pairs.most_common()
            if pair not in inside and times >= LEAST_JOINT and not set(pair) & set(BENCHES)
        ]
        bans = [pair for pair, _, _ in bans_of(pairs, counts["left"], counts["right"]) if pair not in inside]
        print(
            f"===== {which}: {len(joints)} joints ({sum(times for _, times in joints)} times), {len(bans)} bans; "
            f"a turn is {360 / STEPS}°, {DRAWS} wheels with the turned ring dealt anew"
        )
        names = [pair for pair, _ in joints]
        weight = numpy.log1p(numpy.array([times for _, times in joints], dtype=float))
        print(
            "\nstill ring > turned ring, look: best turn (deg), joints on a ray there (weighted / kinds), bans broken "
            "there; dealt wheels' best: mean (min-max); wheels as good"
        )
        for still in RINGS:
            for turned in RINGS:
                if still == turned:
                    continue

                for look in ("same", "next"):
                    own, met, broken = turn_score(places[still], places[turned], names, bans, weight, look)
                    best = int(own.argmax())
                    null = [
                        float(turn_score(places[still], dealt(places[turned]), names, bans, weight, look)[0].max())
                        for _ in range(DRAWS)
                    ]
                    as_good = sum(one >= own.max() for one in null)
                    flag = "  <<<" if as_good == 0 else ""
                    print(
                        f"  {still} > {turned} {look}: turn {best * 360 / STEPS:6.1f}  score {own.max():6.1f} "
                        f"({int(met[:, best].sum())} of {len(names)} kinds, bans broken {int(broken[:, best].sum())} "
                        f"of {len(bans)})  dealt {sum(null) / len(null):6.1f} ({min(null):.1f}-{max(null):.1f})  "
                        f"{as_good}/{DRAWS}{flag}"
                    )
                    if flag:
                        print(
                            "      on a ray: " + " ".join(f"{a}{b}" for (a, b), hit in zip(names, met[:, best]) if hit)
                        )


def turn_score(
    still: list[list[Place]],
    turned: list[list[Place]],
    names: list[tuple[Sign, Sign]],
    bans: list[tuple[Sign, Sign]],
    weight: numpy.ndarray,
    look: str,
) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]:
    """For every turn the weighted joints on a ray minus twice the mean weight for every ban broken."""
    met = rays(still, turned, names, look)
    broken = rays(still, turned, bans, look)
    return weight @ met - (weight.mean() * 2) * broken.sum(axis=0), met, broken


def places_of(ring: int) -> list[list[Place]]:
    """The signs of a ring item by item, each with the angles of its start and end."""
    out = []
    for item, found in zip(windows.ring_items(ring), sources.wheel.glyphs(ring)):
        glyphs = list(found.glyphs)
        if len(glyphs) == len(item):
            out.append([(sign, glyph.start, glyph.end) for sign, glyph in zip(item, glyphs)])
            continue

        start, width = glyphs[0].start, ((glyphs[-1].end - glyphs[0].start) % 360) / len(item)
        out.append(
            [(sign, (start + at * width) % 360, (start + (at + 1) * width) % 360) for at, sign in enumerate(item)]
        )
    return out


def dealt(items: list[list[Place]]) -> list[list[Place]]:
    """The items in a new order around the ring, each with its own width, the gaps where they were."""
    gaps = [(b[0][1] - a[-1][2]) % 360 for a, b in zip(items, items[1:] + items[:1])]
    order = random.sample(items, len(items))
    at, out = items[0][0][1], []
    for item, gap in zip(order, gaps):
        base = item[0][1]
        out.append(
            [(sign, (at + (start - base) % 360) % 360, (at + (end - base) % 360) % 360) for sign, start, end in item]
        )
        at = (out[-1][-1][2] + gap) % 360
    return out


def rays(
    still: list[list[Place]], turned: list[list[Place]], pairs: list[tuple[Sign, Sign]], look: str
) -> numpy.ndarray:
    """
    For every pair (a on the still ring, b on the turned one) the turns at which they meet: `same` b stands on the
    ray of a, `next` b stands on the ray just past the end of a.
    """
    wanted = collections.defaultdict(list)
    for at, (a, b) in enumerate(pairs):
        wanted[(a, b)].append(at)
    met = numpy.zeros((len(pairs), STEPS), dtype=bool)
    step = 360 / STEPS
    for a, a_start, a_end in (place for item in still for place in item):
        a_half = ((a_end - a_start) % 360) / 2
        a_centre = a_start + a_half
        for b, b_start, b_end in (place for item in turned for place in item):
            rows = wanted.get((a, b))
            if not rows:
                continue

            b_half = ((b_end - b_start) % 360) / 2
            b_centre = b_start + b_half
            target, reach = (a_centre, max(a_half, b_half)) if look == "same" else (a_end + 0.5, b_half)
            centre = (target - b_centre) % 360
            low, high = int((centre - reach) / step), int((centre + reach) / step)
            for turn in range(low, high + 1):
                met[rows, turn % STEPS] = True
    return met


def borders(texts: list[str]) -> None:
    inside, _ = wheel_pairs()
    triples = {item[at : at + 3] for ring in RINGS for item in windows.ring_items(ring) for at in range(len(item) - 2)}
    for which in texts:
        lines = text_of(which)
        counts = counts_of(lines)
        seen = {
            pair: times
            for pair, times in counts["pairs"].items()
            if pair not in inside and not set(pair) & set(BENCHES)
        }
        print(f"\n===== {which}: joints without benches {sum(seen.values())}")
        for ring in RINGS:
            items = windows.ring_items(ring)
            for name, backwards in (("reading on", False), ("reading back", True)):
                own = border_hits(items, seen, backwards)
                null = [border_hits(random.sample(items, len(items)), seen, backwards) for _ in range(BORDER_DRAWS)]
                centre = sum(null) / len(null)
                spread = (sum((one - centre) ** 2 for one in null) / len(null)) ** 0.5 or 1e-9
                print(
                    f"  ring {ring}, {name}: joints that are a border of two neighbours {own}, items in a new order "
                    f"{centre:.0f} ({min(null)}-{max(null)}), z {(own - centre) / spread:+.1f}, "
                    f"{sum(one >= own for one in null)}/{BORDER_DRAWS}"
                )
        three_sign_joints(lines, inside, triples)


def border_hits(order: list[Signs], seen: dict, backwards: bool) -> int:
    order = order[::-1] if backwards else order
    found = {(a[-1], b[0]) for a, b in zip(order, order[1:] + order[:1])}
    return sum(times for pair, times in seen.items() if pair in found)


def three_sign_joints(lines: Lines, inside: set, triples: set) -> None:
    three = collections.Counter()
    words = collections.defaultdict(collections.Counter)
    spots = collections.defaultdict(collections.Counter)
    for line in lines:
        for word in line:
            for at in range(len(word) - 2):
                trio = word[at : at + 3]
                if trio not in triples and trio[:2] in inside and trio[1:] in inside:
                    three[trio] += 1
                    words[trio]["".join(word)] += 1
                    spots[trio]["start" if at == 0 else "end" if at == len(word) - 3 else "mid"] += 1
    total = sum(len(word) - 2 for line in lines for word in line if len(word) > 2)
    print(
        f"  joints of three signs (both pairs stand in items, the three in none): {sum(three.values())} of {total} threes"
    )
    for trio, times in three.most_common(22):
        print(
            f"    {''.join(trio):<8} {times:5d}  {spots[trio]['start']:4d}/{spots[trio]['mid']:4d}/{spots[trio]['end']:4d}  "
            + ", ".join(f"{word} {n}" for word, n in words[trio].most_common(4))
        )


def slots(texts: list[str]) -> None:
    for which in texts:
        lines = text_of(which)
        print(f"\n===== {which}")
        for named in SLOT_STEPS:
            items = [fold(item, named) for ring in RINGS for item in windows.ring_items(ring)]
            runs = {
                size: {item[at : at + size] for item in items for at in range(len(item) - size + 1)}
                for size in (2, 3, 4)
            }
            words = [fold(word, named) for line in lines for word in line]
            shares = []
            for size in (2, 3, 4):
                seen = collections.Counter(word[at : at + size] for word in words for at in range(len(word) - size + 1))
                shares.append(
                    sum(times for run, times in seen.items() if run in runs[size]) / max(1, sum(seen.values()))
                )
            whole = sum(
                any(word == item[at : at + len(word)] for item in items for at in range(len(item) - len(word) + 1))
                for word in words
            ) / len(words)
            print(
                f"  slots {'+'.join(named) or 'none':<28} inside an item: pairs {shares[0]:.2f}, threes {shares[1]:.2f}, "
                f"fours {shares[2]:.2f}; whole words that are one run of one item {whole:.2f}"
            )
        staying_joints(lines, SLOT_STEPS[-1])


def fold(word: Signs, named: tuple[str, ...]) -> Signs:
    """
    The signs with the slots named folded: every gallows one sign G, ch and sh one sign C, a run of e (of i) one
    sign; `through` reads a benched gallows as the bare gallows first.
    """
    out = []
    for sign in word:
        sign = BENCHED.get(sign, sign) if "through" in named else sign
        for slot in named:
            if slot in SLOT_SIGNS:
                sign = SLOT_SIGNS[slot].get(sign, sign)
        if sign in named and out and out[-1] == sign:
            continue

        out.append(sign)
    return tuple(out)


def staying_joints(lines: Lines, named: tuple[str, ...]) -> None:
    items = [fold(item, named) for ring in RINGS for item in windows.ring_items(ring)]
    pairs = {item[at : at + 2] for item in items for at in range(len(item) - 1)}
    threes = {item[at : at + 3] for item in items for at in range(len(item) - 2)}
    two, three, shown = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
    for line in lines:
        for word in line:
            short = fold(word, named)
            for at in range(len(short) - 1):
                if short[at : at + 2] not in pairs:
                    two[short[at : at + 2]] += 1
                    shown[short[at : at + 2]]["".join(word)] += 1
            for at in range(len(short) - 2):
                trio = short[at : at + 3]
                if trio not in threes and trio[:2] in pairs and trio[1:] in pairs:
                    three[trio] += 1
                    shown[trio]["".join(word)] += 1
    for name, found in (("pairs", two), ("threes", three)):
        print(f"  joints that stay with every slot free, {name} ({sum(found.values())}):")
        for run, times in found.most_common(14):
            print(
                f"    {' '.join(run):<10} {times:5d}  "
                + ", ".join(f"{word} {n}" for word, n in shown[run].most_common(5))
            )


def after(texts: list[str]) -> None:
    inside, _ = wheel_pairs()
    for which in texts:
        counts = counts_of(text_of(which))
        print(
            f"\n===== {which}: after the sign, what follows at a joint inside a word / over the space (shares; "
            "a bench with a gallows is `bench`)"
        )
        for a in AFTER_SIGNS:
            joint, seam = collections.Counter(), collections.Counter()
            for (x, b), times in counts["pairs"].items():
                if x == a and (x, b) not in inside:
                    joint[bench_folded(b)] += times
            for (x, b), times in counts["seams"].items():
                if x == a:
                    seam[bench_folded(b)] += times
            joints, seams = max(1, sum(joint.values())), max(1, sum(seam.values()))
            every = set(joint) | set(seam)
            keys = sorted(every, key=lambda key: (-(joint[key] / joints + seam[key] / seams), key))[:9]
            distance = sum(abs(joint[key] / joints - seam[key] / seams) for key in every) / 2
            print(
                f"  {a}: joints {sum(joint.values())}, spaces {sum(seam.values())}, distance {distance:.2f}   "
                + "  ".join(f"{key} {joint[key] / joints:.2f}/{seam[key] / seams:.2f}" for key in keys)
            )


def bench_folded(sign: Sign) -> Sign:
    return "bench" if sign in BENCHES else sign


if __name__ == "__main__":
    main()
