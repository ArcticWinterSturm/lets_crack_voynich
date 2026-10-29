"""
The three nulls of the protocol for the frozen procedure, on design and on held-out blocks, 2000 draws each.

Share = draws that score at least as high as the real leaf, by the count of agreeing columns and by the excess of step 7.
"""

from __future__ import annotations

import sys
import copy
import random
import core

DRAWS = 2000


def share(real: dict, draws: list[dict]) -> str:
    by_count = sum(draw["agree"] >= real["agree"] for draw in draws) / len(draws)
    by_excess = sum(draw["excess"] >= real["excess"] - 1e-9 for draw in draws) / len(draws)
    mean = sum(draw["agree"] for draw in draws) / len(draws)
    pairs = sum(draw["pairs"] for draw in draws) / len(draws)
    return f"count>= {by_count:.4f}  excess>= {by_excess:.4f}  (mean count {mean:.2f}, mean pairs {pairs:.2f})"


def columns_dealt(blocks: list[dict], rng: random.Random) -> list[dict]:
    dealt = copy.deepcopy(blocks)
    for block in dealt:
        for line in block["lines"]:
            rng.shuffle(line["columns"])
    return dealt


def signs_dealt(blocks: list[dict], rng: random.Random, only_readable: bool = False, wheel: core.Wheel | None = None) -> list[dict]:
    dealt = copy.deepcopy(blocks)
    lines = [line for block in dealt for line in block["lines"]]
    if only_readable:
        readable = set()
        for block in dealt:
            turns = core.turns_of(wheel, [line["sign"] for line in block["lines"]])
            for line, turn in zip(block["lines"], turns):
                if turn is not None and line["columns"] and len(block["lines"]) > 1:
                    readable.add(id(line))
        lines = [line for line in lines if id(line) in readable]
    signs = [line["sign"] for line in lines]
    rng.shuffle(signs)
    for line, sign in zip(lines, signs):
        line["sign"] = sign
    return dealt


def ring_dealt(ring: list[dict], rng: random.Random) -> list[dict]:
    """
    Words among word places, marks among mark places; the place keeps its angles.
    """
    dealt = [dict(item) for item in ring]
    for kind in ("word", "mark"):
        places = [item for item in dealt if item["kind"] == kind]
        texts = [item["text"] for item in places]
        rng.shuffle(texts)
        for item, text in zip(places, texts):
            item["text"] = text
    return dealt


def run(title: str, blocks: list[dict], extra_sign_pool: list[dict] | None = None) -> None:
    wheel = core.Wheel()
    real = core.score_blocks(wheel, blocks)
    print(f"== {title}: pairs {real['pairs']}, columns {real['columns']}, agree {real['agree']}, excess {real['excess']:.3f}")

    rng = random.Random(1)
    print("  (a) columns of every line dealt:           ", share(real, [core.score_blocks(wheel, columns_dealt(blocks, rng)) for _ in range(DRAWS)]))

    rng = random.Random(2)
    print("  (b) signs dealt among all lines of the set: ", share(real, [core.score_blocks(wheel, signs_dealt(blocks, rng)) for _ in range(DRAWS)]))

    rng = random.Random(3)
    print("  (b2) signs dealt among readable lines:      ", share(real, [core.score_blocks(wheel, signs_dealt(blocks, rng, True, wheel)) for _ in range(DRAWS)]))

    if extra_sign_pool is not None:
        rng = random.Random(4)
        draws = []
        for _ in range(DRAWS):
            pool = [line["sign"] for line in extra_sign_pool]
            rng.shuffle(pool)
            dealt = copy.deepcopy(blocks)
            at = 0
            for block in dealt:
                for line in block["lines"]:
                    line["sign"] = pool[at]
                    at += 1
            draws.append(core.score_blocks(wheel, dealt))
        print("  (b3) signs drawn from the whole leaf:       ", share(real, draws))

    rng = random.Random(5)
    print("  (c) ring3 dealt:                            ", share(real, [core.score_blocks(core.Wheel(ring3=ring_dealt(core.PACK["ring3"], rng)), blocks) for _ in range(DRAWS)]))

    rng = random.Random(6)
    print("  (c2) ring3 and ring4 dealt:                 ", share(real, [core.score_blocks(core.Wheel(ring3=ring_dealt(core.PACK["ring3"], rng), ring4=ring_dealt(core.PACK["ring4"], rng)), blocks) for _ in range(DRAWS)]))

    rng = random.Random(7)
    print("  (c3) ring4 dealt:                           ", share(real, [core.score_blocks(core.Wheel(ring4=ring_dealt(core.PACK["ring4"], rng)), blocks) for _ in range(DRAWS)]))
    sys.stdout.flush()


if __name__ == "__main__":
    leaf = [{"sign": line["sign"]} for line in core.project_lines()]
    run("design (rary, qor), transcript", core.transcript_blocks(core.DESIGN))
    run("held-out project-only (f66r.63 to f66r.81)", core.project_only_blocks(), leaf)
    without = [block for block in core.project_only_blocks() if block["name"] not in ("salf", "qolsa")]
    run("held-out project-only without salf and qolsa", without)
    only = [block for block in core.project_only_blocks() if block["name"] in ("salf", "qolsa")]
    run("held-out project-only, salf and qolsa alone", only)
