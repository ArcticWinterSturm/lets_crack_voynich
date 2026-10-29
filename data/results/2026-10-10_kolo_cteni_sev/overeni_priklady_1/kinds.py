"""
Control of the proposal 'priklady': its table 'what kind of list' applied to texts that cannot be a rule list.

Question  The proposal sorts rings 1 and 3 by four kinds of list. Paradigm: many pairs of words one glyph
          apart. Syllabary: the keys in the order of the row. Key with pairs: one key, one value. Rule list
          with examples: what is left, nothing asked of it. Then it says what the examples are: forms the book
          does not otherwise use (the 20 words after a group against draws of 20 words of hand 1). Does the
          same procedure say the same of a text with the same marks that is no list of rules?
Controls  ring words dealt   the 48 words of the rings dealt over the word places, the marks stay
          labels             48 labels of the book one after another, put on the word places of the rings
          ring texts         48 words of the ring texts of other pages one after another
          text of hand 1     48 words of the paragraphs of hand 1 one after another
          TRIALS trials each; the labels, ring texts and paragraphs start at a place drawn by lot.
Steps     paradigm   pairs of different words one glyph apart, 'yes' when at most LEVEL of DRAWS draws of 48
                     tokens have as many, against each of three pools (labels, ring texts, first words of
                     lines of hands 2, 3, 5: the three the reader quotes for the column of f66r)
          syllabary  the last marks in order against their place in the row (rank correlation, shuffled);
                     the marks stay in every control, so the answer is that of the rings
          one value  a group that stands twice with two different words after it; the same
          examples   the reader's test: the median of the 20 words after a group, and how many of them the
                     book writes nowhere else, against DRAWS draws of 20 tokens of hand 1 (the word itself
                     not counted); 'odd' when at most LEVEL of the draws are as far out
          contrast   the median of the words after a group at most 2.5 and of the later words at least 40
Times in the book as written, outside f57v.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > kinds_run.txt
"""

from __future__ import annotations

import base
import lists
import corpus
import random
import statistics

SEED = 5704
TRIALS = 1000
DRAWS = 3000
LEVEL = 0.05
ROW = "o l d r v x k m f 169 t r? 170 171 y c 172".split()


def main() -> None:
    rng = random.Random(SEED)
    rings = base.rings()
    ring_words = [text for name in ("ring3", "ring1") for text, is_mark in rings[name] if not is_mark]
    first, later = places(rings)
    print(f"the rings: {len(ring_words)} words, {len(first)} right after a group, {len(later)} later in an entry")

    marks_only(rings, rng)

    pools = lists.draw_pools()
    quoted = {name: pools[name] for name in ("labels (L)", "ring texts (C)", "hands 2, 3, 5, first in line")}
    near_draws = {name: sorted(lists.one_apart(rng.sample(pool, len(ring_words)))[0] for _ in range(DRAWS)) for name, pool in quoted.items()}
    hand1 = base.pool("P", "1")
    rare_draws = [[base.times(word, "written") - 1 for word in rng.sample(hand1, len(first))] for _ in range(DRAWS)]
    medians = [statistics.median(drawn) for drawn in rare_draws]
    zeros = [sum(value <= 0 for value in drawn) for drawn in rare_draws]

    def judged(words: list[str], own: int) -> dict[str, bool]:
        near = lists.one_apart(words)[0]
        times = [base.times(word, "written") - own for word in words]
        after = [times[place] for place in first]
        rest = [times[place] for place in later]
        median, nowhere = statistics.median(after), sum(value <= 0 for value in after)
        found = {f"paradigm against {name}": sum(n >= near for n in drawn) / DRAWS <= LEVEL for name, drawn in near_draws.items()}
        found["examples odd by the median"] = sum(m <= median for m in medians) / DRAWS <= LEVEL
        found["examples odd by words nowhere else"] = sum(z >= nowhere for z in zeros) / DRAWS <= LEVEL
        found["examples odd by both"] = found["examples odd by the median"] and found["examples odd by words nowhere else"]
        found["as far out as the rings on both (median 2.5, 9 nowhere else)"] = median <= 2.5 and nowhere >= 9
        found["contrast: after at most 2.5, later at least 40"] = median <= 2.5 and statistics.median(rest) >= 40
        return found

    real = judged(ring_words, 0)
    print("\nthe rings themselves")
    for key, value in real.items():
        print(f"   {key:66} {'yes' if value else 'no'}")

    rows = {
        "labels": [token.written for token in corpus.tokens() if token.kind == "L" and token.page != base.PAGE and token.noise == "-" and len(base.glyphs(token.written)) > 1],
        "ring texts": [word for _, row in lists.ring_texts() for word in row],
        "text of hand 1": hand1,
    }
    for control in ("ring words dealt", "labels", "ring texts", "text of hand 1"):
        tally = dict.fromkeys(real, 0)
        for _ in range(TRIALS):
            if control == "ring words dealt":
                words, own = rng.sample(ring_words, len(ring_words)), 0
            else:
                at = rng.randrange(len(rows[control]) - len(ring_words))
                words, own = rows[control][at : at + len(ring_words)], 1
            for key, value in judged(words, own).items():
                tally[key] += value
        print(f"\ncontrol: {control} ({TRIALS} trials)")
        for key, hits in tally.items():
            print(f"   {key:66} {hits / TRIALS:6.1%}")
        fits = TRIALS - tally["paradigm against ring texts (C)"]
        print(f"   {'left as a rule list with examples (no paradigm against ring texts)':66} {fits / TRIALS:6.1%}")


def places(rings: dict[str, tuple[base.Item, ...]]) -> tuple[list[int], list[int]]:
    """
    The places of the words right after a group and of the later words of an entry among the 48 ring words,
    ring 3 first; the header of ring 3 is neither, as in the reader's cut.
    """
    first, later, at = [], [], 0
    for name in ("ring3", "ring1"):
        for marks, words in base.entries(rings[name]):
            for number in range(len(words)):
                if marks:
                    (first if number == 0 else later).append(at)
                at += 1
    return first, later


def marks_only(rings: dict[str, tuple[base.Item, ...]], rng: random.Random) -> None:
    place = {sign: number for number, sign in enumerate(ROW, 1)}
    place["p"] = place["f"]
    found = [(marks, words) for name in ("ring3", "ring1") for marks, words in base.entries(rings[name]) if marks]
    last = [base.glyphs(marks[-1])[-1] for marks, _ in found]
    kept = [place[sign] for sign in last if sign in place]
    value = lists_spearman(list(range(len(kept))), kept)
    dealt = [lists_spearman(list(range(len(kept))), rng.sample(kept, len(kept))) for _ in range(5000)]
    print(f"\nsyllabary: last marks {' '.join(last)}; {len(kept)} on the row, rho of order against place {value:+.2f}; shuffled as large in {sum(abs(x) >= abs(value) for x in dealt) / 5000:.1%}")
    seen: dict[tuple[str, ...], list[str]] = {}
    for marks, words in found:
        seen.setdefault(marks, []).append(words[0] if words else "-")
    twice = {" ".join(marks): after for marks, after in seen.items() if len(after) > 1}
    print(f"one key, one value: groups that stand twice: {twice}")
    by_last: dict[str, list[str]] = {}
    for marks, words in found:
        by_last.setdefault(base.glyphs(marks[-1])[-1], []).append(words[0] if words else "-")
    print(f"the same by the last mark alone (the key of the premise): {{{', '.join(f'{sign}: {after}' for sign, after in by_last.items() if len(after) > 1)}}}")


def lists_spearman(one: list[float], other: list[float]) -> float:
    a, b = ranked(one), ranked(other)
    mean_a, mean_b = statistics.mean(a), statistics.mean(b)
    top = sum((x - mean_a) * (y - mean_b) for x, y in zip(a, b))
    bottom = (sum((x - mean_a) ** 2 for x in a) * sum((y - mean_b) ** 2 for y in b)) ** 0.5
    return top / bottom if bottom else 0.0


def ranked(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda at: values[at])
    out = [0.0] * len(values)
    at = 0
    while at < len(order):
        stop = at
        while stop + 1 < len(order) and values[order[stop + 1]] == values[order[at]]:
            stop += 1
        for place in range(at, stop + 1):
            out[order[place]] = (at + stop) / 2
        at = stop + 1
    return out


if __name__ == "__main__":
    main()
