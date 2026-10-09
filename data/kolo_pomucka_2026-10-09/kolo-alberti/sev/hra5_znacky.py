"""
Play 5, nothing measured: the groups of marks of rings 1 and 3 of f57v taken as shown seams (the first mark
is the key: the end of the word before or the sign of the line; the second is what the next word starts
with), and the same pairs looked for on f66r as (sign of the line, first glyph of the line).

A  Every pair of marks standing side by side, how the text takes it as a seam (hand 1 / language B); the
   same pairs turned round as the wrong rule.
B  What follows a mark o on rings 1 and 3 (next mark or first glyph of the next word), and what follows the
   other single marks; how the text takes it.
C  f66r: lines whose (sign, first glyph) is a pair of marks of the wheel (f and p taken as one sign); the
   same with the signs moved by 1 to 31 lines.
D  Play 4 again with the seam taken from the six forms of the text of language B and from hand 1.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import metrics
import sevlib
import hra4_znak_radku as leafs
import f57v_seam_on_wheel as on_wheel
import f66r_wheel_match as match

RING_1 = "v saly soeos vs ar okees o d soefchees l g sos okey defo f o rkedam sh ofol sar ddal yty s y daiir otey dshdy dkals oty pchchy a r opaiin dal karody v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin".split()
RING_3 = "daiin otey ofchey shes o d okeeod l o lkeeol dkedar yf aros s y chedaiin k eeety x deeodal vo tchor sh kedar dal 172 daiin aiin otal daro v".split()
MARKS = {"v", "vs", "ar", "o", "d", "l", "g", "f", "sh", "s", "y", "a", "r", "k", "yf", "x", "vo", "172"}
SPLIT = {"vs": ("v", "s"), "yf": ("y", "f"), "vo": ("v", "o"), "ar": ("a", "r")}


def is_mark(ring: list[str], at: int) -> bool:
    item = ring[at]
    if item not in MARKS:
        return False
    if item == "ar":
        return ring is RING_1 and at == 4
    return True


def glyphs_of(item: str) -> tuple[str, ...]:
    return SPLIT.get(item, match.glyphs(item) if not item[0].isdigit() else (item,))


def taken(tables, last: str, first: str) -> str:
    return "/".join(sevlib.mark(table, last, first) for table in tables)


def main() -> None:
    tables = (sevlib.seam("ruka 1"), sevlib.seam("podoba B"))

    print("# A. pairs of marks side by side as seams (hand 1 / B); turned round beside")
    pairs = []
    for name, ring in (("1", RING_1), ("3", RING_3)):
        for at in range(len(ring)):
            if not is_mark(ring, at):
                continue
            inside = glyphs_of(ring[at])
            if len(inside) == 2:
                pairs.append((name, ring[at], inside[0], inside[1]))
            after = (at + 1) % len(ring)
            if is_mark(ring, after):
                pairs.append((name, f"{ring[at]} {ring[after]}", inside[-1], glyphs_of(ring[after])[0]))
    for name, said, last, first in pairs:
        print(f"  ring {name}  {said:<8} {last} -> {first}: {taken(tables, last, first):<8} turned {first} -> {last}: {taken(tables, first, last)}")
    print()

    print("# B. what follows a single mark (next mark, or the first glyph of the next word)")
    for name, ring in (("1", RING_1), ("3", RING_3)):
        for at in range(len(ring)):
            if not is_mark(ring, at):
                continue
            after = ring[(at + 1) % len(ring)]
            last = glyphs_of(ring[at])[-1]
            first = glyphs_of(after)[0]
            before = ring[at - 1]
            print(f"  ring {name}  {before:>10} [{ring[at]}] {after:<10} {last} -> {first}: {taken(tables, last, first):<8}   before: {glyphs_of(before)[-1]} -> {glyphs_of(ring[at])[0]}: {taken(tables, glyphs_of(before)[-1], glyphs_of(ring[at])[0])}")
    print()

    print("# C. f66r: (sign, first glyph of the line) that is a pair of marks of the wheel")
    wheel_pairs = {(last, first) for _, _, last, first in pairs}
    wheel_pairs |= {(last, "p") for last, first in wheel_pairs if first == "f"} | {("p", first) for last, first in wheel_pairs if last == "f"}
    print("  pairs of the wheel: " + " ".join(f"{last}{first}" for last, first in sorted(wheel_pairs)))
    leaf = leafs.read(leafs.F66R)
    signs = [sign for sign, _ in leaf]
    firsts = [leafs.first_glyph(words[0]) for _, words in leaf]
    own = [(at + 1, sign, first) for at, (sign, first) in enumerate(zip(signs, firsts)) if (sign, first) in wheel_pairs]
    print(f"  as the leaf stands: {len(own)} lines: " + ", ".join(f"{at}: {sign} {first}" for at, sign, first in own))
    moved = sorted(sum(1 for at in range(len(leaf)) if (signs[(at - shift) % len(leaf)], firsts[at]) in wheel_pairs) for shift in range(1, len(leaf)))
    print(f"  signs moved by 1 to {len(leaf) - 1} lines: {moved[0]} to {moved[-1]} (middle {moved[len(moved) // 2]}); at least as many: {sum(1 for found in moved if found >= len(own))} of {len(moved)}")
    print()

    print("# D. play 4 with the seam from other forms of the text")
    for name, block, paragraphs in (("f66r", leafs.F66R, leafs.F66R_PARAGRAPHS), ("f49v", leafs.F49V, leafs.F49V_PARAGRAPHS)):
        leaf = leafs.read(block)
        signs = [leafs.AS_END.get(sign, sign) if sign != "2" else "r" for sign, _ in leaf]
        firsts = [leafs.first_glyph(words[0]) for _, words in leaf]
        for said, chosen in (("B", {"language": "B"}), ("hand 1", {"hands": "1"}), ("hands 2 and 3", {"hands": "23"}), ("A", {"language": "A"})):
            for form in metrics.STACKS:
                table = on_wheel.Seam(metrics.STACKS[form], chosen)
                own = leafs.count(table, list(zip(signs, firsts)))
                liked = sorted(leafs.count(table, [(signs[(at - shift) % len(leaf)], firsts[at]) for at in range(len(leaf))])["+"] for shift in range(1, len(leaf)))
                print(f"  {name} {said:<14} {form:<9} liked {own['+']:>2} avoided {own['-']:>2} chance {own['=']:>2} not said {own['?']:>2} | moved: liked {liked[0]} to {liked[-1]}, middle {liked[len(liked) // 2]}, at least as many {sum(1 for found in liked if found >= own['+'])} of {len(liked)}")
        print()


if __name__ == "__main__":
    main()
