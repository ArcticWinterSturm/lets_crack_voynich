"""
One more deal next to the ticking lines of procedure 3: the words of a page moved only among the places of the
page whose word has the same first and the same last glyph (order_beyond_seam.seam_shuffle).

Question: how much of the ticking of the lines of f66r, and of the surplus of steps one down over steps one up
in the text of hands 1, 2 and 3, is left when the deal keeps the seam (the last glyph of a word and the first
glyph of the next) and the page?
Measure: as a_obloucky (arcs with a bench as two; lines that tick three ways; steps one down and one up).
Null: seam_shuffle, DEALS times on the leaf and HAND_DEALS times on a hand. It keeps the page of every word,
the first and the last glyph at every place, and so the seam and the glyph in front of the line; it loses the
order of the words that share both glyphs. Words: cut at every space of the transliteration (the pages of
order_beyond_seam.voynich); the leaf also with the uncertain spaces closed.
Nothing is merged.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import telo
import random
import a_obloucky
import order_beyond_seam

DEALS = 2000
HAND_DEALS = 20
SEED = 20261011


def main() -> None:
    rng = random.Random(SEED)
    for joined in (True, False):
        lines = telo.raw_lines(joined)
        page = [words for locus, (name, kind, _, words, _) in lines.items() if name == "f66r" and kind.startswith("P") and words]
        real = a_obloucky.measured([[telo.arcs(word) for word in line] for line in page])
        dealt = {name: [] for name in real}
        for _ in range(DEALS):
            shuffled = order_beyond_seam.seam_shuffle([page], rng)[0]
            for name, value in a_obloucky.measured([[telo.arcs(word) for word in line] for line in shuffled]).items():
                dealt[name].append(value)
        moved = sum(1 for _ in range(200) for line, other in zip(page, order_beyond_seam.seam_shuffle([page], rng)[0]) for word, new in zip(line, other) if word != new) / 200
        print(f"## f66r, nejisté mezery {'zavřené' if joined else 'jako mezery'}: {len(page)} řádků, {sum(map(len, page))} slov; rozdání pohne v průměru {moved:.0f} slovy")
        for name, value in real.items():
            print(f"   {name:<22} {value:>3}; první a poslední glyf drží: průměr {sum(dealt[name]) / DEALS:.1f}, tolik nebo víc v {100 * sum(1 for one in dealt[name] if one >= value) / DEALS:.1f} %")
        print()

    hands = order_beyond_seam.voynich()
    print("## kroky o jeden dolů a o jeden nahoru po rukách (lavice 2), a totéž s rozdáním, které drží první a poslední glyf na stránce")
    for hand in "1235":
        pages = hands[hand]
        real = a_obloucky.measured([[telo.arcs(word) for word in line] for page in pages for line in page])
        down = up = 0.0
        for _ in range(HAND_DEALS):
            found = a_obloucky.measured([[telo.arcs(word) for word in line] for page in order_beyond_seam.seam_shuffle(pages, rng) for line in page])
            down += found["o jeden dolů"] / HAND_DEALS
            up += found["o jeden nahoru"] / HAND_DEALS
        print(f"   ruka {hand}: dolů {real['o jeden dolů']}, nahoru {real['o jeden nahoru']}; šev drží: dolů {down:.0f}, nahoru {up:.0f}")


if __name__ == "__main__":
    main()
