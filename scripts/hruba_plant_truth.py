"""
Why the brute force's anneal beats the truth on its own control (no annealing here, a greedy walk at most): the
plant of lamac_hruba (`k3 prev whole + next next proj_above`, latin) built exactly as lamac_hruba builds it, then

  cut      the planted pieces of every word against the pieces the device cuts out of the word as read back
  truth    the score (kolo.WheelScorer, bits per piece) of the planted key with the planted turns, its parts
           (trigram letters, drops, cells), the signs outside the key (loose glyphs, pieces no item writes at
           the turn) given their best strings first, so the truth is priced as the anneal prices its keys
  descent  from the truth, the best single change of one cell (a letter, a drop) or a swap of two item signs
           (lamac.allowed with --descent-caps; 99 = no cap), step by step until none improves
  climb    (--climb s) a first-improvement greedy from the anneal's own start (random page offsets,
           lamac.starting_key + kolo.frequency_key), key moves then every offset of every page, until a sweep
           finds nothing; --valid-cap: the cap an invariant over all item signs (a valid start, a turn cannot
           break it), --valid-cap-all: over every cell of the key, --drop-foreign: a piece no item writes at the
           line's turn is dropped and has no key cell

Run from data/:
PYTHONPATH=../scripts python ../scripts/hruba_plant_truth.py --lang latin
PYTHONPATH=../scripts python ../scripts/hruba_plant_truth.py --lang latin --valid-cap --drop-foreign --climb 100
"""

from __future__ import annotations

import re
import sys
import time
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import lamac_hruba as hruba  # noqa: E402
import wheel_programs as wp  # noqa: E402
from language_model import Language  # noqa: E402

PLANT = "k3 prev whole + next next proj_above"
ITEM_SIGN = re.compile(r"i\d\d")


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    tagged = lamac.page_lines(args.hand, args.sample, rng)
    pages = [words[0][1:] for words in tagged]
    lines = [words[1:] for words in tagged]
    wheel = wp.Wheel(kolo.load_rings())
    prog = sito.parse_program(PLANT)
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    reading = hruba.Reading("open", False)

    written, true_pieces, plain_lines, turns, key = planted(wheel, prog, pages, lines, lang, random.Random(1011))
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), reading, "keep", "item")
    text = [[hruba.word_readings(w, reading) for w in words] for words in written]
    cut = [[device.cut(w) for w in words] for words in text]
    report_cut(device, cut, true_pieces)

    items = [[(li, ps) for ps in row] for li, row in enumerate(cut)]
    sc = kolo.WheelScorer(items, lang, drop_cost, device, {s: 0 for s in range(len(items))})
    sc.set_turns(turns, 0)
    true_key = {device.sign_of[item]: letter for letter, (item, *_) in key.items()}
    occurring = lamac.occurring(sc.by_out)
    full_key = {z: true_key.get(z, "" if z in occurring else "e") for z in sorted(set(device.signs) | set(sc.signs))}
    sc.set_key(full_key)
    report_truth(sc, lang, drop_cost, plain_lines, full_key)
    print(f"empty key: {empty_score(sc, full_key):.3f}")
    items_only = set(true_key)
    descend(sc, full_key, args.cap, occurring - items_only, "the signs outside the key (loose glyphs, pieces of no item) only", 200)
    truth_fair = sc.score()
    print(f"truth with the best strings for the signs outside the key: {truth_fair:.4f}")
    for cap in [] if args.climb else args.descent_caps:
        k = dict(full_key)
        sc.set_key(k)
        descend(sc, k, cap, occurring, f"every sign, cap {cap}", args.steps)
        print(f"cap {cap}: local optimum {sc.score():.4f} = truth {sc.score() - truth_fair:+.4f}; key letters still true {sum(k[z] == v for z, v in true_key.items())}/{len(true_key)}")
        print("   changed: " + " ".join(f"{z}:{v}->{k[z] or '∅'}" for z, v in sorted(true_key.items()) if k[z] != v))
        print("   decoded: " + " ".join(sc.decoded_rows([0, 1])))
    print("   plain:   " + " ".join(" ".join(row) for row in plain_lines[:2]))
    if args.climb:
        climb(sc, device, full_key, true_key, turns, kolo.page_groups(pages), args.cap, args.climb, truth_fair, args.valid_cap, args.drop_foreign, args.valid_cap_all)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="latin")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=6)
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--valid-cap", action="store_true", help="the cap an invariant over all item signs (a valid start, turns cannot break it); pieces of no item outside it")
    p.add_argument("--descent-caps", type=int, nargs="*", default=[1, 2], help="caps of the descent from the truth (99: none)")
    p.add_argument("--steps", type=int, default=200, help="steps of the descent from the truth")
    p.add_argument("--valid-cap-all", action="store_true", help="the cap an invariant over every cell of the key, pieces of no item included (a valid start, the surplus empty)")
    p.add_argument("--drop-foreign", action="store_true", help="a piece no item writes at the turn is dropped (no key cell); the quarter of drops over the item signs")
    p.add_argument("--climb", type=float, default=0.0, help="seconds of a greedy climb from the frequency key with the page offsets free (no annealing)")
    return p.parse_args()


def planted(wheel: wp.Wheel, prog: wp.Program, pages: list[str], lines: list[list[str]], lang: Language, rng: random.Random):
    """lamac_hruba.planted_lines with the same draws, keeping what it throws away: the pieces, plain words, turns."""
    plain = sito.plain_words(lang, sum(len(line) for line in lines), rng)
    key = sito.keys_for(wheel, prog, plain, 0, rng)[0]
    offsets: dict[str, int] = {}
    on_page: Counter[str] = Counter()
    written, pieces, plain_lines, turns, at = [], [], [], [], 0
    for page, line in zip(pages, lines):
        turn = (offsets.setdefault(page, rng.randrange(kolo.TURNS)) + on_page[page]) % kolo.TURNS
        on_page[page] += 1
        row_words, row_pieces, row_plain = [], [], []
        for word in plain[at : at + len(line)]:
            ps = [wheel.run(prog, key[letter][0], turn) or "" for letter in word if letter in key]
            if "".join(ps):
                row_words.append("".join(ps))
                row_pieces.append(ps)
                row_plain.append("".join(letter for letter in word if letter in key))
        at += len(line)
        written.append(row_words)
        pieces.append(row_pieces)
        plain_lines.append(row_plain)
        turns.append(turn)
    return written, pieces, plain_lines, turns, key


def report_cut(device: hruba.ProgramDevice, cut: list[list[list[str]]], true_pieces: list[list[list[str]]]) -> None:
    words = same = 0
    n_true = n_cut = 0
    examples = []
    for row_cut, row_true in zip(cut, true_pieces):
        for c, t in zip(row_cut, row_true):
            labels = [device.label(p) for p in t if p]
            words += 1
            n_true += len(labels)
            n_cut += len(c)
            if c == labels:
                same += 1
            elif len(examples) < 8:
                examples.append((labels, c))
    print(f"cut: {same}/{words} words cut into exactly the planted pieces; pieces planted {n_true}, cut {n_cut}")
    for labels, c in examples:
        print(f"   planted {' '.join(labels)}")
        print(f"   cut     {' '.join(c)}")


def report_truth(sc: kolo.WheelScorer, lang: Language, drop_cost: float, plain_lines: list[list[str]], key: dict) -> None:
    letters = sum(sc.term(i, k) for i in range(sc.n) for k in range(len(sc.out[i])))
    n_letters = sum(len(o) for o in sc.out)
    drops = sum(1 for o in sc.out if not o)
    cells = sum(sc.cell_cost(v) for v in key.values())
    plain = "".join(w for row in plain_lines for w in row)
    decoded = "".join(sc.out)
    print(f"truth: {sc.score():.3f} bits per piece over {sc.n} pieces = letters {letters / sc.n:.3f} ({n_letters} letters, {letters / max(1, n_letters):.3f} per letter) + drops {drop_cost * drops / sc.n:.3f} ({drops} dropped, {drop_cost:.2f} bits each) + cells {cells / sc.n:.3f}")
    print(f"   decoded equals the plain letters: {decoded == plain} ({len(decoded)} vs {len(plain)}); signs dropped in the true key: {sorted(z for z, v in key.items() if not v and any(x == z for out in sc.wheel_out for x in out))[:20]}")
    print(f"   the plain text alone: {lang.bits(plain):.3f} bits per letter (lang.bits)")


def empty_score(sc: kolo.WheelScorer, key: dict) -> float:
    saved = dict(key)
    sc.set_key({z: "" for z in key})
    bits = sc.score()
    sc.set_key(saved)
    return bits


def descend(sc: kolo.WheelScorer, key: dict, cap: int, free: set, title: str, steps: int) -> None:
    """A greedy walk from `key`, every step the best legal change of one cell of `free` or a swap of two; until none improves."""
    occurring = lamac.occurring(sc.by_out)
    print(f"descent, {title}:")
    for step in range(steps):
        moves = []
        for z in sorted(free):
            for new in [""] + sc.letters:
                if new == key[z] or not lamac.allowed(new, z, key, occurring, cap):
                    continue
                moves.append(({z: new}, f"{z}: {key[z] or '∅'} -> {new or '∅'}"))
            for other in sorted(free):
                if other > z and key[z] != key[other] and ITEM_SIGN.fullmatch(z) and ITEM_SIGN.fullmatch(other):
                    moves.append(({z: key[other], other: key[z]}, f"swap {z}({key[z] or '∅'}) {other}({key[other] or '∅'})"))
        scored = []
        for changes, label in moves:
            d = trial(sc, key, changes)
            if d < 0:
                scored.append((d, label, changes))
        scored.sort(key=lambda x: x[0])
        if step < 3 or not scored:
            print(f"   step {step}: score {sc.score():.4f}, {len(scored)} improving of {len(moves)} moves; best: " + "; ".join(f"{label} {d * sc.n:+.1f} bits" for d, label, _ in scored[:6]), flush=True)
        if not scored:
            return
        _, _, changes = scored[0]
        apply(sc, key, changes)


def climb(sc: kolo.WheelScorer, device: hruba.ProgramDevice, truth: dict, true_key: dict, true_turns: list[int], pages: list[list[int]], cap: int, seconds: float, truth_bits: float, valid_cap: bool, drop_foreign: bool = False, valid_cap_all: bool = False) -> None:
    """
    First-improvement greedy from the anneal's own start (random offsets, the frequency key): a sweep of key moves
    in random order (a letter, a drop, a swap of two item signs), then every other offset of every page; until a
    sweep finds nothing or the time is up. Where it ends against the truth, and what its key does.
    """
    rng = random.Random(3)
    turns = list(true_turns)
    for group in pages:
        offset = rng.randrange(kolo.TURNS)
        for k, s in enumerate(group):
            turns[s] = kolo.line_turn(offset, k)
    sc.set_turns(turns, 0)
    key = lamac.starting_key(sorted(truth), sc.letters, rng, cap)
    key = kolo.frequency_key(key, sc.by_out, sc.letters)
    if valid_cap:
        key = valid_start(key, device.signs, sc, cap)
    if valid_cap_all:
        key = valid_start(key, sorted(key), sc, cap)
    if drop_foreign:
        key = {z: ("" if z not in device.signs else v) for z, v in key.items()}
        truth_key = {z: ("" if z not in device.signs else v) for z, v in truth.items()}
        sc.set_turns(true_turns, 0)
        sc.set_key(truth_key)
        truth_bits = sc.score()
        print(f"truth with foreign pieces dropped: {truth_bits:.4f}")
        sc.set_turns(turns, 0)
    sc.set_key(key)
    started = time.time()
    print(f"climb from the frequency key, cap {cap}: start {sc.score():.4f}", flush=True)
    while time.time() - started < seconds:
        occurring = lamac.occurring(sc.by_out)
        if drop_foreign:
            occurring = {z for z in occurring if z in device.signs}
        signs = sorted(occurring)
        moves = [{z: new} for z in signs for new in [""] + sc.letters if new != key[z]]
        moves += [(z, o) for z in signs for o in signs if z < o and ITEM_SIGN.fullmatch(z) and ITEM_SIGN.fullmatch(o)]
        rng.shuffle(moves)
        improved = 0
        for changes in moves:
            if isinstance(changes, tuple):
                z, o = changes
                if key[z] == key[o]:
                    continue
                changes = {z: key[o], o: key[z]}
            else:
                (z, new), = changes.items()
                cap_over = sorted(key) if valid_cap_all else device.signs
                if not (allowed_items(new, z, key, occurring, cap_over, cap) if valid_cap or valid_cap_all else lamac.allowed(new, z, key, occurring, cap)):
                    continue
            if trial(sc, key, changes) < 0:
                apply_fast(sc, key, changes)
                improved += 1
        for group in pages:
            now = turns[group[0]]
            best = (sc.score(), None)
            for offset in range(kolo.TURNS):
                if offset == now:
                    continue
                trial_turns = list(turns)
                for k, s in enumerate(group):
                    trial_turns[s] = kolo.line_turn(offset, k)
                sc.set_turns(trial_turns, 0)
                sc.set_key(key)
                best = min(best, (sc.score(), offset), key=lambda x: x[0])
            if best[1] is not None:
                for k, s in enumerate(group):
                    turns[s] = kolo.line_turn(best[1], k)
                improved += 1
            sc.set_turns(turns, 0)
            sc.set_key(key)
        print(f"   sweep: {sc.score():.4f} ({improved} changes, {time.time() - started:.0f} s)", flush=True)
        if not improved:
            break
    right = sum(1 for g in pages if (turns[g[0]] - true_turns[g[0]]) % kolo.TURNS == 0)
    used = Counter(z for out in sc.wheel_out for z in out if ITEM_SIGN.fullmatch(z))
    print(f"climb end: {sc.score():.4f} = truth {sc.score() - truth_bits:+.4f}; page offsets right {right}/{len(pages)}; key letters right {sum(key.get(z) == v for z, v in true_key.items())}/{len(true_key)}; item signs in use {len(used)} (truth {len(true_key)})")
    print(f"   offsets found - true per page: {[(turns[g[0]] - true_turns[g[0]]) % kolo.TURNS for g in pages]}")
    drops = [z for z in lamac.occurring(sc.by_out) if not key[z]]
    print(f"   dropped signs {len(drops)} of {len(lamac.occurring(sc.by_out))}, occurrences dropped {sum(1 for o in sc.out if not o)}; letters on two signs: {sorted(c for c, n in Counter(v for z, v in key.items() if z in lamac.occurring(sc.by_out) and len(v) == 1).items() if n > 1)}")
    letters = sum(sc.term(i, k) for i in range(sc.n) for k in range(len(sc.out[i])))
    n_letters = sum(len(o) for o in sc.out)
    print(f"   letters {n_letters} ({letters / max(1, n_letters):.3f} bits each)")
    print("   decoded: " + " ".join(sc.decoded_rows([0, 1])))
    by_letter = Counter(v for z, v in key.items() if z in lamac.occurring(sc.by_out))
    print("   item signs by use (true -> found): " + " ".join(f"{z}x{n}:{true_key.get(z, '-')}->{key[z] or '∅'}" for z, n in used.most_common()))
    print("   signs per found letter: " + " ".join(f"{c or '∅'}{n}" for c, n in by_letter.most_common()))


def valid_start(key: dict, item_signs: list[str], sc: kolo.WheelScorer, cap: int) -> dict:
    """The item signs re-lettered by their use, the commonest the commonest letter, each letter at most `cap` times; past that empty."""
    ranked = sorted(item_signs, key=lambda z: (-len(sc.by_out.get(z, ())), z))
    pool = [c for _ in range(cap) for c in sc.letters]
    return key | {z: (pool[i] if i < len(pool) else "") for i, z in enumerate(ranked)}


def allowed_items(new: str, sign: str, key: dict, occurring: set, item_signs: list[str], cap: int) -> bool:
    """lamac.allowed with the cap counted over every item sign (occurring or not), and none on pieces of no item."""
    if not new:
        return lamac.allowed(new, sign, key, occurring, cap)
    if sign not in item_signs:
        return True
    same = sum(1 for y in item_signs if y != sign and key[y] == new)
    return same == 0 if len(new) > 1 else same < cap


def apply_fast(sc: kolo.WheelScorer, key: dict, changes: dict) -> None:
    old = {y: key[y] for y in changes}
    key.update(changes)
    positions = sorted(set().union(*(sc.by_out[y] for y in changes)))
    cell_delta = sum(sc.cell_cost(v) - sc.cell_cost(old[y]) for y, v in changes.items())
    _, _, bits = sc.try_positions(positions, [sc.render(key, i) for i in positions], cell_delta)
    sc.total_bits = bits


def trial(sc: kolo.WheelScorer, key: dict, changes: dict) -> float:
    old = {y: key[y] for y in changes}
    key.update(changes)
    positions = sorted(set().union(*(sc.by_out[y] for y in changes)))
    cell_delta = sum(sc.cell_cost(v) - sc.cell_cost(old[y]) for y, v in changes.items())
    d, undo, _ = sc.try_positions(positions, [sc.render(key, i) for i in positions], cell_delta)
    sc.undo_positions(undo)
    key.update(old)
    return d


def apply(sc: kolo.WheelScorer, key: dict, changes: dict) -> None:
    key.update(changes)
    sc.set_key(key)


if __name__ == "__main__":
    main()
