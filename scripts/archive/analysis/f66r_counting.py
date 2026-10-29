"""
Is a sign of the column of f66r a count? (RemoteFox, 8. 10. 2026: "maybe it is geometric, maybe there are
some indexes, like count off the same counts from the beginning"; theory 20 of
remotefox_analyza_spojeni_dokumentu.md)

A sign of the column that stands in the row of seventeen of the wheel has a count there, its place in the
row from one (r has two, 4 and 12; p counts as f, 195 as 172, as RemoteFox reads it). The signs s, sh and
air have none and are left out.

Ring      The count is counted off along ring 1, 3 or 4 from its start, with the writing or against it,
          and the item it lands on is laid beside the line of the sign: does the first word of the line
          begin with the first glyph of the item; and beside the word of the column standing at the sign:
          does the word begin or end with the first glyph of the item.
Line      The count is counted off along the line of the sign: does the word at that place begin with the
          sign, does it end with it, and is the glyph at that place of the line the sign.

Whole     Added after the first run, on seeing its table: how alike the word of the column is to the
          whole item its sign lands on (one minus the edit distance in glyphs over the longer length), for
          every ring and direction; the mean over the words and the count of words alike by NEAR or more.

Other     Added after the second run and predicted before it was run: the one measure of Ring that can be
          asked of f49v, which has a column of signs and no column of words (the count counted off ring 1
          against the writing; does the first word of the line of the sign begin with the first glyph of
          the item). On f66r it gave 5 of 27 (dealt 2,1). Predicted: f49v gives no more than its dealt
          mean and one.

Angle     Theory 21, added on seeing two words in the tables above (saiin stands in the column at the
          signs o 195 l, and in ring 1 over the join of the row, 172 and o l; dary stands at f 169, and
          under the 169 of the first quarter rings 1 and 4 have d). Every sign of a word of the column
          that stands in the row has four angles there, one a quarter; the items of rings 1, 3 and 4
          whose middle lies within REACH degrees of one of them are the items at the word. How alike the
          word is to the item at it most like it; for the sign the word stands at, and for all its signs.
          Null: the groups of signs dealt anew among the words. The two words were seen first, so this is
          no test of them; it says how the other words do.

Null: the counts dealt anew among the signs that have one (DEALS times); the lines, the words of the column
and the rings stay. Fifteen measures, and twelve numbers more of Whole; what all of them together are worth
is the share of dealings in which the rarest of them is as rare as the rarest on the leaf. There is no
control with a known answer (twenty-nine signs with a count, thirteen words at them).

Predicted before the first run: no measure is rarer than 5 % after the fifteen are counted in; one or two
of them alone may be.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_counting.py > f66r_counting_run.txt
"""

from __future__ import annotations

import random
import column_f49v
import numpy as np
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
from typing import Callable
from f57v_reading import joined
from theory_page_figures import code

ROW = 17
SAME = {"p": "f", "195": "172"}
RINGS = ("prstenec1", "prstenec3", "prstenec4")
DEALS = 20000
NEAR = 0.6
REACH = 5.0

Token = tuple[str, ...]


def main() -> None:
    items = joined(wheel.ring_items())
    row = [match.token(item[0])[0] for item in items["prstenec2"][:ROW]]
    counts_of: dict[str, list[int]] = {}
    for place, sign in enumerate(row, 1):
        counts_of.setdefault(sign, []).append(place)

    rows = leaf.read_rows()
    signs = [match.shown(row.text) for row in rows["znak"]]
    lines = [[match.glyphs(word) for word in words] for _, words in leaf.read_lines()]
    paired = {sign: line for sign, line in leaf.paired_off(rows) if sign is not None}
    words_at = {min(range(len(signs)), key=lambda place: abs(rows["znak"][place].middle - word.middle)): match.glyphs(word.text) for word in rows["slovo"]}
    counted = [number for number, sign in enumerate(signs) if SAME.get(sign, sign) in counts_of]
    counts = [counts_of[SAME.get(signs[number], signs[number])] for number in counted]

    print("### Řada a počty znaků sloupce\n")
    print("Řada: " + " ".join(f"{code(sign)} {place}" for place, sign in enumerate(row, 1)) + ".\n")
    print(f"Znaků sloupce s počtem je {len(counted)} z {len(signs)}; bez počtu: {', '.join(code(sign) for number, sign in enumerate(signs) if number not in counted)}.\n")

    measures: dict[str, Callable[[int, list[int]], bool | None]] = {}
    for name in RINGS:
        ring = [match.token(item[0]) for item in items[name]]
        for step, said in ((1, "po směru zápisu"), (-1, "proti směru")):
            landed = lambda count, ring=ring, step=step: ring[(count - 1) % len(ring)] if step == 1 else ring[-count % len(ring)]
            measures[f"{name[-1]}. prstenec {said}: první slovo řádku začíná prvním glyfem položky"] = lambda number, own, landed=landed: None if paired[number] is None else any(lines[paired[number]][0][0] == landed(count)[0] for count in own)
            measures[f"{name[-1]}. prstenec {said}: slovo sloupce začíná nebo končí prvním glyfem položky"] = lambda number, own, landed=landed: None if number not in words_at else any(landed(count)[0] in (words_at[number][0], words_at[number][-1]) for count in own)
    measures["řádek: slovo na tom místě začíná znakem"] = lambda number, own: None if paired[number] is None else any(count <= len(lines[paired[number]]) and lines[paired[number]][count - 1][0] == signs[number] for count in own)
    measures["řádek: slovo na tom místě končí znakem"] = lambda number, own: None if paired[number] is None else any(count <= len(lines[paired[number]]) and lines[paired[number]][count - 1][-1] == signs[number] for count in own)
    measures["řádek: glyf na tom místě je znak"] = lambda number, own: None if paired[number] is None else any(count <= len(flat(lines[paired[number]])) and flat(lines[paired[number]])[count - 1] == signs[number] for count in own)

    dealer = random.Random(0)
    orders = [dealer.sample(counts, len(counts)) for _ in range(DEALS)]
    print("### Je znak počet?\n")
    print("| co se počítá | znaků, kde to jde říct | sedí | při rozdání počtů | tolik nebo víc |")
    print("|---|---|---|---|---|")
    least = 1.0
    family: list[tuple[float, list[float]]] = []
    for said, holds in measures.items():
        seen = [holds(number, own) for number, own in zip(counted, counts)]
        hits = sum(1 for value in seen if value)
        dealt = [sum(1 for number, own in zip(counted, order) if holds(number, own)) for order in orders]
        share = sum(1 for other in dealt if other >= hits) / len(dealt)
        least = min(least, share)
        family.append((hits, dealt))
        print(f"| {said} | {sum(1 for value in seen if value is not None)} | {hits} | {czech(sum(dealt) / len(dealt), 1)} | {czech(share * 100, 1)} % |")
    print(f"\nMěr je {len(measures)}; nejvzácnější vyšla v {czech(least * 100, 1)} % rozdání, krát počet měr {czech(min(1.0, least * len(measures)) * 100, 0)} %.\n")

    print("### Slovo sloupce proti celé položce, na kterou počet padne (přidáno po prvním běhu)\n")
    print("| prstenec | směr | průměrná podoba slova a položky | při rozdání počtů | tolik nebo víc | slov podobných položce aspoň z " + czech(NEAR * 100, 0) + " % | při rozdání | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|---|")
    at_words = [(number, own) for number, own in zip(counted, counts) if number in words_at]
    for name in RINGS:
        ring = [match.token(item[0]) for item in items[name]]
        for step, said in ((1, "po směru zápisu"), (-1, "proti směru")):
            landed = lambda count, ring=ring, step=step: ring[(count - 1) % len(ring)] if step == 1 else ring[-count % len(ring)]
            alike = lambda number, own, landed=landed: max(1 - match.apart(words_at[number], landed(count)) / max(len(words_at[number]), len(landed(count))) for count in own)
            seen = [alike(number, own) for number, own in at_words]
            dealt_mean, dealt_near = [], []
            for order in orders:
                given = dict(zip(counted, order))
                other = [alike(number, given[number]) for number, _ in at_words]
                dealt_mean.append(sum(other) / len(other))
                dealt_near.append(sum(1 for value in other if value >= NEAR))
            mean, near = sum(seen) / len(seen), sum(1 for value in seen if value >= NEAR)
            family += [(mean, dealt_mean), (near, dealt_near)]
            print(f"| {name[-1]}. | {said} | {czech(mean, 3)} | {czech(sum(dealt_mean) / len(dealt_mean), 3)} | {czech(sum(1 for other in dealt_mean if other >= mean) / len(dealt_mean) * 100, 2)} % | {near} | {czech(sum(dealt_near) / len(dealt_near), 2)} | {czech(sum(1 for other in dealt_near if other >= near) / len(dealt_near) * 100, 2)} % |")
    print()

    rarest_seen, rarest_dealt = 1.0, np.ones(DEALS)
    for seen_value, dealt_values in family:
        ordered = np.sort(np.array(dealt_values))
        shares = 1 - np.searchsorted(ordered, np.array(dealt_values) - 1e-9, side="left") / DEALS
        rarest_dealt = np.minimum(rarest_dealt, shares)
        rarest_seen = min(rarest_seen, 1 - np.searchsorted(ordered, seen_value - 1e-9, side="left") / DEALS)
    print(f"Všech {len(family)} čísel obou tabulek naráz: nejvzácnější na listu vyšlo v {czech(rarest_seen * 100, 2)} % rozdání; aspoň jedno stejně vzácné číslo má {czech(float((rarest_dealt <= rarest_seen).mean()) * 100, 1)} % rozdání.\n")

    at_angle(items, rows, signs, dealer)

    ring = [match.token(item[0]) for item in items["prstenec1"]]
    column, other_lines = column_f49v.read()
    with_count = [(counts_of[SAME.get(match.shown(sign), match.shown(sign))], line) for sign, line in zip(column, other_lines) if SAME.get(match.shown(sign), match.shown(sign)) in counts_of and line]
    fits = lambda own, line: any(line[0][0] == ring[-count % len(ring)][0] for count in own)
    hits = sum(1 for own, line in with_count if fits(own, line))
    dealt = []
    for _ in range(DEALS):
        order = dealer.sample([own for own, _ in with_count], len(with_count))
        dealt.append(sum(1 for own, (_, line) in zip(order, with_count) if fits(own, line)))
    print("### Totéž na f49v (první prstenec proti směru, první slovo řádku)\n")
    print(f"Znaků sloupce f49v s počtem je {len(with_count)} z {len(column)}; první slovo řádku začíná prvním glyfem položky u {hits}; při rozdání počtů {czech(sum(dealt) / len(dealt), 1)}, tolik nebo víc v {czech(sum(1 for other in dealt if other >= hits) / len(dealt) * 100, 1)} %.\n")

    print("### První prstenec odpočítaný od konce, slovo po slovu\n")
    print("| slovo sloupce | znak, u kterého stojí | počet | položka prvního prstence | úhel | podoba |")
    print("|---|---|---|---|---|---|")
    for number, own in at_words:
        for count in own:
            item = items["prstenec1"][-count % len(ring)]
            piece = match.token(item[0])
            print(f"| {code(''.join(words_at[number]))} | {code(signs[number])} | {count} | {code(item[0])} | {item[1]:.0f}° | {czech(1 - match.apart(words_at[number], piece) / max(len(words_at[number]), len(piece)), 2)} |")


def at_angle(items: dict, rows: dict, signs: list[str], dealer: random.Random) -> None:
    angles: dict[str, list[float]] = {}
    for item in items["prstenec2"]:
        angles.setdefault(match.token(item[0])[0], []).append(match.middle(item))
    around = [(name, item, match.token(item[0])) for name in RINGS for item in items[name] if "@" not in item[0]]
    groups = [[SAME.get(sign, sign) for sign in group] for group in match.groups_of_signs(rows)]
    words = [match.glyphs(row.text) for row in rows["slovo"]]

    def best(word: Token, group: list[str], every: bool) -> tuple[float, str]:
        found = (0.0, "–")
        for sign in group if every else group[:1]:
            for angle in angles.get(sign, []):
                for name, item, piece in around:
                    if abs((match.middle(item) - angle + 180) % 360 - 180) <= REACH:
                        alike = 1 - match.apart(word, piece) / max(len(word), len(piece))
                        if alike > found[0]:
                            found = (alike, f"{code(item[0])} ({name[-1]}. prstenec, {match.middle(item):.0f}°, pod {code(sign)} na {angle:.0f}°)")
        return found

    print(f"### Teorie 21: slovo sloupce na úhlech, kde jeho znaky stojí v řadě (do {czech(REACH, 0)}°)\n")
    print("| slovo | znaky | nejpodobnější položka u znaku, u kterého slovo stojí | podoba | nejpodobnější položka u kteréhokoli jeho znaku | podoba |")
    print("|---|---|---|---|---|---|")
    for row, word, group in zip(rows["slovo"], words, groups):
        first, every = best(word, group, False), best(word, group, True)
        print(f"| {code(row.text)} | {' '.join(code(sign) for sign in group)} | {first[1]} | {czech(first[0], 2)} | {every[1]} | {czech(every[0], 2)} |")
    print()

    print("| co se počítá | slov | průměrná podoba | při rozdání skupin | tolik nebo víc | slov s položkou podobnou aspoň z " + czech(NEAR * 100, 0) + " % | při rozdání | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|---|")
    seen_first = ("saiin", "dary")
    for said, every, chosen in (
        ("znak, u kterého slovo stojí", False, range(len(words))),
        ("všechny znaky slova", True, range(len(words))),
        ("znak, u kterého slovo stojí; bez dvou slov viděných předem", False, [place for place, row in enumerate(rows["slovo"]) if row.text not in seen_first]),
        ("všechny znaky slova; bez dvou slov viděných předem", True, [place for place, row in enumerate(rows["slovo"]) if row.text not in seen_first]),
    ):
        scores = [best(words[place], groups[place], every)[0] for place in chosen]
        dealt_mean, dealt_near = [], []
        for _ in range(DEALS // 10):
            order = dealer.sample(groups, len(groups))
            other = [best(words[place], order[place], every)[0] for place in chosen]
            dealt_mean.append(sum(other) / len(other))
            dealt_near.append(sum(1 for value in other if value >= NEAR))
        mean, near = sum(scores) / len(scores), sum(1 for value in scores if value >= NEAR)
        print(f"| {said} | {len(scores)} | {czech(mean, 3)} | {czech(sum(dealt_mean) / len(dealt_mean), 3)} | {czech(sum(1 for other in dealt_mean if other >= mean) / len(dealt_mean) * 100, 1)} % | {near} | {czech(sum(dealt_near) / len(dealt_near), 2)} | {czech(sum(1 for other in dealt_near if other >= near) / len(dealt_near) * 100, 1)} % |")
    print()


def flat(line: list[Token]) -> Token:
    return tuple(glyph for word in line for glyph in word)


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
