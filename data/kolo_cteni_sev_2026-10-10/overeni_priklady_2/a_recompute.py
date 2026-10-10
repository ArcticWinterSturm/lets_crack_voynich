"""
The proposal's table and steps applied mechanically: the part it was built on (header of ring 3 against
f66r.50) and the unseen parts it names (f86v5.7 beyond the third word, f86v6.36, f86v6.40).

1 TABLE    the three writings as start.rest (paragraph letter off), to set beside the proposal's table.
2 EQUAL    for every pair of writings and every spelling level L0 to L3: at which places the rests are equal.
3 STEP 5   'from word 4 on look for the next item of the ring'. The proposal gives no rule for a match, so three
           rules are tried, from the one the table states to the ones its sentences need:
             R1  the rest is equal at the level (what steps 1 to 4 do)
             R2  the ring rest is the tail of the word's rest (shes in pches), or equal
             R3  likeness of the rests at least 0.5 (kshdy against shddy is 0.5)
           A mark is matched by a word that ends in the sign of the last mark (premise, point 2).
           For each rule: the ring items 4, 5, 6 ... found in order in the words 4 to 9 of the line.
4 PLACES   likeness of the rests place by place, leaf against f86v5.7.
5 F86V6    f86v6.36 (dairal daiin ...) and f86v6.40 (daiin ar qotal ...) word by word against the head of
           ring 3, the tail of ring 3 and the head of ring 1.
6 SEAM     the seam rule on the header (3 of 3 claimed) and on every stretch of words of the three rings; the
           four words of the header in all 24 orders; four words drawn from the ring words (2000 draws).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > a_recompute_run.txt
"""

from __future__ import annotations

import base
import random
import itertools

SEED = 20261010
HEAD3 = ["daiin", "otey", "ofchey", "shes"]
AFTER = [("shes", False), ("d", True), ("okeeod", False), ("o", True), ("lkeeol", False), ("dkedar", False)]


def main() -> None:
    lines, _ = base.read()
    writings = {"wheel ring 3": HEAD3 + ["okeeod"], "f66r.50": lines["f66r.50"], "f86v5.7": lines["f86v5.7"]}

    print("1 TABLE (paragraph letter off, start.rest as written)")
    for name, words in writings.items():
        print(f"   {name:13} " + " | ".join(f"{start}.{rest}" for start, rest in (base.cut(word) for word in base.letter_off(words))))

    print("\n2 EQUAL rests, place by place")
    for level in base.LEVELS:
        cut = {name: base.rests(words, level) for name, words in writings.items()}
        print(f"   {level}: " + "   ".join(f"{name}: {' '.join(rests)}" for name, rests in cut.items()))
        for one, other in itertools.combinations(writings, 2):
            same = [place + 1 for place, (a, b) in enumerate(zip(cut[one], cut[other])) if a == b and not (one.startswith("wheel") and place > 3)]
            span = min(len(cut[one]), len(cut[other])) if not one.startswith("wheel") else 4
            print(f"      {one} = {other}: places {same} of {span}")

    print("\n3 STEP 5: the ring items after the third word (shes, [d], okeeod, [o], lkeeol, dkedar) looked for in order in words 4 to 9")
    for level in ("L1", "L2", "L3"):
        for rule in ("R1", "R2", "R3"):
            for name in ("f66r.50", "f86v5.7"):
                words = base.letter_off(writings[name])
                found = follow(words[3:], level, rule)
                print(f"   {level} {rule} {name}: " + (", ".join(f"{item}>{word} (word {place + 4})" for item, word, place in found) or "nothing"))

    print("\n4 PLACES: likeness of the rests, f66r.50 against f86v5.7")
    for level in ("L0", "L2"):
        a, b = base.rests(writings["f66r.50"], level), base.rests(writings["f86v5.7"], level)
        print(f"   {level}: " + "  ".join(f"{place + 1}:{x}~{y} {base.likeness(x, y):.2f}" for place, (x, y) in enumerate(zip(a, b))))
        print(f"      mean of places 4 to 9: {sum(base.likeness(x, y) for x, y in list(zip(a, b))[3:9]) / 6:.3f}; whole words (first run): 0.188")
    wheel4 = base.bare("shes", "L2")
    for name in ("f66r.50", "f86v5.7"):
        cut = base.rests(writings[name], "L2")
        print(f"   wheel word 4 (shes, rest {wheel4}) against every word of {name}: " + "  ".join(f"{place + 1}:{rest} {base.likeness(wheel4, rest):.2f}" for place, rest in enumerate(cut)))

    print("\n5 F86V6: the two lines of f86v6 word by word against three stretches of the wheel")
    targets = {
        "head of ring 3 (daiin otey ofchey shes)": HEAD3,
        "tail of ring 3 (daiin aiin otal daro)": ["daiin", "aiin", "otal", "daro"],
        "tail of ring 3, then its head (daiin aiin otal daro daiin otey ofchey shes)": ["daiin", "aiin", "otal", "daro"] + HEAD3,
        "head of ring 1 (saly soeos okees)": ["saly", "soeos", "okees"],
    }
    for locus, skip in (("f86v6.36", 1), ("f86v6.36", 0), ("f86v6.40", 0)):
        words = base.letter_off(lines[locus])[skip:]
        print(f"   {locus}{' after dairal' if skip else ''}: {' '.join(lines[locus])}")
        for level in ("L1", "L2", "L3"):
            cut = [base.bare(word, level) for word in words]
            shown = []
            for name, target in targets.items():
                aim = [base.bare(word, level) for word in target]
                same = [place + 1 for place, (a, b) in enumerate(zip(cut, aim)) if a == b]
                shown.append(f"{name.split(' (')[0]}: {same} of {len(aim)}")
            print(f"      {level} rests {' '.join(cut[:8])} | " + "; ".join(shown))

    print("\n6 SEAM: the word carries the commonest start of its place (hands 123, and hand 1)")
    rng = random.Random(SEED)
    for hands in ("123", "1"):
        starts = base.seam_table(hands)
        print(f"   hands {hands}")
        for name, words in writings.items():
            judged = [(a, b, base.fits(starts, a, b)) for a, b in zip(base.letter_off(words), base.letter_off(words)[1:])]
            if name.startswith("wheel"):
                judged = judged[:3]
            print(f"      {name}: fits {sum(f is True for _, _, f in judged)} of {sum(f is not None for _, _, f in judged)}: " + " ".join(f"{a}>{b}{mark(f)}" for a, b, f in judged))
        for ring, written in (("ring 3", base.RING3), ("ring 1", base.RING1), ("ring 4", base.RING4)):
            for run in base.stretches(written):
                if len(run) < 2:
                    continue
                judged = [base.fits(starts, a, b) for a, b in zip(run, run[1:])]
                print(f"      {ring} stretch {' '.join(run)}: fits {sum(f is True for f in judged)} of {sum(f is not None for f in judged)} ({''.join(mark(f) for f in judged)})")
        orders = [order for order in itertools.permutations(HEAD3)]
        full = [order for order in orders if all(base.fits(starts, a, b) is True for a, b in zip(order, order[1:]))]
        print(f"      the four words of the header in all 24 orders: 3 of 3 in {len(full)} orders: " + "; ".join(" ".join(order) for order in full))
        counts = [sum(base.fits(starts, a, b) is True for a, b in zip(order, order[1:])) for order in orders]
        print(f"         fits over the 24 orders: mean {sum(counts) / 24:.2f} of 3; distribution {sorted((value, counts.count(value)) for value in set(counts))}")
        pool = base.ring_words(base.RING3) + base.ring_words(base.RING1)
        draws, all_three, judged_three = 2000, 0, 0
        share = []
        for _ in range(draws):
            four = rng.sample(pool, 4)
            verdicts = [base.fits(starts, a, b) for a, b in zip(four, four[1:])]
            share.extend(v for v in verdicts if v is not None)
            if all(v is not None for v in verdicts):
                judged_three += 1
                all_three += all(verdicts)
        print(f"      four words drawn from the 48 ring words, {draws} draws: a seam fits in {sum(share) / len(share):.0%}; 3 of 3 in {all_three} of {judged_three} draws with all three judged = {all_three / judged_three:.1%}")


def follow(words: list[str], level: str, rule: str) -> list[tuple[str, str, int]]:
    found = []
    at = 0
    for item, is_mark in AFTER:
        for place in range(at, len(words)):
            if matches(item, is_mark, words[place], level, rule):
                found.append((f"[{item}]" if is_mark else item, words[place], place))
                at = place + 1
                break
    return found


def matches(item: str, is_mark: bool, word: str, level: str, rule: str) -> bool:
    if is_mark:
        return word.endswith(item)
    a, b = base.bare(item, level), base.bare(word, level)
    if rule == "R1":
        return a == b
    if rule == "R2":
        return b.endswith(a)
    return base.likeness(a, b) >= 0.5


def mark(verdict: bool | None) -> str:
    return "?" if verdict is None else "+" if verdict else "-"


if __name__ == "__main__":
    main()
