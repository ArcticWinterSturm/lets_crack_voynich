"""
The breaker for RemoteFox's theory as written on remotefox/remotefox_teorie.md, "Latinka na řadě" (13 Oct 2026),
with its open questions as variants:

  the open side (--open)   2  a letter is a PLACE NUMBER of the row of seventeen (ring 2), the same in every quarter
                           4  a letter is an ITEM of ring 4 (same text, same letter)
  what is written (--out)  3  the item of ring 3 above the ring-4 slot; 1 the item of ring 1 above the row place;
                           13 both rings, every piece of the text follows the ring it comes from
  the turn (--state)       line      one turn per line, searched freely
                           page      one turn per page (the theory: "nebo jednou na stránku")
                           pageline  the page's offset plus the order of the line on the page
  gaps (--gaps)            strict: an item of ring 3 over a gap of ring 4 (a third of the spokes, the theory page's
                           "co nesedí") gets no letter from the wheel and passes through as its own sign; the run
                           prints how many pieces of the text that is. nearest: the nearest slot instead.
  the pieces (--pieces)    items: a piece is an item of the written ring, whole or as one of its two halves.
                           projection (RemoteFox, 14 Oct 2 a.m.: "padneš na políčko a opíšeš, co je nad ním"):
                           rings 3 and 4 are one wheel, so above every slot of ring 4 lies a fixed stretch of the
                           text of ring 3; the piece is exactly that stretch (every glyph of ring 3, its angle
                           spread evenly along its item's arc, goes to the slot whose arc holds it, else to the
                           nearest slot; checked against RemoteFox's reading e -> oke, f -> eod, aiin -> shes). A letter -> its slot
                           -> the stretch above it; the next letter takes the next stretch. Implies --open 2 --out 3.
  the walk (--walk)        how the quarters are walked inside a line, for the CONTROL only: sign / word (a quarter
                           further after every sign or every word, round and round), graph-sign / graph-word (along
                           the gazes of the four figures, 1 -> 2 -> 3 -> 4 -> 3 -> 4 ...). Decoding does not depend
                           on the walk: the place number is the same in every quarter.

Rings 3 and 4 are one inner wheel, rings 1 and 2 the outer one; the only turn is between them. Inside a line the
wheel is not turned, the quarters are walked (that matters for enciphering only; decoding does not depend on it).

Decoding, open side 2, written ring 3:  piece -> item of ring 3 -> the ring-4 slot below it (fixed) -> the row place
    above that slot at the line's turn -> place number 1 to 17 -> one key place -> 0 or 1 letter.
    Written ring 1: piece -> item of ring 1 -> the row place below it (fixed) -> place number; no turn.
Decoding, open side 4: ring 3 -> the slot below (fixed) -> the slot's text -> key; no turn. Ring 1 -> row place
    below -> the slot below that place at the turn -> text -> key.
Pieces     the items of the written rings cut as lamac_prstenec3: a single sign whole, a word whole and as its two
           halves; a glyph of the text that is no piece passes through as itself (its own key cell). The same text
           stands on ring 3 more than once (`o` alone and as a half of `vo`, `da` in `daro`, `daiin`, `dal`): a piece
           belongs to the first item whose whole text it is, else to the first item it is a half of; the control
           writes only pieces that come back to their item.
Score      bits per piece as lamac.py (kolo.WheelJob: key moves and a scan of the seventeen turns per state).
Compared   one key without the wheel on the pieces; the theory; the null: the written rings with their items shuffled
           among their arcs (DRAWS draws). Gain = null - theory.
Control    a held-out text enciphered forwards, one control line per manuscript line with the same state: letter -> place number (random bijection of the commonest letters) ->
           the place of the quarter being walked (--walk) -> the slot below at the planted turn
           -> the ring-3 item above it (the whole item or a half). A letter the wheel cannot place (nothing above
           its place at this turn, or a letter beyond the commonest seventeen) is written with a STEADY glyph of its
           own: a piece that stands over a gap of ring 4, or a glyph of the book that is no piece (q, ch, n, i ...).
           That is what the breaker assumes of the manuscript, where 55 % of the pieces are read by the steady key
           (27 % no piece, 28 % over a gap), and those glyphs are the anchor from which the search starts (without
           them no turn is better than another under a random key, measured 13 Oct). The share of letters written
           by the steady glyphs is printed as "šum". Passes when at least 60 % of the planted turns come back (up to a
           common shift) and the gain is 0.1.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_teorie.py --open 2 --out 3 --state page --lang ofr --checkpoint checkpoints/teorie_o2_v3_page_ofr.json > lamac_teorie_o2_v3_page_ofr_run.txt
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
from lines import GLYPHS  # noqa: E402
from language_model import Language  # noqa: E402

PLACES = 4 * kolo.ROW_PLACES
PASS_THROUGH = ("q", "ch", "n", "i", "ii", "m", "e", "t", "p", "ckh", "cth", "cph", "g", "iii")


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    if args.state in ("page", "pageline"):
        tagged = lamac.page_lines(args.hand, args.sample or 12, rng)
        pages = [words[0][1:] for words in tagged]
        lines = [words[1:] for words in tagged]
    else:
        lines = lamac.lines_of(args.hand)
        rng.shuffle(lines)
        lines = lines[:args.sample or 250]
        pages = None
    device = Projection(kolo.load_rings()) if args.pieces == "projection" else Teorie(kolo.load_rings(), args.open, [int(r) for r in args.out], args.gaps)
    if args.click == "item3":
        kolo.LINE_STEPS = item_steps(kolo.load_rings()[3])
        print(f"   krok na řádek = položka prstence 3: posuny v místech řady {' '.join(str(x) for x in kolo.LINE_STEPS[:20])} …")
    elif args.click == "search":
        kolo.set_line_step(1)
        print("   krok na řádek = společné číslo míst řady, hledá se žíháním (start 1)")
    state_of_line = line_states(args.state, pages, len(lines))
    n_states = max(state_of_line) + 1
    items = [[(state_of_line[li], device.cut(w)) for w in words] for li, words in enumerate(lines)]
    classes = {s: 0 for s in range(n_states)}
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    n_pieces = sum(len(ps) for row in items for _, ps in row)
    known = sum(1 for row in items for _, ps in row for p in ps if p in device.item_of)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(len(l) for l in lines)} slov, {n_pieces} kusů, z toho kusy prstenců {args.out} {known} ({known / n_pieces:.0%}); otevřená strana kruh {args.open}; otočení {args.state}, stavů {n_states}; jazyk {args.lang}; žíhání {args.moves} tahů, nula {args.draws}x přeházené prstence")
    print(f"   kusy: {' '.join(device.pieces)}")
    gap = device.over_gap([p for row in items for _, ps in row for p in ps])
    print(f"   kusy nad mezerou kola 4 (bez písmene z kola, jdou dál jako vlastní znak): {gap} ({gap / max(1, known):.0%} kusů prstenců)" + (" při otočení 0" if device.turn_matters and args.open == 4 else ""))
    if not device.turn_matters:
        print("   v téhle variantě otočení do čtení nevstupuje (výstupní prstenec sedí napevno na otevřené straně)")
    sys.stdout.flush()
    job = kolo.WheelJob(args, lang, drop_cost, device, classes)
    job.pages = kolo.page_groups(pages) if args.state == "pageline" else None
    job.name = f"teorie_o{args.open}_v{args.out}_{args.state}" + ("" if args.pieces == "items" else "_proj") + ("" if args.click == "row" else f"_{args.click}") + ("" if args.walk == "word" else f"_{args.walk}") + ("" if args.sample is None else f"_s{args.sample}") + f"_{args.lang}" + ("" if args.part == "all" else f"_{args.part}") + lamac.piece_suffix(args)

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zašifrovaný dopředu (písmeno → místo řady → slot kola 4 pod ním → položka nad ním)")
        enc, plain_bits, noise, planted, planted_key = control_items(lang, device, state_of_line, random.Random(5), job.pages, args.walk)
        print(f"   písmena psaná pevným glyfem mimo kolo (nad místem nic, nebo písmeno za sedmnácti nejčastějšími): {noise:.0%}")
        bits, gain, turns = job.report("kontrola", enc, n_states, classes, plain_bits)
        if "kontrola:states" not in job.state["done"]:
            print("   kus bez fáze kontrola:states, porovnání s klíčem dělá jiný kus")
        else:
            found = job.state["done"]["kontrola:states"]["key"]
            shift = 0
            used = {s for row in enc for s, _ in row}
            if device.turn_matters:
                offsets = Counter((turns[s] - planted[s]) % kolo.TURNS for s in used)
                shift, right = offsets.most_common(1)[0]
                print(f"   zasazená otočení trefena v {right} z {len(used)} stavů (až na společný posun {shift})")
                ok = right >= 0.6 * len(used) and gain >= 0.1
            else:
                ok = gain >= 0.1
            symbols = [z for z in device.signs if z in planted_key]
            if args.open == 2 and shift:
                shifted = {f"m{(int(z[1:]) - 1 + shift) % kolo.ROW_PLACES + 1:02d}": planted_key[z] for z in symbols}
            else:
                shifted = {z: planted_key[z] for z in symbols}
            right_letters = sum(1 for z, c in shifted.items() if found.get(z) == c)
            steady = [g for g in planted_key if g not in device.signs]
            right_steady = sum(1 for g in steady if found.get(g) == planted_key[g])
            print(f"   klíč vrácen: písmena kola {right_letters} z {len(shifted)} (až na posun), pevné glyfy {right_steady} z {len(steady)}")
            print("   kontrola " + ("prošla" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
            job.state["done"]["kontrola:states"]["key_back"] = {"turns_right": int(right) if device.turn_matters else None, "turns_of": len(used), "letters_right": right_letters, "letters_of": len(shifted), "ok": bool(ok)}
            job.save(None)
        sys.stdout.flush()
    if args.part != "kontrola":
        print("\n== rukopis")
        job.report("rukopis", items, n_states, classes, None, lines)
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=None, help="lines (state line, default 250) or pages (page, pageline; default 12)")
    p.add_argument("--moves", type=int, default=1000000)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--phase", default=None, help="one phase only, e.g. rukopis:null1 (a piece for the queue)")
    p.add_argument("--seed", type=int, default=None, help="the chain's seed of a piece")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--open", type=int, choices=(2, 4), default=2, help="the open side: 2 = place number of the row, 4 = item of ring 4")
    p.add_argument("--out", choices=("3", "1", "13"), default="3", help="the ring that is written: 3, 1, or both")
    p.add_argument("--state", choices=("line", "page", "pageline"), default="page")
    p.add_argument("--walk", choices=("sign", "word", "graph-sign", "graph-word"), default="word", help="how the control walks the quarters inside a line")
    p.add_argument("--gaps", choices=("strict", "nearest"), default="strict", help="an item over a gap of ring 4: strict = no letter from the wheel, nearest = the nearest slot")
    p.add_argument("--pieces", choices=("items", "projection"), default="items", help="items = whole items and halves of the written ring; projection = the stretch of ring 3 above every slot of ring 4")
    p.add_argument("--click", choices=("row", "item3", "search"), default="row", help="pageline: the step per line is one row place (row), one item of ring 3 (item3), or a constant number of places searched (search)")
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null, args.freq_cost = "teorie", "sign", 1, 0.5, 0.4, "random", 0.0
    args.mode, args.step, args.row12 = "shift", 0, "r"
    return args


def line_states(state: str, pages: list[str] | None, n_lines: int) -> list[int]:
    if state != "page":
        return list(range(n_lines))
    numbers: dict[str, int] = {}
    return [numbers.setdefault(name, len(numbers)) for name in pages]


def angular_distance(a: float, b: float) -> float:
    d = (a - b) % 360
    return min(d, 360 - d)


def slot_at(angle: float, arcs: list[tuple[float, float]], gaps: str = "nearest") -> int | None:
    """The arc containing the angle; in a gap the nearest arc by its middle, or None when `gaps` is strict."""
    for i, (s, e) in enumerate(arcs):
        if (angle - s) % 360 <= (e - s) % 360:
            return i
    if gaps == "strict":
        return None
    return min(range(len(arcs)), key=lambda i: angular_distance(angle, kolo.middle(*arcs[i])))


class Teorie:
    """The wheel as the theory page describes it: an outer wheel (ring 1 over the row) and an inner wheel (ring 3
    over ring 4), turned against each other by whole row places."""

    def __init__(self, rings: dict, open_ring: int = 2, out_rings: list[int] = (3,), gaps: str = "strict"):
        self.open_ring = open_ring
        self.out_rings = list(out_rings)
        self.gaps = gaps
        row = sorted(rings[2], key=lambda item: kolo.middle(item[1], item[2]))
        first = min(range(len(row)), key=lambda i: (kolo.middle(row[i][1], row[i][2]) - rings[2][0][1]) % 360)
        row = row[first:] + row[:first]
        self.row_arcs = [(s, e) for _, s, e in row]
        self.ring4 = list(rings[4])
        self.ring4_arcs = [(s, e) for _, s, e in self.ring4]
        self.written = {r: [(t, s, e) for t, s, e in rings[r] if not any(ch.isdigit() for ch in t)] for r in self.out_rings}
        self.turn_matters = (open_ring == 2 and 3 in self.out_rings) or (open_ring == 4 and 1 in self.out_rings)
        self.item_of: dict[str, tuple[int, int]] = {}
        for r in self.out_rings:
            for i, (text, _, _) in enumerate(self.written[r]):
                self.item_of.setdefault(text, (r, i))
        for r in self.out_rings:
            for i, (text, _, _) in enumerate(self.written[r]):
                g = GLYPHS.findall(text)
                if len(g) >= 2:
                    h = len(g) // 2
                    self.item_of.setdefault("".join(g[:h]), (r, i))
                    self.item_of.setdefault("".join(g[h:]), (r, i))
        self.pieces_of: dict[tuple[int, int], list[str]] = {}
        for piece, where in self.item_of.items():
            self.pieces_of.setdefault(where, []).append(piece)
        self.pieces = sorted(self.item_of, key=lambda p: -len(GLYPHS.findall(p)))
        self.piece_glyphs = [tuple(GLYPHS.findall(p)) for p in self.pieces]
        if open_ring == 2:
            self.signs = [f"m{k + 1:02d}" for k in range(kolo.ROW_PLACES)]
        else:
            self.signs = sorted({t for t, _, _ in self.ring4})
        self.cache: dict = {}

    def shuffled(self, rng: random.Random) -> Teorie:
        other = Teorie.__new__(Teorie)
        other.__dict__.update(self.__dict__)
        other.written = {}
        for r, items in self.written.items():
            geometry = [(s, e) for _, s, e in items]
            rng.shuffle(geometry)
            other.written[r] = [(t, s, e) for (t, _, _), (s, e) in zip(items, geometry)]
        other.cache = {}
        return other

    def cut(self, word: str) -> list[str]:
        glyphs = GLYPHS.findall(word)
        out, i = [], 0
        while i < len(glyphs):
            for piece, pg in zip(self.pieces, self.piece_glyphs):
                if tuple(glyphs[i:i + len(pg)]) == pg:
                    out.append(piece)
                    i += len(pg)
                    break
            else:
                out.append(glyphs[i])
                i += 1
        return out

    def place_of(self, ring: int, item: int, turn: int) -> int | None:
        """The full row place (0 to 67) a written item points at: ring 3 through the slot below it and the turn,
        ring 1 straight down. None when the ring-3 item stands over a gap of ring 4."""
        _, s, e = self.written[ring][item]
        if ring == 1:
            return slot_at(kolo.middle(s, e), self.row_arcs)
        slot = slot_at(kolo.middle(s, e), self.ring4_arcs, self.gaps)
        if slot is None:
            return None
        return slot_at(kolo.middle(*self.ring4_arcs[slot]) + turn * kolo.CLICK, self.row_arcs)

    def slot_of(self, ring: int, item: int, turn: int) -> int | None:
        """The ring-4 slot a written item points at: ring 3 straight down, ring 1 through the row place and the
        turn. None over a gap of ring 4."""
        _, s, e = self.written[ring][item]
        if ring == 3:
            return slot_at(kolo.middle(s, e), self.ring4_arcs, self.gaps)
        place = slot_at(kolo.middle(s, e), self.row_arcs)
        return slot_at(kolo.middle(*self.row_arcs[place]) - turn * kolo.CLICK, self.ring4_arcs, self.gaps)

    def symbol(self, ring: int, item: int, turn: int) -> str | None:
        if self.open_ring == 2:
            place = self.place_of(ring, item, turn)
            return None if place is None else f"m{place % kolo.ROW_PLACES + 1:02d}"
        slot = self.slot_of(ring, item, turn)
        return None if slot is None else self.ring4[slot][0]

    def map(self, piece: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        """The symbol of a piece at a turn (code 3), or the piece itself (code 0: no piece, or a piece over a gap)."""
        key = (piece, turn)
        if key in self.cache:
            return self.cache[key]
        where = self.item_of.get(piece)
        symbol = None if where is None else self.symbol(where[0], where[1], turn)
        self.cache[key] = ([piece], 0) if symbol is None else ([symbol], 3)
        return self.cache[key]

    def over_gap(self, pieces: list[str], turn: int = 0) -> int:
        """How many of the pieces belong to an item that gives no symbol at the turn."""
        return sum(1 for p in pieces if p in self.item_of and self.map(p, 0, turn)[1] == 0)

    def initial_turns(self, items: list, n_states: int, pages: list[list[int]] | None) -> list[int]:
        """Turns to start the annealing from, without a key: a turn shifts the place numbers of a state, so the
        turn of a state is the one under which its symbol frequencies look like those of the states already
        aligned (cosine of the frequency vectors; two passes). With pages, the page's offset is aligned with the
        lines at offset + order. Without the turn in the reading, all zeros."""
        if not self.turn_matters:
            return [0] * n_states
        pieces_of_state: dict[int, list[str]] = {s: [] for s in range(n_states)}
        for row in items:
            for s, ps in row:
                pieces_of_state[s].extend(p for p in ps if p in self.item_of)
        index = {z: i for i, z in enumerate(self.signs)}

        def counts(state: int, turn: int) -> list[float]:
            v = [0.0] * len(self.signs)
            for p in pieces_of_state[state]:
                out, code = self.map(p, 0, turn)
                if code == 3:
                    v[index[out[0]]] += 1
            return v

        groups = pages if pages else [[s] for s in range(n_states)]
        table = {s: [counts(s, turn) for turn in range(kolo.TURNS)] for s in range(n_states)}
        vectors = []
        for group in groups:
            at_offset = []
            for offset in range(kolo.TURNS):
                v = [0.0] * len(self.signs)
                for k, s in enumerate(group):
                    v = [a + b for a, b in zip(v, table[s][kolo.line_turn(offset, k)])]
                at_offset.append(v)
            vectors.append(at_offset)
        offsets = align_pairwise(vectors) if len(groups) <= 40 else align_to_reference(vectors)
        turns = [0] * n_states
        for g, group in enumerate(groups):
            for k, s in enumerate(group):
                turns[s] = kolo.line_turn(offsets[g], k)
        return turns


def align_pairwise(vectors: list[list[list[float]]]) -> list[int]:
    """Offsets of the groups that make every pair of groups agree best, by coordinate ascent over the fits of all
    pairs at all 17 x 17 offsets, from several starts."""
    n = len(vectors)
    fits = {}
    for g in range(n):
        for h in range(g + 1, n):
            fits[g, h] = [[common_fit(vectors[g][a], vectors[h][b]) for b in range(kolo.TURNS)] for a in range(kolo.TURNS)]

    def pair_fit(g: int, a: int, h: int, b: int) -> float:
        return fits[g, h][a][b] if g < h else fits[h, g][b][a]

    rng = random.Random(3)
    best_total, best = -1.0, [0] * n
    for start in range(6):
        offsets = [0] * n if start == 0 else [rng.randrange(kolo.TURNS) for _ in range(n)]
        for _ in range(8):
            changed = False
            for g in range(n):
                scores = [sum(pair_fit(g, a, h, offsets[h]) for h in range(n) if h != g) for a in range(kolo.TURNS)]
                a = max(range(kolo.TURNS), key=lambda a: scores[a])
                if a != offsets[g]:
                    offsets[g] = a
                    changed = True
            if not changed:
                break
        total = sum(pair_fit(g, offsets[g], h, offsets[h]) for g in range(n) for h in range(g + 1, n))
        if total > best_total:
            best_total, best = total, offsets[:]
    shift = best[0]
    return [(o - shift) % kolo.TURNS for o in best]


def align_to_reference(vectors: list[list[list[float]]]) -> list[int]:
    """Offsets for many groups: each aligned to the sum of the groups already placed, largest first, three passes."""
    n = len(vectors)
    offsets = [0] * n
    reference = [0.0] * len(vectors[0][0])
    order = sorted(range(n), key=lambda g: -sum(vectors[g][0]))
    placed: set[int] = set()
    for _ in range(3):
        for g in order:
            if g in placed:
                reference = [a - b for a, b in zip(reference, vectors[g][offsets[g]])]
            offsets[g] = max(range(kolo.TURNS), key=lambda o: common_fit(vectors[g][o], reference))
            placed.add(g)
            reference = [a + b for a, b in zip(reference, vectors[g][offsets[g]])]
    return offsets


def common_fit(v: list[float], reference: list[float]) -> float:
    """Cosine of two frequency vectors over the symbols both of them have: which places the wheel reaches
    depends on the turn of the reading alone, so the zeros sit at the same symbols whatever the planted turn, and
    only the letters on the places reached by both tell the shift."""
    both = [i for i, (a, b) in enumerate(zip(v, reference)) if a > 0 and b > 0]
    if len(both) < 4:
        return 0.0
    a = [v[i] for i in both]
    b = [reference[i] for i in both]
    norm = (sum(x * x for x in a) * sum(x * x for x in b)) ** 0.5
    return sum(x * y for x, y in zip(a, b)) / norm if norm else 0.0


class Projection(Teorie):
    """Rings 3 and 4 as one wheel read straight up: the piece of slot j is the stretch of ring-3 text above the
    slot's arc. The open side is the row (a letter is a place number), the written ring is 3."""

    def __init__(self, rings: dict):
        super().__init__(rings, 2, [3], "strict")
        glyph_angles: list[tuple[float, str]] = []
        for text, s, e in rings[3]:
            if any(ch.isdigit() for ch in text):
                continue
            g = GLYPHS.findall(text)
            span = (e - s) % 360
            for k, glyph in enumerate(g):
                glyph_angles.append(((s + span * (k + 0.5) / len(g)) % 360, glyph))
        self.written = {4: []}
        self.item_of = {}
        self.pieces_of = {}
        self.chunks: list[str] = []
        above: dict[int, list[str]] = {j: [] for j in range(len(self.ring4))}
        for a, glyph in sorted(glyph_angles):
            inside = [j for j, (_, s4, e4) in enumerate(self.ring4) if (a - s4) % 360 <= (e4 - s4) % 360]
            j = inside[0] if inside else min(range(len(self.ring4)), key=lambda j: angular_distance(a, kolo.middle(*self.ring4_arcs[j])))
            above[j].append(glyph)
        for j, (text, s4, e4) in enumerate(self.ring4):
            chunk = "".join(above[j])
            self.written[4].append((chunk, s4, e4))
            self.chunks.append(chunk)
            if chunk and chunk not in self.item_of:
                self.item_of[chunk] = (4, j)
                self.pieces_of[(4, j)] = [chunk]
        self.out_rings = [4]
        self.pieces = sorted(self.item_of, key=lambda p: -len(GLYPHS.findall(p)))
        self.piece_glyphs = [tuple(GLYPHS.findall(p)) for p in self.pieces]
        self.turn_matters = True
        self.cache = {}

    def shuffled(self, rng: random.Random) -> Projection:
        other = Projection.__new__(Projection)
        other.__dict__.update(self.__dict__)
        slots = list(range(len(self.ring4)))
        rng.shuffle(slots)
        other.written = {4: [(self.written[4][j][0], self.ring4[k][1], self.ring4[k][2]) for j, k in zip(range(len(slots)), slots)]}
        other.cache = {}
        return other

    def place_of(self, ring: int, item: int, turn: int) -> int | None:
        _, s4, e4 = self.written[4][item]
        return slot_at(kolo.middle(s4, e4) + turn * kolo.CLICK, self.row_arcs)

    def slot_of(self, ring: int, item: int, turn: int) -> int | None:
        return item


def item_steps(ring3: list[tuple[str, float, float]]) -> list[int]:
    """The turn of the k-th line in row places when the inner wheel moves one item of ring 3 per line: the angle
    from the middle of the first item to the middle of the k-th, going round as often as needed."""
    middles = sorted(kolo.middle(s, e) % 360 for _, s, e in ring3)
    steps = []
    for k in range(400):
        angle = (middles[k % len(middles)] - middles[0]) % 360 + 360 * (k // len(middles))
        steps.append(round(angle / kolo.CLICK) % kolo.TURNS)
    return steps


def quarter_walked(count: int, walk: str) -> int:
    """The quarter (0 to 3) after `count` steps: round and round, or along the gazes 1 -> 2 -> 3 -> 4 -> 3 -> 4 ..."""
    if walk.startswith("graph"):
        return count if count < 4 else 2 + count % 2
    return count % 4


def control_items(lang: Language, device: Teorie, states: list[int], rng: random.Random, pages: list[list[int]] | None = None, walk: str = "word") -> tuple[list, float, float, list[int], dict[str, str]]:
    """`states` is the state of every control line, as the manuscript's lines have them (a page holds many lines)."""
    n_states = max(states) + 1
    plain = lang.control(20000, rng)
    by_count = [c for c, _ in Counter(plain).most_common()]
    letters = by_count[:len(device.signs)]
    symbols = device.signs[:]
    rng.shuffle(symbols)
    to_symbol = dict(zip(letters, symbols))
    steady = [p for p in device.pieces if device.map(p, 0, 0)[1] == 0 and not device.turn_matters or p in device.item_of and all(device.symbol(*device.item_of[p], turn) is None for turn in range(kolo.TURNS))]
    steady += [g for g in PASS_THROUGH if g not in device.item_of]
    rng.shuffle(steady)
    to_glyph = {c: steady[i % len(steady)] for i, c in enumerate(by_count)}
    turns = [rng.randrange(kolo.TURNS) for _ in range(n_states)]
    if pages:
        for group in pages:
            offset = rng.randrange(kolo.TURNS)
            for k, s in enumerate(group):
                turns[s] = kolo.line_turn(offset, k)
    by_symbol: dict[tuple[str, int], list[tuple[int, int]]] = {}
    by_place: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for turn in range(kolo.TURNS):
        for r in device.out_rings:
            for i in range(len(device.written[r])):
                symbol = device.symbol(r, i, turn)
                if symbol is None:
                    continue
                by_symbol.setdefault((symbol, turn), []).append((r, i))
                if device.open_ring == 2:
                    by_place.setdefault((device.place_of(r, i, turn), turn), []).append((r, i))
    items, i, noise, total = [], 0, 0, 0
    for state in states:
        if i >= len(plain) - 10:
            break
        row, steps = [], 0
        for j in range(rng.randint(6, 10)):
            n = rng.randint(3, 7)
            chunk = plain[i:i + n]
            i += n
            pieces = []
            for c in chunk:
                total += 1
                q = quarter_walked(steps, walk)
                steps += walk.endswith("sign")
                z = to_symbol.get(c)
                choices = None
                if z and device.open_ring == 2:
                    choices = by_place.get((q * kolo.ROW_PLACES + int(z[1:]) - 1, turns[state]))
                if z and not choices:
                    choices = by_symbol.get((z, turns[state]))
                writable = [p for where in choices or [] for p in device.pieces_of.get(where, [])]
                if not writable:
                    noise += 1
                    pieces.append(to_glyph[c])
                    continue
                pieces.append(rng.choice(writable))
            row.append((state, pieces))
            steps += walk.endswith("word")
        items.append(row)
    n_letters = sum(len(ps) for row in items for _, ps in row)
    planted_key = {z: c for c, z in to_symbol.items()}
    planted_key.update({g: c for c, g in to_glyph.items() if g not in planted_key})
    return items, lang.bits(plain[:n_letters]), noise / max(1, total), turns, planted_key


if __name__ == "__main__":
    main()
