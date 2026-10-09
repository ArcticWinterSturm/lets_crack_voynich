"""
The disk as a table for reading (ring 4 under the row, as drawn and four places on), the unwrappings of cit2
printed on the same lines as u1_look, and every unwrapping against the set of examples:

T3  the three words the wheel and the leaf share: does the unwrapping give the same units for both?
T2  twenty items "marks and a word" of rings 3 and 1: are the marks among the units of the word?
T1  fifteen pairs of the column of f66r: are the signs beside the word among its units?

Nothing is counted but "fits k of n".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u2_disk_and_set.py
"""

from __future__ import annotations

import cit
import cit2

NEW = (
    "d0_ram_kotoucem_prvni_kopie",
    "d_ram_kotoucem_o4_ctvrtina_e",
    "d_ram_kotoucem_o4_ctvrtina_jadro",
    "d_ram_kotoucem_kresleny_ctvrtina_e",
    "i_kroky_po_rade",
    "k_kostra",
    "k2_kostra_slita",
    "a2_ram_dve_abecedy",
    "b2_vysoky_a_konec_dve_abecedy",
    "e4_konec_a_e_dve_abecedy",
)


def main() -> None:
    for turned in (0, 4):
        print(f"## ring 4 turned {turned} places clockwise: item of ring 4 -> sign of the row above it, by quarter")
        table = cit2.disk(turned)
        for quarter in (1, 2, 3, 4):
            here = [f"{item} -> {row}" for item, copies in table.items() for stands, row in copies if stands == quarter]
            print(f"  quarter {quarter}: " + ",  ".join(here))
        print()

    unwrappings = cit2.unwrappings()
    lines = cit.read_text_lines()
    leaf = [line for line in lines if line.page == cit.LEAF][:10]
    baths = cit.paragraphs_of(lines, *cit.BATHS)[0][:8]
    recipes = cit.paragraphs_of(lines, *cit.RECIPES)[0]
    for name in NEW:
        unwrap = unwrappings[name]
        print(f"\n## {name}: {(unwrap.__doc__ or name).strip().splitlines()[0]}")
        for title, chosen, signs in (("f66r, lines 1 to 10", leaf, cit.LEAF_SIGNS), (f"baths {cit.BATHS[0]}, first lines", baths, None), (f"recipes {cit.RECIPES[0]}, paragraph 1", recipes, None)):
            print(f"\n  {title}")
            for number, line in enumerate(chosen):
                sign = f"{signs[number]:<4}" if signs else ""
                print(f"    {line.locus:>3} {sign}{cit.shown(cit.unwrapped(line.stems, unwrap))}")

    print("\n\n## every unwrapping against the set")
    print(f"  {'unwrapping':<36} T3 same  T2 all / some   T1 all / some")
    for name, unwrap in unwrappings.items():
        same = sum(whole(unwrap, wheel) == whole(unwrap, leaf_word) for wheel, leaf_word in cit2.T3)
        marks = [fits(unwrap, word, signs) for _, signs, word in cit2.T2]
        pairs = [fits(unwrap, word, signs) for word, signs in cit2.T1]
        print(f"  {name:<36} {same} of 3   {sum(a for a, _ in marks):>2} / {sum(s for _, s in marks):>2} of 20   {sum(a for a, _ in pairs):>2} / {sum(s for _, s in pairs):>2} of 15")

    print("\n## T3 word by word")
    for name, unwrap in unwrappings.items():
        shown = "   ".join(f"{wheel} {'·'.join(whole(unwrap, wheel)) or '∅'} | {leaf_word} {'·'.join(whole(unwrap, leaf_word)) or '∅'}" for wheel, leaf_word in cit2.T3)
        print(f"  {name:<36} {shown}")

    print("\n## T1 word by word: signs beside the word | units of the word")
    for name in ("a_ram", "b_vysoky_a_konec", "c_konec", "h_vse_z_kotouce", "d0_ram_kotoucem_prvni_kopie", "d_ram_kotoucem_o4_ctvrtina_e", "i_kroky_po_rade", "k_kostra"):
        unwrap = unwrappings[name]
        print(f"  {name}")
        for word, signs in cit2.T1:
            got = units(unwrap, word)
            print(f"    {word:<8} {' '.join(signs):<10} | {'·'.join(got) or '∅':<16} {'all' if all(sign in got for sign in signs) else 'some' if any(sign in got for sign in signs) else ''}")

    print("\n## T2 item by item: marks | units of the word")
    for name in ("a_ram", "b_vysoky_a_konec", "c_konec", "h_vse_z_kotouce", "d0_ram_kotoucem_prvni_kopie", "d_ram_kotoucem_o4_ctvrtina_e", "i_kroky_po_rade", "k_kostra"):
        unwrap = unwrappings[name]
        print(f"  {name}")
        for ring, signs, word in cit2.T2:
            got = units(unwrap, word)
            print(f"    ring {ring} {' '.join(signs):<8} {word:<10} | {'·'.join(got) or '∅':<18} {'all' if all(sign in got for sign in signs) else 'some' if any(sign in got for sign in signs) else ''}")


def whole(unwrap, word: str) -> list[str]:
    return list(unwrap(cit.glyphs_of(word)))


def units(unwrap, word: str) -> list[str]:
    """
    The units of a word as bare signs, to be held against the signs beside it: the name of the alphabet and
    the number of the quarter taken off.
    """
    out = []
    for unit in unwrap(cit.glyphs_of(word)):
        if len(unit) > 2 and unit[1] == ":":
            unit = unit[2:]
        out.append(unit if unit.isdigit() else unit.rstrip("0123"))
    return out


def fits(unwrap, word: str, signs: tuple[str, ...]) -> tuple[bool, bool]:
    got = units(unwrap, word)
    return all(sign in got for sign in signs), any(sign in got for sign in signs)


if __name__ == "__main__":
    main()
