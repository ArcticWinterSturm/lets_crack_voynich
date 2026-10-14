"""
The composed breaker through the wheel (RemoteFox, 13 Oct 2026 evening): enciphering starts on ring 2 (the row of
seventeen, the open side), the turn of the wheel moves the letter to another place of the row, and under that place
the scribe reads what stands on the ring that belongs to the part of the word (start, core, ending) and writes it.
Decoding runs backwards: the text is cut into items of the rings, every item gives the row places over it, the
turn of the state brings them back, and one key place -> letter reads them.

Units     every word is split into start, core and ending (word_parts.split); the glyphs of a part are cut into
          items of the ring assigned to that part (longest item first, as the ring writes them; rings 1, 3, 4);
          a glyph that is no item passes through as itself.
Stage 1   an item -> the row places over its arc (lamac_kolo.load_rings, by angle; one to three places), in the
          quarter the item lies in; the state's turn (0 to 16, a cell per state) brings each place back.
Stage 2   one key: place of the row (17) -> 0 or 1 letter, and pass-through glyph -> 0 or 1 letter; a letter whole
          for at most --cap cells (lamac.allowed).
Searched  the turn of every state, which ring belongs to which part of the word (--rings fixes it, e.g. 3,3,4;
          otherwise searched among 27), the key.
Score     bits per unit as lamac.py (letters of the unit, dropped unit costs a letter without context, prices of
          the key).
Compared  one key without the wheel on the glyphs; the composed breaker; the null: the same with the items of
          every ring shuffled among their arcs (DRAWS draws).
Control   held-out text enciphered forwards through the same device: letter -> place by a random key, the state's
          random turn, the item under that place on the part's ring (random among several, noise when none);
          the breaker must come back within 0.25 bits per unit of the plain text and gain 0.1 over the null.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_slozeny.py --lang ofr --rings 3,3,4 --checkpoint checkpoints/slozeny_334_ofr.json > lamac_slozeny_334_ofr_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import itertools
from pathlib import Path
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import split  # noqa: E402
from language_model import Language  # noqa: E402

TURNS = 17
PARTS = 3
RING_CHOICES = (1, 3, 4)


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    lines = lamac.lines_of(args.hand)
    rng.shuffle(lines)
    lines = lines[:args.sample]
    device = Device(kolo.load_rings(), args.row12)
    items, n_states = lamac.prepare(lines, "states64", "sign")
    classes = kolo.class_of_states(lines)
    words = [[w for w in line] for line in lines]
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(len(l) for l in lines)} slov; {n_states} stavů; prstence částem {'hledané' if args.rings is None else args.rings}; jazyk {args.lang}; žíhání {args.moves} tahů, nula {args.draws}x přeházené kolo")
    for ring in RING_CHOICES:
        print(f"   prstenec {ring}: {len(device.items[ring])} položek s místy řady")
    sys.stdout.flush()
    job = ComposedJob(args, lang, drop_cost, device, classes)

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zašifrovaný dopředu přes kolo (řada → otočení → položka prstence podle části slova)")
        enc_words, enc_states, plain_bits, noise, planted = control_words(lang, device, n_states, classes, random.Random(5), args.rings)
        print(f"   šum (písmena bez položky pod místem): {noise:.0%}; zasazené prstence částem {planted['rings']}")
        bits, gain, found = job.report("kontrola", enc_words, enc_states, n_states, classes, plain_bits)
        ok = bits <= plain_bits + 0.25 and gain >= 0.1
        print(f"   zasazená otočení trefena v {sum(1 for s in range(n_states) if found['turns'][s] == planted['turns'][s])} z {n_states} stavů; prstence nalezené {found['rings']}")
        print("   kontrola " + ("prošla" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
        sys.stdout.flush()
    if args.part != "kontrola":
        print("\n== rukopis")
        states_of_words = [[s for s, _ in row] for row in items]
        job.report("rukopis", words, states_of_words, n_states, classes, None, lines)
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hand", default="23")
    p.add_argument("--rings", default=None, help="ring for the start, core and ending, e.g. 3,3,4; omitted = searched")
    p.add_argument("--row12", default="r")
    p.add_argument("--sample", type=int, default=250)
    p.add_argument("--moves", type=int, default=1000000)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null, args.freq_cost = "slozeny", "sign", 1, 0.5, 0.4, "random", 0.0
    args.rings = tuple(int(r) for r in args.rings.split(",")) if args.rings else None
    return args


class Device:
    """The rings with, for every item, its glyphs, its quarter and the row places (0 to 16) over its arc."""

    def __init__(self, rings: dict, row12: str = "r"):
        self.wheel = kolo.Wheel(rings, "shift", row12)
        mid = kolo.middle
        row = sorted(rings[2], key=lambda i: mid(i[1], i[2]))
        first = min(range(len(row)), key=lambda i: (mid(row[i][1], row[i][2]) - rings[2][0][1]) % 360)
        row = row[first:] + row[:first]
        self.items: dict[int, list[tuple[tuple[str, ...], int, list[int]]]] = {}
        for ring in RING_CHOICES:
            found = []
            for text, s, e in rings[ring]:
                if any(ch.isdigit() for ch in text):
                    continue
                over = [k for k, (_, rs, re_) in enumerate(row) if (mid(rs, re_) - s) % 360 <= (e - s) % 360]
                if not over:
                    continue
                quarter = over[0] // kolo.ROW_PLACES
                places = [k % kolo.ROW_PLACES for k in over]
                found.append((tuple(GLYPHS.findall(text)), quarter, places))
            found.sort(key=lambda f: -len(f[0]))
            self.items[ring] = found
        self.by_places = places_index(self.items)

    def shuffled(self, rng: random.Random) -> Device:
        other = Device.__new__(Device)
        other.wheel = self.wheel
        other.items = {}
        for ring, found in self.items.items():
            geometry = [(quarter, places) for _, quarter, places in found]
            rng.shuffle(geometry)
            other.items[ring] = sorted([(glyphs, q, p) for (glyphs, _, _), (q, p) in zip(found, geometry)], key=lambda f: -len(f[0]))
        other.by_places = places_index(other.items)
        return other

    def cut(self, glyphs: tuple[str, ...], ring: int) -> list[tuple[str, list[tuple[int, int]] | None]]:
        """A part of a word cut into items of the ring (longest first) and pass-through glyphs: units of
        (text, [(quarter, place), ...] or None)."""
        units, i = [], 0
        while i < len(glyphs):
            for item, quarter, places in self.items[ring]:
                if glyphs[i:i + len(item)] == item:
                    units.append(("".join(item), [(quarter, p) for p in places]))
                    i += len(item)
                    break
            else:
                units.append((glyphs[i], None))
                i += 1
        return units


def places_index(items: dict) -> dict[int, dict[tuple[int, tuple[int, ...]], list]]:
    """For every ring: (quarter, the row places over an item) -> the items there, words with several places too."""
    index: dict = {ring: defaultdict(list) for ring in items}
    for ring, found in items.items():
        for glyphs, quarter, places in found:
            index[ring][(quarter, tuple(places))].append(glyphs)
    return index


def units_of(words: list[list[str]], rings: tuple[int, int, int], device: Device) -> list[list[list[tuple[str, list | None]]]]:
    """Every word of every line as units, part by part, under a ring assignment."""
    out = []
    for line in words:
        row = []
        for w in line:
            parts = split(tuple(GLYPHS.findall(w)))
            units = []
            for part, ring in zip(parts, rings):
                if part:
                    units.extend(device.cut(part, ring))
            row.append(units)
        out.append(row)
    return out


class ComposedScorer(lamac.Scorer):
    """lamac.Scorer over units: a unit is a cut item (its row places) or a pass-through glyph; the output of a unit
    is the letters its places give under the turn of its state and the key, or the key of the glyph."""

    def __init__(self, unit_rows: list, states_rows: list, lang: Language, drop_cost: float):
        self.lang = lang
        self.drop_cost = drop_cost
        self.freq_cost = 0.0
        self.tie_weight = 0.0
        self.units: list[tuple[str, list | None]] = []
        self.states: list[int] = []
        self.row_of: list[int] = []
        for r, (row, states) in enumerate(zip(unit_rows, states_rows)):
            for s, word_units in zip(states, row):
                for u in word_units:
                    self.units.append(u)
                    self.states.append(s)
                    self.row_of.append(r)
        self.n = len(self.units)
        self.signs = [u[0] for u in self.units]
        self.cache: dict = {}
        self.letters = [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]
        self.weights = [lang.uni[c] for c in self.letters]
        self.cell_unit = math.log2(len(self.letters))
        self.out: list[str] = [""] * self.n
        self.by_state: dict = defaultdict(list)
        for i, s in enumerate(self.states):
            self.by_state[s].append(i)
        self.by_cell: dict = defaultdict(set)
        self.counts: Counter = Counter()

    def cells_of(self, i: int, turn: int) -> list[str]:
        text, places = self.units[i]
        if places is None:
            return [text]
        return [f"p{(p - turn) % kolo.ROW_PLACES}" for _q, p in places]

    def set_all(self, turns: list[int], key: dict) -> None:
        self.turns = list(turns)
        self.key = dict(key)
        self.by_cell = defaultdict(set)
        for i in range(self.n):
            for c in self.cells_of(i, turns[self.states[i]]):
                self.by_cell[c].add(i)
        self.out = [self.render(key, i) for i in range(self.n)]
        self.total_bits = (sum(self.term(i, k) for i in range(self.n) for k in range(len(self.out[i])))
                           + self.drop_cost * sum(1 for o in self.out if not o)
                           + sum(self.cell_cost(v) for v in key.values()))

    def render(self, key: dict, i: int) -> str:
        return "".join(key.get(c, "") for c in self.cells_of(i, self.turns[self.states[i]]))

    def try_positions(self, positions: list[int], new_out: list[str], cell_delta: float) -> tuple[float, list[tuple[int, str]], float]:
        old_positions = self.touched(positions)
        old_bits = sum(self.term(i, k) for i, k in old_positions)
        undo = [(i, self.out[i]) for i in positions]
        old_drops = sum(1 for _, o in undo if not o)
        for i, o in zip(positions, new_out):
            self.out[i] = o
        new_positions = self.touched(positions)
        new_bits = sum(self.term(i, k) for i, k in new_positions)
        new_drops = sum(1 for o in new_out if not o)
        bits = self.total_bits - old_bits + new_bits + self.drop_cost * (new_drops - old_drops) + cell_delta
        return (bits - self.total_bits) / self.n, undo, bits

    def undo_positions(self, undo: list[tuple[int, str]]) -> None:
        for i, o in undo:
            self.out[i] = o


class ComposedJob(lamac.Job):
    def __init__(self, args: argparse.Namespace, lang: Language, drop_cost: float, device: Device, classes: dict[int, int]):
        self.device = device
        self.classes = classes
        super().__init__(args, lang, drop_cost)
        self.floor = lang.bits(lang.control(20000, random.Random(1)))
        rings = "x" if args.rings is None else "".join(str(r) for r in args.rings)
        self.name = f"slozeny_{rings}" + ("" if args.row12 == "r" else f"_row12{args.row12}") + f"_{args.lang}" + ("" if args.part == "all" else f"_{args.part}")

    def anneal_composed(self, name: str, words: list, states_rows: list, n_states: int, device: Device, floor: float) -> tuple[float, dict, ComposedScorer]:
        rng = random.Random(name)
        running = self.state.get("phase")
        if name in self.state["done"]:
            done = self.state["done"][name]
            rings = tuple(done["rings"])
            sc = ComposedScorer(units_of(words, rings, device), states_rows, self.lang, self.drop_cost)
            sc.set_all(done["turns"], done["key"])
            return done["bits"], done, sc
        glyphs = sorted({g for line in words for w in line for g in GLYPHS.findall(w)})
        cells = [f"p{p}" for p in range(kolo.ROW_PLACES)] + glyphs
        if running and running["name"] == name:
            rings, turns, key = tuple(running["rings"]), running["turns"], running["key"]
            start = running["move"]
            rng.setstate(lamac.json_to_rng(running["rng"]))
            best_bits, best = running["best_bits"], running["best"]
            start_bits = running.get("start_bits", best_bits)
            print(f"   {name}: pokračuju od tahu {start}")
        else:
            rings = self.args.rings or tuple(rng.choice(RING_CHOICES) for _ in range(PARTS))
            turns = [rng.randrange(TURNS) for _ in range(n_states)]
            key = lamac.starting_key(cells, sc_letters(self.lang), rng, self.args.cap)
            start, best_bits, best = 0, math.inf, None
            start_bits = None
        sc = ComposedScorer(units_of(words, rings, device), states_rows, self.lang, self.drop_cost)
        sc.set_all(turns, key)
        if start_bits is None:
            start_bits = sc.score()
        cur = sc.score()
        moves = self.args.moves
        phase_started = time.time()
        cells_set = set(cells)
        for m in range(start, moves):
            if m % 20 == 0:
                self.status(name, m, cur, best_bits, phase_started, m - start, floor, start_bits)
            if lamac.STOP_REQUESTED:
                self.save({"name": name, "move": m, "rings": list(rings), "turns": turns, "key": key, "rng": lamac.rng_to_json(rng), "best_bits": best_bits, "best": best or {"rings": list(rings), "turns": list(turns), "key": dict(key)}, "start_bits": start_bits})
                print(f"   zastaveno na požádání v tahu {m}, checkpoint uložen", flush=True)
                sys.exit(lamac.STOPPED)
            if self.path and time.time() - self.saved_at > lamac.CHECKPOINT_SECONDS:
                self.save({"name": name, "move": m, "rings": list(rings), "turns": turns, "key": key, "rng": lamac.rng_to_json(rng), "best_bits": best_bits, "best": best or {"rings": list(rings), "turns": list(turns), "key": dict(key)}, "start_bits": start_bits})
            t = 0.08 * (1 - m / moves) + 0.001
            r = rng.random()
            if r < 0.005 and self.args.rings is None:
                new_rings = list(rings)
                new_rings[rng.randrange(PARTS)] = rng.choice(RING_CHOICES)
                new_rings = tuple(new_rings)
                if new_rings == rings:
                    continue
                trial = ComposedScorer(units_of(words, new_rings, device), states_rows, self.lang, self.drop_cost)
                trial.set_all(turns, key)
                d = trial.score() - cur
                if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * sc.n)):
                    rings, sc, cur = new_rings, trial, trial.score()
            elif r < 0.06 and n_states > 1:
                s = rng.randrange(n_states)
                new_turn = rng.randrange(TURNS)
                if new_turn == turns[s] or not sc.by_state[s]:
                    continue
                positions = sc.by_state[s]
                old_turn = turns[s]
                turns[s] = new_turn
                sc.turns[s] = new_turn
                new_outs = [sc.render(key, i) for i in positions]
                d, undo, bits = sc.try_positions(positions, new_outs, 0.0)
                if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                    for i in positions:
                        for c in sc.cells_of(i, old_turn):
                            sc.by_cell[c].discard(i)
                        for c in sc.cells_of(i, new_turn):
                            sc.by_cell[c].add(i)
                    sc.total_bits = bits
                    cur = sc.score()
                else:
                    turns[s] = old_turn
                    sc.turns[s] = old_turn
                    sc.undo_positions(undo)
            else:
                c = rng.choice(cells)
                new = self.proposal(key[c], False, sc, rng, key, cells)
                if new is None or not lamac.allowed(new, c, key, cells_set, self.args.cap):
                    continue
                positions = sorted(sc.by_cell.get(c, ()))
                if not positions:
                    continue
                old = key[c]
                key[c] = new
                new_outs = [sc.render(key, i) for i in positions]
                d, undo, bits = sc.try_positions(positions, new_outs, sc.cell_cost(new) - sc.cell_cost(old))
                if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                    sc.total_bits = bits
                    cur = sc.score()
                else:
                    key[c] = old
                    sc.undo_positions(undo)
            if cur < best_bits - 0.001:
                best_bits, best = cur, {"rings": list(rings), "turns": list(turns), "key": dict(key)}
        if best is None or cur <= best_bits:
            best_bits, best = cur, {"rings": list(rings), "turns": list(turns), "key": dict(key)}
        sc = ComposedScorer(units_of(words, tuple(best["rings"]), device), states_rows, self.lang, self.drop_cost)
        sc.set_all(best["turns"], best["key"])
        best["bits"] = best_bits
        best["sample"] = sc.decoded_rows([0])[0][:70]
        self.state["done"][name] = best
        self.save(None)
        return best_bits, best, sc

    def report(self, label: str, words: list, states_rows: list, n_states: int, classes: dict[int, int], plain_bits: float | None, lines: list | None = None) -> tuple[float, float, dict]:
        floor = plain_bits if plain_bits is not None else self.floor
        flat = [[(0, lamac.signs_of(w, "sign")) for w in line] for line in words]
        big = {x for row in flat for _, xs in row for x in xs if lamac.is_big(x)}
        b1, _k1, _ = self.anneal(f"{label}:single", flat, 1, big, floor)
        bw, found, sc = self.anneal_composed(f"{label}:states", words, states_rows, n_states, self.device, floor)
        draws = self.args.control_draws if label == "kontrola" else self.args.draws
        nulls = [self.anneal_composed(f"{label}:null{k}", words, states_rows, n_states, self.device.shuffled(random.Random(1000 + k)), floor)[0] for k in range(draws)]
        m = sum(nulls) / len(nulls)
        spread = (max(nulls) - min(nulls)) if len(nulls) > 1 else 0.0
        pieces, share = self.lang.segment(sc.stream(), min_len=5)
        found_words = " ".join(p for p in pieces if len(p) >= 5 and p in self.lang.lexicon)[:120]
        extra = f", čistý text {plain_bits:.2f} na jednotku" if plain_bits is not None else ""
        print(f"   {self.args.lang:<10} jeden klíč bez kola {b1:.3f} | složené kolo {bw:.3f} | přeházené kolo {m:.3f} (rozpětí {spread:.3f}) | zisk {m - bw:+.3f} | slovník {share:.2f}{extra} | {found_words}")
        print(f"   prstence částem (začátek, jádro, koncovka): {found['rings']}; otočení po stavech: {' '.join(str(t) for t in found['turns'])}")
        print("   klíč míst řady: " + " ".join(f"{p}→{found['key'].get(f'p{p}') or '∅'}" for p in range(kolo.ROW_PLACES)))
        if lines:
            for words_in, text in zip(lines[:3], sc.decoded_rows([0, 1, 2])):
                print(f"      {' '.join(words_in)}")
                print(f"      → {text}")
        self.final_status(label, floor)
        sys.stdout.flush()
        return bw, m - bw, found


def sc_letters(lang: Language) -> list[str]:
    return [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]


def control_words(lang: Language, device: Device, n_states: int, classes: dict[int, int], rng: random.Random, rings: tuple | None):
    """Held-out text enciphered forwards: letter -> row place (random key over the 17 commonest letters) -> turned
    by the state -> an item under that place on the ring of the part, and inside the core an item lying under two
    or three places takes two or three letters at once (a word of the ring); words of 3 to 7 letters, first
    letter the start, last the ending, the rest the core."""
    plain = lang.control(6000, rng)
    common = [c for c, _ in Counter(plain).most_common(kolo.ROW_PLACES)]
    places = list(range(kolo.ROW_PLACES))
    rng.shuffle(places)
    to_place = dict(zip(common, places))
    turns = [rng.randrange(TURNS) for _ in range(n_states)]
    planted_rings = rings or tuple(rng.choice(RING_CHOICES) for _ in range(PARTS))
    words, states, i, noise, total = [], [], 0, 0, 0
    line_words, line_states = [], []
    while i < len(plain) - 10 and len(words) < 120:
        n = rng.randint(3, 7)
        w = plain[i:i + n]
        i += n
        s = (len(words) * 7 + len(line_words)) % n_states
        q = classes.get(s, 0)
        glyphs = []
        k = 0
        while k < len(w):
            part = 0 if k == 0 else (2 if k == len(w) - 1 else 1)
            ring = planted_rings[part]
            written = False
            for length in (3, 2, 1):
                if k + length > len(w) or (length > 1 and part != 1):
                    continue
                chunk = w[k:k + length]
                if any(c not in to_place for c in chunk):
                    continue
                turned = tuple((to_place[c] + turns[s]) % kolo.ROW_PLACES for c in chunk)
                choices = device.by_places[ring].get((q, turned))
                if choices:
                    glyphs.extend(rng.choice(choices))
                    total += length
                    k += length
                    written = True
                    break
            if not written:
                total += 1
                noise += 1
                glyphs.extend(rng.choice(device.items[ring])[0])
                k += 1
        line_words.append("".join(glyphs))
        line_states.append(s)
        if len(line_words) >= rng.randint(6, 10):
            words.append(line_words)
            states.append(line_states)
            line_words, line_states = [], []
    n_letters = sum(len(w) for line in words for w in line) if words else 1
    plain_bits = lang.bits(plain[:i]) * i / max(1, sum(len(GLYPHS.findall(w)) for line in words for w in line))
    return words, states, plain_bits, noise / max(1, total), {"turns": turns, "rings": planted_rings}


if __name__ == "__main__":
    main()
