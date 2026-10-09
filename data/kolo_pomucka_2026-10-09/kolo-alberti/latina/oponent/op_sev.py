"""
The opponent against the candidate "the seam across the centre" of the direction "latina" (9 Oct 2026).

The candidate: the last sign of a word is found under 171 of the row, a quarter is reached by a fixed step (the
one across the centre), and the next word begins with what begins some item of that quarter. Here it is counted
again with the opponent's own reading of the wheel (opwheel.py), and then:

  1  the four steps against the same three tables the finder took (text B, hand 1, the pairs of the task);
  2  the same with every sign under 171 kept in every quarter where it stands (the finder dropped the l of
     ring 3 in the first quarter);
  3  the line across the centre taken to the letter: what the ray opposite the sign crosses on rings 1, 3, 4;
  4  where the only q and the only ch of the wheel stand against the signs under 171, in degrees and places;
  5  the seams of the leaf f66r itself, every pair of neighbours in a line, all four steps;
  6  the columns of signs of f66r and f49v, the sign before a line as the last sign;
  7  wheels with the items of every ring dealt anew among the places of that ring: how often some step wins
     as clearly as the step across wins on the drawn wheel.

The tables of starts are copied: text B and the pairs from the task, hand 1 from hra0_cil_run.txt of the
direction "sev" (the three most frequent, and beside them the starts that listing marks as strong, at least
1.3 times more frequent after that end than in general). Nothing is tested against chance beyond point 7.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import re
import random
import opwheel
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

TOP_B = {"y": ("q", "o", "ch"), "n": ("o", "ch", "sh"), "r": ("o", "a", "ch"), "l": ("o", "ch", "sh"), "o": ("l", "r", "d"), "s": ("a", "o", "ch"), "d": ("q", "o", "ch")}
TOP_ONE = {"y": ("ch", "d", "q"), "n": ("ch", "o", "d"), "r": ("ch", "o", "sh"), "l": ("ch", "d", "o"), "o": ("ch", "d", "k"), "s": ("o", "ch", "a")}
STRONG_B = {"y": ("q", "p", "r", "l", "t", "s", "d"), "n": ("ch", "y", "sh", "o"), "l": ("k", "e", "t", "sh"), "r": ("a", "e", "sh"), "s": ("a",), "o": ("r", "l", "k", "s", "d", "t"), "d": ("y", "l", "a", "q")}
STRONG_ONE = {"y": ("t", "k", "q", "f", "p"), "l": ("d",), "r": ("a", "e", "sh"), "s": ("a", "y", "o", "sh"), "o": ("r", "k", "t"), "d": ("y",)}
TASK = (("y", "q"), ("n", "o"), ("n", "ch"), ("s", "a"), ("r", "a"), ("o", "l"))
STEPS = {"same": 0, "next": 1, "across": 2, "before": 3}
F66R_SIGNS = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 195 l r t o x p d".split()
EXTRA_FIRST = ("p", "t", "k", "f")
SHUFFLES = 40
SEED = 20261009


def main() -> None:
    wheel = opwheel.drawn_wheel()
    bounds = opwheel.quarter_bounds(wheel)

    print("## 0 what stands under 171, three ways of telling 'under'")
    for how in ("middle", "ink", "ray"):
        found = index_signs(wheel, how)
        print(f"  {how:<7} " + "; ".join(f"ring {opwheel.SAID[name]}: " + ", ".join(f"{text} Q{'+'.join(str(quarter + 1) for quarter in quarters)}" for text, quarters in signs.items()) for name, signs in found.items() if signs))
    starts = starts_by_quarter(wheel, bounds)
    print()
    print("## 0 the starts of the items of every quarter (rings 1, 3, 4; an item belongs to the quarter of its middle)")
    for quarter in range(4):
        print(f"  Q{quarter + 1}: " + " ".join(f"{first}({len(found)})" for first, found in sorted(starts[quarter].items(), key=lambda pair: -len(pair[1]))))
    lettered = sorted({first for quarter in starts for first in quarter if not first[0].isdigit() and first not in opwheel.NOT_WRITTEN})
    print("  starts by the quarters they stand in: " + "  ".join(f"{first}:{''.join(str(quarter + 1) for quarter in range(4) if first in starts[quarter])}" for first in lettered))

    signs = index_signs(wheel, "middle")
    finder = {text: quarters for text, quarters in signs[opwheel.INNER].items()}
    finder_merged = merged_ring4_first(signs)
    everything = merged_all(signs)

    print()
    print("## 1 the count of the finder again (index signs of ring 4; then of rings 4, 3, 1 with ring 4 first)")
    for title, chosen in (("ring 4 only", finder), ("rings 4, 3, 1, ring 4 first", finder_merged)):
        print(f"  index signs, {title}: " + ", ".join(f"{text} Q{'+'.join(str(quarter + 1) for quarter in quarters)}" for text, quarters in chosen.items()))
        for whose, table in (("text B top 3", TOP_B), ("hand 1 top 3", TOP_ONE)):
            print("    " + f"{whose:<13}" + "  ".join(f"{said} {count(chosen, starts, table, step)[0]}/{count(chosen, starts, table, step)[1]}" for said, step in STEPS.items()))
        print("    " + f"{'task pairs':<13}" + "  ".join(f"{said} {pairs(chosen, starts, step)[0]}/{pairs(chosen, starts, step)[1]}" for said, step in STEPS.items()))

    print()
    print("## 2 every sign under 171 kept in every quarter where it stands (l of ring 3 in Q1 too)")
    print("  index signs: " + ", ".join(f"{text} Q{'+'.join(str(quarter + 1) for quarter in quarters)}" for text, quarters in everything.items()))
    for whose, table in (("text B top 3", TOP_B), ("hand 1 top 3", TOP_ONE), ("text B strong", STRONG_B), ("hand 1 strong", STRONG_ONE)):
        print("    " + f"{whose:<14}" + "  ".join(f"{said} {count(everything, starts, table, step)[0]}/{count(everything, starts, table, step)[1]}" for said, step in STEPS.items()))
    print("    " + f"{'task pairs':<14}" + "  ".join(f"{said} {pairs(everything, starts, step)[0]}/{pairs(everything, starts, step)[1]}" for said, step in STEPS.items()))
    print("  the pairs that tell the steps apart (a hit under some step and a miss under another):")
    for whose, table in (("text B top 3", TOP_B), ("text B strong", STRONG_B), ("hand 1 top 3", TOP_ONE), ("hand 1 strong", STRONG_ONE)):
        telling = []
        for last, quarters in finder.items():
            for first in table.get(last, ()):
                marks = [any(first in starts[(quarter + step) % 4] for quarter in quarters) for step in STEPS.values()]
                if len(set(marks)) > 1:
                    telling.append(f"{last}->{first} " + "".join("+" if mark else "-" for mark in marks))
        print(f"    {whose:<14} (ring 4 signs; order same next across before) " + ", ".join(telling))

    print()
    print("## 3 the line across the centre to the letter: what the opposite ray of the sign crosses (ink against ink), and the same for the ray itself and a quarter turn")
    for name in opwheel.TEXT_RINGS:
        for item in wheel.standing(name):
            if item not in under_171(wheel, name, "middle"):
                continue

            if not opwheel.is_single(item.text):
                continue

            print(f"  ring {opwheel.SAID[name]} {item.text} at {item.middle:.1f}:")
            for said, by in (("on its own ray", 0), ("a quarter on", 90), ("across", 180), ("a quarter back", 270)):
                there = virtual.Standing("", (item.start + by) % 360, (item.end + by) % 360)
                crossed = [f"{opwheel.SAID[other]}:{found.text}" for other in opwheel.TEXT_RINGS for found in wheel.standing(other) if opwheel.overlap(found, there) and found != item]
                print(f"      {said:<15} {there.start:6.1f} to {there.end:6.1f}: " + (" ".join(crossed) or "nothing"))
    for whose, table in (("text B top 3", TOP_B), ("hand 1 top 3", TOP_ONE), ("text B strong", STRONG_B), ("hand 1 strong", STRONG_ONE)):
        shown = []
        for said, by in (("own ray", 0), ("quarter on", 90), ("across", 180), ("quarter back", 270)):
            hits = tried = 0
            for item in under_171(wheel, opwheel.INNER, "middle"):
                if not opwheel.is_single(item.text) or item.text not in table:
                    continue

                there = virtual.Standing("", (item.start + by) % 360, (item.end + by) % 360)
                firsts = {first_of(found.text) for other in opwheel.TEXT_RINGS for found in wheel.standing(other) if opwheel.overlap(found, there) and found != item}
                for first in table[item.text]:
                    tried += 1
                    hits += first in firsts
            shown.append(f"{said} {hits}/{tried}")
        print(f"  to the letter, ring 4 signs s (twice), y, l, {whose:<14} " + "  ".join(shown))

    print()
    print("## 4 where the only q and the only ch stand")
    qokar = next(item for item in wheel.standing(opwheel.OUTER) if item.text == "qokar")
    chedaiin = next(item for item in wheel.standing(opwheel.THIRD) if item.text == "chedaiin")
    print(f"  qokar ring 1 {qokar.start:.1f} to {qokar.end:.1f}; chedaiin ring 3 {chedaiin.start:.1f} to {chedaiin.end:.1f}; between their middles {virtual.apart(qokar.middle, chedaiin.middle):.1f} degrees (across would be 180)")
    for item in under_171(wheel, opwheel.INNER, "middle"):
        if not opwheel.is_single(item.text):
            continue

        across = (item.middle + 180) % 360
        print(f"  ring 4 {item.text} at {item.middle:.1f}: across is {across:.1f}; from there to qokar {gap_to(qokar, across):.1f} degrees ({gap_to(qokar, across) / opwheel.PLACE:.1f} places), to chedaiin {gap_to(chedaiin, across):.1f} degrees ({gap_to(chedaiin, across) / opwheel.PLACE:.1f} places)")
    y_sign = next(item for item in under_171(wheel, opwheel.INNER, "middle") if item.text == "y")
    for said, by in (("its own ray", 0), ("a quarter on", 90), ("across", 180), ("a quarter back", 270)):
        print(f"  from the y under 171 of Q2, {said:<14} ({(y_sign.middle + by) % 360:6.1f}): to qokar {gap_to(qokar, (y_sign.middle + by) % 360):5.1f} degrees")

    print()
    print("## 5 the seams of the leaf f66r: every pair of neighbours in a line whose first word ends in an index sign")
    leaf = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    seams = [(GLYPHS.findall(one)[-1], GLYPHS.findall(other)[0]) for line in leaf for one, other in zip(line.words, line.words[1:]) if "?" not in one + other]
    print(f"  {len(leaf)} lines, {len(seams)} seams; the first line reads: {' '.join(leaf[0].words)}")
    for title, chosen in (("ring 4 signs s y l", finder), ("every sign under 171", everything)):
        mine = [(last, first) for last, first in seams if last in chosen]
        print(f"  {title}: {len(mine)} seams;  " + "  ".join(f"{said} {sum(any(first in starts[(quarter + step) % 4] for quarter in chosen[last]) for last, first in mine)}" for said, step in STEPS.items()))
        for last in chosen:
            own = [first for end, first in mine if end == last]
            tally = {first: own.count(first) for first in dict.fromkeys(own)}
            marks = {first: "".join("+" if any(first in starts[(quarter + step) % 4] for quarter in chosen[last]) else "-" for step in STEPS.values()) for first in tally}
            print(f"    after -{last} ({len(own)}): " + "  ".join(f"{first} {number} {marks[first]}" for first, number in sorted(tally.items(), key=lambda pair: -pair[1])))

    print()
    print("## 6 the columns of signs: the sign before a line as the last sign, the first glyph of the line as the start")
    first_of_paragraph = paragraph_starts("f66r")
    pairs_leaf = [(sign, line.words[0], number in first_of_paragraph) for number, (sign, line) in enumerate(zip(F66R_SIGNS, leaf))]
    column("f66r", pairs_leaf, everything, starts)
    column("f49v", f49v_pairs(), everything, starts)

    print()
    print(f"## 7 {SHUFFLES} wheels with the items of rings 1, 3 and 4 dealt anew among the places of their ring")
    rng = random.Random(SEED)
    drawn = verdict(wheel, TOP_B)
    print(f"  the drawn wheel, text B top 3, ring 4 signs: {drawn}")
    for title, rings in (("rings 1, 3, 4 dealt", opwheel.TEXT_RINGS), ("rings 1 and 3 dealt, ring 4 as drawn", (opwheel.OUTER, opwheel.THIRD))):
        clear = both = usable = 0
        gaps, shares = [], []
        for _ in range(SHUFFLES):
            dealt = opwheel.shuffled_wheel(rng, rings)
            found = verdict(dealt, TOP_B)
            if found["tried"] == 0:
                continue

            usable += 1
            gaps.append(found["gap"])
            shares.append(found["best"] / found["tried"])
            clear += found["gap"] >= drawn["gap"] and found["best"] / found["tried"] >= drawn["best"] / drawn["tried"]
            both += q_and_ch(dealt)
        gaps.sort()
        print(f"  {title}: {usable} wheels with some index sign; some step wins by {drawn['gap']} or more and with {drawn['best']}/{drawn['tried']} or more of its pairs on {clear}; the middle wheel has a gap of {gaps[len(gaps) // 2]}; some step reaches both the q after y and the ch after l (where y and l stand under 171) on {both}")


def under_171(wheel: virtual.Wheel, name: str, how: str) -> list[virtual.Standing]:
    row = wheel.standing(opwheel.ROW)
    return [item for quarter in range(4) for item in opwheel.under(wheel, name, row[quarter * 17 + 13], how)]


def index_signs(wheel: virtual.Wheel, how: str) -> dict[str, dict[str, list[int]]]:
    """
    The single signs that stand under 171 of the row, by ring: sign -> the quarters (from 0) where it does.
    """
    row = wheel.standing(opwheel.ROW)
    out: dict[str, dict[str, list[int]]] = {name: {} for name in opwheel.TEXT_RINGS}
    for name in opwheel.TEXT_RINGS:
        for quarter in range(4):
            for item in opwheel.under(wheel, name, row[quarter * 17 + 13], how):
                if opwheel.is_single(item.text) and quarter not in out[name].setdefault(item.text, []):
                    out[name][item.text].append(quarter)
    return out


def first_of(text: str) -> str:
    return text if text[0].isdigit() else GLYPHS.findall(text)[0]


def starts_by_quarter(wheel: virtual.Wheel, bounds: list[float]) -> list[dict[str, list[str]]]:
    starts: list[dict[str, list[str]]] = [{} for _ in range(4)]
    for name in opwheel.TEXT_RINGS:
        for item in wheel.standing(name):
            starts[opwheel.quarter_of(bounds, item.middle)].setdefault(first_of(item.text), []).append(item.text)
    return starts


def merged_ring4_first(signs: dict[str, dict[str, list[int]]]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = {}
    for name in (opwheel.INNER, opwheel.THIRD, opwheel.OUTER):
        for text, quarters in signs[name].items():
            if text in TOP_B and text not in out:
                out[text] = quarters
    return out


def merged_all(signs: dict[str, dict[str, list[int]]]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = {}
    for name in (opwheel.INNER, opwheel.THIRD, opwheel.OUTER):
        for text, quarters in signs[name].items():
            if text in TOP_B:
                out[text] = sorted(set(out.get(text, [])) | set(quarters))
    return out


def count(signs: dict[str, list[int]], starts: list[dict[str, list[str]]], table: dict[str, tuple[str, ...]], step: int) -> tuple[int, int]:
    hits = tried = 0
    for last, quarters in signs.items():
        for first in table.get(last, ()):
            tried += 1
            hits += any(first in starts[(quarter + step) % 4] for quarter in quarters)
    return hits, tried


def pairs(signs: dict[str, list[int]], starts: list[dict[str, list[str]]], step: int) -> tuple[int, int]:
    mine = [(last, first) for last, first in TASK if last in signs]
    return sum(any(first in starts[(quarter + step) % 4] for quarter in signs[last]) for last, first in mine), len(mine)


def gap_to(item: virtual.Standing, angle: float) -> float:
    return 0.0 if item.covers(angle) else min(virtual.apart(item.start, angle), virtual.apart(item.end, angle))


def paragraph_starts(page: str) -> set[int]:
    """
    The numbers (from 0) of the lines of a page that open a paragraph, read from the marks <%> of the transliteration.
    """
    found, number = set(), 0
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        if not re.match(rf"<{page}\.\d+,[^>]*P0>", raw):
            continue

        if "<%>" in raw:
            found.add(number)
        number += 1
    return found


def f49v_pairs() -> list[tuple[str, str, bool]]:
    out, pending = [], None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        found = re.match(r"<f49v\.\d+,[^>]*?([LP])0>\s+(.*)", raw)
        if not found:
            continue

        kind, text = found.groups()
        if kind == "L":
            pending = {"@192;": "r", "@140;": "c-turned", "@164;": "164"}.get(text.strip(), text.strip())
            continue

        opens = "<%>" in text
        word = re.sub(r"<[^>]*>|\{|\}|'", "", text)
        word = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", word).split(".")[0].split(",")[0]
        out.append((pending, word, opens))
    return out


def column(title: str, found: list[tuple[str, str, bool]], signs: dict[str, list[int]], starts: list[dict[str, list[str]]]) -> None:
    usable = [(sign, word, opens) for sign, word, opens in found if sign in signs or sign in ("k", "sh")]
    places = dict(signs) | {"k": [3], "sh": [2]}
    print(f"  {title}: {len(found)} lines, {len(usable)} whose sign stands under 171: " + " ".join(f"{sign}|{word}" for sign, word, _ in usable))
    for said, bare in (("the first glyph as written", False), ("the gallows before the first word of a paragraph taken off", True)):
        shown = []
        for name, step in STEPS.items():
            hits = 0
            for sign, word, opens in usable:
                glyphs = GLYPHS.findall(word)
                first = glyphs[1] if bare and opens and glyphs[0] in EXTRA_FIRST else glyphs[0]
                hits += any(first in starts[(quarter + step) % 4] for quarter in places[sign])
            shown.append(f"{name} {hits}/{len(usable)}")
        print(f"    {said}: " + "  ".join(shown))


def verdict(wheel: virtual.Wheel, table: dict[str, tuple[str, ...]]) -> dict[str, int | str]:
    """
    The count of the candidate on a wheel: the best step, its hits, the gap to the second best step.
    """
    bounds = opwheel.quarter_bounds(wheel)
    starts = starts_by_quarter(wheel, bounds)
    signs = {text: quarters for text, quarters in index_signs(wheel, "middle")[opwheel.INNER].items() if text in table}
    found = sorted(((count(signs, starts, table, step)[0], said) for said, step in STEPS.items()), reverse=True)
    tried = count(signs, starts, table, 0)[1]
    return {"step": found[0][1], "best": found[0][0], "tried": tried, "gap": found[0][0] - found[1][0], "signs": " ".join(f"{text}{''.join(str(quarter + 1) for quarter in quarters)}" for text, quarters in signs.items())}


def q_and_ch(wheel: virtual.Wheel) -> bool:
    """
    Whether one step reaches from every y under 171 a quarter with q and from every l under 171 a quarter with ch
    (ring 4 signs); False if y or l does not stand under 171.
    """
    bounds = opwheel.quarter_bounds(wheel)
    starts = starts_by_quarter(wheel, bounds)
    signs = index_signs(wheel, "middle")[opwheel.INNER]
    if "y" not in signs or "l" not in signs:
        return False

    return any(any("q" in starts[(quarter + step) % 4] for quarter in signs["y"]) and any("ch" in starts[(quarter + step) % 4] for quarter in signs["l"]) for step in range(4))


if __name__ == "__main__":
    main()
