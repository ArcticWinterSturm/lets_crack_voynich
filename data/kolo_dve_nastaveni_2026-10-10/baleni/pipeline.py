"""
The search, the judging and the planted control of the cracker 'baleni'.

search()   scores every variant of packing.all_variants() on the given blocks, ranks them by the
           share of column shuffles (null a) that score at least as high, ties by distance from the
           shuffle mean in standard deviations, and gives the best-of-variants share.
judged()   one frozen variant on held-out blocks against the three nulls.
planted()  a synthetic leaf written by one variant of the family on the real wheel, with the line
           lengths and signs of the real leaf and a given share of groups written at random.
found()    the whole pipeline on a leaf: search on the design blocks, the best distinct variants
           frozen, judged on the held-out blocks, corrected for the number of frozen variants.
"""

from __future__ import annotations

import numpy as np
import packing
from packing import ID
from packing import REAL
from packing import Block
from packing import Wheel
from packing import TOKENS
from packing import Variant
from dataclasses import dataclass

FROZEN = {"sign": 5, "free shift": 3, "no wheel": 3}
TRIES = 40
HIT_LEVEL = 0.01
SKEW = 1.0


def found(design: list[Block], held_out: list[Block], rng: np.random.Generator, search_draws: int, judge_draws: tuple[int, int, int]) -> tuple[bool, list[Candidate], list[Verdict]]:
    """
    The whole pipeline on one leaf: search on the design blocks, freeze, judge on the held-out blocks.

    The frozen variants are judged in the order of the ranking and the judging stops at the first one
    that passes; the level is the same as if all were judged.

    Returns:
        Whether some frozen variant has a held-out null share, times the number of frozen variants,
        of at most HIT_LEVEL; the frozen variants; the verdicts of those that were judged.
    """
    ranking, _ = search(design, REAL, search_draws, rng)
    frozen = frozen_of(ranking)
    verdicts = []
    for candidate in frozen:
        verdicts.append(judged(candidate.variant, held_out, REAL, judge_draws, rng))
        if verdicts[-1].worst * len(frozen) <= HIT_LEVEL:
            return True, frozen, verdicts

    return False, frozen, verdicts


def frozen_of(ranking: list[Candidate]) -> list[Candidate]:
    """
    The variants carried to the held-out blocks, each class with places of its own: the best five
    that use the sign of the line, the best three with a free constant shift, the best three that
    use neither the sign nor the wheel.
    """
    return [candidate for name, count in FROZEN.items() for candidate in distinct_best([candidate for candidate in ranking if class_of(candidate.variant) == name], count)]


def class_of(variant: Variant) -> str:
    if variant[0][0] == "FREE":
        return "free shift"

    return "no wheel" if variant[0][0] in ("ZERO", "ISO") else "sign"


def uses_sign(variant: Variant) -> bool:
    return class_of(variant) == "sign"


def settable_column_pairs(variant: Variant, blocks: list[Block], wheel: Wheel) -> int:
    """
    The largest total a variant can reach on the blocks: carried signs in the columns of two lines
    that both have a setting.
    """
    decoder, rule, merge, bench = variant
    read = packing.reading(decoder, wheel, merge, bench)
    total = 0
    for block in blocks:
        setting = packing.settings(read, [ID[packing.sign_token(line.sign)] for line in block.lines])
        settable = [read.kind != "table" or (row >= 0 and bool((read.table[row] >= 0).any())) for row in setting]
        for one in range(len(block.lines)):
            for two in range(one + 1, len(block.lines)):
                if settable[one] and settable[two]:
                    total += min(len(block.lines[one].units), len(block.lines[two].units))

    return total * (len(rule) if isinstance(rule, tuple) else 1)


def search(blocks: list[Block], wheel: Wheel, draws: int, rng: np.random.Generator) -> tuple[list[Candidate], dict[str, float]]:
    """
    Every variant on the blocks against the column shuffle.

    Returns:
        The variants from best to worst, and for all variants, for those that use the sign and for
        those that do not the share of shuffles whose best variant stands at least as far from its
        own shuffle mean as the best variant of the leaf as written.
    """
    scores = packing.shuffled_scores(blocks, wheel, draws, rng)
    candidates = []
    furthest = {name: np.full(1 + draws, -np.inf) for name in ("all", "with sign", "without sign")}
    for variant in packing.all_variants():
        totals = scores[variant].astype(np.float64)
        mean = totals[1:].mean()
        spread = totals[1:].std()
        distance = (totals - mean) / spread if spread > 0 else np.zeros(1 + draws)
        for name in ("all", "with sign" if uses_sign(variant) else "without sign"):
            furthest[name] = np.maximum(furthest[name], distance)

        candidates.append(Candidate(variant, int(totals[0]), float(mean), float(spread), float(distance[0]), packing.share(totals[0], totals[1:]), scores[variant].tobytes()))

    ranking = sorted(candidates, key=lambda candidate: (candidate.share, -candidate.distance))
    return ranking, {name: packing.share(distances[0], distances[1:]) for name, distances in furthest.items()}


def distinct_best(ranking: list[Candidate], count: int) -> list[Candidate]:
    """
    The best variants that behave differently on the design blocks (same totals on the leaf and on
    every shuffle = one variant; the first in the order of the ranking stands for the group).
    """
    seen = set()
    best = []
    for candidate in ranking:
        if candidate.behaviour in seen:
            continue

        seen.add(candidate.behaviour)
        best.append(candidate)
        if len(best) == count:
            break

    return best


def judged(variant: Variant, blocks: list[Block], wheel: Wheel, draws: tuple[int, int, int], rng: np.random.Generator) -> Verdict:
    real = packing.score(variant, blocks, wheel)
    shuffled = packing.shuffled_scores(blocks, wheel, draws[0], rng, {variant})[variant][1:]
    signs = packing.sign_dealt_scores(variant, blocks, wheel, draws[1], rng)
    wheels = packing.wheel_dealt_scores(variant, blocks, wheel, draws[2], rng)
    return Verdict(
        real,
        packing.share(real, shuffled),
        None if signs is None else packing.share(real, signs),
        None if wheels is None else packing.share(real, wheels),
        float(shuffled.mean()),
        None if signs is None else float(signs.mean()),
        None if wheels is None else float(wheels.mean()),
    )


def planted(variant: Variant, templates: list[Block], wheel: Wheel, rng: np.random.Generator, error: float) -> tuple[list[Block], int, int]:
    """
    A leaf written by the variant: every block gets a plain string, every line carries it through
    its own setting, the packing comes from real groups of the leaf.

    A line whose sign gives no setting is written with real groups at random, and so is every group
    that falls to the error share or whose sign no group can carry under the rule.

    Returns:
        The leaf, the number of groups that carry their sign as meant, and the number of all groups.
    """
    decoder, rule, merge, bench = variant
    rules = rule if isinstance(rule, tuple) else (rule,)
    member = packing.members(packing.family_of(decoder), bench)
    read = packing.reading(decoder, wheel, merge, bench)
    if read.kind == "free":
        read = packing.shift_reading("PAIR-", read.index, read.modulus)

    leaf = []
    meant = 0
    for block in templates:
        setting = packing.settings(read, [ID[packing.sign_token(line.sign)] for line in block.lines])
        if decoder[0] == "FREE":
            setting = [int(rng.integers(read.modulus)) for _ in block.lines]

        carriers = [{at: carriers_of(read.table[row], name, member, rng) for at, row in enumerate(setting) if row >= 0} for name in rules]
        carriers = [{at: by_value for at, by_value in by_line.items() if by_value} for by_line in carriers]
        strings = [plain_string(by_line, max(len(line.units) for line in block.lines), rng) for by_line in carriers]
        lines = []
        for at, line in enumerate(block.lines):
            units = []
            for column in range(len(line.units)):
                tokens = [by_line.get(at, {}).get(string[column]) for by_line, string in zip(carriers, strings)]
                unit = None
                if rng.random() >= error and all(tokens):
                    unit = group_carrying(tuple(str(rng.choice(choice)) for choice in tokens), rules, member, rng)

                meant += unit is not None
                units.append(unit if unit is not None else POOL[rng.integers(len(POOL))])

            lines.append(packing.Line(line.sign, tuple(units)))

        leaf.append(Block(block.name, tuple(lines)))

    return leaf, meant, sum(len(line.units) for block in templates for line in block.lines)


def carriers_of(row: np.ndarray, rule: str, member: frozenset[str], rng: np.random.Generator) -> dict[int, list[str]]:
    """
    For every plain value of a setting the signs that give it and that a group can carry.
    """
    carriers: dict[int, list[str]] = {}
    for number, plain in enumerate(row[: packing.SIZE]):
        if plain >= 0 and can_carry(TOKENS[number], rule, member, rng):
            carriers.setdefault(int(plain), []).append(TOKENS[number])

    return carriers


def can_carry(token: str, rule: str, member: frozenset[str], rng: np.random.Generator) -> bool:
    key = (token, rule, member)
    if key not in CARRIABLE:
        CARRIABLE[key] = group_carrying((token,), (rule,), member, rng) is not None

    return CARRIABLE[key]


def plain_string(by_line: dict[int, dict[int, list[str]]], length: int, rng: np.random.Generator) -> list[int]:
    """
    A plain string for one block: values every line with a setting can carry (when there are none,
    values some line can carry), drawn with unequal frequencies (the value of rank r has the weight
    1 / (1 + r) ** SKEW); -1 where nothing can be carried.
    """
    if not by_line:
        return [-1] * length

    values = set.intersection(*(set(carriers) for carriers in by_line.values()))
    if not values:
        values = set.union(*(set(carriers) for carriers in by_line.values()))

    if not values:
        return [-1] * length

    order = rng.permutation(sorted(values))
    weights = 1 / (1 + np.arange(len(order))) ** SKEW
    return [int(value) for value in rng.choice(order, size=length, p=weights / weights.sum())]


def group_carrying(tokens: tuple[str, ...], rules: tuple[str, ...], member: frozenset[str], rng: np.random.Generator) -> tuple[str, ...] | None:
    """
    A real group of the leaf rewritten so that it carries the given sign under every rule.
    """
    for _ in range(TRIES):
        word = POOL[rng.integers(len(POOL))]
        for token, rule in zip(tokens, rules):
            word = rewritten(word, rule, token, member) if word else None

        if word and all(packing.carried(word, rule, member) == packing.GALLOWS.get(token, token) for token, rule in zip(tokens, rules)):
            return word

    return None


def rewritten(word: tuple[str, ...], rule: str, token: str, member: frozenset[str]) -> tuple[str, ...] | None:
    if rule == "unit_last":
        return word[: len(word) - packing.ending_unit(word)[1]] + packing.UNIT_GLYPHS.get(token, (token,))

    if len(packing.glyphs(token)) != 1:
        return None

    rest = packing.without_start(word)
    head = word[: len(word) - len(rest)]
    if rule == "first":
        return (token,) + word[1:]

    if rule == "second":
        return word[:1] + (token,) + word[2:]

    if rule == "last":
        return word[:-1] + (token,)

    if rule == "penult":
        return word[:-2] + (token,) + word[-1:] if len(word) > 1 else None

    if rule == "after_start":
        return head + (token,) + rest[1:]

    if rule in ("gallows", "after_gallows"):
        at = next((place for place, glyph in enumerate(word) if glyph in packing.GALLOWS), None)
        if at is None:
            return head + (token,) + rest if rule == "gallows" else None

        return word[:at] + (token,) + word[at + 1 :] if rule == "gallows" else word[: at + 1] + (token,) + word[at + 2 :]

    if rule in ("before_e", "after_e"):
        if "e" not in word:
            return None

        at = word.index("e")
        if rule == "before_e":
            return word[: max(at - 1, 0)] + (token,) + word[at:]

        while at < len(word) and word[at] == "e":
            at += 1

        return word[:at] + (token,) + word[at + 1 :]

    places = [place for place, glyph in enumerate(word) if packing.GALLOWS.get(glyph, glyph) in member and (rule != "first_in_after_start" or place >= len(head))]
    if not places:
        return {"first_in": (token,) + word, "last_in": word + (token,), "first_in_after_start": head + (token,) + rest}[rule]

    at = places[-1] if rule == "last_in" else places[0]
    return word[:at] + (token,) + word[at + 1 :]


def real_groups() -> list[tuple[str, ...]]:
    groups = []
    for block in packing.transcript_blocks(packing.TRANSCRIPT_WORDS):
        groups.extend(unit for line in block.lines for unit in line.units)

    for block in packing.PACK["leaf_project"]:
        groups.extend(packing.glyphs(word) for line in block["lines"] for word in line["words"])

    return groups


@dataclass
class Candidate:
    variant: Variant
    real: int
    mean: float
    spread: float
    distance: float
    share: float
    behaviour: bytes


@dataclass
class Verdict:
    real: int
    shuffled: float
    signs: float | None
    wheel: float | None
    shuffled_mean: float
    signs_mean: float | None
    wheel_mean: float | None

    @property
    def worst(self) -> float:
        """
        The largest of the null shares that exist for the variant.
        """
        return max(value for value in (self.shuffled, self.signs, self.wheel) if value is not None)


POOL = real_groups()
CARRIABLE: dict[tuple, bool] = {}
