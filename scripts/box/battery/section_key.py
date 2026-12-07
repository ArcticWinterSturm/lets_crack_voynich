"""
The setting of a SECTION of a text under a key that is otherwise frozen: a reader who has the key but was not told
the setting of a paragraph (a shift of the row, one of a few tables) tries every setting and keeps the one under which
the section reads best. Beside box.battery.additive_key, which searches the key itself.

settled    every group of words (a section, or the sections that share a sign) takes one of K settings. Given are, per
           chain, the letters of its words under every setting (K rows; -1 a word that setting cannot read). The
           value of a choice is log2 P(letters) under the padded trigram of the language over the runs of read
           words, an unread word UNREAD bits (two letters drawn from seventeen, more than a letter of nonsense
           costs: at the price of one drawn letter the setting that reads least won on planted texts). Start: every group alone, on its own words. Then sweeps over the groups, each taking
           the setting that is best with its neighbours in the chains as they stand, until a sweep changes nothing.
aligned    a first guess of the SHIFTS of groups before any key: the counts of the places of the row in every group
           are turned against the sum of the groups laid so far (largest first) to the turn with the highest cosine;
           then every group once more against the sum of the others. Group 0 of the order (the largest) is the zero.
polished   stage 3 of additive_key.search alone, from a key in hand: the ascent on the full score, then `kicks` times
           `kick` parameters to random values and an ascent, kept when better.
"""

from __future__ import annotations

import numpy as np

from box.battery import many_to_one
from box.battery import additive_key
from box.plaintext import folded17

LETTERS = folded17.SIZE
START = folded17.START
UNREAD = -2 * float(np.log2(LETTERS))
SWEEPS = 8
ALIGN_PASSES = 2


def language_bits(letters: np.ndarray, model: folded17.Model) -> float:
    """log2 P of a chain under the padded trigram, runs broken by an unread word (-1), which costs UNREAD."""
    letters = np.asarray(letters, dtype=np.int64)
    if not len(letters):
        return 0.0
    read = letters >= 0
    one = np.concatenate([[START], letters])[: len(letters)]
    two = np.concatenate([[START, START], letters])[: len(letters)]
    two = np.where((one >= 0) & (two >= 0), two, START)
    one = np.where(one >= 0, one, START)
    return float(model.tri[two[read], one[read], letters[read]].sum()) + UNREAD * float((~read).sum())


def settled(
    chains: list[np.ndarray],
    groups: list[np.ndarray],
    count: int,
    model: folded17.Model,
    start: np.ndarray | None = None,
    sweeps: int = SWEEPS,
) -> np.ndarray:
    """
    Per group the setting it reads best under (module, settled).

    Args:
        chains: Per chain an array (K, words): the letter of every word under every setting, -1 unread.
        groups: Per chain the group of every word (0 .. count - 1).
        count: The number of groups.
        start: A choice to start the sweeps from; left out, every group alone.
    """
    if not count:
        return np.zeros(0, dtype=np.int64)
    settings = chains[0].shape[0] if chains else 1
    holds = [np.flatnonzero([(group == number).any() for group in groups]) for number in range(count)]

    def value(at: int, choice: np.ndarray) -> float:
        picked = chains[at][choice[groups[at]], np.arange(chains[at].shape[1])]
        return language_bits(picked, model)

    if start is None:
        choice = np.zeros(count, dtype=np.int64)
        for number in range(count):
            alone = np.zeros(settings)
            for at in holds[number]:
                mine = groups[at] == number
                for setting in range(settings):
                    alone[setting] += language_bits(chains[at][setting][mine], model)
            choice[number] = int(np.argmax(alone))
    else:
        choice = np.array(start, dtype=np.int64)

    for _ in range(sweeps):
        moved = False
        for number in range(count):
            had = int(choice[number])
            found = np.zeros(settings)
            for setting in range(settings):
                choice[number] = setting
                found[setting] = sum(value(at, choice) for at in holds[number])
            best = int(np.argmax(found))
            choice[number] = had if found[had] >= found[best] else best
            moved |= choice[number] != had
        if not moved:
            break
    return choice


def aligned(counts: np.ndarray) -> np.ndarray:
    """
    Per group the shift (0..16) that lays its places on those of the others (module, aligned).

    Args:
        counts: (groups, 17) the number of words of every group at every place of the row.
    """
    counts = np.asarray(counts, dtype=float)
    shifts = np.zeros(len(counts), dtype=np.int64)
    if len(counts) < 2:
        return shifts
    order = np.argsort(-counts.sum(1), kind="stable")
    total = counts[order[0]].copy()
    for number in order[1:]:
        shifts[number] = best_turn(total, counts[number])
        total += np.roll(counts[number], shifts[number])
    for _ in range(ALIGN_PASSES):
        for number in order[1:]:
            total -= np.roll(counts[number], shifts[number])
            shifts[number] = best_turn(total, counts[number])
            total += np.roll(counts[number], shifts[number])
    return shifts


def best_turn(total: np.ndarray, mine: np.ndarray) -> int:
    """The turn of `mine` with the highest cosine against `total`; 0 for an empty group."""
    if not mine.sum() or not total.sum():
        return 0
    return int(np.argmax([float(total @ np.roll(mine, turn)) for turn in range(LETTERS)]))


def polished(
    stream: additive_key.Stream,
    key: additive_key.Key,
    model: folded17.Model,
    budget: many_to_one.Budget,
    rng: np.random.Generator,
) -> additive_key.Found:
    """The key after the ascent and the kicks of the budget (module, polished)."""
    if not stream.letters:
        return additive_key.Found(key, 0.0, 0)
    none = np.zeros(0)
    key = stream.climb(key, model, rng, none, 0, budget.sweeps)
    value = stream.score(key, model)
    for _ in range(budget.kicks):
        theta = key.theta.copy()
        where = rng.choice(stream.n_params, size=min(budget.kick, stream.n_params), replace=False)
        theta[where] = stream.random_values(where, rng)
        kicked = stream.climb(additive_key.Key(theta, key.sigma), model, rng, none, 0, budget.sweeps)
        found = stream.score(kicked, model)
        if found > value:
            key, value = kicked, found
    return additive_key.Found(key, float(value), stream.letters)
