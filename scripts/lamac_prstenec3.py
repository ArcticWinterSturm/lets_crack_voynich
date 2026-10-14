"""
The breaker for RemoteFox's procedure (b) of 13 Oct 2026, late evening: a letter -> a sign of the row -> the same
sign found by its shape on ring 4 -> what lies above it on ring 3 is written (a word gives half of itself); the
wheel turns one place to the right on every new line. Decoding runs backwards.

Units     every word of the text is cut into pieces of ring 3 (its single signs and the halves of its words,
          longest first); a glyph that is no piece passes through as itself. --ring 1 reads ring 1 above the
          twin instead, --ring 13 both rings (RemoteFox: "nevím, jak si vybíráš mezi kolem 1 a kolem 3").
Stage 1   a piece -> the item of ring 3 it belongs to (a half to its word) -> the sign of ring 4 that lies below
          the item (by angle) with the turn of the line (0 to 16 clicks of a row place, a cell per line, searched;
          the procedure says "one to the right per line", which the search can find); a ring-4 word below gives
          nothing (the procedure finds "the same sign" on ring 4; a word of ring 4 is no sign).
Stage 2   one key: sign of ring 4 (or a pass-through glyph) -> 0 or 1 letter, a letter whole for at most two signs.
Score     bits per piece as lamac.py.
Compared  one key without the wheel on the glyphs; the procedure; the null: ring 3 with its items shuffled among
          their arcs (DRAWS draws). Gain = null - procedure.
Control   held-out text enciphered forwards: letter -> ring-4 sign (random key) -> the item of ring 3 above it at
          the planted turn of the line (noise when none) -> written as the item, a word as one of its halves.
          The breaker passes when it gives back at least 60 % of the planted turns (up to a common shift) and
          gains 0.1 over the null.
Counting first (13 Oct): the words of the book decompose into pieces of ring 3 in 43.5 %, the halves of twenty
          random words of the book in 27 to 74 % (median 41.5 %): the pieces are not special. This breaker is
          what RemoteFox asked for anyway ("no určitě to zkus dešifrovat takhle").

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_prstenec3.py --lang ofr --checkpoint checkpoints/prstenec3_ofr.json > lamac_prstenec3_ofr_run.txt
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


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    if args.state == "pageline":
        tagged = lamac.page_lines(args.hand, args.sample, rng)
        pages, lines = [], []
        for words in tagged:
            pages.append(words[0][1:])
            lines.append(words[1:])
    else:
        lines = lamac.lines_of(args.hand)
        rng.shuffle(lines)
        lines = lines[:args.sample]
        pages = None
    device = Ring3(kolo.load_rings(), [int(r) for r in args.ring])
    items = [[(li, device.cut(w)) for w in words] for li, words in enumerate(lines)]
    n_states = len(lines)
    classes = {s: 0 for s in range(n_states)}
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    n_pieces = sum(len(ps) for row in items for _, ps in row)
    known = sum(1 for row in items for _, ps in row for p in ps if p in device.item_of)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(len(l) for l in lines)} slov, {n_pieces} kusů, z toho kusy prstence 3 {known} ({known / n_pieces:.0%}); otočení per řádek; jazyk {args.lang}; žíhání {args.moves} tahů, nula {args.draws}x přeházený prstenec 3")
    print(f"   kusy prstence 3: {' '.join(device.pieces)}")
    sys.stdout.flush()
    job = kolo.WheelJob(args, lang, drop_cost, device, classes)
    job.pages = kolo.page_groups(pages) if pages else None
    job.name = f"prstenec{args.ring}" + ("_pageline" if args.state == "pageline" else "") + f"_{args.lang}" + ("" if args.part == "all" else f"_{args.part}")
    if pages:
        print(f"   stránek {len(job.pages)}; otočení = posun stránky + pořadí řádku na stránce (hledá se jen posun)")

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zašifrovaný dopředu (písmeno → znak kola 4 → položka prstence 3 nad ním, slovo jako půlka)")
        enc, plain_bits, noise, planted = control_items(lang, device, n_states, random.Random(5), job.pages)
        print(f"   šum (písmena bez položky nad znakem): {noise:.0%}")
        bits, gain, turns = job.report("kontrola", enc, n_states, classes, plain_bits)
        used = {s for row in enc for s, _ in row}
        offsets = Counter((turns[s] - planted[s]) % kolo.TURNS for s in used)
        shift, right = offsets.most_common(1)[0]
        print(f"   zasazená otočení trefena v {right} z {len(used)} řádků (až na společný posun {shift})")
        ok = right >= 0.6 * len(used) and gain >= 0.1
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
    p.add_argument("--sample", type=int, default=250)
    p.add_argument("--moves", type=int, default=1000000)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--state", choices=("line", "pageline"), default="line", help="turn per line searched freely, or (pageline) the page's offset plus the order of the line on the page, whole pages sampled (--sample pages)")
    p.add_argument("--ring", default="3", help="which ring is read above the ring-4 twin: 3, 1, or 13 for both (RemoteFox: not sure whether ring 1 or ring 3)")
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null, args.freq_cost = "prstenec3", "sign", 1, 0.5, 0.4, "random", 0.0
    args.mode, args.step, args.row12 = "shift", 0, "r"
    return args


class Ring3:
    """Ring 3 cut into pieces, and for every item the ring-4 item below it at a turn."""

    def __init__(self, rings: dict, which: list[int] = (3,)):
        self.ring3 = [(t, s, e) for ring in which for t, s, e in rings[ring] if not any(ch.isdigit() for ch in t)]
        self.ring4 = [(t, s, e) for t, s, e in rings[4]]
        self.item_of: dict[str, int] = {}
        for i, (text, _, _) in enumerate(self.ring3):
            g = GLYPHS.findall(text)
            if len(g) >= 2:
                h = len(g) // 2
                self.item_of.setdefault("".join(g[:h]), i)
                self.item_of.setdefault("".join(g[h:]), i)
            else:
                self.item_of.setdefault(text, i)
        self.pieces = sorted(self.item_of, key=lambda p: -len(GLYPHS.findall(p)))
        self.piece_glyphs = [tuple(GLYPHS.findall(p)) for p in self.pieces]
        self.signs = sorted({g for t, _, _ in self.ring4 for g in (GLYPHS.findall(t) if not any(ch.isdigit() for ch in t) else [t])})
        self.cache: dict = {}

    def shuffled(self, rng: random.Random) -> Ring3:
        other = Ring3.__new__(Ring3)
        other.ring4 = self.ring4
        geometry = [(s, e) for _, s, e in self.ring3]
        rng.shuffle(geometry)
        other.ring3 = [(t, s, e) for (t, _, _), (s, e) in zip(self.ring3, geometry)]
        other.item_of, other.pieces, other.piece_glyphs, other.signs, other.cache = self.item_of, self.pieces, self.piece_glyphs, self.signs, {}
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

    def below(self, item: int, turn: int) -> list[str] | None:
        """The ring-4 item below the middle of a ring-3 item when ring 3 is turned by `turn` clicks."""
        _, s, e = self.ring3[item]
        angle = (kolo.middle(s, e) + turn * kolo.CLICK) % 360
        for t, s4, e4 in self.ring4:
            if (angle - s4) % 360 <= (e4 - s4) % 360:
                glyphs = [t] if any(ch.isdigit() for ch in t) else GLYPHS.findall(t)
                return glyphs if len(glyphs) == 1 else None
        return None

    def map(self, piece: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        key = (piece, turn)
        if key in self.cache:
            return self.cache[key]
        item = self.item_of.get(piece)
        if item is None:
            self.cache[key] = ([piece], 0)
        else:
            under = self.below(item, turn)
            self.cache[key] = (under if under else [piece], 3 if under else 0)
        return self.cache[key]


def control_items(lang: Language, device: Ring3, n_lines: int, rng: random.Random, pages: list[list[int]] | None = None) -> tuple[list, float, float, list[int]]:
    plain = lang.control(6000, rng)
    letters = [c for c, _ in Counter(plain).most_common(len(device.signs))]
    signs = device.signs[:]
    rng.shuffle(signs)
    to_sign = dict(zip(letters, signs))
    turns = [rng.randrange(kolo.TURNS) for _ in range(n_lines)]
    if pages:
        for group in pages:
            offset = rng.randrange(kolo.TURNS)
            for k, s in enumerate(group):
                turns[s] = kolo.line_turn(offset, k)
    above: dict[tuple[str, int], list[int]] = {}
    for turn in range(kolo.TURNS):
        for i in range(len(device.ring3)):
            for g in device.below(i, turn) or []:
                above.setdefault((g, turn), []).append(i)
    items, i, noise, total = [], 0, 0, 0
    for li in range(n_lines):
        if i >= len(plain) - 10:
            break
        row = []
        for _ in range(rng.randint(6, 10)):
            n = rng.randint(3, 7)
            chunk = plain[i:i + n]
            i += n
            pieces = []
            for c in chunk:
                total += 1
                z = to_sign.get(c)
                choices = above.get((z, turns[li])) if z else None
                if not choices:
                    noise += 1
                    pieces.append(rng.choice(device.pieces))
                    continue
                text = device.ring3[rng.choice(choices)][0]
                g = GLYPHS.findall(text)
                if len(g) >= 2:
                    h = len(g) // 2
                    pieces.append("".join(g[:h]) if rng.random() < 0.5 else "".join(g[h:]))
                else:
                    pieces.append(text)
            row.append((li, pieces))
        items.append(row)
    n_letters = sum(len(ps) for row in items for _, ps in row)
    return items, lang.bits(plain[:n_letters]), noise / max(1, total), turns


if __name__ == "__main__":
    main()
