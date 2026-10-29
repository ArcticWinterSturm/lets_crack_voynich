"""
Planted control: a synthetic leaf written by one of the literal ways on the real wheel, then the same search.

Writing: every block gets a secret text, one unit per word place of its columns. A line is written word by
word: among words of the book (language B, forms written three times and more, drawn by how often they are
written) the scribe takes one whose unit under the setting of that line is the unit of the text. With
probability ERROR he takes any word instead (a slip); when no word fits in TRIES draws he also takes any
word. Signs, block words and the number of words in every column are those of the real leaf. Lines whose
sign the way cannot set (s, sh, air ...) are written from random words.

Search, as on the real leaf: all 53 variants on the design blocks (rary, qor), three nulls, the best by the
worst of the three shares is frozen and run on the other blocks.
Found = the three null shares of the frozen variant on the held-out blocks are all at most 0.01, that is the
search ends in a hit on a leaf that holds a cipher of this family; printed too is how often the frozen
variant has the planted way, sign and direction.

Two ways of writing:
  first  the scribe writes so that the reading rule of the family (first occurrence of the sign on ring 4)
         gives the unit back; the secret text uses only units that every settable line of the block can write.
  any    harder and closer to a real disc (only for way A, sign last, direction out): the text is any of the
         17 row signs; the scribe finds it in the row in any of the four quarters and writes a word that ends
         in the ring-4 item under it. Ring 4 repeats l five times, y and s three times, so the reading rule
         of the family gets the unit back only when he happened to use the first one.

Also printed: the co-repeat test without the wheel (last sign, null a) on the held-out blocks of the synthetic leaf.

Run: python3 planted.py <way/sign/direction/geometry> [leaves] [draws] [first|any]
"""

from __future__ import annotations

import csv
import sys
import zlib
import random
from common import all_blocks, DESIGN
from wheel import Wheel, PLACE
from ways import variants, name, units, decoded, agreements, score, line_words, paired, word_sign, turn_for
from battery import null_a, dealt_variant
from likeness import TOKENS

ERROR = 0.15
TRIES = 300
SEARCH = ("all",) if "all" in sys.argv else ("first",)


def pool() -> tuple[list[str], list[int]]:
    counts: dict[str, int] = {}
    with TOKENS.open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["language"] != "B" or row["kind"] != "P" or "?" in row["written"] or not row["written"] or row["page"] in ("f66r", "f57v"):
                continue

            counts[row["written"]] = counts.get(row["written"], 0) + 1
    kept = {word: count for word, count in counts.items() if count >= 3 and word.isalpha()}
    return list(kept), list(kept.values())


def written(wheel: Wheel, variant: dict, rng: random.Random, words: list[str], weights: list[int]) -> tuple[list[dict], dict]:
    """
    The synthetic leaf in the shape of all_blocks(), and how it went.
    """
    leaf = []
    slips = forced = placed = unset = 0
    for block in all_blocks():
        widest = [max(len(line["columns"][column]) if column < len(line["columns"]) else 0 for line in block["lines"]) for column in range(max(len(line["columns"]) for line in block["lines"]))]
        new_lines = []
        signs = [line["sign"] for line in block["lines"]]
        settable = []
        for at, line in enumerate(block["lines"]):
            other = signs[(at + 1) % len(signs)] if len(signs) > 1 else None
            probe = units(wheel, variant, line["sign"], [(0, word) for word in rng.choices(words, weights, k=40)], other)
            settable.append(sum(unit is not None for unit in probe) >= 5)
        reach = None
        for at, line in enumerate(block["lines"]):
            if not settable[at]:
                continue

            other = signs[(at + 1) % len(signs)] if len(signs) > 1 else None
            seen = {unit for unit in units(wheel, {**variant, "way": "A" if variant["way"] in ("C", "F") else variant["way"]}, line["sign"], [(0, word) for word in rng.choices(words, weights, k=400)], other) if unit is not None}
            reach = seen if reach is None else (reach & seen)
        alphabet = sorted(reach, key=str) if reach else []
        text = [[rng.choice(alphabet) if alphabet else None for _ in range(width)] for width in widest]
        for at, line in enumerate(block["lines"]):
            other = signs[(at + 1) % len(signs)] if len(signs) > 1 else None
            so_far: list[tuple[int, str]] = []
            new_columns = []
            for column, cell in enumerate(line["columns"]):
                new_cell = []
                for position in range(len(cell)):
                    target = text[column][position]
                    choice = None
                    if not settable[at] or target is None:
                        unset += 1
                    elif rng.random() < ERROR:
                        slips += 1
                    else:
                        for candidate in rng.choices(words, weights, k=TRIES):
                            if units(wheel, variant, line["sign"], so_far + [(column, candidate)], other)[-1] == target:
                                choice = candidate
                                break
                        if choice is None:
                            forced += 1
                        else:
                            placed += 1
                    if choice is None:
                        choice = rng.choices(words, weights, k=1)[0]
                    so_far.append((column, choice))
                    new_cell.append(choice)
                new_columns.append(new_cell)
            new_lines.append({"sign": line["sign"], "columns": new_columns})
        leaf.append({"word": block["word"], "source": block["source"], "lines": new_lines})
    return leaf, {"placed": placed, "slips": slips, "forced": forced, "unset": unset}


def written_any(wheel: Wheel, variant: dict, rng: random.Random, words: list[str], weights: list[int]) -> tuple[list[dict], dict]:
    """
    The harder leaf: any of the four copies of the row sign, so repeated ring-4 signs are homophones.
    """
    geometry = variant["geometry"]
    by_ending: dict[str, tuple[list[str], list[int]]] = {}
    for word, weight in zip(words, weights):
        ending = word_sign(word, "last", "out")
        by_ending.setdefault(ending, ([], []))
        by_ending[ending][0].append(word)
        by_ending[ending][1].append(weight)
    leaf = []
    slips = forced = placed = unset = first_one = 0
    for block in all_blocks():
        widest = [max(len(line["columns"][column]) if column < len(line["columns"]) else 0 for line in block["lines"]) for column in range(max(len(line["columns"]) for line in block["lines"]))]
        text = [[rng.randrange(17) for _ in range(width)] for width in widest]
        new_lines = []
        for line in block["lines"]:
            turn = turn_for(wheel, geometry, line["sign"])
            new_columns = []
            for column, cell in enumerate(line["columns"]):
                new_cell = []
                for position in range(len(cell)):
                    choice = None
                    if turn is None:
                        unset += 1
                    elif rng.random() < ERROR:
                        slips += 1
                    else:
                        place = text[column][position]
                        under = [wheel.under_row(geometry, "ring4", quarter * 17 + place, turn) for quarter in range(4)]
                        options = sorted({item for item in under if item is not None and wheel.text("ring4", item) in by_ending})
                        if options:
                            item = rng.choice(options)
                            pool_words, pool_weights = by_ending[wheel.text("ring4", item)]
                            choice = rng.choices(pool_words, pool_weights, k=1)[0]
                            placed += 1
                            first_one += wheel.first("ring4", wheel.text("ring4", item)) == item
                        else:
                            forced += 1
                    if choice is None:
                        choice = rng.choices(words, weights, k=1)[0]
                    new_cell.append(choice)
                new_columns.append(new_cell)
            new_lines.append({"sign": line["sign"], "columns": new_columns})
        leaf.append({"word": block["word"], "source": block["source"], "lines": new_lines})
    return leaf, {"placed": placed, "slips": slips, "forced": forced, "unset": unset, "first_one": first_one}


def written_in_any(wheel: Wheel, variant: dict, rng: random.Random, words: list[str], weights: list[int]) -> tuple[list[dict], dict]:
    """
    Direction in, any copy: the text is made of items of ring 4. The scribe finds the item on ring 4
    (any place where it stands), takes a row sign whose middle stands over it and that a word can end
    with, and writes a word ending in that row sign. The secret text uses only items that every
    settable line of the block can write.
    """
    geometry = variant["geometry"]
    by_ending: dict[str, tuple[list[str], list[int]]] = {}
    for word, weight in zip(words, weights):
        ending = word_sign(word, "last", "in")
        if ending in PLACE:
            by_ending.setdefault(ending, ([], []))
            by_ending[ending][0].append(word)
            by_ending[ending][1].append(weight)
    cell_sign = {cell: sign for sign, place in PLACE.items() if sign in by_ending for cell in range(place, 68, 17)}
    leaf = []
    slips = forced = placed = unset = 0
    for block in all_blocks():
        widest = [max(len(line["columns"][column]) if column < len(line["columns"]) else 0 for line in block["lines"]) for column in range(max(len(line["columns"]) for line in block["lines"]))]
        tables = []
        for line in block["lines"]:
            turn = turn_for(wheel, geometry, line["sign"])
            if turn is None:
                tables.append(None)
                continue

            table: dict[str, list[int]] = {}
            for cell in cell_sign:
                item = wheel.under_row(geometry, "ring4", cell, turn)
                if item is not None:
                    table.setdefault(wheel.text("ring4", item), []).append(cell)
            tables.append(table)
        settable = [table for table in tables if table is not None]
        alphabet = sorted(set.intersection(*[set(table) for table in settable])) if settable else []
        text = [[rng.choice(alphabet) if alphabet else None for _ in range(width)] for width in widest]
        new_lines = []
        for line, table in zip(block["lines"], tables):
            new_columns = []
            for column, cell_words in enumerate(line["columns"]):
                new_cell = []
                for position in range(len(cell_words)):
                    choice = None
                    target = text[column][position]
                    if table is None or target is None:
                        unset += 1
                    elif rng.random() < ERROR:
                        slips += 1
                    elif target in table:
                        pool_words, pool_weights = by_ending[cell_sign[rng.choice(table[target])]]
                        choice = rng.choices(pool_words, pool_weights, k=1)[0]
                        placed += 1
                    else:
                        forced += 1
                    if choice is None:
                        choice = rng.choices(words, weights, k=1)[0]
                    new_cell.append(choice)
                new_columns.append(new_cell)
            new_lines.append({"sign": line["sign"], "columns": new_columns})
        leaf.append({"word": block["word"], "source": block["source"], "lines": new_lines})
    return leaf, {"placed": placed, "slips": slips, "forced": forced, "unset": unset}


def co_repeat_share(blocks: list[dict], draws: int, rng: random.Random) -> tuple[int, float]:
    """
    The test without the wheel on a synthetic leaf: co-repeats of the last sign, null a.
    """
    pairs = []
    for block in blocks:
        lines = block["lines"]
        for one in range(len(lines)):
            for other in range(one + 1, len(lines)):
                first = [word_sign(word, "last", "out") for _, word in line_words(lines[one])]
                second = [word_sign(word, "last", "out") for _, word in line_words(lines[other])]
                matched = paired(lines[one], lines[other])
                pairs.append(([first[left] for left, _ in matched], [second[right] for _, right in matched]))

    def total(mixed: bool) -> int:
        count = 0
        for first, second in pairs:
            other = second[:]
            if mixed:
                rng.shuffle(other)
            count += sum((first[one] == first[two]) * (other[one] == other[two]) for one in range(len(first)) for two in range(one + 1, len(first)))
        return count

    real = total(False)
    return real, sum(total(True) >= real for _ in range(draws)) / draws


def shares(leaf: list[dict], blocks: list[dict], variant: dict, draws: int, rng: random.Random) -> tuple[int, int, dict]:
    wheel = Wheel()
    pairs = decoded(wheel, variant, blocks)
    agree, usable = agreements(pairs)
    real = score(pairs, variant) - 1e-9
    out = {"a": sum(null_a(pairs, rng, variant) >= real for _ in range(draws)) / draws}
    keys = [(block["word"], at) for block in leaf for at in range(len(block["lines"]))]
    signs = [block["lines"][at]["sign"] for block in leaf for at in range(len(block["lines"]))]
    beaten = 0
    for _ in range(draws):
        mixed = signs[:]
        rng.shuffle(mixed)
        beaten += score(decoded(wheel, variant, blocks, dict(zip(keys, mixed))), variant) >= real
    out["b"] = beaten / draws
    beaten = 0
    for _ in range(draws):
        new_variant, new_wheel = dealt_variant(variant, wheel, rng)
        beaten += score(decoded(new_wheel, new_variant, blocks), new_variant) >= real
    out["c"] = beaten / draws
    return agree, usable, out


def main() -> None:
    wanted = sys.argv[1] if len(sys.argv) > 1 else "A/last/out/count"
    leaves = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    draws = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    mode = sys.argv[4] if len(sys.argv) > 4 else "first"
    planted = next(variant for variant in variants(("first",)) if name(variant) == wanted)
    target = wanted + ("/all" if SEARCH == ("all",) else "")
    own = next(variant for variant in variants(SEARCH) if name(variant) == target)
    words, weights = pool()
    rng = random.Random(zlib.crc32((wanted + mode).encode()))
    wheel = Wheel()
    found = exact = 0
    print(f"writing mode: {mode}; the search reads by {SEARCH[0]} occurrence(s), {len(variants(SEARCH))} variants")
    print(f"planted way {wanted}; pool of {len(words)} word forms; {leaves} synthetic leaves; {draws} draws per null; slips {ERROR:.0%}")
    for number in range(leaves):
        writer = written if mode != "any" else (written_in_any if planted["direction"] == "in" else written_any)
        leaf, how = writer(wheel, planted, rng, words, weights)
        firsts = how.pop("first_one", None)
        total = sum(how.values())
        design = [block for block in leaf if block["word"] in DESIGN]
        held = [block for block in leaf if block["word"] not in DESIGN]
        table = []
        for variant in variants(SEARCH):
            real, usable, share = shares(leaf, design, variant, draws, rng)
            table.append((max(share.values()), -real, name(variant), variant, real, usable, share))
        half = max(row[5] for row in table) / 2
        table.sort(key=lambda row: (row[5] < half,) + row[:3])
        best = table[0]
        rank = next(at for at, row in enumerate(table) if row[2] == target) + 1
        real, usable, share = shares(leaf, held, best[3], draws * 3, rng)
        same = best[3]["way"] == planted["way"] and best[3]["sign"] == planted["sign"] and best[3]["direction"] == planted["direction"]
        hit = max(share.values()) <= 0.01
        exact += hit and same
        found += hit
        own_real, own_usable, own_share = shares(leaf, held, own, draws * 3, rng)
        print(f"leaf {number + 1}: words written by the way {how['placed']}, slips {how['slips']}, no word fitted {how['forced']}, line cannot be set {how['unset']} (wrong or unset {1 - how['placed'] / total:.0%})")
        print(f"   design: best {best[2]} agree {best[4]} of {best[5]}, shares a {best[6]['a']:.3f} b {best[6]['b']:.3f} c {best[6]['c']:.3f}; the planted variant ranks {rank} of {len(table)}")
        print(f"   held-out, frozen {best[2]}: agree {real} of {usable}, shares a {share['a']:.3f} b {share['b']:.3f} c {share['c']:.3f} -> {'FOUND' if hit else 'not found'}")
        print(f"   held-out, the planted variant itself: agree {own_real} of {own_usable}, shares a {own_share['a']:.3f} b {own_share['b']:.3f} c {own_share['c']:.3f}")
        if firsts is not None:
            print(f"   of the {how['placed']} words written by the way, {firsts} used the first occurrence of their ring-4 sign")
        repeats, repeat_share = co_repeat_share(held, draws * 3, rng)
        print(f"   held-out, test without the wheel (co-repeats of the last sign): {repeats}, null a share {repeat_share:.3f}", flush=True)
    print(f"found (the frozen variant has all three held-out shares at most 0.01): {found} of {leaves}; of these with the planted way, sign and direction: {exact}")


if __name__ == "__main__":
    main()
