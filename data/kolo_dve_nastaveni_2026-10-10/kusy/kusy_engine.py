"""
Engine of cracker 'kusy': is the change of a piece between the lines of a block a fixed shift along an order of
the pieces, the shift given by the two signs before the lines?

Model    A disc holds the pieces of one kind (back piece, front piece without start, ...) in some order. Under a
         sign the scribe writes the piece that stands h(sign) places further. Two lines of a block are the same
         text, so for every column  place(piece in line 2) - place(piece in line 1) = h(sign 2) - h(sign 1) = k.
Shift k  D0 free (not taken from the wheel)
         D1 the row of 17: place of sign 2 - place of sign 1 (p = f, 169 = 169v), modulo 17
         D2 ring 4: index of the first standing of sign 2 - of sign 1, modulo 35
         D3 the same with the start bar as a cell, modulo 36
         D4 buckets: quarter of ring 4 (cells 9/9/9/9 with the start bar) of sign 2 - of sign 1, modulo 4
         D5 cell inside the quarter of ring 4, modulo 9
         A block is counted under D1..D5 only when both signs stand on that ring.
Measures (each is high if the claim is true)
  SA     same shift, same map: pairs of columns (in one pair of lines, or in two pairs of lines with the same
         shift; k and N-k are one shift read backwards) that hold the same piece in line 1 and the same piece in
         line 2. With a shift that is not 0 a column with the same piece in both lines is not counted (a turned
         disc leaves no piece in place); with shift 0 every column with the same piece counts 1.
         Under D0 only pairs of columns inside one pair of lines count, and equal pieces count too.
  NAT    orders that need no learning: number of e as a counter 0,1,2 (modulo 3) and the gallows k,t,p,f as a
         ring of four; hit when the piece of line 2 stands k steps after the piece of line 1 (forward or
         backward); under D0 the commonest step of every pair of lines.
  MS     the order learned: the most columns that one placing of the N commonest pieces on N places (one piece
         per place) can satisfy, found by swaps from several random starts (the same search for the nulls).
  DL     the order learned on the design blocks alone, applied to the other blocks: columns whose two pieces are
         placed the same way by every best placing of the design, and how many of them show the shift of their
         block.
Nulls    (a) the cells of every line but the first of a block shuffled among the columns of the block
         (b) the signs dealt anew among the lines
         (c) the signs of the row dealt anew among its 17 places and the marks of ring 4 among its mark places
Held-out The design blocks stay in as known text: counted are pairs of columns of which at least one is from a
         held-out block; the nulls touch the held-out blocks only (null c touches the wheel).
Merged   t>k, f>p, sh>ch, cth>ckh, cfh>cph, runs of i; the gallows of NAT are read unmerged.
"""

from __future__ import annotations

import random
import numpy as np
import kusy_common as kc
from collections import Counter
from collections import defaultdict

SA_UNITS = ("back", "front0", "group", "residue", "e", "gallows", "start")
DISTANCES = ("D0", "D1", "D2", "D3", "D4", "D5")
MODULUS = {"D1": 17, "D2": 35, "D3": 36, "D4": 4, "D5": 9}
NATURAL = {"e3": ("e", {0: 0, 1: 1, 2: 2}, 3), "gal4": ("rawgallows", {"k": 0, "t": 1, "p": 2, "f": 3}, 4)}
NATURAL_DISTANCES = ("D1", "D2", "D4")
MS_UNITS = ("back", "front0")
MS_DISTANCES = ("D1", "D3")
SAME_SIGN = {"p": "f", "169": "169v"}
PRIMARY = "SA:back:D1"
ROW_SIZE = 17
MS_RESTARTS = 3
DL_RESTARTS = 8
SWEEPS = 6

Leaf = list  # of (name, is_design, [(sign, [cell or None, ...]), ...])


class Wheel:
    def __init__(self, row: list[str] | None = None, ring4: list[tuple[str, str]] | None = None) -> None:
        self.row = row or [item["sign"] for item in kc.PACK["row"][:ROW_SIZE]]
        self.ring4 = ring4 or [(item["text"], item["kind"]) for item in kc.PACK["ring4"]]
        self.place: dict[str, int] = {}
        for at, sign in enumerate(self.row):
            self.place.setdefault(sign, at)
        self.first: dict[str, int] = {}
        for at, (text, kind) in enumerate(self.ring4):
            if kind == "mark":
                self.first.setdefault(text, at)
        self.known: dict[tuple[str, str, str], int | None] = {}

    def dealt(self, rng: random.Random) -> Wheel:
        row = self.row[:]
        rng.shuffle(row)
        marks = [text for text, kind in self.ring4 if kind == "mark"]
        rng.shuffle(marks)
        deal = iter(marks)
        return Wheel(row, [(next(deal), kind) if kind == "mark" else (text, kind) for text, kind in self.ring4])

    def shift(self, distance: str, first: str, second: str) -> int | None:
        key = (distance, first, second)
        if key not in self.known:
            self.known[key] = self.counted(distance, SAME_SIGN.get(first, first), SAME_SIGN.get(second, second))
        return self.known[key]

    def counted(self, distance: str, first: str, second: str) -> int | None:
        if distance == "D1":
            if first not in self.place or second not in self.place:
                return None
            return (self.place[second] - self.place[first]) % 17
        if first not in self.first or second not in self.first:
            return None
        i, j = self.first[first], self.first[second]
        if distance == "D2":
            return (j - i) % 35
        if distance == "D3":
            return (j - i) % 36
        if distance == "D4":
            return ((j + 1) * 4 // 36 - (i + 1) * 4 // 36) % 4
        return ((j + 1) % 9 - (i + 1) % 9) % 9


def leaf_of(blocks: list[kc.Block]) -> Leaf:
    """
    Blocks with their lines padded to the width of the block; a block with one line of text gives no pairs.
    """
    leaf = []
    for block in blocks:
        width = max(len(line.cells) for line in block.lines)
        leaf.append((block.word, block.design, [(line.sign, list(line.cells) + [None] * (width - len(line.cells))) for line in block.lines]))
    return leaf


def real_leaf() -> Leaf:
    return leaf_of(kc.transcript_blocks() + kc.project_blocks())


def pairs_of(leaf: Leaf) -> list[tuple]:
    """
    Every column of every pair of lines of a block: (design, pair of lines, sign 1, sign 2, cell 1, cell 2).
    """
    found = []
    for at, (_, design, lines) in enumerate(leaf):
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                for a, b in zip(lines[i][1], lines[j][1]):
                    if a is not None and b is not None:
                        found.append((design, (at, i, j), lines[i][0], lines[j][0], a, b))
    return found


def piece(cell: str, unit: str):
    if unit == "rawgallows":
        return kc.cut(cell, False).gallows
    return getattr(kc.cut(cell), unit)


def shuffled(leaf: Leaf, rng: random.Random, design: bool) -> Leaf:
    """
    Null (a): the cells of every line but the first shuffled among the columns, in the design blocks or in the others.
    """
    made = []
    for name, is_design, lines in leaf:
        if is_design != design:
            made.append((name, is_design, lines))
            continue
        made.append((name, is_design, [lines[0]] + [(sign, rng.sample(cells, len(cells))) for sign, cells in lines[1:]]))
    return made


def signs_dealt(leaf: Leaf, rng: random.Random, design: bool) -> Leaf:
    """
    Null (b): the signs dealt anew among the lines of the design blocks or of the others.
    """
    signs = [sign for _, is_design, lines in leaf if is_design == design for sign, _ in lines]
    rng.shuffle(signs)
    deal = iter(signs)
    return [(name, is_design, [(next(deal), cells) for _, cells in lines] if is_design == design else lines) for name, is_design, lines in leaf]


def cheap_names() -> list[str]:
    names = [f"SA:{unit}:{distance}" for unit in SA_UNITS for distance in DISTANCES]
    for natural in NATURAL:
        names.append(f"NAT:{natural}:D0")
        names += [f"NAT:{natural}:{distance}{way}" for distance in NATURAL_DISTANCES for way in "+-"]
    return names


def cheap(pairs: list[tuple], wheel: Wheel, heldout: bool) -> dict[str, float]:
    """
    SA and NAT of every variant. With heldout the pairs of columns that lie both in design blocks are not counted.
    """
    scores = {}
    for unit in SA_UNITS:
        for distance in DISTANCES:
            total = same_shift(pairs, wheel, unit, distance, None)
            if heldout:
                total -= same_shift(pairs, wheel, unit, distance, True)
            scores[f"SA:{unit}:{distance}"] = total
    for natural, (unit, order, size) in NATURAL.items():
        used = [row for row in pairs if not (heldout and row[0])]
        steps = defaultdict(Counter)
        for _, lines, _, _, a, b in used:
            x, y = order.get(piece(a, unit)), order.get(piece(b, unit))
            if x is not None and y is not None:
                steps[lines][(y - x) % size] += 1
        scores[f"NAT:{natural}:D0"] = sum(max(seen.values()) for seen in steps.values())
        for distance in NATURAL_DISTANCES:
            hits = {"+": 0, "-": 0}
            for _, _, first, second, a, b in used:
                k = wheel.shift(distance, first, second)
                x, y = order.get(piece(a, unit)), order.get(piece(b, unit))
                if k is None or x is None or y is None:
                    continue
                hits["+"] += (y - x - k) % size == 0
                hits["-"] += (y - x + k) % size == 0
            for way in "+-":
                scores[f"NAT:{natural}:{distance}{way}"] = hits[way]
    return scores


def same_shift(pairs: list[tuple], wheel: Wheel, unit: str, distance: str, design_only: bool | None) -> int:
    groups: dict = defaultdict(Counter)
    identity = 0
    for design, lines, first, second, cell_a, cell_b in pairs:
        if design_only and not design:
            continue
        a, b = piece(cell_a, unit), piece(cell_b, unit)
        if distance == "D0":
            groups[lines][(a, b)] += 1
            continue
        k = wheel.shift(distance, first, second)
        if k is None:
            continue
        if k == 0:
            identity += a == b
            continue
        if a == b:
            continue
        size = MODULUS[distance]
        if 2 * k == size:
            groups[k][(a, b) if str(a) <= str(b) else (b, a)] += 1
        elif 2 * k > size:
            groups[size - k][(b, a)] += 1
        else:
            groups[k][(a, b)] += 1
    return identity + sum(n * (n - 1) // 2 for seen in groups.values() for n in seen.values())


def constraints(pairs: list[tuple], wheel: Wheel, unit: str, distance: str, design: bool | None = None) -> list[tuple]:
    """
    (piece 1, piece 2, shift) of every column whose block has both signs on the ring; design=True or False picks.
    """
    found = []
    for is_design, _, first, second, cell_a, cell_b in pairs:
        if design is not None and is_design != design:
            continue
        k = wheel.shift(distance, first, second)
        if k is not None:
            found.append((piece(cell_a, unit), piece(cell_b, unit), k))
    return found


def placed(found: list[tuple], size: int, rng: random.Random, restarts: int, keep: bool = False) -> tuple[int, list[dict]]:
    """
    The most columns one placing of the commonest pieces (one piece per place) satisfies; with keep the best placings.
    """
    always = 0
    weights: Counter = Counter()
    for a, b, k in found:
        if a == b:
            always += k == 0
        elif k != 0:
            weights[(a, b, k)] += 1
    use: Counter = Counter()
    for (a, b, _), weight in weights.items():
        use[a] += weight
        use[b] += weight
    pieces = [p for p, _ in sorted(use.items(), key=lambda item: (-item[1], str(item[0])))[:size]]
    at = {p: i for i, p in enumerate(pieces)}
    rows = [(at[a], at[b], k, weight) for (a, b, k), weight in weights.items() if a in at and b in at]
    if not rows:
        return always, []
    A, B, K, W = (np.array(column) for column in zip(*rows))
    count = len(pieces)
    spots = np.arange(size)
    best, best_places = -1, []
    for _ in range(restarts):
        place = np.array(rng.sample(range(size), count))
        holder = -np.ones(size, dtype=int)
        holder[place] = np.arange(count)
        now = int((((place[B] - place[A] - K) % size) == 0) @ W)
        for _ in range(SWEEPS):
            moved = False
            for p in rng.sample(range(count), count):
                tried = np.repeat(place[None, :], size, axis=0)
                tried[spots, p] = spots
                taken = (holder >= 0) & (holder != p)
                tried[spots[taken], holder[taken]] = place[p]
                reached = (((tried[:, B] - tried[:, A] - K) % size) == 0) @ W
                spot = int(reached.argmax())
                if reached[spot] > now:
                    old, other = int(place[p]), int(holder[spot])
                    place[p], holder[spot], holder[old] = spot, p, other
                    if other >= 0:
                        place[other] = old
                    now, moved = int(reached[spot]), True
            if not moved:
                break
        if now > best:
            best, best_places = now, []
        if now == best and keep:
            best_places.append({p: int(place[i]) for i, p in enumerate(pieces)})
    return best + always, best_places


def learned_hits(design_found: list[tuple], heldout_found: list[tuple], size: int, rng: random.Random) -> tuple[int, int, list[dict]]:
    """
    DL: the order from the design blocks alone; held-out columns it predicts and those it gets right.
    """
    _, places = placed(design_found, size, rng, DL_RESTARTS, keep=True)
    return told_by(places, heldout_found, size) + (places,)


def told_by(places: list[dict], heldout_found: list[tuple], size: int) -> tuple[int, int]:
    hits = told = 0
    for a, b, k in heldout_found:
        if a == b or not places or any(a not in place or b not in place for place in places):
            continue
        steps = {(place[b] - place[a]) % size for place in places}
        if len(steps) == 1:
            told += 1
            hits += steps.pop() == k
    return hits, told


def planted_leaf(leaf: Leaf, wheel: Wheel, rng: random.Random, error: float) -> tuple[Leaf, dict]:
    """
    A leaf written by the family on the real wheel: the 17 commonest back pieces and the 17 commonest front
    pieces (without start) of the leaf stand on two discs in a secret order; every later line of a block is the
    first line of the block with both pieces moved on by the distance of the two signs on the row (a sign that is
    not on the row has a secret place). Line lengths as on the leaf; a share of the words is replaced by a word
    of the leaf drawn at random.
    """
    words = [cell for _, _, lines in leaf for _, cells in lines for cell in cells if cell is not None]
    discs = {}
    for unit in ("back", "front0"):
        disc = [p for p, _ in Counter(piece(w, unit) for w in words).most_common(ROW_SIZE)]
        rng.shuffle(disc)
        discs[unit] = disc
    secret: dict[str, int] = {}
    made, broken, written = [], 0, 0
    for name, design, lines in leaf:
        sign0, cells0 = lines[0]
        source = [cell for cell in cells0 if cell is not None]
        new_lines = [lines[0]]
        for sign, cells in lines[1:]:
            k = (place_of(sign, wheel, secret, rng) - place_of(sign0, wheel, secret, rng)) % ROW_SIZE
            length = sum(cell is not None for cell in cells)
            line = []
            for word in source[:length]:
                turned, ok = turn(word, k, discs)
                broken += not ok
                written += 1
                line.append(turned)
            line += [rng.choice(words) for _ in range(length - len(line))]
            line = [rng.choice(words) if rng.random() < error else word for word in line]
            new_lines.append((sign, line + [None] * (len(cells) - len(line))))
        made.append((name, design, new_lines))
    return made, {"discs": discs, "secret": secret, "not read back": broken, "written": written}


def place_of(sign: str, wheel: Wheel, secret: dict[str, int], rng: random.Random) -> int:
    sign = SAME_SIGN.get(sign, sign)
    if sign in wheel.place:
        return wheel.place[sign]
    if sign not in secret:
        secret[sign] = rng.randrange(ROW_SIZE)
    return secret[sign]


def turn(word: str, k: int, discs: dict[str, list]) -> tuple[str, bool]:
    c = kc.cut(word)
    front, back = c.front0, c.back
    if front in discs["front0"]:
        front = discs["front0"][(discs["front0"].index(front) + k) % ROW_SIZE]
    if back in discs["back"]:
        back = discs["back"][(discs["back"].index(back) + k) % ROW_SIZE]
    made = "".join(part for part in (c.start, front, "e" * c.e, back) if part != kc.EMPTY)
    again = kc.cut(made)
    return made, (again.front0, again.back) == (front, back)
