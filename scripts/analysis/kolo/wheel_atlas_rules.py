"""
Shared rules over the atlas of the wheel (kolo_navod_tahy_navrh.md, 26 Oct 2026): does one way of taking pieces
from the wheel of f57v repeat across the words of f66r and of the book, more than it would on a wheel with the same
pieces laid out at random?

Question  The atlas (wheel_atlas.py) says where on the wheel the pieces of every word can be taken. Every sign
          stands on the wheel five times and more, so that a word CAN be composed says nothing (I188); the
          information is in a rule shared by many words: the pieces of a word lie to each other in the same way
          (neighbours on a ring, the same ray, a fixed number of places of the row apart, a frame from a pair of
          marks around a core). This script counts, for every such rule, the words whose pieces can be taken that
          way, and asks whether the real wheel gives more of them than a shuffled one.
Rules     Over the kept decompositions of a word (fewest pieces and one more, forward; one pass with single letters
          allowed and one with pieces of two units and more only, where every piece has few places and the rules bite):
          a rule holds for a word when SOME decomposition with two pieces or more has SOME choice of places such
          that EVERY pair of consecutive pieces satisfies the relation (not only the places the atlas printed).
          Relations: same item; neighbouring items on one ring (one apart either way); the same ray (one ring in or
          out); the same place of the row in another quarter; the row delta +k for a fixed k (the places of the row
          nearest the two pieces are k apart, k the same for every pair of the word, k in -8..8 but 0); all pieces
          from one ring; all pieces whole items or marks (no part of an item). Frame rule (RemoteFox 11 Oct, I68),
          read off the word itself: the word starts with the first mark of a pair of consecutive marks of ring 1 or
          3 and ends with both marks in either order, with anything between.
Produced  A second pass with the "produced" signs removed from the words before decomposing: every `e` and a
          word-initial `q` (RemoteFox 6 Oct: the signs not on the wheel are made by the procedure, not looked up;
          the count of e as a parameter, T5; q by rule, T10). How many pieces the residue needs and the same rules.
Measure   Words covered by each rule: distinct words (types) and their occurrences (tokens), for f66r (RemoteFox's
          reading) and the 200 commonest words of the book; greedy cover: how many rules for 50 / 80 / 95 % of the
          tokens with two pieces or more.
Null      The same wheel with the texts of its items dealt anew among the items' places, within each ring (rings
          1, 3, 4 and the centre's inscriptions among themselves; a mark stays a mark where its text goes): the
          same pieces, the same composability (single-piece words come out identical by construction), the
          geometry broken. Null (b) also deals the seventeen signs of the row anew, the same order in all four
          copies. DRAWS draws each; verdict per rule: the real wheel against the mean and spread of the draws (z)
          and against the best draw.
Check     The words of the wheel's own rings (ring 3's words taken as a text) must come out whole items on the real
          wheel and must satisfy "same item" trivially; the frame rule must find `okeeod` after `o d` and `lkeeol`
          after `l o` on the real wheel.
Prediction (written before the run) Pieces from items carry nothing over the shuffled wheel (I182, I188): the
          coverage of the relation rules on the real wheel lies inside the draws. If anything stands out it is on
          the frame rule or a fixed row delta, and on f66r rather than the book.
Changes   30 Oct 2026 (battery, phase 3a): run(sources) for the battery takes the 200 commonest words of the book
          from the battery's setting (the transcription; the atlas reads in the canon's fixed readings, the alphabet
          profile does not reach it), f66r (his reading through page_readings, outside box.sources) stays with
          main(); the z of a rule is computed by one function for the printout and the battery. The draws as they
          were: a fresh stream of SEED for every pass.
Not here  Turns (what stands under what after turning the inner disk, T6, "one turn per line"): the atlas has no
          turn, so neither has this; the hands of the figures and the beaks' directions are not in the data.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_atlas_rules.py > wheel_atlas_rules_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import itertools
from box import result
from box.wheel import atlas
from box.control import streams
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from box import sources as box_sources
from analysis.kolo import wheel_atlas as wa

COST = "light"
ALPHABET_AWARE = False
DRAWS = 20
SEED = 26102026
ROW_DELTAS = tuple(k for k in range(-8, 9) if k)
COVER_MARKS = (0.5, 0.8, 0.95)
TOP_SHOWN = 8


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--sources", default="f66r,top200", help="comma separated: f66r, top200")
    args = parser.parse_args()

    wheel = atlas.load_wheel()
    sources = {name: loader() for name, loader in (("f66r", wa.f66r_words), ("top200", lambda: wa.top_words(wa.book_text(box_sources.using())))) if name in args.sources.split(",")}
    print("wheel_atlas_rules: shared rules over the atlas of the wheel, real wheel against DRAWS shuffled wheels")
    print("prediction (written before the run): pieces from items carry nothing over the shuffled wheel (I182, I188), the coverage of the relation rules on the real wheel lies inside the draws; if anything stands out it is the frame rule or a fixed row delta, and on f66r rather than the book")
    check(wheel)
    for name, words in sources.items():
        measure_source(wheel, name, words, args.draws)


PASSES = {"read letters": (False, True), "read pieces": (False, False), "produced letters": (True, True), "produced pieces": (True, False)}


def run(setting: box_sources.Sources) -> result.Result:
    """The battery: the 200 commonest words of the book; per pass the best z of a rule in each null and the rules over 3 in both."""
    wheel = atlas.load_wheel()
    text = wa.book_text(setting)
    words = wa.top_words(text)
    check(wheel)
    passes = measure_source(wheel, "top200", words, DRAWS)
    numbers = []
    said = []
    for label, (real, nulls) in passes.items():
        zs = {rule: {name: rule_z(real, nulls[name], rule)[2] for name in nulls} for rule in tested_rules(real, nulls)}
        best = {name: max((z[name] for z in zs.values() if z[name] == z[name]), default=float("nan")) for name in nulls}
        both = sum(1 for z in zs.values() if z["a"] >= 3 and z["b"] >= 3)
        frame = real.tokens(FRAME) if FRAME in real.covered else 0
        words_cz = PASS_WORDS[label]
        numbers += [
            result.Number(f"best z a {label}", best["a"], "", f"nejvyšší z pravidla proti položkám rozdaným v prstenci, {words_cz}"),
            result.Number(f"best z b {label}", best["b"], "", f"nejvyšší z pravidla proti položkám a řadě rozdaným, {words_cz}"),
            result.Number(f"rules over 3 {label}", both, "", f"pravidel nad z 3 v obou nulách, {words_cz}"),
            result.Number(f"frame tokens {label}", frame, "", f"výskytů s rámem z dvojice značek, {words_cz}"),
        ]
        said.append(f"{words_cz} nejvýš z {result.czech(best['a'])} / {result.czech(best['b'])}, v obou nad 3: {both}")
    tests = sum(len(tested_rules(real, nulls)) * 2 for real, nulls in passes.values())
    return result.Result(
        name="wheel_atlas_rules",
        title="Sdílené pravidlo skládání slov z kusů kola",
        question="Opakuje se mezi slovy knihy jeden způsob, jak brát kusy z kola f57v (sousední položky, paprsek, posun po řadě, rám z dvojice značek), víc než na kole s položkami rozdanými náhodně?",
        sentence=f"200 nejčastějších slov knihy, {tests} testů pravidel (nula a: položky rozdané v prstenci, b: navíc řada v náhodném pořadí, {DRAWS} losů): " + "; ".join(said) + ".",
        numbers=tuple(numbers),
        null=f"položky kola rozdané znovu v prstenci, a navíc řada v náhodném pořadí ({DRAWS} losů každá)",
        check=result.Check(True, "vlastní slova prstence 3 vyjdou jako celé položky a rám najde `okeeod` po `o d` a `lkeeol` po `l o` (jinak by skript spadl), prošla.", bounds=(result.bound('own words whole', 1.0, '>= 1', label='vlastní slova prstence 3 celými položkami (bez losu)', sigma=0.0),)),
        verdict=result.NO if all(n.value == 0 for n in numbers if n.name.startswith("rules over 3")) else result.UNDECIDED,
        facts=("I197",),
        reads="200 nejčastějších zapsaných slov knihy (všechny druhy lokusů), čtení skládá box.wheel.atlas v pevných čteních kanonu (profil abecedy se neuplatní)",
        banner=box_sources.banner(text),
    )


PASS_WORDS = {"read letters": "slova jak čtená, s jednotlivými písmeny", "read pieces": "slova jak čtená, jen kusy ≥ 2 jednotek", "produced letters": "bez vyrobených znaků (`e`, počáteční `q`), s písmeny", "produced pieces": "bez vyrobených znaků, jen kusy ≥ 2 jednotek"}
FRAME = "frame from a pair of marks"


def measure_source(wheel: atlas.Wheel, name: str, words: list[atlas.Word], draws: int) -> dict[str, tuple[Measured, dict[str, list[Measured]]]]:
    """Every pass over one word list: the real wheel and the draws of both nulls (a fresh stream of SEED per pass), printed."""
    print(f"\n{'=' * 110}\n{name}: {len(words)} distinct words, {sum(w.count for w in words)} occurrences")
    out = {}
    for label, (produced, letters) in PASSES.items():
        rng = random.Random(streams.salted_seed(SEED))
        started = time.time()
        real = measure(wheel, words, produced, letters)
        print(f"\n-- {'produced signs removed (every e, initial q)' if produced else 'words as read'}; {'single letters allowed' if letters else 'pieces of two units and more only (no single letters)'}; real wheel measured in {time.time() - started:.0f} s", flush=True)
        nulls = {"a": [], "b": []}
        for k in range(draws):
            nulls["a"].append(measure(shuffled(wheel, rng, row=False), words, produced, letters))
            nulls["b"].append(measure(shuffled(wheel, rng, row=True), words, produced, letters))
            print(f"   draw {k + 1}/{draws} done ({time.time() - started:.0f} s)", file=sys.stderr, flush=True)
        report(real, nulls, words)
        out[label] = (real, nulls)
    return out


def tested_rules(real: Measured, nulls: dict[str, list[Measured]]) -> list[str]:
    """Every rule the real wheel or a draw covers, the real wheel's commonest first (ties by name)."""
    found = set(real.covered) | {r for draws in nulls.values() for d in draws for r in d.covered}
    return sorted(found, key=lambda r: (-real.tokens(r) if r in real.covered else 0, r))


def rule_z(real: Measured, draws: list[Measured], rule: str) -> tuple[float, float, float, int]:
    """The tokens a rule covers on the draws: mean, sd (of the draws themselves), the real wheel's z and the best draw."""
    values = [d.tokens(rule) if rule in d.covered else 0 for d in draws]
    mean = sum(values) / len(values)
    sd = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5
    value = real.tokens(rule) if rule in real.covered else 0
    return mean, sd, (value - mean) / sd if sd else float("nan"), max(values)


@dataclass
class Measured:
    """One wheel's result on one word list: per rule the covered words (type -> tokens), pieces per word, greedy cover."""

    covered: dict[str, dict[str, int]]
    pieces: dict[str, int]
    missing: int
    single: int
    examples: dict[str, list[str]]

    def tokens(self, rule: str) -> int:
        return sum(self.covered[rule].values())

    def types(self, rule: str) -> int:
        return len(self.covered[rule])


def measure(wheel: atlas.Wheel, words: list[atlas.Word], produced: bool, letters: bool = True) -> Measured:
    index = atlas.PieceIndex(wheel)
    relations = Relations(wheel)
    pairs = mark_pairs(wheel)
    covered: dict[str, dict[str, int]] = defaultdict(dict)
    examples: dict[str, list[str]] = defaultdict(list)
    pieces: dict[str, int] = {}
    missing = single = 0
    for word in words:
        readings = atlas.word_readings(word.variants, rs_hook=False)
        if produced:
            readings = strip_produced(readings)
        run = wa.decompose(readings, index, backward=False, letters=letters)
        if run.best is None or run.best[0] > 0 or not run.kept:
            missing += 1
            continue
        pieces[word.eva] = run.best[1]
        if run.best[1] == 1:
            single += 1
        for rule, witness in rules_of(run.kept, index, relations):
            covered[rule][word.eva] = word.count
            if len(examples[rule]) < TOP_SHOWN:
                examples[rule].append(f"{word.eva}: {witness}")
        for rule, witness in frame_rules(readings, pairs):
            covered[rule][word.eva] = word.count
            if len(examples[rule]) < TOP_SHOWN:
                examples[rule].append(f"{word.eva}: {witness}")
    return Measured(dict(covered), pieces, missing, single, dict(examples))


RULES = ("same item", "neighbouring items", "same ray", "same row place, other quarter", *(f"row delta {k:+d}" for k in ROW_DELTAS))
ALL_RULES = (1 << len(RULES)) - 1
PATHS_USED = 10


class Relations:
    """The relation rules two items satisfy, as a bitmask over RULES, computed once per pair of items of one wheel."""

    def __init__(self, wheel: atlas.Wheel) -> None:
        self.wheel = wheel
        self.row_of = {item.id: wheel.row_index(item.mid) for item in wheel.items}
        self.cache: dict[tuple[str, str], int] = {}

    def mask(self, a: atlas.Item, b: atlas.Item) -> int:
        key = (a.id, b.id)
        found = self.cache.get(key)
        if found is None:
            found = self.compute(a, b)
            self.cache[key] = found
        return found

    def compute(self, x: atlas.Item, y: atlas.Item) -> int:
        bits = 0
        if x is y:
            bits |= 1 << 0
        if x.ring == y.ring and x.ring in atlas.RINGS:
            n = self.wheel.ring_size(x.ring)
            delta = (y.number - x.number) % n
            if min(delta, n - delta) == 1:
                bits |= 1 << 1
        if x.ring != y.ring and atlas.overlapping(x, y):
            bits |= 1 << 2
        rx, ry = self.row_of[x.id], self.row_of[y.id]
        full = 4 * atlas.ROW_LENGTH
        delta_row = (ry - rx) % full
        if delta_row > full // 2:
            delta_row -= full
        if delta_row != 0 and (rx - ry) % atlas.ROW_LENGTH == 0:
            bits |= 1 << 3
        if delta_row in ROW_DELTAS:
            bits |= 1 << (4 + ROW_DELTAS.index(delta_row))
        return bits


def rules_of(kept: list[atlas.Path_], index: atlas.PieceIndex, relations: Relations) -> list[tuple[str, str]]:
    """
    Every rule some kept decomposition of two pieces or more satisfies, with one witness assignment of places.
    Relation rules: a layered reachability over the items that give each piece, every item carrying the mask of
    rules a chain of places up to it can still satisfy.
    """
    found: dict[str, str] = {}
    for path in kept[:PATHS_USED]:
        if len(path.pieces) < 2:
            continue
        places = [index.places(piece, False) for piece in path.pieces]
        if any(not p for p in places):
            continue
        if all(len({p.item.ring for p in options}) == 1 for options in places) and len({options[0].item.ring for options in places}) == 1:
            found.setdefault(f"all pieces from ring {places[0][0].item.ring}", witness_text(path, [o[0] for o in places]))
        if all(all(p.kind == "whole" for p in options) for options in places):
            found.setdefault("all pieces whole items or marks", witness_text(path, [o[0] for o in places]))
        reached = reach(places, relations)
        if reached is None:
            continue
        final, history, layers = reached
        for k, rule in enumerate(RULES):
            if final & (1 << k) and rule not in found:
                found[rule] = witness_text(path, backtrack(history, layers, k, relations))
    return list(found.items())


def reach(places: list[list[atlas.Place]], relations: Relations) -> tuple[int, list[dict[str, int]], list[dict[str, atlas.Place]]] | None:
    """
    Layered reachability over the items that give each piece: every item of a layer carries the mask of rules a
    chain of places up to it can still satisfy. Returns the mask reachable at the last layer, the history and the
    layers, or None when no chain reaches the end.
    """
    layers = [{p.item.id: p for p in options} for options in places]
    history: list[dict[str, int]] = [{key: ALL_RULES for key in layers[0]}]
    for layer, previous in zip(layers[1:], layers):
        current: dict[str, int] = {}
        for a, mask in history[-1].items():
            item_a = previous[a].item
            for b, place_b in layer.items():
                bits = mask & relations.mask(item_a, place_b.item)
                if bits:
                    current[b] = current.get(b, 0) | bits
        history.append(current)
        if not current:
            return None
    final = 0
    for bits in history[-1].values():
        final |= bits
    return final, history, layers


def delta_mask(kept: list[atlas.Path_], index: atlas.PieceIndex, relations: Relations) -> frozenset[int]:
    """The row deltas k some kept decomposition of two pieces or more can satisfy for every consecutive pair."""
    out = 0
    for path in kept[:PATHS_USED]:
        if len(path.pieces) < 2:
            continue
        places = [index.places(piece, False) for piece in path.pieces]
        if any(not p for p in places):
            continue
        reached = reach(places, relations)
        if reached is not None:
            out |= reached[0]
    return frozenset(k for i, k in enumerate(ROW_DELTAS) if out & (1 << (4 + i)))


def backtrack(history: list[dict[str, int]], layers: list[dict[str, atlas.Place]], bit: int, relations: Relations) -> list[atlas.Place]:
    """One chain of places, found from the last layer back, whose every pair satisfies the rule of the bit."""
    flag = 1 << bit
    chosen = [layers[-1][next(key for key, bits in history[-1].items() if bits & flag)]]
    for reach, layer in zip(reversed(history[:-1]), reversed(layers[:-1])):
        chosen.append(layer[next(key for key, bits in reach.items() if bits & flag and relations.mask(layer[key].item, chosen[-1].item) & flag)])
    return chosen[::-1]


def witness_text(path: atlas.Path_, assignment: list[atlas.Place]) -> str:
    return " + ".join(f"{atlas.render(piece)} ← {atlas.plain(place.short())}" for piece, place in zip(path.pieces, assignment))


def mark_pairs(wheel: atlas.Wheel) -> list[tuple[atlas.Units, atlas.Units, str]]:
    """Consecutive marks on rings 1 and 3 as pairs of single units (first, second, where)."""
    out = []
    for ring in ("1", "3"):
        items = wheel.by_ring[ring]
        for a, b in itertools.pairwise(items):
            if a.mark and b.mark and len(a.readings[0][0]) == 1 and len(b.readings[0][0]) == 1:
                out.append((a.readings[0][0], b.readings[0][0], f"P{ring} #{a.number}-{b.number} `{a.text} {b.text}`"))
    return out


def frame_rules(readings: list[atlas.Reading], pairs: list[tuple[atlas.Units, atlas.Units, str]]) -> list[tuple[str, str]]:
    """The frame rule: the word starts with the first mark of a pair and ends with both marks, either order, anything between."""
    for reading in readings:
        units = reading.units
        for first, second, where in pairs:
            if len(units) < 3 or units[:1] != first:
                continue
            if units[-2:] in (first + second, second + first):
                core = atlas.render(units[1:-2]) or "∅"
                return [("frame from a pair of marks", f"{where}: {atlas.render(first)} + {core} + {atlas.render(units[-2:])}")]
    return []


def strip_produced(readings: list[atlas.Reading]) -> list[atlas.Reading]:
    """The readings without every `e` and without a word-initial `q`; readings that collapse to nothing are dropped."""
    out: dict[atlas.Units, atlas.Reading] = {}
    for reading in readings:
        units = tuple(u for u in reading.units if u != "e")
        if units[:1] == ("q",):
            units = units[1:]
        if units:
            out.setdefault(units, atlas.Reading(reading.variant, units, reading.notes))
    return list(out.values())


def shuffled(wheel: atlas.Wheel, rng: random.Random, row: bool) -> atlas.Wheel:
    """
    The wheel with the texts of its items dealt anew among the items' places within each ring (1, 3, 4, centre),
    the mark flag travelling with the text; with row=True the seventeen signs of the row dealt anew too, the same
    order in all four copies.
    """
    items = []
    for ring in atlas.RING_ORDER:
        originals = wheel.by_ring[ring]
        if ring == "2":
            order = list(range(atlas.ROW_LENGTH))
            if row:
                rng.shuffle(order)
            texts = [(originals[q * atlas.ROW_LENGTH + order[k]].text, True, originals[q * atlas.ROW_LENGTH + order[k]].doubted) for q in range(4) for k in range(atlas.ROW_LENGTH)]
        elif ring == "vně":
            texts = [(i.text, i.mark, i.doubted) for i in originals]
        else:
            texts = [(i.text, i.mark, i.doubted) for i in originals]
            rng.shuffle(texts)
        for original, (text, mark, doubt) in zip(originals, texts):
            items.append(atlas.Item(original.ring, original.number, text, original.start, original.end, mark, doubt))
    return atlas.Wheel(items)


def report(real: Measured, nulls: dict[str, list[Measured]], words: list[atlas.Word]) -> None:
    multi_tokens = sum(w.count for w in words if real.pieces.get(w.eva, 0) >= 2)
    print(f"   words composed {len(real.pieces)} of {len(words)} (missing a sign: {real.missing}); one piece {real.single}; two pieces or more {len(real.pieces) - real.single} words, {multi_tokens} occurrences; mean pieces {sum(real.pieces.values()) / max(1, len(real.pieces)):.2f}")
    for name, draws in nulls.items():
        if draws:
            means = [sum(d.pieces.values()) / max(1, len(d.pieces)) for d in draws]
            print(f"   null {name}: mean pieces {sum(means) / len(means):.2f} ({min(means):.2f} to {max(means):.2f}), single-piece words {min(d.single for d in draws)} to {max(d.single for d in draws)}")
    rules = tested_rules(real, nulls)
    print(f"\n   {'rule':38} {'real types':>10} {'tokens':>7} | {'null a tokens':>22} {'z':>6} {'best':>5} | {'null b tokens':>22} {'z':>6} {'best':>5}")
    for rule in rules:
        line = f"   {rule:38} {real.types(rule) if rule in real.covered else 0:10d} {real.tokens(rule) if rule in real.covered else 0:7d}"
        for name in ("a", "b"):
            if not nulls[name]:
                line += " | " + " " * 37
                continue
            mean, sd, z, best = rule_z(real, nulls[name], rule)
            line += f" | {mean:9.1f} +- {sd:7.1f} {z:6.1f} {best:5d}"
        print(line)
    print("\n   greedy cover of the occurrences with two pieces or more (rules needed for 50 / 80 / 95 %):")
    print(f"   real wheel: {greedy(real, multi_tokens)}")
    for name, draws in nulls.items():
        if draws:
            covers = [greedy(d, sum(w.count for w in words if d.pieces.get(w.eva, 0) >= 2)) for d in draws]
            print(f"   null {name}: " + "; ".join(f"{int(m * 100)} %: {min(c[i] for c in covers)} to {max(c[i] for c in covers)} rules" for i, m in enumerate(COVER_MARKS)))
    print("\n   examples on the real wheel (word: pieces ← places), per rule:")
    for rule in rules:
        if rule in real.examples:
            print(f"   {rule}:")
            for text in real.examples[rule]:
                print(f"      {text}")


def greedy(measured: Measured, total: int) -> tuple[int, ...]:
    """Rules needed to cover 50 / 80 / 95 % of the occurrences of the words with two pieces or more; -1 when unreachable."""
    remaining = {rule: dict(found) for rule, found in measured.covered.items()}
    covered_tokens = 0
    used = 0
    reached: list[int] = []
    while remaining and len(reached) < len(COVER_MARKS):
        rule = max(remaining, key=lambda r: sum(remaining[r].values()))
        gained = remaining.pop(rule)
        if not gained:
            break
        covered_tokens += sum(gained.values())
        used += 1
        for other in remaining.values():
            for word in gained:
                other.pop(word, None)
        while len(reached) < len(COVER_MARKS) and covered_tokens >= COVER_MARKS[len(reached)] * total:
            reached.append(used)
    return tuple(reached + [-1] * (len(COVER_MARKS) - len(reached)))


def check(wheel: atlas.Wheel) -> None:
    """The wheel's own words come out whole; the frame rule finds okeeod and lkeeol."""
    index = atlas.PieceIndex(wheel)
    own = [i for i in wheel.by_ring["3"] if not i.mark]
    whole = 0
    for item in own:
        run = wa.decompose([atlas.Reading(item.text, units, ()) for units, _ in item.readings], index, backward=False, letters=True)
        whole += run.best == (0, 1)
    pairs = mark_pairs(wheel)
    frames = [w for word in ("okeeod", "lkeeol") for _, w in frame_rules(atlas.word_readings((word,), False), pairs)]
    print(f"check: ring 3 words whole items {whole} of {len(own)}; frame rule on okeeod / lkeeol: {len(frames)} of 2 ({'; '.join(frames)})")
    if whole != len(own) or len(frames) != 2:
        raise ValueError("check failed")


if __name__ == "__main__":
    main()
