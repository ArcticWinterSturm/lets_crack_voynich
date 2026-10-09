"""
Opponent, K2: "a beak with a letter is a seam". Every beak outside the row, read by every consistent rule,
against the seams of T4 (after s an a, after r an a, after o an l, after n an o or ch, after y a q); the
finder's free reading (a single letter inside the item of the beak, right behind it or right before it, and
the item that follows) counted on the real rings and on rings with their items dealt again.
"""

from __future__ import annotations

import random
import opp
import f66r_wheel_match as match

SEAMS = {("s", "a"), ("r", "a"), ("o", "l"), ("n", "o"), ("n", "ch"), ("y", "q")}
BEAKS = {"v": None, "vs": "s", "vo": "o"}
RINGS = ("prstenec1", "prstenec3", "prstenec4")
DEALS = 400


def first(text: str) -> str:
    return match.glyphs(text)[0] if not text.isdigit() else text


def last(text: str) -> str:
    glyphs = match.glyphs(text) if not text.isdigit() else (text,)
    return "n" if glyphs[-1] == "n" or (len(glyphs) > 1 and glyphs[-1].startswith("i")) else glyphs[-1]


def single(text: str) -> bool:
    return not text.isdigit() and len(match.glyphs(text)) == 1 and text not in BEAKS


def readings(ring: list[str], place: int) -> dict[str, tuple[str, str]]:
    """
    The pairs (end, start of what follows) a beak gives by each rule.
    """
    before, behind, further = ring[place - 1], ring[(place + 1) % len(ring)], ring[(place + 2) % len(ring)]
    out = {"across": (last(before), first(behind))}
    if BEAKS[ring[place]]:
        out["letter in the beak"] = (BEAKS[ring[place]], first(behind))
    if single(behind):
        out["letter behind"] = (behind, first(further))
    if single(before):
        out["letter before"] = (before, first(behind))
    return out


def free(ring: list[str]) -> int:
    """
    Beaks of the ring that give a seam of T4 by any of the letter rules (the finder's free reading).
    """
    count = 0
    for place, text in enumerate(ring):
        if text in BEAKS:
            found = readings(ring, place)
            count += any(pair in SEAMS for rule, pair in found.items() if rule != "across")
    return count


def main() -> None:
    wheel = opp.wheel()
    rings = {name: [item.text for item in wheel.standing(name)] for name in RINGS}
    print("== every beak outside the row, by every rule (a star: a seam of T4)")
    totals: dict[str, list[int]] = {}
    for name, ring in rings.items():
        for place, text in enumerate(ring):
            if text not in BEAKS:
                continue
            found = readings(ring, place)
            said = "; ".join(f"{rule}: {end} -> {start}{' *' if (end, start) in SEAMS else ''}" for rule, (end, start) in found.items())
            print(f"   ring {name[-1]}: {ring[place - 1]} [{text}] {ring[(place + 1) % len(ring)]} {ring[(place + 2) % len(ring)]}   {said}")
            for rule, pair in found.items():
                totals.setdefault(rule, [0, 0])
                totals[rule][0] += pair in SEAMS
                totals[rule][1] += 1
    for rule, (hits, of) in totals.items():
        print(f"   rule '{rule}': {hits} of {of}")

    neighbours = [(last(ring[place - 1]), first(ring[place])) for ring in rings.values() for place in range(len(ring)) if ring[place] not in BEAKS and ring[place - 1] not in BEAKS]
    print(f"\n== all neighbours of rings 1, 3, 4 without a beak between them: {sum(1 for pair in neighbours if pair in SEAMS)} of {len(neighbours)} are a seam of T4")

    real = sum(free(ring) for ring in rings.values())
    rng = random.Random(57)
    dealt = []
    for _ in range(DEALS):
        count = 0
        for ring in rings.values():
            other = list(ring)
            rng.shuffle(other)
            count += free(other)
        dealt.append(count)
    spread = {count: dealt.count(count) for count in sorted(set(dealt))}
    print(f"\n== beaks (of 6) that give a seam of T4 by the free reading: real {real}; items of each ring dealt again: {spread}; as many or more {sum(1 for count in dealt if count >= real)} of {DEALS}")


if __name__ == "__main__":
    main()
