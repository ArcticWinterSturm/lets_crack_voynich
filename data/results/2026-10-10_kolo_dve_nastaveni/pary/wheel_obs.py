"""
Observations on the wheel alone and on the sign column of the leaf, each with a count and a null.
They are looks, not procedures: nothing here is a held-out test.

  O1  do the marks that stand together in a mark group fall into classes? (glyphs linked when neighbours in a
      group; number of linked classes and size of the largest) Null: marks dealt anew among the mark places.
  O2  is a group a rewrite rule between the word before it and the word after it on the ring? (glyph
      substitutions between the two words that are a pair of neighbours of the group, either direction)
      Null: marks dealt anew among the mark places.
  O3  does a group frame its neighbours? (word after starts with the first glyph of the group; word after ends
      with the last; word before ends with a glyph of the group) Null: marks dealt anew among the mark places.
  O4  are two signs that follow each other inside one block of the leaf neighbours on the row, on ring4, or
      inside a mark group? Null: the signs of the leaf dealt anew among the lines.
  O5  how much alike are the lines of a block column by column with no decoding (glyphs in common minus the
      average over shuffled columns)? Null: words of the later line dealt among its columns.
  O6  which signs of the leaf stand on which part of the wheel.

Run: python3 wheel_obs.py wheel   (O1 to O4 and O6: the wheel and the sign column only)
     python3 wheel_obs.py lines   (O5: reads the text of all blocks, so it was run only after the procedures were frozen)
"""

from __future__ import annotations

import sys
import random
import common as c

DRAWS = 2000
SEED = 8852


def linked(wheel: c.Wheel, rings: tuple) -> tuple[int, int, list[set[str]]]:
    """
    Classes of glyphs linked by standing next to each other in a mark group: (number of classes, size of the largest, classes).
    Only glyphs of groups with at least two glyphs count.
    """
    parent: dict[str, str] = {}

    def root(glyph: str) -> str:
        while parent[glyph] != glyph:
            parent[glyph] = parent[parent[glyph]]
            glyph = parent[glyph]
        return glyph

    for ring in rings:
        for group in wheel.groups(ring):
            signs = group["glyphs"]
            if len(signs) < 2:
                continue

            for glyph in signs:
                parent.setdefault(glyph, glyph)
            for at in range(len(signs) - 1):
                parent[root(signs[at])] = root(signs[at + 1])
    classes: dict[str, set[str]] = {}
    for glyph in parent:
        classes.setdefault(root(glyph), set()).add(glyph)
    found = sorted(classes.values(), key=lambda one: (-len(one), sorted(one)))
    return len(found), len(found[0]) if found else 0, found


def rewrites(wheel: c.Wheel, rings: tuple) -> tuple[int, list[str]]:
    hits, shown = 0, []
    for ring in rings:
        items = wheel.rings[ring]
        for group in wheel.groups(ring):
            signs = group["glyphs"]
            before = items[(group["marks"][0] - 1) % len(items)]
            if len(signs) < 2 or before["kind"] != "word" or not group["after"]:
                continue

            pairs = {(signs[at], signs[at + 1]) for at in range(len(signs) - 1)}
            pairs |= {(later, earlier) for earlier, later in pairs}
            after = items[group["after"][0]]
            for one, other in c.aligned(c.glyphs(before["text"]), c.glyphs(after["text"])):
                if one and other and one != other and (one, other) in pairs:
                    hits += 1
                    shown.append(f"ring{ring}: {before['text']} [{' '.join(group['signs'])}] {after['text']}: {one}>{other}")
    return hits, shown


def frames(wheel: c.Wheel, rings: tuple) -> tuple[int, int, int, int, list[str]]:
    starts = ends = closes = groups = 0
    shown = []
    for ring in rings:
        items = wheel.rings[ring]
        for group in wheel.groups(ring):
            signs = group["glyphs"]
            groups += 1
            if group["after"]:
                after = c.glyphs(items[group["after"][0]]["text"])
                if after[0] == signs[0]:
                    starts += 1
                    shown.append(f"ring{ring}: [{' '.join(group['signs'])}] {''.join(after)} starts with {signs[0]}")
                if after[-1] == signs[-1]:
                    ends += 1
                    shown.append(f"ring{ring}: [{' '.join(group['signs'])}] {''.join(after)} ends with {signs[-1]}")
            before = items[(group["marks"][0] - 1) % len(items)]
            if before["kind"] == "word" and c.glyphs(before["text"])[-1] in signs:
                closes += 1
                shown.append(f"ring{ring}: {before['text']} [{' '.join(group['signs'])}] ends with a glyph of the group")
    return starts, ends, closes, groups, shown


def dealt_marks(rng: random.Random) -> c.Wheel:
    """
    Marks of ring1 and ring3 dealt anew among their mark places; the words stay.
    """
    rings = dict(c.RINGS)
    for ring in (1, 3):
        marks = [item["text"] for item in c.RINGS[ring] if item["kind"] == "mark"]
        rng.shuffle(marks)
        left = iter(marks)
        rings[ring] = [{**item, "text": next(left)} if item["kind"] == "mark" else item for item in c.RINGS[ring]]
    return c.Wheel(rings, c.ROW)


def neighbours(wheel: c.Wheel) -> dict[str, set[frozenset]]:
    row = [c.canon(cell["sign"]) for cell in wheel.row[:17]]
    ring4 = [c.canon(item["text"]) for item in wheel.rings[4]]
    found = {
        "row": {frozenset((row[at], row[(at + 1) % 17])) for at in range(17)},
        "ring4": {frozenset((ring4[at], ring4[(at + 1) % len(ring4)])) for at in range(len(ring4))},
        "group": set(),
    }
    for ring in (1, 3):
        for group in wheel.groups(ring):
            signs = group["glyphs"]
            found["group"] |= {frozenset((signs[at], signs[at + 1])) for at in range(len(signs) - 1)}
    return found


def followers(blocks: list[dict]) -> list[frozenset]:
    return [frozenset((c.canon(block["lines"][at]["sign"]), c.canon(block["lines"][at + 1]["sign"]))) for block in blocks for at in range(len(block["lines"]) - 1)]


def main() -> None:
    wheel = c.Wheel()
    rng = random.Random(SEED)
    if sys.argv[1:] == ["lines"]:
        lines(rng)
        return

    print("O1 classes of marks linked inside mark groups")
    for rings in ((1,), (3,), (1, 3)):
        count, largest, classes = linked(wheel, rings)
        types = sum(len(one) for one in classes)
        draws = [linked(dealt_marks(rng), rings)[:2] for _ in range(DRAWS)]
        print(f"  rings {rings}: {types} glyphs in {count} classes, largest {largest}: " + " | ".join(" ".join(sorted(one)) for one in classes))
        print(f"     null: at least {count} classes in {sum(draw[0] >= count for draw in draws) / DRAWS:.4f} of {DRAWS} deals; largest class at most {largest} in {sum(draw[1] <= largest for draw in draws) / DRAWS:.4f}; mean classes {sum(draw[0] for draw in draws) / DRAWS:.2f}, mean largest {sum(draw[1] for draw in draws) / DRAWS:.2f}")

    print("O2 a group as a rewrite rule between the word before and the word after it")
    for rings in ((1,), (3,), (1, 3)):
        hits, shown = rewrites(wheel, rings)
        draws = [rewrites(dealt_marks(rng), rings)[0] for _ in range(DRAWS)]
        print(f"  rings {rings}: {hits} hits; null mean {sum(draws) / DRAWS:.2f}, share of deals with at least as many {sum(draw >= hits for draw in draws) / DRAWS:.4f}")
        for line in shown:
            print("     ", line)

    print("O3 a group and the ends of its neighbours")
    for rings in ((1,), (3,), (1, 3)):
        starts, ends, closes, groups, shown = frames(wheel, rings)
        draws = [frames(dealt_marks(rng), rings)[:3] for _ in range(DRAWS)]
        print(f"  rings {rings}, {groups} groups: word after starts with the first glyph of the group {starts} (null mean {sum(draw[0] for draw in draws) / DRAWS:.2f}, share {sum(draw[0] >= starts for draw in draws) / DRAWS:.4f}); word after ends with the last glyph {ends} (null mean {sum(draw[1] for draw in draws) / DRAWS:.2f}, share {sum(draw[1] >= ends for draw in draws) / DRAWS:.4f}); word before ends with a glyph of the group {closes} (null mean {sum(draw[2] for draw in draws) / DRAWS:.2f}, share {sum(draw[2] >= closes for draw in draws) / DRAWS:.4f})")
        for line in shown:
            print("     ", line)

    print("O4 signs that follow each other inside a block of the leaf, as neighbours on the wheel")
    known = neighbours(wheel)
    for name, blocks in (("transcript where it exists, project elsewhere", c.leaf()), ("project", c.project_leaf())):
        pairs = followers(blocks)
        print(f"  reading: {name}; {len(pairs)} pairs of signs")
        for where, sets in known.items():
            real = [pair for pair in pairs if pair in sets]
            draws = [sum(pair in sets for pair in followers(c.dealt_signs(blocks, rng))) for _ in range(DRAWS)]
            print(f"     neighbours on {where}: {len(real)} ({', '.join(' '.join(sorted(pair)) for pair in real) or '-'}); null mean {sum(draws) / DRAWS:.2f}, share of deals with at least as many {sum(draw >= len(real) for draw in draws) / DRAWS:.4f}")

    print("O6 where the signs of the leaf stand on the wheel")
    groups = {glyph for ring in (1, 3) for group in wheel.groups(ring) for glyph in group["glyphs"]}
    for sign in dict.fromkeys(c.sign_column(c.project_leaf())):
        print(f"  {sign:4} row {len(wheel.outer_places(sign))}  ring4 {len(wheel.inner_places(sign))}  mark of ring1 {sum(item['kind'] == 'mark' and c.canon(sign) in c.glyphs(item['text']) for item in c.RINGS[1])}  mark of ring3 {sum(item['kind'] == 'mark' and c.canon(sign) in c.glyphs(item['text']) for item in c.RINGS[3])}  in a group {c.canon(sign) in groups}  lines {c.sign_column(c.project_leaf()).count(sign)}")


def lines(rng: random.Random) -> None:
    print("O5 lines of one block, column by column, no decoding: glyphs in common minus the average over shuffled columns")
    everything = c.leaf()
    design, held, rest = c.split(everything)
    for name, blocks in (("design (rary, qor)", design), ("held-out transcript", held), ("held-out project only", rest), ("all", everything)):
        made = [[[float(c.lcs(one, other)) for other in second["cols"]] for one in first["cols"]] for _, first, second in c.line_pairs(blocks)]
        real = sum(c.excess(one) for one in made)
        columns = sum(min(len(one), len(one[0])) for one in made)
        draws = [sum(c.shuffled_excess(one, rng) for one in made) for _ in range(DRAWS)]
        same = sum(first["cols"][at] == second["cols"][at] for _, first, second in c.line_pairs(blocks) for at in range(min(len(first["cols"]), len(second["cols"]))))
        print(f"  {name}: {len(made)} pairs of lines, {columns} columns, identical words in one column {same}, excess {real:.2f} glyphs; share of shuffles with at least as much {sum(draw >= real - 1e-9 for draw in draws) / DRAWS:.4f}")
    for block, first, second in c.line_pairs(everything):
        if first["sign"] == second["sign"]:
            same = sum(first["cols"][at] == second["cols"][at] for at in range(min(len(first["cols"]), len(second["cols"]))))
            print(f"  block {block['word']} has the sign {first['sign']} before both lines {first['locus']} and {second['locus']}: identical words in one column {same} of {min(len(first['cols']), len(second['cols']))}")


if __name__ == "__main__":
    main()
