"""
Two numbers of the text that procedure 3 leans on, counted with the reader that gave the first agent's steps
(order_beyond_seam.voynich: lines of paragraphs of two words and more, words with ? left out).

 1 The share of neighbouring pairs that go by the rule "the same, one fewer, or after a word with no arc three
   and more", by hand, and with the words of every line in a new order.
 2 Three neighbours going down by one and going up by one, and four (3 2 1 0 and any four down by one).
Arcs: e one, a bench and a gallows in a bench two. Null: the words of a line in a new order (SHUFFLES times).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import telo
import random
import order_beyond_seam

SHUFFLES = 200
SEED = 20261011


def counted(text: list[list[int]]) -> dict[str, float]:
    pairs = [(before, after) for counts in text for before, after in zip(counts, counts[1:])]
    by_rule = sum(1 for before, after in pairs if after in (before, before - 1) or (before == 0 and after >= 3))
    triples = [tuple(counts[start : start + 3]) for counts in text for start in range(len(counts) - 2)]
    fours = [tuple(counts[start : start + 4]) for counts in text for start in range(len(counts) - 3)]
    return {
        "dvojic": len(pairs),
        "podle pravidla": by_rule,
        "tři dolů po jedné": sum(1 for one, two, three in triples if two == one - 1 and three == two - 1),
        "tři nahoru po jedné": sum(1 for one, two, three in triples if two == one + 1 and three == two + 1),
        "čtyři dolů po jedné": sum(1 for found in fours if all(after == before - 1 for before, after in zip(found, found[1:]))),
        "3 2 1 0": sum(1 for found in fours if found == (3, 2, 1, 0)),
    }


def main() -> None:
    rng = random.Random(SEED)
    hands = order_beyond_seam.voynich()
    for hand in "1235":
        text = [[telo.arcs(word) for word in line] for page in hands[hand] for line in page]
        real = counted(text)
        dealt = {name: 0.0 for name in real}
        for _ in range(SHUFFLES):
            for name, value in counted([rng.sample(counts, len(counts)) for counts in text]).items():
                dealt[name] += value / SHUFFLES
        print(f"ruka {hand}: dvojic {real['dvojic']}; podle pravidla {real['podle pravidla']} = {100 * real['podle pravidla'] / real['dvojic']:.1f} % (přeházené {100 * dealt['podle pravidla'] / real['dvojic']:.1f} %); tři dolů po jedné {real['tři dolů po jedné']} ({dealt['tři dolů po jedné']:.0f}), tři nahoru {real['tři nahoru po jedné']} ({dealt['tři nahoru po jedné']:.0f}); čtyři dolů po jedné {real['čtyři dolů po jedné']} ({dealt['čtyři dolů po jedné']:.1f}); řad 3 2 1 0 {real['3 2 1 0']} ({dealt['3 2 1 0']:.1f})")


if __name__ == "__main__":
    main()
