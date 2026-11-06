"""
Frames and seams across the rings of f57v under a turn of the discs (item 3 of the plan of the wheel thread;
RemoteFox 6 Nov 2026: "to že to nevychází u jiných rámů znamená že něco mezitím nechápeme. nějakou rotaci nebo
tak něco").

Question  Inside one ring two groups of marks dress the word after them (o d okeeod, l o lkeeol on ring 3; I68)
          and 13 of 14 groups of rings 1 and 3 read as a seam with the word after them (I90, I145). The others
          do not fit. Do marks of one ring and words of another ring make frames or seams once the discs stand
          at some turn: the marks of ring Y lying radially over the start and the end of a word of ring X?
Measure   For every ordered pair (X a ring with words: 1, 3, 4; Y any other ring) and every relative turn d of a
          grid (the 68 clicks of the row by default) the line through the middle of the first (last) sign of a
          word of X crosses ring Y; the sign it falls in, or the nearest sign within TOLERANCE degrees (half a
          click), is the mark over the start (end) when its item is a mark or a numbered sign.
            frame  the word's first sign is the mark over its start and its last sign the mark over its end;
            seam   the mark over its start and the word fit the seam table: seam_table.fit >= FIT, the mark the end
                   of the word before, the word's start the one the text writes most often after that end (I90 with
                   the table of I145; text of hands 1 to 3, paragraphs, box.sources with his readings, canon);
            strong the end of the mark and the first unit of the word are a strong seam of the table of I145 (lift
                   >= STRONG_LIFT, z >= STRONG_Z against the words dealt anew in the line, >= STRONG_MIN seen, a row
                   of >= seam_table.FLOOR pairs; the criterion of I193) for half the weight of their readings or
                   more. The fit of I90 is easy (the start the text writes most often given the next unit is o or
                   nothing after nearly every end; I90: "začátek nic sedí snadno"), 20 to 30 words fit it at every
                   setting of a dealt wheel and six planted ones do not stand out; a strong seam is rare.
          Signs as the VM has them (geometry_vm.wheel_items: ch, sh and 169v one sign each, 171' a sign of its own,
          r and s apart), angles measured on the scan (box.sources.wheel.glyphs).
Splits    12|34: rings 3 and 4 turn by a against rings 1 and 2; every pair across the two discs ((1,3), (1,4),
          (3,1), (3,2), (4,1), (4,2)) takes that turn, pairs inside a disc stay as drawn (printed apart, no turn).
          1|2|34: ring 2 turns by b against ring 1 as well, 68 x 68 settings: (1,2) takes -b, (3,2) and (4,2)
          a - b. The statistic of a setting is the sum of frames (seams, strong seams) over the pairs across discs.
Null      the same scan with the same settings and the same maximum, on
            deal  the items of rings 1, 3 and 4 dealt anew among the places of their ring (an item keeps its signs
                  and its length, the gaps of the ring stay in their order; ring 2, the row, stays);
            turn  every ring turned by an angle of its own (uniform, continuous): the discs no longer rigid.
          p = share of draws whose best setting reaches the real best. Every draw of a null is one wheel.
Control   a dealt wheel (no alignment of the real one left) with PLANT_SIZES words of the pairs across discs rewritten at
          one setting: frame, the word's first and last sign set to the marks over them; seam (strong), the word
          replaced by a word of the wheel that fits the mark over its start (fit 1; a strong seam with it; its first
          sign keeps its arc). The scan must put
          the planted setting first and alone, above the 95th percentile of the deal null and of the turn null of
          the planted wheel; BASES dealt wheels per split and statistic. The smallest size that passes on every
          base is the effect a no on the real wheel stands on.
Prediction written before the real wheel was scanned (6 Nov 2026): no setting of either split makes more frames or
          seams than the nulls give (p > 0.05); the two frames of ring 3 and the seams of I90 are things of one ring.
          A setting above both nulls would be a candidate for the turn of the inner disc to read by.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/frame_seam_turn.py control > results/2026-11-06_frame_seam_turn/frame_seam_turn_control.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/frame_seam_turn.py wheel > results/2026-11-06_frame_seam_turn/frame_seam_turn_run.txt
(--grid 360 scans one degree steps instead of the 68 clicks)
"""

from __future__ import annotations

import random
import hashlib
import argparse
import itertools
import numpy as np
from pathlib import Path
from box import sources
from dataclasses import dataclass
from box.wheel import geometry_vm
from box.language import seam_table

WORD_RINGS = (1, 3, 4)
MARK_RINGS = (1, 2, 3, 4)
DEALT_RINGS = (1, 3, 4)
MARK_KINDS = ("mark", "sign")
CLICKS = sources.wheel.ROW_ITEMS
TOLERANCE = 360 / CLICKS / 2
SPLITS = {"12|34": ((1, 2), (3, 4)), "1|2|34": ((1,), (2,), (3, 4))}
STATS = ("frame", "seam", "strong")
FIT = 0.5
STRONG_LIFT, STRONG_Z, STRONG_MIN = 2.0, 3.0, 20.0
TABLE_DEALS = 100
DRAWS = 200
CONTROL_DRAWS = 100
TURN_DRAWS = 40
PLANT_SIZES = (4, 6, 8, 12)
BASES = 5
LEVEL = 0.95
SEED = 1
SHOWN = 12
TOP = 5


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("control", "wheel"))
    parser.add_argument("--grid", type=int, default=CLICKS, help="settings of a turn round the wheel (68 clicks)")
    args = parser.parse_args()

    text = sources.pages(hands="123", kind="P")
    seams = SeamFit(text)
    real = wheel_of_scan()
    print(sources.banner(text))
    print(f"script {Path(__file__).name} sha256 {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]}; read layer {sources.fingerprint()['sha256'][:16]}")
    print(f"grid {args.grid} settings per turn ({360 / args.grid:.2f} deg), tolerance {TOLERANCE:.2f} deg, fit >= {FIT}, seed {SEED}")
    print(
        f"seam table: {seams.pairs:.0f} pairs of words, {len(seams.seams)} strong seams ({', '.join(f'-{seam_table.show(a)}>{seam_table.show(b)} {lift:.1f}' for (a, b), lift in sorted(seams.seams.items(), key=lambda kv: -kv[1]))})"
    )
    print(
        f"drawn wheel, inside one ring: I68 frames (group of two marks or more, the word after starts with the first and ends with the last two) {i68()}; I90 seams (the word after the group) {i90(seams)}"
    )
    print("prediction (written before the real wheel was scanned): no setting of 12|34 or 1|2|34 above both nulls (p > 0.05)")
    if args.what == "control":
        control(real, seams, args.grid)
    else:
        measure_wheel(real, seams, args.grid)


def wheel_of_scan() -> Wheel:
    out = {}
    for number, found in geometry_vm.wheel_items().items():
        out[number] = Ring(number, tuple(Item(item.text, item.kind, item.start, item.end, tuple(Sign(sign.text, sign.start, sign.end) for sign in item.signs)) for item in found))
    return out


def i68() -> str:
    found = tried = 0
    for ring in (1, 3):
        items = [item.text for item in sources.wheel.items(ring)]
        for marks, _, after in seam_table.groups(f"prstenec{ring}", items):
            glyphs = [glyph for mark in marks for glyph in sources.wheel.pieces(mark)]
            word = sources.wheel.pieces(after)
            if len(glyphs) < 2:
                continue
            tried += 1
            found += word[0] == glyphs[0] and sorted(word[-2:]) == sorted(glyphs[-2:])
    return f"{found} of {tried}"


def i90(seams: SeamFit) -> str:
    fits = judged = 0
    for ring in (1, 3):
        items = [item.text for item in sources.wheel.items(ring)]
        for marks, _, after in seam_table.groups(f"prstenec{ring}", items):
            score = seams.score(marks[-1], after)
            if score is None:
                continue
            judged += 1
            fits += score >= FIT
    return f"{fits} of {judged}"


def control(real: Wheel, seams: SeamFit, grid: int) -> None:
    """
    Planted frames and seams on dealt wheels, PLANT_SIZES words at one setting: the scan must find the planted
    setting and the nulls stay below it. The smallest size that passes on every base is what a no on the real
    wheel can stand on.
    """
    rng = random.Random(SEED)
    deal_null = [profiles(dealt(real, rng), seams, grid) for _ in range(CONTROL_DRAWS)]
    print(f"\n=== control: {PLANT_SIZES} planted words at one setting on {BASES} dealt wheels per split; deal null {CONTROL_DRAWS} draws, turn null of each planted wheel {TURN_DRAWS}")
    smallest: dict[tuple[str, str], int | None] = {}
    for split, discs in SPLITS.items():
        deal_max = {stat: np.array([scan(found, split, grid)[stat].max() for found in deal_null]) for stat in STATS}
        deal_level = {stat: float(np.quantile(deal_max[stat], LEVEL)) for stat in STATS}
        print(f"\n-- {split}: deal null best " + "; ".join(f"{stat} mean {deal_max[stat].mean():.2f}, {LEVEL:.0%} {deal_level[stat]:.2f}, max {deal_max[stat].max():.0f}" for stat in STATS))
        bases = []
        for _ in range(BASES):
            base = dealt(real, rng)
            bases.append((base, scan(profiles(base, seams, grid), split, grid), tuple(rng.randrange(1, grid) for _ in range(len(discs) - 1))))
        print("   unplanted bases, best: " + "; ".join(f"{stat} {[int(found[stat].max()) for _, found, _ in bases]}" for stat in STATS))
        for stat in STATS:
            smallest[split, stat] = None
            for size in PLANT_SIZES:
                lines, passed = [], 0
                for base, _, setting in bases:
                    line, ok = planted_check(base, split, setting, stat, size, deal_level[stat], seams, grid, rng)
                    lines.append(line)
                    passed += ok
                print(f"   {stat:6} {size:2} planted: {passed} of {BASES} pass | " + " | ".join(lines))
                if passed == BASES and smallest[split, stat] is None:
                    smallest[split, stat] = size
    print("\ncontrol, smallest planted size that passes on every base: " + "; ".join(f"{split} {stat} {size if size is not None else 'none'}" for (split, stat), size in smallest.items()))


def planted_check(base: Wheel, split: str, setting: tuple[int, ...], stat: str, size: int, deal_level: float, seams: SeamFit, grid: int, rng: random.Random) -> tuple[str, bool]:
    """One planted wheel: rank of the planted setting, its value against the deal null and its own turn null."""
    try:
        planted = plant(base, split, setting, stat, size, seams, grid, rng)
    except ValueError:
        return f"{setting} cannot plant", False

    values = scan(profiles(planted, seams, grid), split, grid)[stat]
    value = values[setting_index(setting, grid)]
    above = int(np.sum(values > value))
    tied = int(np.sum(values == value)) - 1
    turn_level = float(np.quantile([scan(profiles(turned(planted, rng), seams, grid), split, grid)[stat].max() for _ in range(TURN_DRAWS)], LEVEL))
    ok = above == 0 and tied == 0 and value > deal_level and value > turn_level
    return f"{setting} {value:.0f} r{above + 1} t{tied} turn {turn_level:.1f} {'pass' if ok else 'FAIL'}", ok


def measure_wheel(real: Wheel, seams: SeamFit, grid: int) -> None:
    rng = random.Random(SEED + 1)
    found = profiles(real, seams, grid)
    deal_null = [profiles(dealt(real, rng), seams, grid) for _ in range(DRAWS)]
    turn_null = [profiles(turned(real, rng), seams, grid) for _ in range(DRAWS)]

    print("\n=== every pair at the drawn wheel (d = 0; pairs inside a disc never turn)")
    for x, y in sorted(found):
        profile = found[x, y]
        print(f"   words of ring {x}, marks of ring {y}: frames {profile.frame[0]:.0f}, seams {profile.fits[0]:.0f} of {profile.judged[0]:.0f}, strong {profile.strong[0]:.0f}")

    for split in SPLITS:
        real_scan = scan(found, split, grid)
        grid_settings = settings(split, grid)
        print(f"\n=== {split}: {len(grid_settings)} settings, pairs across discs {cross_pairs(split)}")
        for stat in STATS:
            values = real_scan[stat]
            best = values.max()
            winners = [grid_settings[k] for k in np.flatnonzero(values == best)]
            deal_max = np.array([scan(profile, split, grid)[stat].max() for profile in deal_null])
            turn_max = np.array([scan(profile, split, grid)[stat].max() for profile in turn_null])
            p_deal, p_turn = float(np.mean(deal_max >= best)), float(np.mean(turn_max >= best))
            drawn = values[0]
            judged = f", judged {real_scan['judged'][np.flatnonzero(values == best)[0]]:.0f}" if stat != "frame" else ""
            verdict = "above both nulls" if max(p_deal, p_turn) <= 1 - LEVEL else "within the nulls"
            print(
                f"-- {stat}: best {best:.0f} at {winners[:SHOWN]}{' ...' if len(winners) > SHOWN else ''} ({len(winners)} settings){judged}; drawn wheel {drawn:.0f}; deal null best mean {deal_max.mean():.2f} [{deal_max.min():.0f} {deal_max.max():.0f}] p {p_deal:.3f}; turn null mean {turn_max.mean():.2f} [{turn_max.min():.0f} {turn_max.max():.0f}] p {p_turn:.3f} -> {verdict}"
            )
            if stat == "seam":
                continue
            for k in np.argsort(-values, kind="stable")[:TOP]:
                setting = grid_settings[k]
                print(f"   {stat} at {setting} ({values[k]:.0f}; turns in degrees {tuple(round(step * 360 / grid, 2) for step in setting)}):")
                for line in aligned(real, split, setting, stat, seams, grid):
                    print(f"      {line}")
        print(f"-- per pair (secondary, {len(cross_pairs(split))} pairs, best turn of each pair alone against the deal null of that pair)")
        for x, y in cross_pairs(split):
            for stat in STATS:
                values = found[x, y].values(stat)
                null_max = np.array([profile[x, y].values(stat).max() for profile in deal_null])
                print(
                    f"   ({x},{y}) {stat:5} best {values.max():.0f} at d {np.flatnonzero(values == values.max()).tolist()[:6]}; deal null mean {null_max.mean():.2f}, p {np.mean(null_max >= values.max()):.3f}"
                )


def profiles(wheel: Wheel, seams: SeamFit, grid: int) -> dict[tuple[int, int], Profile]:
    """Frames and seams of every ordered pair (word ring, mark ring) at every relative turn d of the grid."""
    tables = {number: sign_table(wheel[number]) for number in MARK_RINGS}
    turns = np.arange(grid) * 360 / grid
    out = {}
    for x in WORD_RINGS:
        words = [item for item in wheel[x].items if item.kind == "word"]
        first = np.array([word.signs[0].middle for word in words])
        last = np.array([word.signs[-1].middle for word in words])
        for y in MARK_RINGS:
            if y == x:
                continue
            over_first = marks_over(tables[y], first[None, :] + turns[:, None])
            over_last = marks_over(tables[y], last[None, :] + turns[:, None])
            frame, fits, strong, judged = np.zeros(grid), np.zeros(grid), np.zeros(grid), np.zeros(grid)
            for d, k in zip(*np.nonzero(over_first != "")):
                word = words[k]
                mark = over_first[d, k]
                if mark == word.signs[0].text and over_last[d, k] == word.signs[-1].text:
                    frame[d] += 1
                strong[d] += seams.strong(mark, word.text)
                score = seams.score(mark, word.text)
                if score is None:
                    continue
                judged[d] += 1
                fits[d] += score >= FIT
            out[x, y] = Profile(frame, fits, strong, judged)
    return out


def sign_table(ring: Ring) -> SignTable:
    signs = [(sign, item.kind in MARK_KINDS) for item in ring.items for sign in item.signs]
    return SignTable(
        np.array([sign.start for sign, _ in signs]),
        np.array([sign.end for sign, _ in signs]),
        np.array([sign.text if mark else "" for sign, mark in signs] + [""], dtype=object),
    )


def marks_over(table: SignTable, angles: np.ndarray) -> np.ndarray:
    """The mark each line at angles crosses on the ring ("" over a word, in a gap wider than TOLERANCE)."""
    at = angles[..., None] % 360
    inside = (at - table.starts) % 360 <= (table.ends - table.starts) % 360
    distance = np.where(inside, 0.0, np.minimum((table.starts - at) % 360, (at - table.ends) % 360))
    nearest = distance.argmin(axis=-1)
    nearest = np.where(distance.min(axis=-1) <= TOLERANCE, nearest, len(table.texts) - 1)
    return table.texts[nearest]


def scan(found: dict[tuple[int, int], Profile], split: str, grid: int) -> dict[str, np.ndarray]:
    """Frames, seams that fit and seams judged at every setting of the split, summed over the pairs across discs."""
    turn = ring_turns(split, grid)
    out = {"frame": 0, "seam": 0, "strong": 0, "judged": 0}
    for x, y in cross_pairs(split):
        d = (turn[x] - turn[y]) % grid
        out["frame"] = out["frame"] + found[x, y].frame[d]
        out["seam"] = out["seam"] + found[x, y].fits[d]
        out["strong"] = out["strong"] + found[x, y].strong[d]
        out["judged"] = out["judged"] + found[x, y].judged[d]
    return out


def ring_turns(split: str, grid: int) -> dict[int, np.ndarray]:
    """The turn of every ring (in steps of the grid, ring 1 never turns) at every setting of the split."""
    every = np.array(settings(split, grid), dtype=np.int64).reshape(-1, len(SPLITS[split]) - 1)
    out = {}
    for disc, rings in enumerate(SPLITS[split]):
        for number in rings:
            out[number] = np.zeros(len(every), dtype=np.int64) if disc == 0 else every[:, disc - 1]
    return out


def settings(split: str, grid: int) -> list[tuple[int, ...]]:
    """Turns of the discs after the first, the drawn wheel first."""
    return list(itertools.product(range(grid), repeat=len(SPLITS[split]) - 1))


def setting_index(setting: tuple[int, ...], grid: int) -> int:
    return int(np.ravel_multi_index(setting, (grid,) * len(setting)))


def cross_pairs(split: str) -> list[tuple[int, int]]:
    disc = {number: k for k, rings in enumerate(SPLITS[split]) for number in rings}
    return [(x, y) for x in WORD_RINGS for y in MARK_RINGS if disc[x] != disc[y]]


def dealt(wheel: Wheel, rng: random.Random) -> Wheel:
    out = dict(wheel)
    for number in DEALT_RINGS:
        out[number] = deal_ring(wheel[number], rng)
    return out


def deal_ring(ring: Ring, rng: random.Random) -> Ring:
    """The items laid anew in a random order from the ring's start, each keeping its length and the gaps their order."""
    items = ring.items
    gaps = [(items[(k + 1) % len(items)].start - items[k].end) % 360 for k in range(len(items))]
    order = list(items)
    rng.shuffle(order)
    at = items[0].start
    placed = []
    for item, gap in zip(order, gaps):
        placed.append(item.turned(at - item.start))
        at = (at + item.length + gap) % 360
    return Ring(ring.number, tuple(placed))


def turned(wheel: Wheel, rng: random.Random) -> Wheel:
    out = {}
    for number, ring in wheel.items():
        angle = rng.uniform(0, 360)
        out[number] = Ring(number, tuple(item.turned(angle) for item in ring.items))
    return out


def plant(base: Wheel, split: str, setting: tuple[int, ...], stat: str, size: int, seams: SeamFit, grid: int, rng: random.Random) -> Wheel:
    """
    size words of the pairs across discs rewritten so that they make a frame (stat "frame") or a fitting seam
    ("seam") with the marks over them at the setting.

    Raises:
        ValueError: When the setting does not lay size words under marks.
    """
    index = setting_index(setting, grid)
    turn = {number: int(turns[index]) for number, turns in ring_turns(split, grid).items()}
    candidates = []
    for x, y in cross_pairs(split):
        table = sign_table(base[y])
        angle = (turn[x] - turn[y]) * 360 / grid
        for place, item in enumerate(base[x].items):
            if item.kind != "word":
                continue
            start = marks_over(table, np.array([item.signs[0].middle + angle]))[0]
            end = marks_over(table, np.array([item.signs[-1].middle + angle]))[0]
            if letter(start) and (stat != "frame" or letter(end)):
                candidates.append((x, place, start, end))

    pool = [item for number in WORD_RINGS for item in base[number].items if item.kind == "word"]
    rng.shuffle(candidates)
    items = {number: list(ring.items) for number, ring in base.items()}
    done: set[tuple[int, int]] = set()
    for x, place, start, end in candidates:
        if (x, place) in done:
            continue
        item = items[x][place]
        if stat == "frame":
            new = item.with_ends(start, end)
        else:
            fitting = [word for word in pool if word.text != item.text and (seams.score(start, word.text) == 1.0 if stat == "seam" else seams.strong(start, word.text))]
            if not fitting:
                continue
            new = item.spelled_as(rng.choice(fitting))
        items[x][place] = new
        done.add((x, place))
        if len(done) == size:
            break
    if len(done) < size:
        raise ValueError(f"setting {setting} of {split} lays only {len(done)} words under marks for a {stat}")
    return {number: Ring(number, tuple(found)) for number, found in items.items()}


def letter(mark: str) -> bool:
    return bool(mark) and not mark.startswith("@")


def aligned(wheel: Wheel, split: str, setting: tuple[int, ...], stat: str, seams: SeamFit, grid: int) -> list[str]:
    """What makes the statistic at a setting: the words and the marks over them."""
    index = setting_index(setting, grid)
    turn = {number: int(turns[index]) for number, turns in ring_turns(split, grid).items()}
    out = []
    for x, y in cross_pairs(split):
        table = sign_table(wheel[y])
        angle = (turn[x] - turn[y]) * 360 / grid
        for item in wheel[x].items:
            if item.kind != "word":
                continue
            first, last = item.signs[0].middle, item.signs[-1].middle
            start = marks_over(table, np.array([first + angle]))[0]
            end = marks_over(table, np.array([last + angle]))[0]
            if not start:
                continue
            where = f"ring {x} {item.text} (first sign {first:.1f}, last {last:.1f} deg as drawn)"
            if stat == "frame" and start == item.signs[0].text and end == item.signs[-1].text:
                out.append(f"{where} under ring {y} {start} at {(first + angle) % 360:.1f} ... {end} at {(last + angle) % 360:.1f} deg as drawn on ring {y}")
            if stat == "strong" and seams.strong(start, item.text):
                out.append(f"{where} after ring {y} {start} at {(first + angle) % 360:.1f} deg as drawn on ring {y}: {seams.strong_cells(start, item.text)}")
    return out


class SeamFit:
    """The seam table of I145 on the text and the fit of a mark and a word (seam_table.fit), cached."""

    def __init__(self, text: sources.Text) -> None:
        self.reader = seam_table.Reader(sources.CANON)
        table = seam_table.Text(seam_table.text_lines(text), self.reader)
        self.pairs = table.pairs
        self.starts = table.starts()
        self.seams = strong_seams(table.table("first", TABLE_DEALS, random.Random(SEED)))
        self.cache: dict[tuple[str, str], tuple[float | None, str]] = {}
        self.strong_cache: dict[tuple[str, str], bool] = {}

    def score(self, mark: str, word: str) -> float | None:
        return self.fitted(mark, word)[0]

    def strong(self, mark: str, word: str) -> bool:
        """The end of the mark and the first unit of the word are a strong seam for half their weight or more."""
        if (mark, word) not in self.strong_cache:
            ends, firsts = self.reader.features(mark)["last"], self.reader.features(word)["first"]
            weight = sum(we * wf for end, we in ends.items() for first, wf in firsts.items() if (end, first) in self.seams)
            self.strong_cache[mark, word] = weight >= 0.5
        return self.strong_cache[mark, word]

    def strong_cells(self, mark: str, word: str) -> str:
        ends, firsts = self.reader.features(mark)["last"], self.reader.features(word)["first"]
        return ", ".join(f"-{seam_table.show(end)} > {seam_table.show(first)} {self.seams[end, first]:.2f}x" for end in ends for first in firsts if (end, first) in self.seams)

    def shown(self, mark: str, word: str) -> str:
        return self.fitted(mark, word)[1]

    def fitted(self, mark: str, word: str) -> tuple[float | None, str]:
        if (mark, word) not in self.cache:
            self.cache[mark, word] = seam_table.fit(self.starts, self.reader, mark, word)
        return self.cache[mark, word]


def strong_seams(table: seam_table.Table) -> dict[tuple[str, str], float]:
    """The strong seams of the table (end, first unit of the next word) with their lift."""
    rows = table.observed.sum(axis=1)
    out = {}
    for r, c in zip(*np.nonzero(table.observed >= STRONG_MIN)):
        if rows[r] >= seam_table.FLOOR and table.lift[r, c] >= STRONG_LIFT and table.z[r, c] >= STRONG_Z:
            out[table.rows[r], table.columns[c]] = float(table.lift[r, c])
    return out


@dataclass(frozen=True, slots=True)
class Sign:
    text: str
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360

    def turned(self, angle: float) -> Sign:
        return Sign(self.text, (self.start + angle) % 360, (self.end + angle) % 360)


@dataclass(frozen=True, slots=True)
class Item:
    text: str
    kind: str
    start: float
    end: float
    signs: tuple[Sign, ...]

    @property
    def length(self) -> float:
        return (self.end - self.start) % 360

    def turned(self, angle: float) -> Item:
        return Item(self.text, self.kind, (self.start + angle) % 360, (self.end + angle) % 360, tuple(sign.turned(angle) for sign in self.signs))

    def with_ends(self, first: str, last: str) -> Item:
        texts = [sign.text for sign in self.signs]
        texts[0], texts[-1] = first, last
        signs = tuple(Sign(text, sign.start, sign.end) for text, sign in zip(texts, self.signs))
        return Item("".join(texts), self.kind, self.start, self.end, signs)

    def spelled_as(self, other: Item) -> Item:
        """This item's arc written with the signs of another word: the first sign keeps its arc, the rest share what is left."""
        first = Sign(other.signs[0].text, self.signs[0].start, self.signs[0].end)
        rest = other.signs[1:]
        room = (self.end - self.signs[0].end) % 360
        step = room / len(rest) if rest else 0.0
        signs = (first, *(Sign(sign.text, (self.signs[0].end + k * step) % 360, (self.signs[0].end + (k + 1) * step) % 360) for k, sign in enumerate(rest)))
        return Item(other.text, self.kind, self.start, self.end, signs)


@dataclass(frozen=True, slots=True)
class Ring:
    number: int
    items: tuple[Item, ...]


@dataclass(frozen=True, slots=True)
class SignTable:
    starts: np.ndarray
    ends: np.ndarray
    texts: np.ndarray


@dataclass(frozen=True, slots=True)
class Profile:
    frame: np.ndarray
    fits: np.ndarray
    strong: np.ndarray
    judged: np.ndarray

    def values(self, stat: str) -> np.ndarray:
        return {"frame": self.frame, "seam": self.fits, "strong": self.strong}[stat]


Wheel = dict[int, Ring]


if __name__ == "__main__":
    main()
