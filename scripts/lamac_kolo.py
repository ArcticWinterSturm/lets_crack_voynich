"""
The two-stage breaker through the wheel of f57v (docs/archiv/lamac_design_2026-10-15.md, chapter 6): the dependence on the state
is carried by the wheel, the only free table is one key sign -> letters.

Stage 1  the wheel, sign -> sign, by PLACES of the row of seventeen (ring 2), the only reading that gives a
         steady alphabet: reading along a ray onto rings 1, 3 or 4 reaches only 9 to 15 different items per
         turn and no item in every turn (measured 13 Oct 2026), so it cannot carry a language. The row holds
         the same seventeen signs in four quarters; the quarter is the class of the word (E, EA, A, N -> 1 to
         4, RemoteFox: the state is the quarter). The input sign at place p of the quarter goes to place
           shift   (p + turn) mod 17
           facing  (16 - p + turn) mod 17, the place facing it across the ninth place, then the turn
         of the same quarter; the turn is a cell per state (0 to 16; a move scans all seventeen for one state
         and takes the best, random proposals never recovered the planted turns), and with --step the k-th sign of
         a word adds k * step places (the wheel clicking on under the word; step searched too, or --step 0 for
         a wheel that stands still inside a word). A sign that is not in the row (ch, sh, q, the family of a,
         ii ...) passes through unchanged.
Stage 2  one key, sign of the wheel -> 0 to 3 letters (benches and the family of a up to 3, a letter whole for
         at most two signs; lamac.allowed), one table for all states.
Score    lamac.Scorer: bits per input sign with the prices of lamac.py (dropped sign, longer cells).
Compared one key without the wheel (lamac's "jeden klíč" on the input signs), the wheel with turns by state,
         and the null: the same wheel with the items of every ring shuffled among their places (DRAWS draws).
         Gain = null - wheel.
Control  a held-out text of the language enciphered backwards through the same wheel: letters -> wheel signs
         by a random bijection, then for every state with a planted turn the input sign that the wheel maps to
         that output sign (a random one when several, a random sign when none: the share of such noise is
         printed). The breaker must come back within 0.25 bits of the plain text and gain 0.1 over the null.
Output   as lamac.py: the numbers, the turns by state, the key, the decoded lines, and for every input sign on
         which ring it was found.
States   lamac.prepare with states64 (class x half x glyph before); the turn is a cell per state.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_kolo.py --mode shift --step 0 --lang ofr --checkpoint checkpoints/kolo_shift_step0_ofr.json > lamac_kolo_shift_step0_ofr_run.txt
Smoke test: --sample 30 --moves 150000 --draws 1
"""

from __future__ import annotations

import csv
import sys
import json
import math
import time
import random
import argparse
from pathlib import Path
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_native  # noqa: E402
from lines import GLYPHS  # noqa: E402
from f57v_reading import joined  # noqa: E402
from language_model import Language  # noqa: E402

RINGS_TABLE = Path("f57v_prstence.tsv")
CLICK = 360 / 68
TURNS = 17
QUARTER_OF_CLASS = {"E": 0, "EA": 1, "A": 2, "N": 3}
ROW_PLACES = 17
SWAP_SHARE = 1 / 3
LINE_STEPS: list[int] | None = None
ROW_SAME_PLACE = {"p": "f"}
NATIVE_CHUNK = 2000


def set_line_step(step: int) -> None:
    """The step per line as a constant number of row places (--click search): LINE_STEPS = 0, step, 2 step ..."""
    global LINE_STEPS
    LINE_STEPS = [(k * step) % TURNS for k in range(400)]


def line_turn(offset: int, k: int) -> int:
    """The turn of the k-th line of a page: the page's offset plus k clicks, or plus the k-th entry of LINE_STEPS
    (clicks of row places) when another unit of the step per line is set (--click item3)."""
    step = LINE_STEPS[min(k, len(LINE_STEPS) - 1)] if LINE_STEPS else k
    return (offset + step) % TURNS


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    pages = None
    if args.state == "pageline":
        tagged = lamac.page_lines(args.hand, args.sample, rng)
        pages = [words[0][1:] for words in tagged]
        lines = [words[1:] for words in tagged]
    else:
        lines = lamac.lines_of(args.hand)
        rng.shuffle(lines)
        lines = lines[:args.sample]
    if args.state == "states64":
        items, n_states = lamac.prepare(lines, "states64", "sign")
        classes = class_of_states(lines)
    else:
        items, n_states, classes = prepare_by_line(lines, "line" if args.state == "pageline" else args.state, args.hand)
    wheel = Wheel(load_rings(), args.mode, args.row12)
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(len(r) for r in items)} slov, {sum(len(xs) for row in items for _, xs in row)} znaků; {n_states} stavů; kolo: řada → řada, režim {args.mode}, krok po znacích {'hledaný' if args.step < 0 else args.step}; jazyk {args.lang}; žíhání {args.moves} tahů, nula {args.draws}x přeházené kolo")
    found = wheel.coverage(items)
    print(f"   znaky v řadě: {found[2]}, mimo řadu (projdou beze změny): {found[0]}")
    sys.stdout.flush()
    job = WheelJob(args, lang, drop_cost, wheel, classes)
    job.pages = page_groups(pages) if pages else None
    if pages:
        print(f"   stránek {len(job.pages)}; otočení = posun stránky + pořadí řádku na stránce (hledá se jen posun)")

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zašifrovaný pozpátku přes kolo")
        enc, plain_bits, noise, classes_c, planted_turns, planted_step = control_items(lang, wheel, n_states, classes, random.Random(5), args.step, job.pages)
        print(f"   šum (písmena, která kolo z žádného znaku nedá): {noise:.0%}; zasazený krok po znacích {planted_step}")
        bits, gain, turns = job.report("kontrola", enc, n_states, classes_c, plain_bits)
        used = {s for row in enc for s, _ in row}
        offsets = Counter((turns[s] - planted_turns[s]) % TURNS for s in used)
        shift, right = offsets.most_common(1)[0]
        print(f"   zasazená otočení trefena v {right} z {len(used)} stavů (až na společný posun {shift}; posun otočení a klíče se vyrovnají)")
        ok = right >= 0.6 * len(used) and gain >= 0.1
        print("   kontrola " + ("prošla: zasazené otočení a klíč se vrací" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
        sys.stdout.flush()
    if args.part != "kontrola":
        print("\n== rukopis")
        job.report("rukopis", items, n_states, classes, None, lines)
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", choices=("shift", "facing"), default="shift")
    p.add_argument("--step", type=int, default=-1, help="places the wheel clicks on per sign inside a word; -1 = searched")
    p.add_argument("--row12", default="r", help="reading of the twelfth place of the row (transcribed r, doubted; RemoteFox 13 Oct: maybe s)")
    p.add_argument("--state", choices=("states64", "line", "page", "pageline"), default="states64", help="what carries the turn: the state of the word, the line (free), the page, or pageline: the page's offset plus the order of the line on the page (whole pages sampled, --sample pages)")
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=250)
    p.add_argument("--moves", type=int, default=1000000)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--freq-cost", type=float, default=0.0)
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null = "kolo", "sign", 1, 0.5, 0.4, "random"
    return args


def load_rings() -> dict[int, list[tuple[str, float, float]]]:
    with RINGS_TABLE.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    raw = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}
    return {ring: joined(raw)[f"prstenec{ring}"] for ring in (1, 2, 3, 4)}


def prepare_by_line(lines: list[list[str]], state: str, hand: str) -> tuple[list, int, dict[int, int]]:
    """Every line (or every page) its own state; the quarter of a word still comes from its class."""
    pages = {}
    if state == "page":
        for name, words in lamac.lines_with_pages(hand):
            pages[tuple(words)] = name
    items, states, classes = [], {}, {}
    for li, words in enumerate(lines):
        key = pages.get(tuple(words), li) if state == "page" else li
        states.setdefault(key, len(states))
        row = []
        for w in words:
            row.append((states[key], lamac.signs_of(w, "sign")))
        items.append(row)
    return items, len(states), {s: 0 for s in range(len(states))}


def page_groups(pages: list[str]) -> list[list[int]]:
    """The line states of every page in order: the turn of a line is the page's offset plus its order on the page."""
    groups: dict[str, list[int]] = {}
    for li, name in enumerate(pages):
        groups.setdefault(name, []).append(li)
    return list(groups.values())


def class_of_states(lines: list[list[str]]) -> dict[int, int]:
    """The quarter (0 to 3) of every state number, from the class of the word (the first element of the state)."""
    items, states = [], {}
    quarters = {}
    for words in lines:
        prev = None
        for i, w in enumerate(words):
            st = lamac.state_of(w, i, len(words), prev, "states64", "sign")
            if st not in states:
                states[st] = len(states)
                quarters[states[st]] = QUARTER_OF_CLASS[st[0]]
            prev = GLYPHS.findall(w)[-1]
    return quarters


def first_places(quarter: list[str]) -> dict[str, int]:
    """The place of every sign of a quarter, the first one where a sign stands twice (`r`)."""
    places: dict[str, int] = {}
    for i, text in enumerate(quarter):
        places.setdefault(text, i)
    return places


def middle(start: float, end: float) -> float:
    return (start + (end - start) % 360 / 2) % 360


class Wheel:
    """The row of seventeen in its four quarters, and the map of stage one: (sign, quarter, turn, k) -> sign."""

    def __init__(self, rings: dict[int, list[tuple[str, float, float]]], mode: str, row12: str = "r"):
        self.mode = mode
        row = sorted(rings[2], key=lambda item: middle(item[1], item[2]))
        first = min(range(len(row)), key=lambda i: (middle(row[i][1], row[i][2]) - rings[2][0][1]) % 360)
        row = row[first:] + row[:first]
        self.quarters = [[text for text, _, _ in row[q * ROW_PLACES:(q + 1) * ROW_PLACES]] for q in range(4)]
        for quarter in self.quarters:
            quarter[11] = row12
        self.places = [first_places(quarter) for quarter in self.quarters]
        self.signs = sorted({t for quarter in self.quarters for t in quarter})
        self.cache: dict = {}

    def shuffled(self, rng: random.Random) -> Wheel:
        other = Wheel.__new__(Wheel)
        other.mode = self.mode
        other.quarters = []
        for quarter in self.quarters:
            texts = quarter[:]
            rng.shuffle(texts)
            other.quarters.append(texts)
        other.places = [first_places(quarter) for quarter in other.quarters]
        other.signs = self.signs
        other.cache = {}
        return other

    def map(self, sign: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        """The output sign of an input sign in a quarter with a turn, for the k-th sign of the word with the wheel
        clicking `step` places per sign; and 2 when the sign is in the row, 0 when it passes through."""
        key = (sign, quarter, turn, k, step)
        if key in self.cache:
            return self.cache[key]
        p = self.places[quarter].get(sign)
        if p is None:
            self.cache[key] = ([sign], 0)
            return self.cache[key]
        if self.mode == "facing":
            p = ROW_PLACES - 1 - p
        out = self.quarters[quarter][(p + turn + k * step) % ROW_PLACES]
        self.cache[key] = ([ROW_SAME_PLACE.get(out, out)], 2)
        return self.cache[key]

    def inverse(self, out: str, quarter: int, turn: int, k: int, step: int) -> str | None:
        """An input sign at this setting that gives the output sign (the row holds `r` twice, so the first
        place that works is taken), or None."""
        for q, text in enumerate(self.quarters[quarter]):
            if text != out:
                continue
            p = (q - turn - k * step) % ROW_PLACES
            if self.mode == "facing":
                p = ROW_PLACES - 1 - p
            x = self.quarters[quarter][p]
            if self.map(x, quarter, turn, k, step)[0] == [out]:
                return x
        return None

    def coverage(self, items: list) -> Counter:
        found = Counter()
        for row in items:
            for _, xs in row:
                for x in xs:
                    found[2 if x in self.places[0] else 0] += 1
        return found


class WheelScorer(lamac.Scorer):
    """lamac.Scorer over the input signs, with the output of stage one kept per position; the key of stage two
    is one table over the output signs."""

    def __init__(self, items: list, lang: Language, drop_cost: float, wheel: Wheel, classes: dict[int, int], freq_cost: float = 0.0):
        super().__init__(items, lang, drop_cost, freq_cost)
        self.wheel = wheel
        self.classes = classes
        self.wheel_out: list[list[str]] = [[] for _ in range(self.n)]
        self.k: list[int] = []
        for row in items:
            for _, xs in row:
                self.k.extend(range(len(xs)))
        self.by_state: dict = defaultdict(list)
        for i, s in enumerate(self.states):
            self.by_state[s].append(i)
        self.by_out: dict = defaultdict(set)
        self.step = 0

    def set_turns(self, turns: list[int], step: int = 0) -> None:
        self.turns = list(turns)
        self.step = step
        self.by_out = defaultdict(set)
        for i, (s, x) in enumerate(zip(self.states, self.signs)):
            out, _ = self.wheel.map(x, self.classes.get(s, 0), turns[s], self.k[i], step)
            self.wheel_out[i] = out
            for z in out:
                self.by_out[z].add(i)

    def render(self, key: dict, i: int) -> str:
        return "".join(key.get(z, "") for z in self.wheel_out[i])

    def set_key(self, key: dict) -> None:
        self.key = dict(key)
        self.out = [self.render(key, i) for i in range(self.n)]
        self.strings = defaultdict(Counter)
        for z, v in key.items():
            self.strings[z][v] += 1
        self.total_bits = (sum(self.term(i, k) for i in range(self.n) for k in range(len(self.out[i])))
                           + self.drop_cost * sum(1 for o in self.out if not o)
                           + sum(self.cell_cost(v) for v in key.values()))
        self.counts = Counter(c for o in self.out for c in o)
        self.total_bits += self.freq_penalty(self.counts)

    def try_positions(self, positions: list[int], new_out: list[str], cell_delta: float) -> tuple[float, list[tuple[int, str]], float]:
        """The change of the score when the positions get new strings; what to undo."""
        old_positions = self.touched(positions)
        old_bits = sum(self.term(i, k) for i, k in old_positions)
        undo = [(i, self.out[i]) for i in positions]
        old_drops = sum(1 for _, o in undo if not o)
        for i, o in zip(positions, new_out):
            self.out[i] = o
        new_positions = self.touched(positions)
        new_bits = sum(self.term(i, k) for i, k in new_positions)
        new_drops = sum(1 for o in new_out if not o)
        freq = 0.0
        if self.freq_cost:
            before = self.freq_penalty(self.counts)
            for (_, old), new in zip(undo, new_out):
                for c in old:
                    self.counts[c] -= 1
                for c in new:
                    self.counts[c] += 1
            freq = self.freq_penalty(self.counts) - before
        bits = self.total_bits - old_bits + new_bits + self.drop_cost * (new_drops - old_drops) + cell_delta + freq
        self.pending = (undo, new_out)
        return (bits - self.total_bits) / self.n, undo, bits

    def undo_positions(self, undo: list[tuple[int, str]]) -> None:
        for i, o in undo:
            self.out[i] = o
        if self.freq_cost:
            for (_, old), new in zip(*self.pending):
                for c in old:
                    self.counts[c] += 1
                for c in new:
                    self.counts[c] -= 1


class WheelJob(lamac.Job):
    """lamac.Job with the two-stage annealing: moves on the key of stage two and on the turns of the states."""

    def __init__(self, args: argparse.Namespace, lang: Language, drop_cost: float, wheel: Wheel, classes: dict[int, int]):
        self.wheel = wheel
        self.classes = classes
        super().__init__(args, lang, drop_cost)
        self.pages: list[list[int]] | None = None
        self.floor = lang.control_bits(20000, 1)
        self.name = f"kolo_{args.mode}_step{'x' if args.step < 0 else args.step}" + ("" if args.row12 == "r" else f"_row12{args.row12}") + ("" if args.state == "states64" else f"_{args.state}") + f"_{args.lang}" + ("" if args.part == "all" else f"_{args.part}")

    def anneal_wheel(self, name: str, items: list, n_states: int, classes: dict[int, int], wheel: Wheel, floor: float, seed_name: str | None = None) -> tuple[float, list[int], dict, WheelScorer]:
        """`seed_name` draws the generator of another phase's name (the s3 null of lamac_hruba anneals with its program's draws)."""
        sc = WheelScorer(items, self.lang, self.drop_cost, wheel, classes, self.args.freq_cost)
        rng = random.Random(lamac.chain_seed(self.args, seed_name or name))
        running = self.state.get("phase")
        if name in self.state["done"]:
            done = self.state["done"][name]
            sc.set_turns(done["turns"], done.get("step", 0))
            sc.set_key(done["key"])
            return done["bits"], done["turns"], done["key"], sc
        all_out = sorted(key_symbols(sc, wheel, classes, self.args.step))
        big = {z for z in all_out if lamac.is_big(z)}
        fixed_step = self.args.step
        if running and running["name"] == name:
            turns, key, step = running["turns"], running["key"], running.get("step", 0)
            start = running["move"]
            rng.setstate(lamac.json_to_rng(running["rng"]))
            best_bits, best = running["best_bits"], (running["best_turns"], running["best_key"], running.get("best_step", step))
            start_bits = running.get("start_bits", best_bits)
            print(f"   {name}: pokračuju od tahu {start}")
            sc.set_turns(turns, step)
            sc.set_key(key)
        else:
            turns = [rng.randrange(TURNS) for _ in range(n_states)]
            if self.pages:
                for group in self.pages:
                    offset = rng.randrange(TURNS)
                    for k, s in enumerate(group):
                        turns[s] = line_turn(offset, k)
            if hasattr(wheel, "initial_turns"):
                turns = wheel.initial_turns(items, n_states, self.pages)
                print(f"   {name}: otočení na start z četností symbolů: {' '.join(str(t) for t in turns[:40])}{' …' if n_states > 40 else ''}")
            step = fixed_step if fixed_step >= 0 else rng.randrange(TURNS)
            key = lamac.starting_key(all_out, sc.letters, rng, self.args.cap)
            start, best_bits, best = 0, math.inf, None
            sc.set_turns(turns, step)
            key = frequency_key(key, sc.by_out, sc.letters, self.args.cap)
            sc.set_key(key)
            start_bits = sc.score()
        cur = sc.score()
        if not lamac.is_my_phase(self.args, name):
            print(f"   {name}: jiný kus, přeskočeno", flush=True)
            return math.nan, turns, key, sc
        moves = self.args.moves
        phase_started = time.time()
        annealer = self.native_annealer(sc, wheel, classes, turns, key, step, big, rng, running if running and running["name"] == name else None)
        if annealer is not None:
            self.anneal_wheel_native(annealer, name, start, moves, step, rng, start_bits, floor, phase_started)
            turns, key, cur = annealer.turns(), annealer.key(), annealer.cur
            best_bits, best = annealer.best_bits, annealer.best()
            best = None if best is None else (*best, step)
        else:
            for m in range(start, moves):
                if m % 20 == 0:
                    self.status(name, m, cur, best_bits, phase_started, m - start, floor, start_bits)
                if lamac.STOP_REQUESTED:
                    snapshot = best or (turns, key, step)
                    self.save({"name": name, "move": m, "turns": turns, "key": key, "step": step, "rng": lamac.rng_to_json(rng), "best_bits": best_bits, "best_turns": snapshot[0], "best_key": snapshot[1], "best_step": snapshot[2], "start_bits": start_bits})
                    print(f"   zastaveno na požádání v tahu {m}, checkpoint uložen", flush=True)
                    sys.exit(lamac.STOPPED)
                if self.path and time.time() - self.saved_at > lamac.CHECKPOINT_SECONDS:
                    snapshot = best or (turns, key, step)
                    self.save({"name": name, "move": m, "turns": turns, "key": key, "step": step, "rng": lamac.rng_to_json(rng), "best_bits": best_bits, "best_turns": snapshot[0], "best_key": snapshot[1], "best_step": snapshot[2], "start_bits": start_bits})
                t = 0.08 * (1 - m / moves) + 0.001
                r = rng.random()
                if r < 0.01 and getattr(self.args, "click", "row") == "search" and self.pages:
                    old_steps, new_line_step = LINE_STEPS, rng.randrange(TURNS)
                    if old_steps and new_line_step == old_steps[1]:
                        continue
                    set_line_step(new_line_step)
                    new_turns = list(turns)
                    for group in self.pages:
                        for k, s in enumerate(group):
                            new_turns[s] = line_turn(turns[group[0]], k)
                    positions = list(range(sc.n))
                    new_outs = [wheel.map(sc.signs[i], classes.get(sc.states[i], 0), new_turns[sc.states[i]], sc.k[i], step)[0] for i in positions]
                    d, undo, bits = sc.try_positions(positions, ["".join(key.get(z, "") for z in out) for out in new_outs], 0.0)
                    if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                        turns = new_turns
                        sc.turns = list(turns)
                        for i, out in zip(positions, new_outs):
                            for z in sc.wheel_out[i]:
                                sc.by_out[z].discard(i)
                            sc.wheel_out[i] = out
                            for z in out:
                                sc.by_out[z].add(i)
                        sc.total_bits = bits
                        cur = sc.score()
                    else:
                        sc.undo_positions(undo)
                        globals()["LINE_STEPS"] = old_steps
                    continue
                if r < 0.01 and fixed_step < 0:
                    new_step = rng.randrange(TURNS)
                    if new_step == step:
                        continue
                    positions = list(range(sc.n))
                    new_outs = [wheel.map(sc.signs[i], classes.get(sc.states[i], 0), turns[sc.states[i]], sc.k[i], new_step)[0] for i in positions]
                    d, undo, bits = sc.try_positions(positions, ["".join(key.get(z, "") for z in out) for out in new_outs], 0.0)
                    if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                        step = new_step
                        sc.step = step
                        for i, out in zip(positions, new_outs):
                            for z in sc.wheel_out[i]:
                                sc.by_out[z].discard(i)
                            sc.wheel_out[i] = out
                            for z in out:
                                sc.by_out[z].add(i)
                        sc.total_bits = bits
                        cur = sc.score()
                    else:
                        sc.undo_positions(undo)
                elif r < 0.025 and n_states > 1:
                    if self.pages:
                        group = rng.choice(self.pages)
                        positions = [i for s in group for i in sc.by_state[s]]
                        if not positions:
                            continue
                        offset_now = turns[group[0]]
                        scored = []
                        for offset in range(TURNS):
                            if offset == offset_now:
                                continue
                            trial = {s: line_turn(offset, k) for k, s in enumerate(group)}
                            outs = [wheel.map(sc.signs[i], classes.get(sc.states[i], 0), trial[sc.states[i]], sc.k[i], step)[0] for i in positions]
                            d, undo, bits = sc.try_positions(positions, ["".join(key.get(z, "") for z in out) for out in outs], 0.0)
                            sc.undo_positions(undo)
                            scored.append((d, offset, outs, bits, trial))
                        d, _offset, new_outs, bits, trial = min(scored)
                        if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                            for i, out in zip(positions, new_outs):
                                sc.out[i] = "".join(key.get(z, "") for z in out)
                            for s, turn in trial.items():
                                turns[s] = turn
                            for i, out in zip(positions, new_outs):
                                for z in sc.wheel_out[i]:
                                    sc.by_out[z].discard(i)
                                sc.wheel_out[i] = out
                                for z in out:
                                    sc.by_out[z].add(i)
                            sc.total_bits = bits
                            cur = sc.score()
                        continue
                    s = rng.randrange(n_states)
                    if not sc.by_state[s]:
                        continue
                    positions = sc.by_state[s]
                    scored = []
                    for candidate in range(TURNS):
                        if candidate == turns[s]:
                            continue
                        outs = [wheel.map(sc.signs[i], classes.get(s, 0), candidate, sc.k[i], step)[0] for i in positions]
                        d, undo, bits = sc.try_positions(positions, ["".join(key.get(z, "") for z in out) for out in outs], 0.0)
                        sc.undo_positions(undo)
                        scored.append((d, candidate, outs, bits))
                    d, new_turn, new_outs, bits = min(scored)
                    if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                        for i, out in zip(positions, new_outs):
                            sc.out[i] = "".join(key.get(z, "") for z in out)
                        turns[s] = new_turn
                        for i, out in zip(positions, new_outs):
                            for z in sc.wheel_out[i]:
                                sc.by_out[z].discard(i)
                            sc.wheel_out[i] = out
                            for z in out:
                                sc.by_out[z].add(i)
                        sc.total_bits = bits
                        cur = sc.score()
                else:
                    occurring = lamac.occurring(sc.by_out)
                    if not occurring:
                        continue
                    z = rng.choice(sorted(occurring))
                    if rng.random() < SWAP_SHARE:
                        changes = swapped(key, z, rng.choice(sorted(occurring)), big)
                        if changes is None:
                            continue
                    else:
                        new = self.proposal(key[z], z in big, sc, rng, key, all_out)
                        if new is None or not lamac.allowed(new, z, key, occurring, self.args.cap):
                            continue
                        changes = {z: new}
                    positions = sorted(set().union(*(sc.by_out[y] for y in changes)))
                    old = {y: key[y] for y in changes}
                    key.update(changes)
                    new_outs = [sc.render(key, i) for i in positions]
                    cell_delta = sum(sc.cell_cost(v) - sc.cell_cost(old[y]) for y, v in changes.items())
                    d, undo, bits = sc.try_positions(positions, new_outs, cell_delta)
                    if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * len(positions))):
                        sc.total_bits = bits
                        cur = sc.score()
                    else:
                        key.update(old)
                        sc.undo_positions(undo)
                if cur < best_bits - 0.001:
                    best_bits, best = cur, (list(turns), dict(key), step)
        if best is None or cur <= best_bits:
            best_bits, best = cur, (list(turns), dict(key), step)
        sc.set_turns(best[0], best[2])
        sc.set_key(best[1])
        if annealer is not None and abs(sc.score() - best_bits) > 1e-6:
            raise RuntimeError(f"{name}: the native annealer's best {best_bits!r} is {sc.score()!r} recomputed in Python")
        self.state["done"][name] = {"bits": best_bits, "turns": best[0], "key": best[1], "step": best[2], "sample": sc.decoded_rows([0])[0][:70], "seconds": time.time() - phase_started}
        self.save(None)
        return best_bits, best[0], best[1], sc

    def native_annealer(self, sc: WheelScorer, wheel: Wheel, classes: dict[int, int], turns: list[int], key: dict, step: int, big: set, rng: random.Random, running: dict | None) -> lamac_native.Annealer | None:
        """
        The moves of this phase in native code, or None for the Python loop: no native library, a searched step or
        line step, a frequency price, or a device that writes other than one key symbol per sign. A resumed phase
        goes on with its native generator and best when the checkpoint has them.
        """
        lamac_native.announce()
        if lamac_native.LIB is None or self.args.freq_cost or self.args.step < 0 or getattr(self.args, "click", "row") == "search":
            return None

        seeds = running["native_rng"] if running and "native_rng" in running else [rng.getrandbits(64) for _ in range(4)]
        spec = lamac_native.wheel_spec(sc, wheel, classes, turns, key, step, self.pages, line_turn, self.args.cap, big, seeds)
        if spec is None:
            return None
        annealer = lamac_native.Annealer(spec)
        if running and math.isfinite(running["best_bits"]):
            annealer.set_best(running["best_bits"], running["best_turns"], running["best_key"])
        return annealer

    def anneal_wheel_native(self, annealer: lamac_native.Annealer, name: str, start: int, moves: int, step: int, rng: random.Random, start_bits: float, floor: float, phase_started: float) -> None:
        """The moves NATIVE_CHUNK at a time; between chunks the status, the stop and the checkpoint of the Python loop."""
        for m in range(start, moves, NATIVE_CHUNK):
            self.status(name, m, annealer.cur, annealer.best_bits, phase_started, m - start, floor, start_bits)
            if lamac.STOP_REQUESTED or (self.path and time.time() - self.saved_at > lamac.CHECKPOINT_SECONDS):
                turns, key = annealer.turns(), annealer.key()
                best_turns, best_key = annealer.best() or (turns, key)
                self.save({"name": name, "move": m, "turns": turns, "key": key, "step": step, "rng": lamac.rng_to_json(rng), "native_rng": annealer.rng_state(),
                           "best_bits": annealer.best_bits, "best_turns": best_turns, "best_key": best_key, "best_step": step, "start_bits": start_bits})
                if lamac.STOP_REQUESTED:
                    print(f"   zastaveno na požádání v tahu {m}, checkpoint uložen", flush=True)
                    sys.exit(lamac.STOPPED)
            annealer.run(m, min(moves, m + NATIVE_CHUNK), moves)

    def report(self, label: str, items: list, n_states: int, classes: dict[int, int], plain_bits: float | None, lines: list | None = None) -> tuple[float, float, list[int]]:
        floor = plain_bits if plain_bits is not None else self.floor
        single = [[(0, xs) for _, xs in row] for row in items]
        big = {x for row in items for _, xs in row for x in xs if lamac.is_big(x)}
        b1, _k1, _ = self.anneal(f"{label}:single", single, 1, big, floor)
        bw, turns, key, sc = self.anneal_wheel(f"{label}:states", items, n_states, classes, self.wheel, floor)
        draws = self.args.control_draws if label == "kontrola" else self.args.draws
        nulls = [self.anneal_wheel(f"{label}:null{k}", items, n_states, classes, self.wheel.shuffled(random.Random(1000 + k)), floor)[0] for k in range(draws)]
        m = sum(nulls) / len(nulls)
        spread = (max(nulls) - min(nulls)) if len(nulls) > 1 else 0.0
        pieces, share = self.lang.segment(sc.stream(), min_len=5)
        words = " ".join(p for p in pieces if len(p) >= 5 and p in self.lang.lexicon)[:120]
        extra = f", čistý text {plain_bits:.2f} na znak" if plain_bits is not None else ""
        print(f"   {self.args.lang:<10} jeden klíč bez kola {b1:.3f} | kolo s otočením po stavech {bw:.3f} | přeházené kolo {m:.3f} (rozpětí {spread:.3f}) | zisk kola nad přeházeným {m - bw:+.3f} | slovník {share:.2f}{extra} | {words}")
        print(f"   otočení po stavech: {' '.join(str(t) for t in turns)}; krok po znacích {sc.step}")
        print("   klíč stupně 2: " + " ".join(f"{z}→{key[z] or '∅'}" for z in sorted(key) if z in sc.by_out))
        if lines:
            for words_in, text in zip(lines[:3], sc.decoded_rows([0, 1, 2])):
                print(f"      {' '.join(words_in)}")
                print(f"      → {text}")
        self.final_status(label, floor)
        sys.stdout.flush()
        return bw, m - bw, turns


def frequency_key(key: dict, by_out: dict, letters: list[str], cap: int = 2) -> dict:
    """
    The starting key with the output signs that occur given letters by rank: the commonest sign the commonest
    letter of the language, the next the next; past the last letter the letters go round again, `cap` times in
    all, and the signs past that are empty, as are the cells without an occurrence: the cap holds over every cell
    of the key (lamac.allowed), a turn that brings a sign back brings a drop, and a cell nobody reads holds no
    letter an occurring one could want. 20 Oct 2026: the letters went round without end and the cells without an
    occurrence kept the starting key's, so the anneal began far over the cap.
    """
    occurring = lamac.occurring(by_out)
    ranked = sorted(occurring, key=lambda z: (-len(by_out[z]), z))
    pool = letters * cap
    return {z: "" for z in key} | {z: pool[i] if i < len(pool) else "" for i, z in enumerate(ranked)}


def key_symbols(sc: WheelScorer, wheel, classes: dict[int, int], step: int) -> set[str]:
    """
    The cells the key needs: the wheel's signs and every symbol the device writes for a sign of the text at some
    turn (a sign passing through writes itself). A sign the device writes nothing for, the brute force's piece no
    item writes, has no cell: its position is a drop.
    """
    out = set(wheel.signs)
    for x, q, k in {(x, classes.get(s, 0), k) for x, s, k in zip(sc.signs, sc.states, sc.k)}:
        for t in range(TURNS):
            out.update(wheel.map(x, q, t, k, max(step, 0))[0])
    return out


def swapped(key: dict, z: str, other: str, big: set) -> dict | None:
    """
    The strings of two output signs exchanged, as the changes to the key; None when nothing would change or a
    string of several letters would land on a sign that is not big. The strings stay the same multiset, so the cap
    on a letter and the quarter of drops hold after the swap as they held before.
    """
    a, b = key[z], key[other]
    if z == other or a == b or len(a) > (3 if other in big else 1) or len(b) > (3 if z in big else 1):
        return None
    return {z: b, other: a}


def control_items(lang: Language, wheel: Wheel, n_states: int, classes: dict[int, int], rng: random.Random, step: int = -1, pages: list[list[int]] | None = None) -> tuple[list, float, float, dict[int, int], list[int], int]:
    """A held-out text enciphered backwards through the row: the seventeen commonest letters -> signs of the row by
    a bijection, then per state (with a planted turn, and a planted step per sign) the input sign the row maps to
    that output sign; the rarest letters have no sign and are noise (their share is printed)."""
    plain = lang.control(6000, rng)
    common = [c for c, _ in Counter(plain).most_common(ROW_PLACES)]
    signs = wheel.quarters[0][:]
    rng.shuffle(signs)
    to_sign = dict(zip(common, signs))
    turns = [rng.randrange(TURNS) for _ in range(n_states)]
    if pages:
        for group in pages:
            offset = rng.randrange(TURNS)
            for k, s in enumerate(group):
                turns[s] = line_turn(offset, k)
    planted_step = step if step >= 0 else rng.randrange(TURNS)
    lines, i = [], 0
    while i < len(plain) - 10 and len(lines) < 120:
        words = []
        for _ in range(rng.randint(6, 10)):
            n = rng.randint(3, 7)
            if i + n > len(plain):
                break
            words.append(plain[i:i + n])
            i += n
        if len(words) >= 5:
            lines.append(words)
    items, noise, total = [], 0, 0
    for li, words in enumerate(lines):
        row = []
        for j, w in enumerate(words):
            s = (li * 7 + j) % n_states
            q = classes.get(s, 0)
            out = []
            for k, c in enumerate(w):
                total += 1
                z = to_sign.get(c)
                x = wheel.inverse(z, q, turns[s], k, planted_step) if z else None
                if x is None:
                    noise += 1
                    x = rng.choice(wheel.quarters[q])
                out.append(x)
            row.append((s, out))
        items.append(row)
    n_letters = sum(len(w) for row in lines for w in row)
    return items, lang.bits(plain[:n_letters]), noise / max(1, total), classes, turns, planted_step


if __name__ == "__main__":
    main()
