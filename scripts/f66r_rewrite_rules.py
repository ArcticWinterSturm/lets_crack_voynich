"""
The fifteen pairs of f66r, a word of the column and the signs beside it, taken as worked examples of an aid
for enciphering and deciphering: which rewrite rules would they show? (the chapter "Hra s písmenky" of
remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8. 10. 2026: "I am not looking for a generator, I am
looking for an aid for enciphering and deciphering", "at the least I expect the rewrite rules to be there",
"split it by the parts of words, prefix, root, suffix, and check whether a pair of prefix and suffix does
not answer to some rewrite rule something points at", "count on the clear text getting in everywhere, or
falling out of the cipher text")

Parts     Every word by word_parts.split: start, core, ending.
Leaked    A sign beside the word that is a glyph of the word (or a run of its glyphs), and in which part it
          stands: clear text that got through. Akin signs are shown apart: sh and s (the hooked s; a guess
          of this script), and the free variants of the book f and p, t and k, sh and ch.
Left      The signs that are not in the word and the glyphs of the word no sign answers to: between these a
          rewrite rule would stand.
Rules     For every sign that stands at two words or more: the runs of one to three glyphs that all its
          words hold, with the count of the other words that hold the run too. The other way round, for
          every start, core and ending that two words or more share: the signs that all of them have.
Wheel     For the rules where a sign goes with a run in all its words and in no other word: every place of
          the wheel of f57v where the sign stands by itself and an item holding the run stands on the same
          ray (on another ring, or an inscription of the centre) or beside it on its ring.

Table     The wheel read as a table of rules: a sign of the row gives what stands under it on its ray, on
          rings 1, 3 and 4 and in the centre, and gives something else in each of the four quarters. For
          every word and every sign beside it that stands in the row (169 is 169v; 195 is looked for as 172
          and f as f or p, guesses of the chapter): the items its rule gives that are whole in the word
          as a run of its glyphs (the inscriptions of the centre written along the circle are left out:
          each crosses thirty degrees). Then the glyphs of the word that neither a leaked sign nor a rule
          gives. A first version that took a shared run of two glyphs for a hit gave nearly every word
          whole and said nothing. Before it the table itself: the seventeen signs of the row by the four
          quarters.

The signs of a group stand one under another on the leaf, so their order says nothing of the order of the
glyphs of the word; a group is taken as a set. Nothing is counted against chance and nothing is tested:
fifteen pairs are few, and a sheet to look at is all this is.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_rewrite_rules.py > f66r_rewrite_rules_run.txt
"""

from __future__ import annotations

import word_parts
import f66r_figure as leaf
import f57v_drawing as drawing
import f57v_reading as reading
import f66r_wheel_match as match
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from theory_page_figures import code

AKIN = {"sh": ("s", "ch"), "s": ("sh",), "f": ("p",), "p": ("f",), "t": ("k",), "k": ("t",), "ch": ("sh",)}
LONGEST = 3
PARTS = ("začátek", "jádro", "koncovka")
QUARTER = 17

Glyphs = tuple[str, ...]


def main() -> None:
    rows = leaf.read_rows()
    pairs = [(row.text, match.glyphs(row.text), [match.shown(sign) for sign in group]) for row, group in zip(rows["slovo"], match.groups_of_signs(rows))]

    print("### Slova po částech a znaky vedle nich\n")
    print("| slovo | začátek | jádro | koncovka | znaky | znak je ve slově | znak má ve slově příbuzného | znaky, které ve slově nejsou | písmena slova bez znaku |")
    print("|---|---|---|---|---|---|---|---|---|")
    for word, glyphs, signs in pairs:
        parts = word_parts.split(glyphs)
        leaked, akin, left = [], [], []
        answered: set[int] = set()
        for sign in dict.fromkeys(signs):
            places = held(glyphs, match.glyphs(sign))
            kin = [(other, place) for other in AKIN.get(sign, ()) for place in held(glyphs, (other,))]
            if places:
                leaked.append(f"{code(sign)} ({', '.join(part_of(parts, place) for place in places)})")
                answered.update(place + step for place in places for step in range(len(match.glyphs(sign))))
            elif kin:
                akin.append(", ".join(f"{code(sign)} jako {code(other)} ({part_of(parts, place)})" for other, place in kin))
                answered.update(place for _, place in kin)
            else:
                left.append(code(sign))
        bare = " ".join(code(glyph) for place, glyph in enumerate(glyphs) if place not in answered)
        print(f"| {code(word)} | " + " | ".join(code("".join(part)) if part else "–" for part in parts) + f" | {' '.join(code(sign) for sign in signs)} | {'; '.join(leaked) or '–'} | {'; '.join(akin) or '–'} | {' '.join(left) or '–'} | {bare or '–'} |")

    print("\n### Co mají společného slova, u kterých stojí stejný znak\n")
    print("| znak | slova | kus, který mají všechna | v kolika z ostatních slov ten kus je |")
    print("|---|---|---|---|")
    exact = []
    for sign in dict.fromkeys(sign for _, _, signs in pairs for sign in signs):
        with_sign = [(word, glyphs) for word, glyphs, signs in pairs if sign in signs]
        others = [glyphs for _, glyphs, signs in pairs if sign not in signs]
        if len(with_sign) < 2:
            continue

        shared = [run for run in runs_of(with_sign[0][1]) if all(held(glyphs, run) for _, glyphs in with_sign)]
        shared = [run for run in shared if not any(run != longer and held(longer, run) for longer in shared)]
        for run in shared or [()]:
            elsewhere = sum(1 for glyphs in others if held(glyphs, run)) if run else 0
            print(f"| {code(sign)} | {' '.join(code(word) for word, _ in with_sign)} | {code(''.join(run)) if run else '–'} | {f'{elsewhere} z {len(others)}' if run else ''} |")
            if run and not elsewhere and run != match.glyphs(sign):
                exact.append((sign, run))

    print("\n### Co mají společného znaky u slov se stejnou částí\n")
    print("| část | jaká | slova | znaky, které mají všechna | v kolika z ostatních slov ten znak je |")
    print("|---|---|---|---|---|")
    for which, said in enumerate(PARTS):
        values = dict.fromkeys(word_parts.split(glyphs)[which] for _, glyphs, _ in pairs)
        for value in values:
            with_part = [(word, signs) for word, glyphs, signs in pairs if word_parts.split(glyphs)[which] == value]
            others = [signs for _, glyphs, signs in pairs if word_parts.split(glyphs)[which] != value]
            if len(with_part) < 2:
                continue

            shared = [sign for sign in dict.fromkeys(with_part[0][1]) if all(sign in signs for _, signs in with_part)]
            for sign in shared or [""]:
                elsewhere = sum(1 for signs in others if sign in signs) if sign else 0
                print(f"| {said} | {code(''.join(value)) if value else 'žádná'} | {' '.join(code(word) for word, _ in with_part)} | {code(sign) if sign else '–'} | {f'{elsewhere} z {len(others)}' if sign else ''} |")

    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    print("\n### Kolo jako tabulka: co stojí na paprsku znaku řady, po čtvrtinách\n")
    print("| místo | znak řady | 1. čtvrtina | 2. čtvrtina | 3. čtvrtina | 4. čtvrtina |")
    print("|---|---|---|---|---|---|")
    row = wheel.standing(virtual.ROW)
    for place in range(QUARTER):
        cells = [" ".join(code(item) for item in under(wheel, row[place + QUARTER * quarter])) or "·" for quarter in range(4)]
        said = " / ".join(dict.fromkeys(code(row[place + QUARTER * quarter].text) for quarter in range(4)))
        print(f"| {place + 1} | {said} | " + " | ".join(cells) + " |")

    print("\n### Kolo jako tabulka pravidel: znak řady dá, co pod ním stojí\n")
    print("| slovo | znaky | co dá pravidlo znaku a ve slově to je (čtvrtina řady) | písmena slova, která nedá znak ani pravidlo |")
    print("|---|---|---|---|")
    for word, glyphs, signs in pairs:
        given = {place + step for sign in signs for run in [match.glyphs(sign)] + [(other,) for other in AKIN.get(sign, ())] for place in held(glyphs, run) for step in range(len(run))}
        said = []
        for sign in dict.fromkeys(signs):
            for quarter, item, places in rule_of(wheel, sign, glyphs):
                said.append(f"{code(sign)} → {code(item)} ({quarter}.)")
                given.update(places)
        bare = " ".join(code(glyph) for place, glyph in enumerate(glyphs) if place not in given)
        print(f"| {code(word)} | {' '.join(code(sign) for sign in signs)} | {'; '.join(said) or '–'} | {bare or '–'} |")

    print("\n### Kde na kole stojí znak a kus proti sobě\n")
    print("Jen pravidla, kde znak jde s kusem ve všech svých slovech a kus není v žádném jiném slově.\n")
    for sign, run in exact:
        print(f"**{code(sign)} a {code(''.join(run))}**\n")
        print("\n".join(facing(wheel, sign, run) or ["- nikde"]) + "\n")


def held(glyphs: Glyphs, run: Glyphs) -> list[int]:
    """
    The places where the run of glyphs starts in the word.
    """
    return [place for place in range(len(glyphs) - len(run) + 1) if run and glyphs[place : place + len(run)] == run]


def part_of(parts: tuple[Glyphs, Glyphs, Glyphs], place: int) -> str:
    bounds = (len(parts[0]), len(parts[0]) + len(parts[1]))
    return PARTS[sum(1 for bound in bounds if place >= bound)]


def runs_of(glyphs: Glyphs) -> list[Glyphs]:
    return list(dict.fromkeys(glyphs[place : place + size] for size in range(LONGEST, 0, -1) for place in range(len(glyphs) - size + 1)))


def rule_of(wheel: virtual.Wheel, sign: str, glyphs: Glyphs) -> list[tuple[int, str, set[int]]]:
    """
    What the rule of a sign of the row gives that is whole in the word: the quarter of the row, the item,
    and the places of the glyphs of the word it gives.
    """
    found = []
    for place, standing in enumerate(wheel.standing(virtual.ROW)):
        if standing.text not in virtual.LOOKED_FOR.get(sign, (sign,)):
            continue

        for item in under(wheel, standing):
            run = match.glyphs(item.replace(" ", ""))
            places = {start + step for start in held(glyphs, run) for step in range(len(run))}
            if places:
                found.append((place // QUARTER + 1, item, places))
    return found


def under(wheel: virtual.Wheel, standing: virtual.Standing) -> list[str]:
    """
    What stands on the ray of a sign of the row: the items of rings 1, 3 and 4 and the inscription of the
    centre written as a ray that heads there.
    """
    found = [item.text for name in wheel.rings if name != virtual.ROW for item in wheel.standing(name) if virtual.on_one_ray(standing, item)]
    found += [text for text, heading in virtual.SPOKES.items() if virtual.apart(heading, standing.middle) <= virtual.REACH]
    return list(dict.fromkeys(found))


def facing(wheel: virtual.Wheel, sign: str, run: Glyphs) -> list[str]:
    lines = []
    for name in wheel.rings:
        ring = wheel.standing(name)
        for place, item in enumerate(ring):
            if item.text != sign:
                continue

            found = []
            for beside, said in ((ring[place - 1], "před ním"), (ring[(place + 1) % len(ring)], "za ním")):
                if held(match.glyphs(beside.text), run):
                    found.append(f"{said} {code(beside.text)}")
            for other in wheel.rings:
                if other == name:
                    continue
                found += [f"na paprsku {virtual.SAID[other]} {code(facing_item.text)}" for facing_item in wheel.standing(other) if virtual.on_one_ray(item, facing_item) and held(match.glyphs(facing_item.text), run)]
            found += [f"na paprsku střed {code(text)} (paprskem)" for text, heading in virtual.SPOKES.items() if virtual.apart(heading, item.middle) <= virtual.REACH and held(match.glyphs(text.replace(' ', '')), run)]
            found += [f"na paprsku střed {code(reading.CENTRE.get(text, text))} (obloukem)" for text, start, end, _ in drawing.ALONG if (item.middle - start) % 360 <= (end - start) % 360 and held(match.glyphs(reading.CENTRE.get(text, text)), run)]
            if found:
                lines.append(f"- {code(sign)}, {virtual.SAID[name]} {item.middle:.0f}°: " + "; ".join(found))
    return lines


if __name__ == "__main__":
    main()
