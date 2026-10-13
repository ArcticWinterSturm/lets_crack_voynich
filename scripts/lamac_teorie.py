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
           halves; a glyph of the text that is no piece passes through as itself (its own key cell).
Score      bits per piece as lamac.py (kolo.WheelJob: key moves and a scan of the seventeen turns per state).
Compared   one key without the wheel on the pieces; the theory; the null: the written rings with their items shuffled
           among their arcs (DRAWS draws). Gain = null - theory.
Control    a held-out text enciphered forwards: letter -> place number (random bijection of the commonest letters) ->
           the place of the quarter being walked (--walk) -> the slot below at the planted turn
           -> the ring-3 item above it (the whole item or a half); noise when nothing lies there. Passes when at least
           60 % of the planted turns come back (up to a common shift) and the gain is 0.1.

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
    device = Teorie(kolo.load_rings(), args.open, [int(r) for r in args.out])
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
    if not device.turn_matters:
        print("   v téhle variantě otočení do čtení nevstupuje (výstupní prstenec sedí napevno na otevřené straně)")
    sys.stdout.flush()
    job = kolo.WheelJob(args, lang, drop_cost, device, classes)
    job.pages = kolo.page_groups(pages) if args.state == "pageline" else None
    job.name = f"teorie_o{args.open}_v{args.out}_{args.state}" + ("" if args.walk == "word" else f"_{args.walk}") + f"_{args.lang}" + ("" if args.part == "all" else f"_{args.part}")

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zašifrovaný dopředu (písmeno → místo řady → slot kola 4 pod ním → položka nad ním)")
        enc, plain_bits, noise, planted = control_items(lang, device, n_states, random.Random(5), job.pages, args.walk)
        print(f"   šum (písmena bez položky nad slotem): {noise:.0%}")
        bits, gain, turns = job.report("kontrola", enc, n_states, classes, plain_bits)
        used = {s for row in enc for s, _ in row}
        if device.turn_matters:
            offsets = Counter((turns[s] - planted[s]) % kolo.TURNS for s in used)
            shift, right = offsets.most_common(1)[0]
            print(f"   zasazená otočení trefena v {right} z {len(used)} stavů (až na společný posun {shift})")
            ok = right >= 0.6 * len(used) and gain >= 0.1
        else:
            ok = gain >= 0.1
        print("   kontrola " + ("prošla" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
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
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--open", type=int, choices=(2, 4), default=2, help="the open side: 2 = place number of the row, 4 = item of ring 4")
    p.add_argument("--out", choices=("3", "1", "13"), default="3", help="the ring that is written: 3, 1, or both")
    p.add_argument("--state", choices=("line", "page", "pageline"), default="page")
    p.add_argument("--walk", choices=("sign", "word", "graph-sign", "graph-word"), default="word", help="how the control walks the quarters inside a line")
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


def slot_at(angle: float, arcs: list[tuple[float, float]]) -> int:
    """The arc containing the angle, else the nearest arc by its middle."""
    for i, (s, e) in enumerate(arcs):
        if (angle - s) % 360 <= (e - s) % 360:
            return i
    return min(range(len(arcs)), key=lambda i: angular_distance(angle, kolo.middle(*arcs[i])))


class Teorie:
    """The wheel as the theory page describes it: an outer wheel (ring 1 over the row) and an inner wheel (ring 3
    over ring 4), turned against each other by whole row places."""

    def __init__(self, rings: dict, open_ring: int = 2, out_rings: list[int] = (3,)):
        self.open_ring = open_ring
        self.out_rings = list(out_rings)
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
                g = GLYPHS.findall(text)
                self.item_of.setdefault(text, (r, i))
                if len(g) >= 2:
                    h = len(g) // 2
                    self.item_of.setdefault("".join(g[:h]), (r, i))
                    self.item_of.setdefault("".join(g[h:]), (r, i))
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

    def place_of(self, ring: int, item: int, turn: int) -> int:
        """The full row place (0 to 67) a written item points at: ring 3 through the slot below it and the turn,
        ring 1 straight down."""
        _, s, e = self.written[ring][item]
        if ring == 1:
            return slot_at(kolo.middle(s, e), self.row_arcs)
        slot = slot_at(kolo.middle(s, e), self.ring4_arcs)
        return slot_at(kolo.middle(*self.ring4_arcs[slot]) + turn * kolo.CLICK, self.row_arcs)

    def slot_of(self, ring: int, item: int, turn: int) -> int:
        """The ring-4 slot a written item points at: ring 3 straight down, ring 1 through the row place and the turn."""
        _, s, e = self.written[ring][item]
        if ring == 3:
            return slot_at(kolo.middle(s, e), self.ring4_arcs)
        place = slot_at(kolo.middle(s, e), self.row_arcs)
        return slot_at(kolo.middle(*self.row_arcs[place]) - turn * kolo.CLICK, self.ring4_arcs)

    def symbol(self, ring: int, item: int, turn: int) -> str:
        if self.open_ring == 2:
            return f"m{self.place_of(ring, item, turn) % kolo.ROW_PLACES + 1:02d}"
        return self.ring4[self.slot_of(ring, item, turn)][0]

    def map(self, piece: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        key = (piece, turn)
        if key in self.cache:
            return self.cache[key]
        where = self.item_of.get(piece)
        self.cache[key] = ([piece], 0) if where is None else ([self.symbol(where[0], where[1], turn)], 3)
        return self.cache[key]


def quarter_walked(count: int, walk: str) -> int:
    """The quarter (0 to 3) after `count` steps: round and round, or along the gazes 1 -> 2 -> 3 -> 4 -> 3 -> 4 ..."""
    if walk.startswith("graph"):
        return count if count < 4 else 2 + count % 2
    return count % 4


def control_items(lang: Language, device: Teorie, n_states: int, rng: random.Random, pages: list[list[int]] | None = None, walk: str = "word") -> tuple[list, float, float, list[int]]:
    plain = lang.control(6000, rng)
    letters = [c for c, _ in Counter(plain).most_common(len(device.signs))]
    symbols = device.signs[:]
    rng.shuffle(symbols)
    to_symbol = dict(zip(letters, symbols))
    turns = [rng.randrange(kolo.TURNS) for _ in range(n_states)]
    if pages:
        for group in pages:
            offset = rng.randrange(kolo.TURNS)
            for k, s in enumerate(group):
                turns[s] = (offset + k) % kolo.TURNS
    by_symbol: dict[tuple[str, int], list[tuple[int, int]]] = {}
    by_place: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for turn in range(kolo.TURNS):
        for r in device.out_rings:
            for i in range(len(device.written[r])):
                by_symbol.setdefault((device.symbol(r, i, turn), turn), []).append((r, i))
                if device.open_ring == 2:
                    by_place.setdefault((device.place_of(r, i, turn), turn), []).append((r, i))
    items, i, noise, total = [], 0, 0, 0
    for state in range(n_states):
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
                if not choices:
                    noise += 1
                    pieces.append(rng.choice(device.pieces))
                    continue
                r, item = rng.choice(choices)
                text = device.written[r][item][0]
                g = GLYPHS.findall(text)
                if len(g) >= 2 and rng.random() < 0.5:
                    h = len(g) // 2
                    pieces.append("".join(g[:h]) if rng.random() < 0.5 else "".join(g[h:]))
                else:
                    pieces.append(text)
            row.append((state, pieces))
            steps += walk.endswith("word")
        items.append(row)
    n_letters = sum(len(ps) for row in items for _, ps in row)
    return items, lang.bits(plain[:n_letters]), noise / max(1, total), turns


if __name__ == "__main__":
    main()
