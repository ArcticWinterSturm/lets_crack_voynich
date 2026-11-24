"""
Which ring and quarter gives the FIRST piece of the words of a line of f66r, the endings -eody : -edy per line, and
whether these, and the profile of probe A (column_where), change with the sign of the column more than chance;
every number about rings also on dealt wheels.

Question  (from the neighbouring line "cut by count": a step that writes line 5 breaks on the next lines mostly on
          the first piece) Is the ring (1 or 3) and quarter of the first piece a property of the line that the
          sign of the column sets?
First     the first pieces of a word: every prefix that is a piece of the envelope and from which a whole
          decomposition goes on, any variant ("all"), or only the first pieces of the decompositions of fewest
          pieces ("fewest"). A word is r1 (some first piece stands on ring 1, none only on ring 3), r3 (only ring
          3), both, or none (first pieces only on the row or ring 4, or no decomposition). Quarters: the quarter
          of the row the place lies over in the drawn position, the word's weight spread over its first places
          on rings 1 and 3.
Endings   per line the words ending -eody against -edy (letters of the wheel; sh and ch one letter each).
Profile   the 12-cell profile of probe A over every decomposition, and the jump into each line minus the jump
          expected from the sizes of the two lines (words shuffled between lines).
Tests     (1) the mean change into the lines with a special sign (169, x, 172, 195) and into the block starts;
          null: the column dealt over the lines in another order (the 34 signs permuted over their positions:
          the special lines move), DRAWS times; (2) lines with the same sign against lines with different signs
          (mean distance of pairs), the same null.
Dealt     the same numbers on the wheel dealt (box.wheel.dealt_items.dealt_rings, rings 1, 3, 4) matched (an item
          only onto a place of an item with as many signs, within its ring: which ring holds a piece does not
          change, only where) and matched pooled (across rings 1, 3, 4: the ring changes too), SEEDS each.
Axes      both assignments (order, height). Source: his reading (box.sources.f66r.lines), the wheel box.sources.wheel.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/column_first.py
"""

from __future__ import annotations

import random
import statistics

import column_common as common
from box.wheel import envelope
from box.wheel import dealt_items
from box.sources import wheel as wheel_data

DRAWS = 2000
SEEDS = 20
SHUFFLES = 300
CATEGORIES = ("r1", "r3", "both", "none")
CELLS = tuple((ring, quarter) for ring in common.OUTPUT_RINGS for quarter in (1, 2, 3, 4))


def main() -> None:
    words = [[[(v.letters, v.edges) for v in env.variants] for env in line] for line in common.envelopes()]
    drawn = locations_of(envelope.index())
    print("######## DRAWN wheel, per line")
    for assignment in ("order", "height"):
        print_table(assignment, words, drawn)

    print("\n######## f AND p")
    fp_on_wheel()
    for assignment in ("order", "height"):
        fp_by_line(assignment, words)

    endings = [ending_share(line) for line in words]
    print("\n######## TESTS")
    rng = random.Random(1124)
    true_column = tuple(sign.text for sign in common.column_signs())
    columns = [tuple(rng.sample(true_column, len(true_column))) for _ in range(DRAWS)]
    dealt = {f"matched {seed}": locations_of(dealt_index(seed, pooled=False)) for seed in range(SEEDS)}
    pooled = {f"pooled {seed}": locations_of(dealt_index(seed, pooled=True)) for seed in range(SEEDS)}

    wheels = {"drawn": drawn, **dealt, **pooled}
    features = {
        mode: {name: line_features(words, found, mode) for name, found in wheels.items()} for mode in ("all", "fewest")
    }
    excess = {name: jump_excess(words, found, random.Random(1)) for name, found in wheels.items()}
    for assignment in ("order", "height"):
        print(f"\n== assignment {assignment}")
        for mode in ("all", "fewest"):
            for feature in ("first ring", "first quarter"):
                report(
                    f"{feature} ({mode})",
                    assignment,
                    {name: [f[feature] for f in lines] for name, lines in features[mode].items()},
                    columns,
                    tv,
                )
        report("ending -eody share", assignment, {"drawn": endings}, columns, absolute)
        report_jumps("profile jump excess (probe A)", assignment, excess, columns)


def locations_of(index: dict) -> dict[tuple[str, ...], tuple[tuple[int, int], ...]]:
    """Piece to the (ring, quarter) of every place it stands at."""
    return {piece: tuple((loc.ring, loc.quarter) for loc in locations) for piece, locations in index.items()}


def dealt_index(seed: int, pooled: bool) -> dict:
    """The envelope index (rings 1 to 4) over a wheel whose rings 1, 3, 4 are dealt matched (see the module)."""
    drawn = {ring: tuple(wheel_data.glyphs(ring)) for ring in dealt_items.DEALT_RINGS}
    rings = dealt_items.dealt_rings(drawn, random.Random(seed), pooled=pooled, matched=True)
    rings[2] = tuple(wheel_data.glyphs(2))
    quarters = wheel_data.geometry().quarters
    found: dict = {}
    for ring in sorted(rings):
        for item in rings[ring]:
            for reading in envelope.item_readings(item):
                envelope.add_runs(found, item, reading, quarters)
    return {piece: tuple(places.values()) for piece, places in found.items()}


def first_places(variants, where: dict, mode: str) -> set[tuple[int, int]]:
    """The (ring, quarter) of every first piece of a word (see the module)."""
    out: set[tuple[int, int]] = set()
    for letters, edges in variants:
        least = fewest_to_end(letters, edges)
        if least[0] is None:
            continue
        for end in edges[0]:
            if least[end] is None or (mode == "fewest" and least[end] + 1 != least[0]):
                continue
            out.update(where.get(letters[:end], ()))
    return out


def fewest_to_end(letters, edges) -> list[int | None]:
    size = len(letters)
    least: list[int | None] = [None] * (size + 1)
    least[size] = 0
    for start in range(size - 1, -1, -1):
        options = [least[end] + 1 for end in edges[start] if least[end] is not None]
        least[start] = min(options) if options else None
    return least


def category(places: set[tuple[int, int]]) -> str:
    rings = {ring for ring, _ in places}
    if 1 in rings and 3 in rings:
        return "both"
    return "r1" if 1 in rings else "r3" if 3 in rings else "none"


def line_features(words, where: dict, mode: str) -> list[dict]:
    out = []
    for line in words:
        counts = dict.fromkeys(CATEGORIES, 0.0)
        quarters = [0.0] * 4
        for variants in line:
            places = first_places(variants, where, mode)
            counts[category(places)] += 1
            on13 = [q for ring, q in places if ring in (1, 3)]
            for q in on13:
                quarters[q - 1] += 1 / len(on13)
        total = sum(quarters) or 1.0
        out.append(
            {
                "first ring": [counts[c] / len(line) for c in CATEGORIES],
                "first quarter": [q / total for q in quarters],
                "counts": counts,
            }
        )
    return out


def ending_share(line) -> float | None:
    eody = edy = 0
    for variants in line:
        letters = variants[0][0]
        if letters[-4:] == ("e", "o", "d", "y"):
            eody += 1
        elif letters[-3:] == ("e", "d", "y"):
            edy += 1
    return None if eody + edy == 0 else eody / (eody + edy)


def tv(a, b) -> float:
    return sum(abs(x - y) for x, y in zip(a, b)) / 2


def absolute(a, b) -> float | None:
    return None if a is None or b is None else abs(a - b)


def special_lines(assignment: str, column: tuple[str, ...]) -> frozenset[int]:
    out = set()
    for position, sign in enumerate(common.column_signs()):
        line = sign.order_line if assignment == "order" else sign.height_line
        if line is not None and column[position] in common.SPECIAL:
            out.add(line)
    return frozenset(out)


def line_signs(assignment: str, column: tuple[str, ...]) -> dict[int, tuple[str, ...]]:
    out: dict[int, list[str]] = {line: [] for line in range(1, common.LINES + 1)}
    for position, sign in enumerate(common.column_signs()):
        line = sign.order_line if assignment == "order" else sign.height_line
        if line is not None:
            out[line].append(column[position])
    return {line: tuple(found) for line, found in out.items()}


def change_into(values: list, lines: frozenset[int], distance) -> float | None:
    found = [distance(values[line - 2], values[line - 1]) for line in sorted(lines) if line >= 2]
    found = [f for f in found if f is not None]
    return statistics.mean(found) if found else None


def same_sign_gap(values: list, assignment: str, column: tuple[str, ...], distance) -> float | None:
    """Mean distance of pairs of lines with different signs minus that of pairs with the same sign (lines with one sign)."""
    signs = line_signs(assignment, column)
    single = [line for line in signs if len(signs[line]) == 1]
    same, other = [], []
    for k, a in enumerate(single):
        for b in single[k + 1 :]:
            d = distance(values[a - 1], values[b - 1])
            if d is not None:
                (same if signs[a] == signs[b] else other).append(d)
    if not same or not other:
        return None
    return statistics.mean(other) - statistics.mean(same)


def report(title: str, assignment: str, by_wheel: dict[str, list], columns: list[tuple[str, ...]], distance) -> None:
    true_column = tuple(sign.text for sign in common.column_signs())
    values = by_wheel["drawn"]
    observed = change_into(values, special_lines(assignment, true_column), distance)
    null = [x for x in (change_into(values, special_lines(assignment, c), distance) for c in columns) if x is not None]
    blocks = change_into(values, common.block_starts(assignment) - {1}, distance)
    inside = change_into(values, frozenset(range(2, common.LINES + 1)) - common.block_starts(assignment), distance)
    gap = same_sign_gap(values, assignment, true_column, distance)
    gaps = [x for x in (same_sign_gap(values, assignment, c, distance) for c in columns) if x is not None]
    print(f"\n-- {title}")
    print(
        f"   into special lines {observed:.3f}; column in other order: mean {statistics.mean(null):.3f}, p(larger) {p_larger(observed, null):.3f}, p(smaller) {p_larger(-observed, [-x for x in null]):.3f}"
    )
    print(f"   into block starts {blocks:.3f}, inside blocks {inside:.3f}")
    print(
        f"   same sign closer by {gap:+.3f} (different minus same); other order: mean {statistics.mean(gaps):+.3f}, p(larger) {p_larger(gap, gaps):.3f}"
    )
    dealt = {name: v for name, v in by_wheel.items() if name != "drawn"}
    if dealt:
        for kind in ("matched", "pooled"):
            found = [
                change_into(v, special_lines(assignment, true_column), distance)
                for name, v in dealt.items()
                if name.startswith(kind)
            ]
            gaps = [
                same_sign_gap(v, assignment, true_column, distance)
                for name, v in dealt.items()
                if name.startswith(kind)
            ]
            print(
                f"   dealt {kind} ({len(found)} wheels): into special lines mean {statistics.mean(found):.3f} (range {min(found):.3f} to {max(found):.3f}); same-sign gap mean {statistics.mean(gaps):+.3f}"
            )


def report_jumps(
    title: str, assignment: str, by_wheel: dict[str, dict[int, float]], columns: list[tuple[str, ...]]
) -> None:
    true_column = tuple(sign.text for sign in common.column_signs())
    excess = by_wheel["drawn"]
    observed = statistics.mean(excess[line] for line in special_lines(assignment, true_column) if line >= 2)
    null = [
        statistics.mean(excess[line] for line in special_lines(assignment, c) if line >= 2)
        for c in columns
        if special_lines(assignment, c) - {1}
    ]
    print(f"\n-- {title}")
    print(
        f"   into special lines {observed:+.3f}; column in other order: mean {statistics.mean(null):+.3f}, p(smaller) {p_larger(-observed, [-x for x in null]):.3f}"
    )
    for kind in ("matched", "pooled"):
        found = [
            statistics.mean(v[line] for line in special_lines(assignment, true_column) if line >= 2)
            for name, v in by_wheel.items()
            if name.startswith(kind)
        ]
        print(
            f"   dealt {kind} ({len(found)} wheels): into special lines mean {statistics.mean(found):+.3f} (range {min(found):+.3f} to {max(found):+.3f}); drawn below all: {sum(f > observed for f in found)} of {len(found)}"
        )


def p_larger(observed: float, null: list[float]) -> float:
    return (1 + sum(x >= observed for x in null)) / (1 + len(null))


def jump_excess(words, where: dict, rng: random.Random) -> dict[int, float]:
    """Probe A's jump into every line minus its expectation from the sizes of the lines (all decompositions)."""
    profiles = [[p for p in (profile(v, where) for v in line) if p is not None] for line in words]
    observed = {line: tv(mean(profiles[line - 2]), mean(profiles[line - 1])) for line in range(2, common.LINES + 1)}
    pool = [p for line in profiles for p in line]
    sizes = [len(line) for line in profiles]
    total = dict.fromkeys(observed, 0.0)
    for _ in range(SHUFFLES):
        rng.shuffle(pool)
        at, shuffled = 0, []
        for size in sizes:
            shuffled.append(mean(pool[at : at + size]))
            at += size
        for line in total:
            total[line] += tv(shuffled[line - 2], shuffled[line - 1])
    return {line: observed[line] - total[line] / SHUFFLES for line in observed}


def profile(variants, where: dict) -> list[float] | None:
    """A word over the 12 cells (ring 1, 3, 4 x quarter), every decomposition, each letter spread over its places."""
    mass = dict.fromkeys(CELLS, 0.0)
    for letters, edges in variants:
        size = len(letters)
        back = [0] * (size + 1)
        back[size] = 1
        for start in range(size - 1, -1, -1):
            back[start] = sum(back[end] for end in edges[start])
        front = [0] * (size + 1)
        front[0] = 1
        for start in range(size):
            if not front[start]:
                continue
            for end in edges[start]:
                if not back[end]:
                    continue
                front[end] += front[start]
                places = where.get(letters[start:end], ())
                if not places:
                    continue
                share = front[start] * back[end] * (end - start) / len(places)
                for cell in places:
                    if cell in mass:
                        mass[cell] += share
    total = sum(mass.values())
    return None if total == 0 else [mass[cell] / total for cell in CELLS]


def mean(found: list[list[float]]) -> list[float]:
    return [sum(p[k] for p in found) / len(found) for k in range(len(CELLS))]


def fp_on_wheel() -> None:
    """Every item of rings 1 to 4 and the centre that holds f or p, with the quarter of the row its middle lies over."""
    quarters = wheel_data.geometry().quarters
    rings = {ring: wheel_data.items(ring) for ring in (1, 2, 3, 4)}
    rings[wheel_data.CENTRE_RING] = wheel_data.centre()
    for letter in ("f", "p"):
        found = []
        for ring, items in rings.items():
            for item in items:
                if letter in item.text.replace("@", ""):
                    middle = (item.start + ((item.end - item.start) % 360) / 2) % 360
                    found.append(f"r{ring}:{item.text}@q{envelope.quarter_of(middle, quarters)}")
        print(f"items with {letter}: {' '.join(found)}")


def has(letters: tuple[str, ...], letter: str) -> bool:
    return any(letter in unit for unit in letters)


def fp_by_line(assignment: str, words) -> None:
    """Words with f and with p per line; lines with the sign f / p of the column against the others, first lines of paragraphs apart."""
    signs = common.signs_of_line(assignment)
    paragraphs = common.paragraph_of()
    firsts = {1} | {line for line in range(2, common.LINES + 1) if paragraphs[line - 1] != paragraphs[line - 2]}
    print(
        f"\n== assignment {assignment}: words with f / with p per line (any variant; a bench cfh, cph counts); * first line of a paragraph"
    )
    row = []
    counts = {}
    for line in range(1, common.LINES + 1):
        f = sum(any(has(v[0], "f") for v in variants) for variants in words[line - 1])
        p = sum(any(has(v[0], "p") for v in variants) for variants in words[line - 1])
        counts[line] = (f, p, len(words[line - 1]))
        sign = ",".join(s.text.replace("@", "").replace(";", "") for s in signs[line]) or "-"
        row.append(f"{line}{'*' if line in firsts else ''}[{sign}] {f}/{p}/{len(words[line - 1])}")
    print("   " + "  ".join(row))
    for letter, k in (("f", 0), ("p", 1)):
        marked = [line for line in counts if line not in firsts and letter in [s.text for s in signs[line]]]
        rest = [line for line in counts if line not in firsts and line not in marked]
        first_marked = [line for line in firsts if letter in [s.text for s in signs[line]]]
        print(
            f"   not first lines: sign {letter} on lines {marked}: {sum(counts[l][k] for l in marked)} of {sum(counts[l][2] for l in marked)} words with {letter} ({word_share(counts, marked, k):.3f}); other lines {sum(counts[l][k] for l in rest)} of {sum(counts[l][2] for l in rest)} ({word_share(counts, rest, k):.3f})"
        )
        print(
            f"   first lines {sorted(firsts)}: with {letter} {sum(counts[l][k] for l in firsts)} of {sum(counts[l][2] for l in firsts)} ({word_share(counts, sorted(firsts), k):.3f}); of them with the sign {letter}: {first_marked}"
        )


def word_share(counts: dict[int, tuple[int, int, int]], lines: list[int], k: int) -> float:
    return sum(counts[line][k] for line in lines) / max(1, sum(counts[line][2] for line in lines))


def print_table(assignment: str, words, where: dict) -> None:
    signs = common.signs_of_line(assignment)
    blocks = common.block_starts(assignment)
    by_mode = {mode: line_features(words, where, mode) for mode in ("all", "fewest")}
    print(
        f"\n== assignment {assignment}  (first piece: words r1 / r3 only / both / none; quarters q1..q4 of first places on rings 1, 3)"
    )
    print(
        "line sign   B | all: r1 r3 bo no | q1   q2   q3   q4  | fewest: r1 r3 bo no | q1   q2   q3   q4  | -eody:-edy"
    )
    for line in range(1, common.LINES + 1):
        sign = ",".join(s.text.replace("@", "").replace(";", "") for s in signs[line]) or "-"
        cells = []
        for mode in ("all", "fewest"):
            f = by_mode[mode][line - 1]
            cells.append(
                " ".join(f"{int(f['counts'][c]):>2}" for c in CATEGORIES)
                + " | "
                + " ".join(f"{q:.2f}" for q in f["first quarter"])
            )
        eody = sum(v[0][0][-4:] == ("e", "o", "d", "y") for v in words[line - 1])
        edy = sum(v[0][0][-3:] == ("e", "d", "y") and v[0][0][-4:] != ("e", "o", "d", "y") for v in words[line - 1])
        print(
            f"{line:>3}  {sign:<6}{'B' if line in blocks else ' '} |      {cells[0]} |         {cells[1]} | {eody}:{edy}"
        )


if __name__ == "__main__":
    main()
