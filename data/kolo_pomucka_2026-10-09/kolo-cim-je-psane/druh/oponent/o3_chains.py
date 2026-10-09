"""
Are the inscriptions of the centre of the wheel of f57v chains of standing words more often than other words of
their length?

Question   The finder: four of the nine written words of the centre are cut into three and more standing words
           (ot odar am, opar air dl y, aral ar ar, ar kal dy); so many have 2.7 % of nine consecutive labels
           of hand 1, 3.0 % of hand 4 and no nine words of paragraphs, circles or rays. Nine consecutive words
           are words of every length; the inscriptions of the centre are long (known before her work). A long
           word that is no word of the pattern has more ways to be a chain. And "the pieces stand elsewhere"
           holds by construction: the cut makes only pieces that stand alone corpus.COMMON times and more.
Measure    chain: a written word that the cut into standing words (corpus.PatternCut.into_words, the rules
           learned without f57v, as she cuts the wheel) divides into CHAIN words and more.
           (1) The share of chains among the written words of the book by their number of glyphs (rows
           without noise, f57v left out): all rows, the rows whose word stands nowhere outside its page, the
           rows of labels.
           (2) Sets of words of the book of the lengths of the words of a part of the wheel (for every word
           of the part a row of a class with as many glyphs, drawn at random; then also with the bin of
           rarity of the word): the number of chains in a set and the share of sets with as many as the part.
Null       What the cut finds where there is no chain of words: the same rows with the glyphs shuffled inside
           the word, and words drawn glyph by glyph from the chances of the book after two glyphs (her Chain).
Known      corpus.check_pieces: three neighbours of the pattern glued and cut again come back right in 64.5 %
answer     (docs/system/korpusy.md); not repeated here.
Merged     The cut reads the word with the free variants merged, as corpus.build does.
Prediction In the notes (oponent/poznamky.txt, O7), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o3_chains.py > <this folder>/o3_chains_run.txt
"""

from __future__ import annotations

import opp
import unglued
import numpy as np
import wheel_kind as wk
import b_not_words as nw
from collections import Counter

SEED = 9102103
SETS = 2000
CHAIN = 3
DRAWN = 60000
LENGTHS = range(4, 12)
CLASSES = ("P1", "P2", "P3", "L1", "L4", "C4", "R4")
PARTS = ("centre", "wheel")


def main() -> None:
    rng = np.random.default_rng(SEED)
    rules = wk.rules()
    written = wk.book("written")
    rarity = opp.rarity_of_rows(written)
    kept = np.array([at for at, row in enumerate(written.rows) if row.noise == "-"])
    words = {int(at): written.units[at][0] for at in kept}
    cut: dict[wk.Word, bool] = {}

    def chain(word: wk.Word) -> bool:
        if word not in cut:
            cut[word] = len(wk.standing(word, rules)) >= CHAIN
        return cut[word]

    drawer = nw.Chain(list(words.values()), 2)
    by_length: dict[int, list[wk.Word]] = {}
    for _ in range(DRAWN):
        word = drawer.word(rng)
        by_length.setdefault(len(word), []).append(word)

    print(f"(1) the share of written words cut into {CHAIN} standing words and more, by the number of glyphs of the word (rows without noise outside f57v; shuffled = the same rows with the glyphs shuffled; drawn = words drawn glyph by glyph after two glyphs)")
    print(f"  {'glyphs':<8}{'all rows':>18}{'shuffled':>10}{'stand nowhere else':>24}{'shuffled':>10}{'labels':>16}{'drawn':>16}{'drawn, outside the pattern':>30}")
    for length in LENGTHS:
        mine = [at for at in kept if len(words[int(at)]) == length]
        once = [at for at in mine if rarity[at] == 0]
        labels = [at for at in mine if written.rows[at].kind == "L"]
        outside = [word for word in by_length.get(length, []) if not unglued.fits(wk.merged(word))]
        cells = [
            told([chain(words[int(at)]) for at in mine]),
            f"{np.mean([chain(wk.shuffled(words[int(at)], rng)) for at in mine]):>10.1%}" if mine else f"{'-':>10}",
            told([chain(words[int(at)]) for at in once], 24),
            f"{np.mean([chain(wk.shuffled(words[int(at)], rng)) for at in once]):>10.1%}" if once else f"{'-':>10}",
            told([chain(words[int(at)]) for at in labels], 16),
            told([chain(word) for word in by_length.get(length, [])], 16),
            told([chain(word) for word in outside], 30),
        ]
        print(f"  {length:<8}" + "".join(cells))

    parts = opp.parts_of_wheel()
    pools = {name: [int(at) for at in kept if wk.class_of(written.rows[at]) == name] for name in CLASSES}
    pools["all classes"] = [int(at) for at in kept]
    print(f"\n(2) sets of words of the book of the lengths of the words of a part of the wheel ({SETS} sets a class)")
    for part in PARTS:
        mine = [word for run in parts[part] for word in run]
        chains = [word for word in mine if chain(word)]
        bins = [int(opp.profile_of([word], written).argmax()) for word in mine]
        print(f"\n  the {part}: {len(mine)} written words of {' '.join(str(len(word)) for word in mine)} glyphs; chains {len(chains)}: " + ", ".join(" ".join("".join(piece) for piece in wk.standing(word, rules)) for word in chains))
        for name, rows in pools.items():
            for label, keys in (("the same lengths", [(len(word), None) for word in mine]), ("the same lengths and rarity", [(len(word), rare) for word, rare in zip(mine, bins)])):
                shelves = {key: [at for at in rows if len(words[at]) == key[0] and (key[1] is None or rarity[at] == key[1])] for key in set(keys)}
                short = [key for key, found in shelves.items() if not found]
                if short:
                    print(f"    {name:<12}{label:<28}: no row of " + ", ".join(f"{length} glyphs" + (f" and rarity {wk.ELSEWHERE[rare]}" if rare is not None else "") for length, rare in sorted(short, key=str)))
                    continue

                counts, mixed = [], []
                for _ in range(SETS):
                    chosen = [words[shelves[key][int(rng.integers(len(shelves[key])))]] for key in keys]
                    counts.append(sum(chain(word) for word in chosen))
                    mixed.append(sum(chain(wk.shuffled(word, rng)) for word in chosen))
                print(f"    {name:<12}{label:<28}: chains in a set, median {np.median(counts):.0f}, 2.5% to 97.5% {np.percentile(counts, 2.5):.0f} to {np.percentile(counts, 97.5):.0f}; sets with {len(chains)} and more {np.mean(np.array(counts) >= len(chains)):.1%}; the same words shuffled: median {np.median(mixed):.0f}, with {len(chains)} and more {np.mean(np.array(mixed) >= len(chains)):.1%}")

        short = [len(word) for word in mine if len(word) not in by_length]
        if short:
            print(f"    drawn words: none of {short} glyphs")
            continue

        counts = [sum(chain(by_length[len(word)][int(rng.integers(len(by_length[len(word)])))]) for word in mine) for _ in range(SETS)]
        print(f"    words drawn glyph by glyph, the same lengths: chains in a set, median {np.median(counts):.0f}, 2.5% to 97.5% {np.percentile(counts, 2.5):.0f} to {np.percentile(counts, 97.5):.0f}; sets with {len(chains)} and more {np.mean(np.array(counts) >= len(chains)):.1%}")

    seen = Counter(piece for word in (word for run in parts["centre"] for word in run) if chain(word) for piece in wk.standing(word, rules))
    print("\n(3) the pieces of the chains of the centre and how often each stands alone in the paragraphs (the cut takes only pieces that stand alone 10 times and more): " + ", ".join(f"{''.join(piece)} {written.by_group['P'][piece]}" for piece in seen))


def told(flags: list[bool], width: int = 18) -> str:
    return f"{f'{np.mean(flags):.1%} of {len(flags)}':>{width}}" if flags else f"{'-':>{width}}"


if __name__ == "__main__":
    main()
