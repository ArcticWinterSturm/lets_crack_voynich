"""
Does the leaf f66r read through the two wheels of f57v once the alphabet is reduced? (the chapter "Kolo je
dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 28)

Trials 2 to 4, 22 and 24 read the leaf sign by sign through the row and ring 4 and died on one thing: 40 % of
the signs of the leaf (e, ch, sh, q, the strokes, n) stand on neither ring of signs. The red box on the wheel
page (11. 10. 2026) says the bench is two e joined by a bar and cth is e-t-e, and RemoteFox reads the family
of a (aiin, ar, air ...) as one sign. With that alphabet nearly every sign of the leaf has a place on ring 4,
and the old reading can be tried again.

Alphabet  ch and sh become e e (the hook of sh is dropped, said so), cth ckh cph cfh become e t e, e k e,
          e p e, e f e; a with its strokes and closing sign is one sign, read as aiin (closing n) or ar
          (closing r) because those two stand on ring 4 as items; al and am stay as they are; p is read
          as f (one place of the row), q stays q. e alone is kept as a sign and counted as missing.
Blocks    A block is a word of the first column with the signs beside it and the lines of those signs.
          Lines 61 to 66 go by the reading of RemoteFox (saly with d and sh, salf with y and f; trial 24),
          the rest by the project's pairing of signs and lines. The first thirteen lines are from his
          transcript (papir_prepis.txt, not in the repository), the rest as the project reads the leaf.
Setting   The inner wheel (rings 3 and 4 as one piece) is turned so that one sign of the block, found alone
          on ring 4, stands under another sign of the block in the row. A turn where this holds both ways
          at once (A of ring 4 under B of the row and B of ring 4 under A of the row, as y and o do at
          107.8° in trial 24) is taken first; otherwise every turn of the first kind is tried and the one
          nearest the drawn position is taken. Blocks with one sign or with no such turn are left out.
Reading   Every sign of a line that stands alone on ring 4 is replaced by the sign of the row over it, the
          first place clockwise from the first o of ring 4 (trial 22, "first"); signs without a place on
          ring 4 are skipped.
Measures  (1) One alphabet: the index of coincidence of all signs of the row that come out of all blocks.
          (2) The inverse: the share of those signs that the book does not write (v, x, c, the numbered
          signs, the doubted r of the twelfth place). (3) The column word: the word of the block written
          through the wheels at its setting (row to ring 4) found as a run of signs in a line of the block,
          and the word found among the row signs read from its lines.
Null      The lists of signs dealt among the blocks anew, DEALS times; the share of deals with a value at
          least as high. Coverage of the alphabet is reported before and after the reduction, with the same
          null.
Control   A planted leaf: for every block, lines of the same lengths made of signs of the row drawn with
          uneven chances and written through the wheels at the block's setting; it has to come out as one
          alphabet against its own null, or the measure cannot see such a setting.

Nothing else is merged: k and t, p and f (except in the row), ain and aiin are kept apart in the lines.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_reduced_alphabet.py > f66r_reduced_alphabet_run.txt
"""

from __future__ import annotations

import re
import random
import f57v_reading as reading
import f66r_along_rings as along
import f57v_aligned_pair as aligned
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
import f66r_setting_by_sign as setting22
import f66r_line_decoding as decoding
import f66r_ring_stretch_of_line as stretch
from lines import GLYPHS
from collections import Counter

BENCH = {"ch": ("e", "e"), "sh": ("e", "e"), "cth": ("e", "t", "e"), "ckh": ("e", "k", "e"), "cph": ("e", "p", "e"), "cfh": ("e", "f", "e")}
A_SIGN = re.compile(r"ai*[nrlm]")
A_READ = {"n": "aiin", "r": "ar", "l": "al", "m": "am"}
UNWRITTEN = {"v", "x", "c", "169", "170", "171", "172", "r?"}
HIS_BLOCKS = {"saly": (61, 62), "salf": (63, 64), "fary": (65, 66)}
WITHIN = 3.0
DEALS = 200
SEED = 20261011
SHOWN = 6
RAW: dict[str, list[str]] = {}


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = sorted(wheel.standing(virtual.ROW), key=lambda sign: (sign.middle - along.DRAWN_START) % 360)
    letters = [(aligned.place_of(item.shown), item.middle) for item in wheel.standing("prstenec4") if figures.single(item.text) or item.text[0].isdigit() or item.text in ("ar", "aiin")]
    mark = next(item.middle for item in wheel.standing("prstenec4") if item.text == "o")
    on_ring = {glyph for glyph, _ in letters}
    print("row: " + " ".join(aligned.place_of(sign.shown) for sign in row[:17]))
    print("alone on ring 4: " + " ".join(sorted(on_ring)) + "\n")

    blocks = blocks_of_leaf()
    print(f"{len(blocks)} blocks; signs and lines:")
    for word, signs, lines in blocks:
        print(f"  {word:<8} {' '.join(signs):<12} lines {', '.join(number for number, _ in lines)}")

    coverage(blocks, on_ring)

    rng = random.Random(SEED)
    real = measured(blocks, letters, row, mark)
    print("\nreal leaf, blocks with a setting:")
    for word, said in real["settings"]:
        print(f"  {word:<8} {said}")
    report("real", real)
    dealt = [measured(dealt_blocks(blocks, rng), letters, row, mark) for _ in range(DEALS)]
    for key in ("index", "unwritten", "column"):
        share = sum(other[key] >= real[key] for other in dealt) / DEALS
        print(f"  dealt as high, {key}: {share:.1%}")

    planted = planted_blocks(blocks, real["turns"], letters, row, mark, rng)
    made = measured(planted, letters, row, mark)
    report("planted leaf", made)
    dealt_made = [measured(dealt_blocks(planted, rng), letters, row, mark) for _ in range(DEALS // 2)]
    print(f"  dealt as high, index: {sum(other['index'] >= made['index'] for other in dealt_made) / (DEALS // 2):.1%}")

    print("\nwhat comes out, block by block (row signs read from the lines; '.' is a sign without a place):")
    for word, lines in real["out"]:
        for number, out in lines:
            print(f"  {word:<8} {number:<4} " + " ".join(out))


def blocks_of_leaf() -> list[tuple[str, list[str], list[tuple[str, list[tuple[str, ...]]]]]]:
    """
    Word of the column, its signs, and its lines as (line number, words as reduced units).
    """
    his = {str(50 + at): (sign, words) for at, (sign, words) in enumerate(stretch.his_lines())}
    found = []
    for block in decoding.blocks_of_leaf():
        lines = []
        for line in block.lines:
            if not line.locus:
                continue

            number = line.locus.split(".")[-1]
            sign, words = his.get(number, (line.sign, ["".join(glyphs) for glyphs in line.written]))
            RAW[number] = words
            lines.append((number, sign, [reduced(word) for word in words]))
        found.append((block.word, lines))

    numbered = {number: (sign, words) for _, lines in found for number, sign, words in lines}
    blocks = []
    for word, lines in found:
        wanted = HIS_BLOCKS.get(word)
        numbers = [str(n) for n in range(wanted[0], wanted[1] + 1)] if wanted else [number for number, _, _ in lines if int(number) < 61 or int(number) > 66]
        signs = [aligned.place_of(numbered[number][0]) for number in numbers]
        blocks.append((word, signs, [(number, numbered[number][1]) for number in numbers]))
    return [block for block in blocks if block[2]]


def reduced(word: str) -> tuple[str, ...]:
    joined = "".join(GLYPHS.findall(word.replace(",", "")))
    found: list[str] = []
    at = 0
    for match in A_SIGN.finditer(joined):
        found += spelled(joined[at : match.start()]) + [A_READ[match.group()[-1]]]
        at = match.end()
    return tuple(found + spelled(joined[at:]))


def spelled(text: str) -> list[str]:
    out: list[str] = []
    for glyph in GLYPHS.findall(text):
        out += BENCH.get(glyph, (glyph,))
    return out


def coverage(blocks, on_ring: set[str]) -> None:
    written = Counter()
    cut = Counter()
    for _, _, lines in blocks:
        for _, words in lines:
            for word in words:
                for glyph in word:
                    cut[glyph in on_ring or aligned.place_of(glyph) in on_ring] += 1
                    cut["e"] += glyph == "e"
    for _, _, lines in blocks:
        for number, _ in lines:
            for glyph in stretch.units(" ".join(RAW[number]), "as written"):
                written[glyph in on_ring or aligned.place_of(glyph) in on_ring] += 1
    print(f"\ncoverage of the leaf by signs alone on ring 4: as written {written[True] / (written[True] + written[False]):.1%}, reduced {cut[True] / (cut[True] + cut[False]):.1%} (of the reduced signs, e alone is {cut['e'] / (cut[True] + cut[False]):.1%})")


def turns_of(signs: list[str], letters: list[tuple[str, float]], row: list[virtual.Standing]) -> tuple[list[float], list[float]]:
    """
    Turns of the inner wheel at which one sign of the block on ring 4 stands under another in the row:
    those that hold both ways at once, and all of them.
    """
    places = {}
    for glyph, angle in letters:
        places.setdefault(glyph, []).append(angle)
    copies = {}
    for sign in row:
        copies.setdefault(aligned.place_of(sign.shown), []).append(sign.middle)
    one_way = []
    for below in signs:
        for above in signs:
            if below == above:
                continue

            for at in places.get(below, []):
                for over in copies.get(above, []):
                    one_way.append(((over - at) % 360, below, above))
    both = []
    for turn, below, above in one_way:
        back = any(virtual.apart((at + turn) % 360, over) <= WITHIN for at in places.get(above, []) for over in copies.get(below, []))
        if back:
            both.append(turn)
    return sorted(set(both)), sorted({turn for turn, _, _ in one_way})


def measured(blocks, letters, row, mark: float) -> dict:
    out = []
    pooled: Counter[str] = Counter()
    unwritten = 0
    column = 0
    settings = []
    turns = {}
    for word, signs, lines in blocks:
        if len(set(signs)) < 2:
            continue

        both, every = turns_of(signs, letters, row)
        if both:
            turn = both[0]
        elif every:
            turn = min(every, key=lambda other: min(other, 360 - other))
        else:
            continue

        turns[word] = turn
        setting = setting22.table(letters, row, mark, turn, setting22.DIRECTIONS[0])
        back = setting22.table(letters, row, mark, turn, setting22.DIRECTIONS[1])
        read_lines = []
        hit = False
        for number, words in lines:
            got = setting22.read(words, setting, "first")
            pooled.update(got)
            unwritten += sum(sign in UNWRITTEN for sign in got)
            read_lines.append((number, got))
            joined = " ".join("".join(w) for w in words)
            written = "".join(setting22.read([reduced(word)], back, "first"))
            if len(written) >= 3 and written in joined.replace(" ", ""):
                hit = True
            if len(reduced(word)) >= 3 and "".join(reduced(word)) in "".join(got):
                hit = True
        column += hit
        out.append((word, read_lines))
        settings.append((word, f"turn {turn:6.1f}° ({'both ways' if both else 'one way'}; {len(both)} turns both ways, {len(every)} one way), signs {' '.join(signs)}"))
    count = sum(pooled.values())
    index = sum(n * (n - 1) for n in pooled.values()) / (count * (count - 1)) if count > 1 else 0.0
    return {"index": index, "count": count, "unwritten": unwritten / count if count else 0.0, "column": column, "out": out, "settings": settings, "turns": turns, "pooled": pooled}


def report(said: str, got: dict) -> None:
    print(f"\n{said}: {len(got['settings'])} blocks read, {got['count']} row signs out; index of coincidence {got['index']:.4f}; unwritten signs {got['unwritten']:.1%}; column word found in {got['column']} blocks")
    print("  most common out: " + ", ".join(f"{sign} {n}" for sign, n in got["pooled"].most_common(SHOWN)))


def dealt_blocks(blocks, rng: random.Random):
    lists = [signs for _, signs, _ in blocks]
    rng.shuffle(lists)
    return [(word, signs, lines) for (word, _, lines), signs in zip(blocks, lists)]


def planted_blocks(blocks, turns: dict[str, float], letters, row, mark: float, rng: random.Random):
    """
    A leaf of the same blocks and line lengths, written through the wheels at each block's setting from
    signs of the row drawn with uneven chances.
    """
    wanted = sorted({aligned.place_of(sign.shown) for sign in row})
    chances = [1 / (rank + 1) for rank in range(len(wanted))]
    made = []
    for word, signs, lines in blocks:
        if word not in turns:
            made.append((word, signs, lines))
            continue

        under: dict[str, list[str]] = {}
        for glyph, found in setting22.table(letters, row, mark, turns[word], setting22.DIRECTIONS[0])[1].items():
            for _, over in found:
                if over is not None:
                    under.setdefault(over, []).append(glyph)
        new_lines = []
        for number, words in lines:
            line = []
            for w in words:
                drawn = [rng.choices(wanted, chances)[0] for _ in range(max(1, len(w) // 2))]
                line.append(tuple(rng.choice(under[plain]) for plain in drawn if plain in under))
            new_lines.append((number, line))
        made.append((word, signs, new_lines))
    return made


if __name__ == "__main__":
    main()
