"""
Does the planted control of the cracker resemble the real leaf, and how weak a planted cipher is still found?

The planted leaves are made by the cracker's own function (word_signs.planted); they are scored by my implementation.
"""

from __future__ import annotations

import sys
import copy
import random
import core

sys.path.insert(0, str(core.Path(__file__).parent.parent / "pary"))

import common as theirs  # noqa: E402
import word_signs  # noqa: E402

VARIANT = ("A4", "pair_own_inner", 3, "angle")
OUTSIDE = set(theirs.DESIGN) | set(theirs.HELD_TRANSCRIPT)


def mine(leaf: list[dict]) -> list[dict]:
    """
    Held-out blocks that only the project reads, in the form my scorer takes.
    """
    return [{"name": block["word"], "lines": [{"sign": line["sign"], "locus": line["locus"], "columns": ["".join(column) for column in line["cols"]]} for line in block["lines"]]} for block in leaf if block["word"] not in OUTSIDE]


def describe(title: str, blocks: list[dict]) -> None:
    wheel = core.Wheel()
    ring_words = {item["text"] for item in wheel.words}
    result = core.score_blocks(wheel, blocks)
    likes, exact, read, total = [], 0, 0, 0
    near, far = [0, 0], [0, 0]
    for pair in result["detail"]:
        target = near if pair["block"] in ("salf", "qolsa") else far
        target[0] += pair["agree"]
        target[1] += pair["width"]
    seen = set()
    for number, block in enumerate(blocks):
        turns = core.turns_of(wheel, [line["sign"] for line in block["lines"]])
        usable = [line for line, turn in zip(block["lines"], turns) if turn is not None and line["columns"]]
        if len(usable) < 2:
            continue
        for line in usable:
            if id(line) in seen:
                continue
            seen.add(id(line))
            for column in line["columns"]:
                total += 1
                item = wheel.best_word(column)
                if item is None:
                    continue
                read += 1
                likes.append(core.likeness(column, item["text"]))
                exact += column in ring_words
    likes.sort()
    print(f"  {title}: agree {result['agree']} of {result['columns']}, excess {result['excess']:.2f}; words of the read lines {total}, taken for a ring word {read}, written exactly as a ring word {exact}, median likeness {likes[len(likes) // 2]:.2f}, at the threshold 0.60 exactly {sum(abs(like - 0.6) < 1e-9 for like in likes)}")
    print(f"      salf and qolsa (turns equal, or equal to about a cell modulo a quarter of the row): agree {near[0]} of {near[1]} columns; qotesy and qokal (turns that differ): agree {far[0]} of {far[1]}")


def found_share(blocks: list[dict], rng: random.Random, draws: int) -> float:
    wheel = core.Wheel()
    real = core.score_blocks(wheel, blocks)
    high = 0
    for _ in range(draws):
        dealt = copy.deepcopy(blocks)
        for block in dealt:
            for line in block["lines"]:
                rng.shuffle(line["columns"])
        high += core.score_blocks(wheel, dealt)["excess"] >= real["excess"] - 1e-9
    return high / draws


def limit(everything: list[dict], plants: int, draws: int) -> None:
    print(f"== how weak a planted cipher is still found: {plants} planted leaves per error rate, null (a) with {draws} deals each")
    print("   'found' = share at most 0.01 after the correction for eight procedures (0.00125); 'as the real leaf or better' = excess at least 3.27")
    for errors in (0.15, 0.4, 0.6, 0.7, 0.8, 0.9, 1.0):
        rng = random.Random(int(errors * 100))
        excesses, agrees, found, plain = [], [], 0, 0
        for _ in range(plants):
            blocks = mine(word_signs.planted(everything, VARIANT, rng, errors))
            result = core.score_blocks(core.Wheel(), blocks)
            excesses.append(result["excess"])
            agrees.append(result["agree"])
            part = found_share(blocks, rng, draws)
            found += part <= 0.00125 + 1e-12
            plain += part <= 0.01 + 1e-12
        print(f"  errors {errors:.2f}: mean agree {sum(agrees) / plants:5.1f} of 50, mean excess {sum(excesses) / plants:5.2f}, excess at least 3.27 in {sum(excess >= 3.27 for excess in excesses) / plants:.2f}; found (corrected) {found / plants:.2f}, share at most 0.01 uncorrected {plain / plants:.2f}")
        sys.stdout.flush()


if __name__ == "__main__":
    everything = theirs.leaf()
    print("== the real leaf and one planted leaf of the cracker (15 % of words replaced), held-out blocks that only the project reads")
    describe("real leaf", mine(everything))
    for seed in (1, 2, 3):
        describe(f"planted leaf {seed}", mine(word_signs.planted(everything, VARIANT, random.Random(seed), 0.15)))
    planted = mine(word_signs.planted(everything, VARIANT, random.Random(1), 0.15))
    for block in planted:
        if block["name"] in ("qotesy", "qolsa"):
            for line in block["lines"]:
                print(f"      planted {block['name']} {line['locus']} sign {line['sign']}: {' '.join(line['columns'])}")
    limit(everything, int(sys.argv[1]) if len(sys.argv) > 1 else 20, int(sys.argv[2]) if len(sys.argv) > 2 else 1600)
