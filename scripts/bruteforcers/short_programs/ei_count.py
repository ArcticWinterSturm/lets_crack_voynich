"""
The check number of the e / i step (only reading, no wave): of the neighbouring words of a line that differ only in the
count of e or i (ei_wheel.pair_kind), how many can a program of the wave write with an e / i step (ei_step)?

Writable  a split of the pair into the same pieces but one (ei_wheel.one_piece_apart); the two differing pieces A, B are
          one cell of one program: `e/i` some program of the wave writes A in some cell (its book: items, signs, runs; or
          with `cuts` the thread cuts of steps.cuts_at) and one of e+1, e-1, i+1, i-1 turns A into B (or B into A);
          `opposite` some program writes A in a cell and the same program with `opposite` after its steps writes B in
          that cell (or the other way round). For e/i the varied piece need not stand on the wheel (ar -> air). Only the differing pieces are asked; the pieces around them are pieces of
          the wheel (the envelope), not checked against the same program.
Programs  the wave's list (short_programs `list`): fixed quarters and `any`; a walk writes the pieces of its base in
          every quarter, which `any` already holds.

Run from data/: PYTHONPATH=../scripts python3 ../scripts/bruteforcers/short_programs/ei_count.py > RESULT
"""

from __future__ import annotations

from collections import Counter

import numpy as np

from box import sources
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_wheel
from bruteforcers.short_programs import short_programs as lamac

PAGES = ("f58r", "f76r", "f66r")


def written_pieces() -> tuple[set[str], set[str], set[tuple[str, str]]]:
    """The pieces the wave's programs write whole, through thread cuts, and the (piece, opposite piece) of one cell."""
    wheel = st.Wheel()
    wheel.add_cuts(("thread",))
    composer = st.Composer(wheel)
    pieces = {i: "".join(p) for p, i in wheel.universe.items()}
    programs = [lamac.program_named(p["name"]) for p in lamac.wave_programs("quarter") + lamac.wave_programs("any")]
    whole, cuts, opposite = set(), set(), set()
    for program in programs:
        if program.output not in st.OUTPUTS:
            continue
        book = composer.codebook(program).reshape(-1)
        whole |= {pieces[i] for i in np.unique(book[book >= 0]).tolist()}
        cut = composer.cut_book(program, "thread").reshape(-1)
        cuts |= {pieces[i] for i in np.unique(cut[cut >= 0]).tolist()}
        other = st.finish(wheel, composer.position(program.input, program.steps + ("opposite",)), program.output)
        raw = st.finish(wheel, composer.position(program.input, program.steps), program.output)
        both = (raw >= 0) & (other >= 0)
        opposite |= {(pieces[a], pieces[b]) for a, b in set(zip(raw[both].tolist(), other[both].tolist()))}
    return whole, cuts, opposite


def by_variation(a: str, b: str) -> bool:
    """One of the e / i variations turns the piece a into b (letters as written: sh and ch hold no e of their own)."""
    from box.wheel import envelope

    letters = envelope.decompose_spellings((a,), envelope.MODE)
    return any("".join(ei.varied(v.letters, var) or ()) == b for v in letters for var in ei.VARIATIONS[:4])


def ways(pair: ei_wheel.WordPair, whole: set[str], cuts: set[str], opposite: set[tuple[str, str]]) -> set[str]:
    out = set()
    for c in pair.candidates + pair.varied:
        a, b = c["middles"]
        for x, y in ((a, b), (b, a)):
            if x in whole and by_variation(x, y):
                out.add("e/i")
            if x in cuts and by_variation(x, y):
                out.add("e/i cuts")
    for c in pair.candidates:
        a, b = c["middles"]
        if (a, b) in opposite or (b, a) in opposite:
            out.add("opposite")
    return out


def main() -> None:
    print(sources.banner(sources.pages()), flush=True)
    whole, cuts, opposite = written_pieces()
    print(
        f"pieces the wave writes: {len(whole)} whole, {len(cuts)} through thread cuts; {len(opposite)} (piece, opposite) cells",
        flush=True,
    )
    sets = [(page, sources.page(page).lines()) for page in PAGES] + [("whole manuscript", sources.pages().lines())]
    print("| text | pairs | e/i step over whole pieces | over thread cuts | opposite | any of them | none |")
    print("|---|---|---|---|---|---|---|")
    listing = []
    for name, lines in sets:
        pairs, total = ei_wheel.neighbour_pairs(lines)
        counts = Counter()
        for pair in pairs:
            found = ways(pair, whole, cuts, opposite)
            for k in found:
                counts[k] += 1
            counts["any"] += bool(found)
            if name != "whole manuscript":
                listing.append(
                    f"- {pair.locus} `{pair.words[0]}` `{pair.words[1]}` ({pair.kind}): {sorted(found) or 'none'}"
                )
        print(
            f"| {name} | {len(pairs)} of {total} | {counts['e/i']} | {counts['e/i cuts']} | {counts['opposite']} | {counts['any']} | {len(pairs) - counts['any']} |",
            flush=True,
        )
    print("\n" + "\n".join(listing))


if __name__ == "__main__":
    main()
