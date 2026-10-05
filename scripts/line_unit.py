"""
The line as a unit: what the place of a word in its line says about the word, what is done to the last word of
a line, and whether the period of the grille test is anything more than the place in the line (RemoteFox, 4 Oct 2026)

place   For every place in the line (first, second, third, inside, third from the end, before the last, last;
        lines of at least LEAST words, first lines of paragraphs left out because of their p and f) the share of
        words with a beginning, with a bare bench in front, with a tall glyph, with an ending, the length, the
        share of words written once and of glued words (words the careful cut divides). Then the bits the place
        gives about the beginning, the core, the ending, the length and the three flags, over the same lines
        with the order of words shuffled inside every line (the null). The same without the first place and
        without the first and the last one. Four corpora (metrics.STACKS, free variants merged), hands 1, 2, 3.
        Control: into a shuffled text a word with a beginning is moved to the third place in PLANTED_PLACE of
        the lines; the test must see it.
        The second word: its share of beginnings against what the words inside the line do after a word like the
        first one (after its last glyph, after a word with a beginning, after both), and by whether the first
        word has a beginning or had an extra glyph taken off (difference against second words dealt to other
        lines), on all lines and on lines whose first two words are not glued (in the cut corpora the second
        word is often the back half of the first one).
end     The rule of the end of a line, the twin of the rule of the letters in corpus.py. A tail of one or two
        glyphs is marked when it ends the last word of a line ENRICHED times as often as a word before the end.
        Three kinds:
        off    the final glyph of a marked tail is taken off (oly -> ol),
        swap   it is replaced by another final glyph (okam -> okal),
        short  an ending of word_parts.ENDINGS is added (the last word was cut short).
        Every kind fires only when the restored word has no marked tail and stands in the reference REST_FLOOR
        times and more and RATIO times as often as the word as written. The reference is one for every place
        the rule is tried at: the words before the last TESTED words of the lines (review of 5 Oct 2026,
        finding 2.2: with a reference of its own the word before the last was blocked by the oly and okam of
        the ends of lines). Blind hits: the same rule on the word before the last and on the third from the end.
        Off and swap can fire only on a word with a marked tail, and the tails are picked as commoner at the end,
        so the ratio of hits to blind hits repeats the ratio of the tails (finding 2.1). Printed beside it: how
        many words have a marked tail at each place, on how many of those the kind fires, and the hits with the
        tails learned on the other half of the lines.
        Control (finding 2.3): a text with no habit at the end is made of the same lines, the last word dropped
        and the rest shuffled inside the line. The habit of the kind is planted on its last word in each share
        of PLANTED of the lines (y added after l or r; a final r or l turned into m; an ending of
        word_parts.ENDINGS cut off). The tails are learned again from the planted text and the rule must undo
        the changes; the share 0 shows what the rule finds where nothing was planted.
        Then the share of words written once at the end of a line before and after the rule, against the word
        before the last, against words inside of the same lengths, and against the order shuffled inside the
        line; "free" is the bound, off or swap with no floor.
        The rule reads the words as transcribed (not merged); words written once are counted with the free
        variants merged, over the whole text of paragraphs. The functions end_tails, marked, inside_words,
        final_glyphs and restored are written to be moved to corpus.py.
grille  The statistic of grille_test.py (front piece against back piece, folding, blocks from the second and
        from the first word of a line) on the text as written and cut carefully and loosely
        (unglued.read_as_manuscript, free variants merged as machines_grille.manuscript_lines merges them),
        against nulls that keep more and more: the whole page shuffled; words dealt among the same places from
        the start of the line inside a page (first lines of paragraphs apart); the same with the last word of
        a line kept last; among the same places in lines of the same length inside the hand; among the same places with the first and last glyph
        of the word kept (the seam) inside the hand. Control: the text itself written through a grille of
        PERIOD cells (in SHARES of the blocks the words are put into a fixed order of windows), against the
        same null. Nothing is read from or written to the stores of grille_test.py.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_unit.py > line_unit_run.txt
"""

from __future__ import annotations

import corpus
import random
import unglued
import argparse
import functools
import statistics
import grille_test
import numpy as np
from metrics import STACKS
from slot_rings import cut
from word_parts import parts
from typing import NamedTuple
from slot_rings import mutual
from word_parts import ENDINGS
from collections import Counter
from dataclasses import dataclass
from machines_grille import manuscript_lines

HANDS = "123"
LEAST = 6
LEAST_END = 4
SHUFFLES = 60
DEALS = 200
PLANTED = (0.0, 0.05, 0.1, 0.2, 0.4)
TESTED = 3
HABIT_AFTER = ("l", "r")
PLANTED_PLACE = (0.1, 0.3, 0.6)
CORE_FLOOR = 5
SHOWN = 12
TALL = {"t", "k", "p", "f", "cth", "ckh", "cph", "cfh"}
PLACES = ("first", "second", "third", "inside", "third from end", "before last", "last")
BEGINNINGS = ("qo", "o", "q", "d", "y", "s", "-")
FEATURES = {"beginning": "begin", "core": "core", "ending": "ending", "length": "length", "written once": "once", "glued": "glued", "tall glyph": "tall"}
KEPT = {"all places": PLACES, "without the first": PLACES[1:], "without first and last": PLACES[1:-1]}
KINDS = ("off", "swap", "short")
FORMS = ("written", "careful", "loose")
GRILLE_PERIODS = range(8, 101)
GRILLE_SHUFFLES = 30
LAYOUTS = {"blocks from the second word of a line": 1, "blocks from the first word of a line": 0}
PERIOD = 9
SHARES = (0.0, 0.25, 0.5, 1.0)
NEAR = range(8, 13)

Word = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("parts", nargs="*", help="place, end, grille (all when none is given)")
    chosen = parser.parse_args().parts or ["place", "end", "grille"]
    known = {"place": place_in_line, "end": line_end, "grille": grille_null}
    for part in chosen:
        known[part]()


def place_in_line() -> None:
    print(f"PLACE IN THE LINE: lines of at least {LEAST} words, first lines of paragraphs left out, free variants merged")
    print(f"bits = I(place; part) over the same lines with the words shuffled inside the line, {SHUFFLES} times (z in brackets)")
    for stack in STACKS:
        for hand in HANDS:
            rng = random.Random(f"place {stack} {hand}")
            lines = featured(stack, hand)
            print(f"\n{stack}, hand {hand}: {len(lines)} lines, {sum(map(len, lines))} words")
            show_places(lines)
            show_bits(lines, rng)
            show_planted_place(lines, rng)
            second_word(lines, rng)


def featured(stack: str, hand: str) -> list[list[Seen]]:
    """
    The lines of a hand with every word described; a core written under CORE_FLOOR times in them is "*".
    """
    once = {w for w, n in Counter(p.word for line in text_lines(stack, True) for p in line.words).items() if n == 1}
    lines = [line.words for line in text_lines(stack, True) if line.hand == hand and not line.first and len(line.words) >= LEAST]
    cores = Counter(parts(p.word)[1] for line in lines for p in line)
    out = []
    for line in lines:
        out.append([])
        for p in line:
            begin, core, ending = parts(p.word)
            out[-1].append(Seen(begin, core if cores[core] >= CORE_FLOOR else "*", ending, min(len(p.word), 9), p.word in once, p.glued, bool(TALL & set(p.word)), begin == "-" and p.word[0] == "ch", p.letter, p.word[-1]))
    return out


def place_of(k: int, n: int) -> str:
    if k < 3:
        return PLACES[k]
    return PLACES[k - n] if n - k <= 3 else "inside"


def show_places(lines: list[list[Seen]]) -> None:
    by_place: dict[str, list[Seen]] = {place: [] for place in PLACES}
    for line in lines:
        for k, word in enumerate(line):
            by_place[place_of(k, len(line))].append(word)

    endings = [e for e, _ in Counter(w.ending for line in lines for w in line).most_common(9)]
    print(f"  {'place':<16}{'words':>7}{'beginning':>10}{'bare ch':>8}{'tall':>6}{'ending':>7}{'length':>7}{'once':>6}{'glued':>6}   beginnings " + " ".join(f"{b:>4}" for b in BEGINNINGS) + "   endings " + " ".join(f"{e:>4}" for e in endings))
    for place, words in by_place.items():
        n = len(words)
        seen, ends = Counter(w.begin for w in words), Counter(w.ending for w in words)
        print(
            f"  {place:<16}{n:>7}{share(w.begin != '-' for w in words):>10.1%}{share(w.bench for w in words):>8.1%}{share(w.tall for w in words):>6.0%}{share(w.ending != '-' for w in words):>7.0%}"
            f"{statistics.fmean(w.length for w in words):>7.2f}{share(w.once for w in words):>6.1%}{share(w.glued for w in words):>6.1%}              "
            + " ".join(f"{seen[b] / n:>4.0%}" for b in BEGINNINGS)
            + "           "
            + " ".join(f"{ends[e] / n:>4.0%}" for e in endings)
        )


def show_bits(lines: list[list[Seen]], rng: random.Random) -> None:
    real = place_bits(lines)
    nulls = [place_bits(shuffled_inside(lines, rng)) for _ in range(SHUFFLES)]
    print(f"  {'bits over the null':<24}" + "".join(f"{name:>24}" for name in KEPT))
    for feature in FEATURES:
        cells = []
        for name in KEPT:
            mixed = [null[feature, name] for null in nulls]
            mean, spread = statistics.fmean(mixed), statistics.pstdev(mixed) or 1e-9
            cells.append(f"{real[feature, name] - mean:>12.4f} ({(real[feature, name] - mean) / spread:>+7.1f})")
        print(f"  {feature:<24}" + "".join(f"{cell:>24}" for cell in cells))


def place_bits(lines: list[list[Seen]], features: tuple[str, ...] = tuple(FEATURES)) -> dict[tuple[str, str], float]:
    placed = [(place_of(k, len(line)), word) for line in lines for k, word in enumerate(line)]
    return {(feature, name): mutual([(place, getattr(word, FEATURES[feature])) for place, word in placed if place in kept]) for feature in features for name, kept in KEPT.items()}


def shuffled_inside(lines: list[list[Seen]], rng: random.Random) -> list[list[Seen]]:
    return [rng.sample(line, len(line)) for line in lines]


def show_planted_place(lines: list[list[Seen]], rng: random.Random) -> None:
    """
    The control: in a shuffled text a word with a beginning is moved to the third place in a part of the lines.
    """
    for part in PLANTED_PLACE:
        planted = shuffled_inside(lines, rng)
        before = share(line[2].begin != "-" for line in planted)
        for line in planted:
            later = [k for k in range(3, len(line) - 1) if line[k].begin != "-"]
            if rng.random() < part and line[2].begin == "-" and later:
                k = rng.choice(later)
                line[2], line[k] = line[k], line[2]

        after = share(line[2].begin != "-" for line in planted)
        key = ("beginning", "without first and last")
        real = place_bits(planted, key[:1])[key]
        mixed = [place_bits(shuffled_inside(planted, rng), key[:1])[key] for _ in range(SHUFFLES)]
        print(f"  control: beginnings at the third place of a shuffled text raised from {before:.1%} to {after:.1%}: {real - statistics.fmean(mixed):.4f} bits over the null without first and last (z {(real - statistics.fmean(mixed)) / (statistics.pstdev(mixed) or 1e-9):+.1f})")


def second_word(lines: list[list[Seen]], rng: random.Random) -> None:
    has = lambda word: word.begin != "-"
    inner = [(line[k], line[k + 1]) for line in lines for k in range(2, len(line) - 2)]
    edge = [(line[0], line[1]) for line in lines]
    overall = share(has(b) for _, b in inner)
    print(f"  second word: with a beginning {share(has(b) for _, b in edge):.1%}, a word inside the line {overall:.1%}")
    views = {"the last glyph of the word before": lambda w: w.last, "whether the word before has a beginning": has, "both": lambda w: (w.last, has(w))}
    for name, view in views.items():
        rates = {key: share(has(b) for a, b in inner if view(a) == key) for key in {view(a) for a, _ in inner}}
        print(f"    foretold from {name:<40} {statistics.fmean(rates.get(view(a), overall) for a, _ in edge):.1%}")

    print(f"    inside the line: after a word with a beginning {share(has(b) for a, b in inner if has(a)):.1%}, after a word without {share(has(b) for a, b in inner if not has(a)):.1%}")
    whole = [(a, b) for a, b in edge if not a.glued and not b.glued]
    print(f"    lines whose first two words are not glued (not pieces of a glued word): {len(whole)}, second with a beginning {share(has(b) for _, b in whole):.1%}")
    for name, test in (("has a beginning", has), ("had an extra glyph taken off", lambda w: w.letter)):
        for label, pairs in (("all lines", edge), ("not glued", whole)):
            show_dependence(f"{name}, {label}", pairs, test, rng)


def show_dependence(name: str, pairs: list[tuple[Seen, Seen]], test, rng: random.Random) -> None:
    has = lambda word: word.begin != "-"
    flags = [test(a) for a, _ in pairs]
    if not any(flags) or all(flags):
        return

    split_by = lambda seconds: share(has(b) for b, flag in zip(seconds, flags) if flag) - share(has(b) for b, flag in zip(seconds, flags) if not flag)
    seconds = [b for _, b in pairs]
    real = split_by(seconds)
    yes, no = [b for b, flag in zip(seconds, flags) if flag], [b for b, flag in zip(seconds, flags) if not flag]
    dealt = []
    for _ in range(DEALS):
        rng.shuffle(seconds)
        dealt.append(split_by(seconds))
    print(f"    first word {name:<42} {len(yes):>4} lines, second with a beginning {share(map(has, yes)):.1%}; otherwise {len(no):>4} lines, {share(map(has, no)):.1%}; difference {real:+.1%} (z {real / (statistics.pstdev(dealt) or 1e-9):+.1f} against second words dealt to other lines)")


def line_end() -> None:
    print(f"\n\nTHE END OF THE LINE: text of paragraphs, all hands, lines of at least {LEAST_END} words, words as transcribed")
    print(f"a kind fires when the restored word stands before the last {TESTED} words of lines {corpus.REST_FLOOR} times and more and {corpus.RATIO} times as often as the word as written")
    for stack in STACKS:
        rng = random.Random(f"end {stack}")
        lines = [line for line in text_lines(stack, False) if len(line.words) >= LEAST_END]
        words = [[p.word for p in line.words] for line in lines]
        tails = end_tails(words)
        print(f"\n{stack}: {len(lines)} lines; tails of the last word against a word before the end: " + " ".join(f"{''.join(t)} x{ratio:.1f}" for t, ratio in sorted(tails.items(), key=lambda item: -item[1])))
        plain = [line for line in lines if not marked(line.words[-1].word, tails)]
        print(
            f"  glued (the careful cut divides it): last {share(line.words[-1].glued for line in lines):.1%}, last without such a tail {share(line.words[-1].glued for line in plain):.1%}, "
            f"before last {share(line.words[-2].glued for line in lines):.1%}, inside {share(p.glued for line in lines for p in line.words[2:-2]):.1%}"
        )
        for kind in KINDS:
            show_kind(lines, words, tails, kind, rng)
        show_once(stack, lines, words, tails, rng)


def end_tails(lines: list[list[Word]]) -> dict[Word, float]:
    """
    The tails of one and of two glyphs that end the last word of a line at least ENRICHED times as often as a
    word before the end.
    """
    before = Counter(tail for line in lines for word in line[:-1] for tail in tails_of(word))
    seen = Counter(tail for line in lines for tail in tails_of(line[-1]))
    words = sum(len(line) - 1 for line in lines)
    ratios = {tail: (n / len(lines)) / (max(before[tail], 1) / words) for tail, n in seen.items() if n >= corpus.GLYPH_FLOOR}
    return {tail: ratio for tail, ratio in ratios.items() if ratio >= corpus.ENRICHED}


def tails_of(word: Word) -> list[Word]:
    return [word[-size:] for size in (1, 2) if len(word) > size]


def marked(word: Word, tails: dict[Word, float]) -> bool:
    return any(tail in tails for tail in tails_of(word))


def inside_words(lines: list[list[Word]]) -> Counter:
    """
    How often every word stands before the last TESTED words of a line: the one reference for every place the
    rule is tried at, with none of the tried words in it.
    """
    return Counter(word for line in lines for word in line[:-TESTED])


def restored(word: Word, kind: str, tails: dict[Word, float], inside: Counter, finals: tuple[str, ...]) -> Word | None:
    """
    What the rule makes of a word at the end of a line, None when it does not fire.

    Args:
        word: The word as glyphs.
        kind: "off" takes the final glyph of a marked tail off, "swap" replaces it, "short" adds an ending.
            "free" is not a rule but a bound: off or swap with no floor, whenever the result is a commoner word.
        tails: The tails of the end of a line (end_tails).
        inside: The count of every word of the reference (inside_words).
        finals: The glyphs the words of the reference end with (final_glyphs).
    """
    if kind == "short":
        tried = [word + ending for ending in ENDINGS]
    elif not marked(word, tails):
        return None
    elif kind == "off":
        tried = [word[:-1]]
    elif kind == "swap":
        tried = [word[:-1] + (glyph,) for glyph in finals]
    else:
        tried = [word[:-1], *(word[:-1] + (glyph,) for glyph in finals)]

    tried = [w for w in tried if not marked(w, tails)]
    if not tried:
        return None

    best = max(tried, key=lambda w: inside[w])
    if kind == "free":
        return best if inside[best] > inside[word] else None

    if inside[best] >= corpus.REST_FLOOR and inside[best] >= corpus.RATIO * inside[word]:
        return best
    return None


def final_glyphs(inside: Counter) -> tuple[str, ...]:
    seen = Counter()
    for word, n in inside.items():
        seen[word[-1]] += n
    return tuple(g for g, n in seen.items() if n >= corpus.GLYPH_FLOOR)


def show_kind(lines: list[TextLine], words: list[list[Word]], tails: dict[Word, float], kind: str, rng: random.Random) -> None:
    hits = {at: fired(words, kind, tails, at) for at in (1, 2, 3)}
    last = hits[1]
    by_hand = " / ".join(f"{share(k in last for k, line in enumerate(lines) if line.hand == hand):.1%}" for hand in HANDS)
    closing = share(k in last for k, line in enumerate(lines) if line.closing)
    print(f"  {kind:<6} last word {len(last):>4} ({len(last) / len(lines):.1%}), before last {len(hits[2]) / len(lines):.1%}, third from end {len(hits[3]) / len(lines):.1%}; hands 1 / 2 / 3 {by_hand}; last line of a paragraph {closing:.1%}")
    if kind != "short":
        show_tails(words, tails, kind, hits)
    changes = Counter(change_of(words[k][-1], new) for k, new in last.items())
    print("         changes: " + ", ".join(f"{a or '0'}>{b or '0'} {n}" for (a, b), n in changes.most_common(SHOWN)))
    seen = Counter((words[k][-1], new) for k, new in last.items())
    print("         " + ", ".join(f"{''.join(old)} -> {''.join(new)} {n}" for (old, new), n in seen.most_common(SHOWN)))
    show_planted_end(words, kind, rng)


def fired(words: list[list[Word]], kind: str, tails: dict[Word, float], at: int) -> dict[int, Word]:
    inside = inside_words(words)
    finals = final_glyphs(inside)
    out = {}
    for k, line in enumerate(words):
        new = restored(line[-at], kind, tails, inside, finals)
        if new:
            out[k] = new
    return out


def show_tails(words: list[list[Word]], tails: dict[Word, float], kind: str, hits: dict[int, dict[int, Word]]) -> None:
    """
    What the hits owe to the tails: how many words carry a marked tail at each place, on how many of those the
    kind fires, and the hits when the tails of a line are learned on the other half of the lines.
    """
    places = tuple(hits)
    carried = {at: sum(marked(line[-at], tails) for line in words) for at in places}
    inside = inside_words(words)
    finals = final_glyphs(inside)
    halves = [end_tails(words[k::2]) for k in (0, 1)]
    crossed = {at: sum(restored(line[-at], kind, halves[1 - k % 2], inside, finals) is not None for k, line in enumerate(words)) for at in places}
    print(
        "         last / before last / third from end: a marked tail "
        + " / ".join(f"{carried[at] / len(words):.1%}" for at in places)
        + "; of the words with a marked tail the kind fires on "
        + " / ".join(f"{len(hits[at]) / max(carried[at], 1):.0%}" for at in places)
        + "; with the tails learned on the other half of the lines "
        + " / ".join(f"{crossed[at] / len(words):.1%}" for at in places)
    )


def change_of(old: Word, new: Word) -> tuple[str, str]:
    same = 0
    while same < min(len(old), len(new)) and old[same] == new[same]:
        same += 1
    return "".join(old[same:]), "".join(new[same:])


def show_planted_end(words: list[list[Word]], kind: str, rng: random.Random) -> None:
    """
    The control: the lines without their last word and shuffled inside (no habit at the end), the habit of the
    kind planted on the new last word in a share of the lines, the tails learned again from that text.
    """
    for part in PLANTED:
        planted = [rng.sample(line[:-1], len(line) - 1) for line in words]
        common = inside_words(planted)
        truth = {}
        for k, line in enumerate(planted):
            new = habit(line[-1], kind)
            if new and rng.random() < part:
                truth[k] = line[-1]
                line[-1] = new

        tails = end_tails(planted)
        found = fired(planted, kind, tails, 1)
        right = sum(found.get(k) == old for k, old in truth.items())
        usual = [k for k, old in truth.items() if common[old] >= corpus.REST_FLOOR]
        wrong = sum(k in found and found[k] != old for k, old in truth.items())
        other = sum(k not in truth for k in found)
        learned = " ".join(f"{''.join(t)} x{ratio:.1f}" for t, ratio in sorted(tails.items(), key=lambda item: -item[1])[:SHOWN]) or "none"
        print(
            f"         control, planted in {part:.0%} of the lines: {len(truth)} last words changed ({len(truth) / len(planted):.1%}); tails learned again: {learned}; "
            f"the rule fired on {share(k in found for k in truth):.0%}, undone to the same word {right} ({right / max(len(truth), 1):.0%}), "
            f"of the {len(usual)} that were usual words {sum(found.get(k) == truth[k] for k in usual) / max(len(usual), 1):.0%}; restored to another word {wrong}; hits on unchanged words {other} ({other / (len(planted) - len(truth)):.1%})"
        )


def habit(word: Word, kind: str) -> Word | None:
    """
    The word as the habit of the kind would write it at the end of a line, None when the habit has nothing to change.
    """
    if kind == "short":
        ending = next((e for e in ENDINGS if word[-len(e) :] == e and len(word) > len(e)), None)
        return word[: -len(ending)] if ending else None

    if word[-1] not in HABIT_AFTER or len(word) < 2:
        return None
    return word + ("y",) if kind == "off" else word[:-1] + ("m",)


def show_once(stack: str, lines: list[TextLine], words: list[list[Word]], tails: dict[Word, float], rng: random.Random) -> None:
    """
    The share of words written once (free variants merged, counted over the whole text of paragraphs) by place,
    as written and after the rule on the last word and, as the blind twin, on the word before the last.
    """
    rest = [merged(p.word) for line in text_lines(stack, False) if len(line.words) < LEAST_END for p in line.words]
    plain = [[merged(w) for w in line] for line in words]
    print(f"  written once: first {once_at(plain, rest, 0):.1%}, second {once_at(plain, rest, 1):.1%}, inside {once_inside(plain, rest):.1%}, before last {once_at(plain, rest, -2):.1%}, last {once_at(plain, rest, -1):.1%}")
    counts = Counter(w for line in plain for w in line) + Counter(rest)
    by_length = {}
    for line in plain:
        for w in line[2:-2]:
            by_length.setdefault(len(w), []).append(counts[w] == 1)
    matched = statistics.fmean(share(by_length.get(len(line[-1]), [False])) for line in plain)
    excess = once_at(plain, rest, -1) - once_inside(plain, rest)
    dealt = []
    for _ in range(SHUFFLES):
        mixed = [rng.sample(line, len(line)) for line in plain]
        dealt.append(once_at(mixed, rest, -1) - once_inside(mixed, rest))
    print(f"    last minus inside {excess:+.1%} (z {(excess - statistics.fmean(dealt)) / (statistics.pstdev(dealt) or 1e-9):+.1f} against the order shuffled inside the line); words inside of the lengths of the last words {matched:.1%}")
    ends = [(marked(line[-1], tails), counts[merged(line[-1])] == 1) for line in words]
    middle = [(marked(w, tails), counts[merged(w)] == 1) for line in words for w in line[2:-2]]
    for label, group in (("last words", ends), ("words inside", middle)):
        print(f"    {label}: with a tail of the end of a line {share(m for m, _ in group):.1%}, written once among them {share(o for m, o in group if m):.1%}, among the others {share(o for m, o in group if not m):.1%}")
    left = {
        "last": [line.words[-1] for line in lines if counts[merged(line.words[-1].word)] == 1 and not marked(line.words[-1].word, tails)],
        "inside": [p for line in lines for p in line.words[2:-2] if counts[merged(p.word)] == 1 and not marked(p.word, tails)],
    }
    for label, group in left.items():
        print(f"    written once, no tail of the end, {label}: {len(group)} words, glued {share(p.glued for p in group):.0%}, outside the pattern of a word {share(cut(p.word) is None for p in group):.0%}: " + " ".join("".join(p.word) for p in group[:SHOWN]))
    for kind in (*KINDS, "all", "free"):
        shares = []
        for at in (1, 2):
            found: dict[int, Word] = {}
            for one in KINDS if kind == "all" else (kind,):
                found = {**fired(words, one, tails, at), **found}
            changed = [line[: len(line) - at] + [merged(found[k])] + line[len(line) - at + 1 :] if k in found else line for k, line in enumerate(plain)]
            shares.append((len(found) / len(plain), once_at(plain, rest, -at), once_at(changed, rest, -at)))
        print(f"    after {kind:<6} last word: fired {shares[0][0]:.1%}, written once {shares[0][1]:.1%} -> {shares[0][2]:.1%}; before last (blind): fired {shares[1][0]:.1%}, {shares[1][1]:.1%} -> {shares[1][2]:.1%}")


def merged(word: Word) -> Word:
    return corpus.glyphs_of("".join(word), True)


def once_at(lines: list[list[Word]], rest: list[Word], at: int) -> float:
    counts = Counter(w for line in lines for w in line) + Counter(rest)
    return share(counts[line[at]] == 1 for line in lines)


def once_inside(lines: list[list[Word]], rest: list[Word]) -> float:
    counts = Counter(w for line in lines for w in line) + Counter(rest)
    return share(counts[w] == 1 for line in lines for w in line[2:-2])


def grille_null() -> None:
    print(f"\n\nTHE GRILLE TEST AGAINST THE PLACE IN THE LINE: front piece against back piece, folding, N from {GRILLE_PERIODS[0]} to {GRILLE_PERIODS[-1]}, {GRILLE_SHUFFLES} shuffles for every null")
    print(f"for the text and for every null: the highest z over all N, the highest z over N {NEAR[0]} to {NEAR[-1]}, z at N 8 and 9; in brackets the text in standard deviations of the null")
    shifts = [d for d in range(-12, 13) if d]
    kept = {}
    for form in FORMS:
        with unglued.read_as_manuscript(form):
            hands = manuscript_lines()

        for hand in HANDS:
            pages = hands[hand]
            rng = random.Random(f"grille {form} {hand}")
            real = folded_curves(pages, shifts)
            nulls = {}
            for name, key, across in NULLS:
                dealt = [place_shuffled(pages, key, across, rng) for _ in range(GRILLE_SHUFFLES)]
                nulls[name] = ([folded_curves(mixed, shifts) for mixed, _ in dealt], statistics.fmean(moved for _, moved in dealt))

            for layout in LAYOUTS:
                curve = real[layout]
                period = max(curve, key=curve.get)
                print(f"\n  {form}, hand {hand}, {layout}: {sum(len(line) for page in pages for paragraph in page for line in paragraph)} words; the text: best N {period} z {curve[period]:.1f}, near the line {summary(curve)[1]:.1f}, N 8 {curve[8]:.1f}, N 9 {curve[9]:.1f}")
                for name, (curves, moved) in nulls.items():
                    mixed = list(zip(*(summary(c[layout]) for c in curves)))
                    cells = [f"{statistics.fmean(values):6.1f} ± {statistics.pstdev(values):4.1f} ({(mine - statistics.fmean(values)) / (statistics.pstdev(values) or 1e-9):+6.1f})" for mine, values in zip(summary(curve), mixed)]
                    print(f"     {name:<52} words moved {moved:4.0%}   best {cells[0]}   near {cells[1]}   N 8 {cells[2]}   N 9 {cells[3]}")
            kept[form, hand] = pages

    print(f"\n  control: the same text written through a grille of {PERIOD} cells (blocks from the second word of a line, the words of a block put into a fixed order); z at N {PERIOD} against the planted text dealt by place (last or not, first line) inside the page, and the best N; 0% is the text itself")
    layout = next(iter(LAYOUTS))
    for form in ("careful", "loose"):
        for hand in HANDS:
            rng = random.Random(f"planted {form} {hand}")
            for part in SHARES:
                planted = planted_grille(kept[form, hand], part, rng)
                curve = folded_curves(planted, shifts)[layout]
                mixed = [folded_curves(place_shuffled(planted, by_start_and_last, False, rng)[0], shifts)[layout][PERIOD] for _ in range(GRILLE_SHUFFLES // 2)]
                period = max(curve, key=curve.get)
                print(f"     {form:<8} hand {hand}  {part:4.0%} of the blocks through the grille: z at N {PERIOD} {curve[PERIOD]:6.1f}, null {statistics.fmean(mixed):5.1f} ± {statistics.pstdev(mixed):3.1f} ({(curve[PERIOD] - statistics.fmean(mixed)) / (statistics.pstdev(mixed) or 1e-9):+6.1f}); best N {period} z {curve[period]:.1f}")


def folded_curves(pages: list, shifts: list[int]) -> dict[str, dict[int, float]]:
    """
    The folding measure of grille_test.scan for every N, with blocks from the second and from the first word of
    a line; the table of neighbours is counted once for both.
    """
    units, starts = grille_test.arranged(pages, "line", grille_test.front_piece, grille_test.back_piece)
    values, valid = grille_test.scores(units, shifts)
    lengths = [len(a) for a, _ in units]
    out = {}
    for layout, offset in LAYOUTS.items():
        moved = [[start + offset for start in page] for page in starts]
        out[layout] = {}
        for period in GRILLE_PERIODS:
            residue = grille_test.residues(lengths, period, moved)
            if (residue == 0).sum() >= 8:
                out[layout][period] = grille_test.bumpiness(grille_test.folded(values, valid, residue, period))
    return out


def summary(curve: dict[int, float]) -> tuple[float, float, float, float]:
    return max(curve.values()), max(curve[n] for n in NEAR), curve[8], curve[9]


def place_shuffled(pages: list, key, across: bool, rng: random.Random) -> tuple[list, float]:
    """
    The text with its words dealt again among the places that share the key (of the place in the line, the
    length of the line and the word), inside a page or across the hand; and the share of places whose word changed.
    """
    groups: dict[tuple, list[tuple[int, int, int, int]]] = {}
    for p, page in enumerate(pages):
        for q, paragraph in enumerate(page):
            for at, line in enumerate(paragraph):
                for k, word in enumerate(line):
                    groups.setdefault((None if across else p, key(k, len(line), word, at == 0)), []).append((p, q, at, k))

    out = [[[list(line) for line in paragraph] for paragraph in page] for page in pages]
    moved = total = 0
    for places in groups.values():
        words = [pages[p][q][at][k] for p, q, at, k in places]
        dealt = rng.sample(words, len(words))
        for (p, q, at, k), word, old in zip(places, dealt, words):
            out[p][q][at][k] = word
            moved += word != old
            total += 1
    return out, moved / total


def by_page(k: int, n: int, word: Word, opens: bool) -> int:
    return 0


def by_start_and_paragraph(k: int, n: int, word: Word, opens: bool) -> tuple[int, bool]:
    return k, opens


def by_start_and_last(k: int, n: int, word: Word, opens: bool) -> tuple[int, bool, bool]:
    return k, k == n - 1, opens


def by_both_ends(k: int, n: int, word: Word, opens: bool) -> tuple[int, int, bool]:
    return k, n, opens


def by_start_and_seam(k: int, n: int, word: Word, opens: bool) -> tuple[int, bool, bool, str, str]:
    return k, k == n - 1, opens, word[0], word[-1]


NULLS = (
    ("the whole page shuffled", by_page, False),
    ("place from the start, first line, inside the page", by_start_and_paragraph, False),
    ("place, last or not, first line, inside the page", by_start_and_last, False),
    ("place, line length, first line, inside the hand", by_both_ends, True),
    ("place, last or not, first line, seam, inside the hand", by_start_and_seam, True),
)


def planted_grille(pages: list, part: float, rng: random.Random) -> list:
    """
    The text written through a grille of PERIOD cells: in `part` of the blocks (from the second word of a line)
    the words are put into the order of the windows, the same in every block. What the text has between
    neighbours (the seam) then sits at fixed cells and shifts, as it would after a grille.
    """
    order = random.Random("windows").sample(range(PERIOD), PERIOD)
    out = []
    for page in pages:
        flat = [w for paragraph in page for line in paragraph for w in line]
        starts, at = [], 0
        for paragraph in page:
            for line in paragraph:
                starts.append(at + 1)
                at += len(line)

        residue = grille_test.residues([len(flat)], PERIOD, [starts])
        for start in np.flatnonzero(residue == 0):
            if rng.random() < part:
                flat[start : start + PERIOD] = [flat[start + cell] for cell in order]

        at = 0
        out.append([])
        for paragraph in page:
            out[-1].append([])
            for line in paragraph:
                out[-1][-1].append(flat[at : at + len(line)])
                at += len(line)
    return out


@functools.lru_cache(maxsize=None)
def text_lines(stack: str, merge: bool) -> tuple[TextLine, ...]:
    """
    The text of paragraphs of a corpus by lines, every word with whether the careful cut divides (divided) the
    word it comes from and whether an extra glyph was found in front of it; first lines of paragraphs are told
    the way corpus.paragraphs tells them.
    """
    layers = STACKS[stack] + (("merged",) if merge else ())
    stem = "letters" in layers
    out: list[TextLine] = []
    here, open_paragraph, closing = None, False, False
    for token in corpus.tokens():
        if token.kind != "P":
            continue

        if (token.page, token.locus) != here:
            if here is None or token.page != here[0] or closing:
                open_paragraph = False
            first = bool(token.opens or token.mark in "@*" or not open_paragraph)
            open_paragraph = True
            here, closing = (token.page, token.locus), bool(token.closes)
            out.append(TextLine(token.hand, first, closing, []))

        glued = " " in (token.careful_stem if stem else token.careful)
        out[-1].words.extend(Placed(word, glued, token.letter != "-") for word in corpus.words_of(token, layers))
    return tuple(line for line in out if line.words)


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


class Seen(NamedTuple):
    begin: str
    core: str
    ending: str
    length: int
    once: bool
    glued: bool
    tall: bool
    bench: bool
    letter: bool
    last: str


class Placed(NamedTuple):
    word: Word
    glued: bool
    letter: bool


@dataclass
class TextLine:
    hand: str
    first: bool
    closing: bool
    words: list[Placed]


if __name__ == "__main__":
    main()
