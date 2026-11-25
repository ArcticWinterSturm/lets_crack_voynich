"""
The flows of flow_common.py as ciphers: is the Latin read back, does what they write look like the book, and does the
flow survive a redrawn wheel.

Question  (1) Which share of the plain letters does the reader with the same setting get back as one letter, and
          where is it lost? (2) Does the enciphered Latin look like f66r? (3) How many words change when every ring
          is redrawn with an error of up to half a place of the row?
Measure   (1) `back`: the share of the letters of the held-out Latin (box.plaintext.latin17, the plant's text, 17
          classes) whose word is written by no other letter under the same setting; computed from the table and the
          letters' frequencies, and checked on the text itself for the settings shown (read() over written()).
          `lost`: letters that write nothing. (2) the words written into the shape of f66r (words per line) beside
          f66r, and features: words that are words of the book (any page, his reading where he read the page, every
          reading of a word), babble (neighbours in a line equal, or one sign apart), `q` before another sign than
          `o`, the endings, the lengths, the distinct words. (3) `moved`: the share of the cells of the table (and of
          the words of the sample) that are another word on the redrawn wheel, mean over the draws.
Family    flow_common.configs over every single sign of rings 3 and 4 as the dial (A, B1) and the two bare beaks
          (B2); state = each of the 68 signs; step 0, +1, -1; quarter fixed (q1..q4), alternating by word (alt) or
          drawn by the writer (free). Alphabet: the 17 classes of latin17 on the 17 signs of the row in order (as the
          readers of scripts/analysis/slovo lay it), mirrored, and two random keys (as round_trip.py draws it).
Null      none: nothing is judged here; the judged test is flow_f66r.py.
Merges    nothing; a word is its units joined, `ch` and `sh` signs of the wheel.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_flow ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_flow/flow_show.py > results/2026-11-25_thread_beak_flow/show_run.txt
"""

from __future__ import annotations

import random
import argparse
import statistics
import collections
from dataclasses import dataclass

import numpy as np

import flow_common as flow
from box import report
from box import sources
from box.sources import f66r
from box.plaintext import latin17

LETTERS = 4000
SAMPLE_LINES = 10
REDRAWS = 20
SHORTLIST = 25
ENDINGS = ("y", "dy", "edy", "eody", "aiin", "ar", "al", "ol")
KEY_SEEDS = (1, 2)
SEED = 1125


@dataclass(frozen=True)
class Setting:
    config: flow.Config
    state: int
    step: int
    policy: str
    key: str
    back: float
    lost: float

    def name(self) -> str:
        return f"{self.config.name(flow.drawn())} state={flow.place_name(self.state)} step={self.step:+d} quarter={self.policy} key={self.key}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--named-dials", action="store_true", help="only the five named dials (a quick probe)")
    args = parser.parse_args()

    wheel = flow.drawn()
    plain = latin_classes(LETTERS)
    keys = alphabet_keys()
    lines = [["".join(word.readings()[0]) for word in line] for line in f66r.lines()]
    book = book_words()
    dials = flow.NAMED_DIALS if args.named_dials else flow.single_signs(wheel)
    family = flow.configs(dials)
    print(
        f"wheel: rings 1, 3, 4 of box.sources.wheel.glyphs, row of box.wheel.dialing.place_angles; {len(dials)} dials"
    )
    print(f"plain: {len(plain)} letters of {latin17.PLANT_TEXT} in 17 classes; keys: {', '.join(keys)}")
    print(
        f"family: {len(family)} tables x 68 states x steps {flow.STEPS} x quarters {flow.POLICIES} x {len(keys)} keys"
    )
    print(f"f66r: {len(lines)} lines, {sum(map(len, lines))} words (his reading); book: {len(book)} distinct words")

    found = swept(wheel, family, plain, keys)
    print_back(found)
    shown = chosen(wheel, found, plain, keys, lines, book)
    print_where_lost(wheel, shown, keys)
    print_samples(wheel, shown, plain, keys, lines, book)
    print_redrawn(wheel, shown, plain, keys, lines)
    print_redrawn_by_kind(wheel)


def latin_classes(n: int) -> list[int]:
    out: list[int] = []
    for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        out += latin17.fold("".join(line))
        if len(out) >= 2000 + n:
            return out[2000 : 2000 + n]
    raise ValueError(f"{latin17.PLANT_TEXT}: {len(out)} letters")


def alphabet_keys() -> dict[str, tuple[int, ...]]:
    """Name -> for every class of latin17 (a b c ...) the sign of the row (0 to 16) it lies on."""
    keys = {"row": tuple(range(flow.SIGNS)), "mirror": tuple(reversed(range(flow.SIGNS)))}
    for seed in KEY_SEEDS:
        keys[f"random{seed}"] = tuple(random.Random(seed).sample(range(flow.SIGNS), flow.SIGNS))
    return keys


def sign_weights(plain: list[int], key: tuple[int, ...]) -> np.ndarray:
    counts = collections.Counter(key[letter] for letter in plain)
    return np.array([counts[sign] / len(plain) for sign in range(flow.SIGNS)])


def book_words() -> frozenset[str]:
    return frozenset("".join(reading) for word in sources.words() for reading in word.readings())


def swept(
    wheel: flow.Wheel, family: tuple[flow.Config, ...], plain: list[int], keys: dict[str, tuple[int, ...]]
) -> list[Setting]:
    """Per table, step and key the best state and quarter by `back`."""
    weights = {name: sign_weights(plain, key) for name, key in keys.items()}
    progress = report.Progress(report.job_name(), total=len(family), part="sweep", unit="table")
    quarters = np.arange(4) * flow.SIGNS
    out = []
    for config in family:
        masks = flow.unique_masks(flow.numbered(flow.table(wheel, config)))
        for key, weight in weights.items():
            windows, free, lost = flow.unique_shares(masks, weight)
            for step in flow.STEPS:
                out.append(best_setting(config, step, key, windows, free, lost, quarters))
        progress.advance(1, config.family)
    progress.finish()
    return out


def best_setting(
    config: flow.Config,
    step: int,
    key: str,
    windows: np.ndarray,
    free: np.ndarray,
    lost: np.ndarray,
    quarters: np.ndarray,
) -> Setting:
    """
    The best (state, quarter) of one table under a step. Without a step the state is a row and the quarter an
    offset. With a step flow A walks through every offset of its row, flows B through every row.
    """
    if step == 0:
        by_policy = {f"q{q + 1}": (windows[:, 17 * q], lost[:, 17 * q]) for q in range(4)}
        by_policy["alt"] = (windows[:, quarters].mean(axis=1), lost[:, quarters].mean(axis=1))
        by_policy["free"] = (free[:, 0], lost[:, quarters].mean(axis=1))
    elif config.family == "A":
        by_policy = {"alt": (windows.mean(axis=1), lost.mean(axis=1)), "free": (free.mean(axis=1), lost.mean(axis=1))}
    else:
        walked = np.full(flow.PLACES, windows[:, quarters].mean())
        gone = np.full(flow.PLACES, lost[:, quarters].mean())
        by_policy = {"alt": (walked, gone), "free": (np.full(flow.PLACES, free[:, 0].mean()), gone)}
    policy, (back, gone) = max(by_policy.items(), key=lambda one: one[1][0].max())
    state = int(back.argmax())
    return Setting(config, state, step, policy, key, float(back[state]), float(gone[state]))


def print_back(found: list[Setting]) -> None:
    print(
        "\n== 1. back: the share of plain letters read back as one letter (best state and quarter per table, step, key) =="
    )
    print("family step   tables  median  p90    max    >=0.95  >=0.80")
    for family in flow.FAMILIES:
        for step in flow.STEPS:
            mine = [one.back for one in found if one.config.family == family and one.step == step]
            mine.sort()
            print(
                f"{family:6} {step:+d}   {len(mine):7d}  {statistics.median(mine):.3f}  {mine[int(len(mine) * 0.9)]:.3f}  {mine[-1]:.3f}  {sum(x >= 0.95 for x in mine):6d}  {sum(x >= 0.8 for x in mine):6d}"
            )
    print("\nby cut (flow A, step 0, key row): median / max of back, median of lost")
    for head in flow.HEAD_KINDS:
        for tail in flow.TAIL_KINDS:
            mine = [
                one
                for one in found
                if one.config.family == "A"
                and one.step == 0
                and one.key == "row"
                and one.config.head_kind == head
                and one.config.tail_kind == tail
            ]
            print(
                f"  head {head:8} tail {tail:8} {statistics.median(x.back for x in mine):.3f} / {max(x.back for x in mine):.3f}   lost {statistics.median(x.lost for x in mine):.3f}"
            )
    print(
        "\nby marks of ring 1 (flow A, step 0): median back  "
        + "  ".join(
            f"{marks} {statistics.median(x.back for x in found if x.config.family == 'A' and x.step == 0 and x.config.marks == marks):.3f}"
            for marks in flow.MARKS
        )
    )
    print(
        "by key (all): median back  "
        + "  ".join(
            f"{key} {statistics.median(x.back for x in found if x.key == key):.3f}"
            for key in sorted({x.key for x in found})
        )
    )


def chosen(
    wheel: flow.Wheel, found: list[Setting], plain: list[int], keys: dict, lines: list[list[str]], book: frozenset[str]
) -> list[tuple[str, Setting]]:
    """The settings shown: the one that writes f66r.54, and per flow the one that reads back most among those whose words are most the book's."""
    shown = [("the setting of f66r.54", demo_setting(wheel, plain, keys))]
    for family, stepped in (("A", False), ("A", True), ("B1", True), ("B2", True)):
        mine = [one for one in found if one.config.family == family and (one.step != 0) == stepped]
        mine.sort(key=lambda one: -one.back)
        scored = []
        for one in mine[:SHORTLIST]:
            words = enciphered(wheel, one, plain[:600], keys)
            scored.append((one.back * sum(word in book for word in words) / len(words), one))
        shown.append(
            (
                f"flow {family}{' with a step' if stepped else ''}: most read back x most words of the book",
                max(scored, key=lambda pair: pair[0])[1],
            )
        )
    return shown


def demo_setting(wheel: flow.Wheel, plain: list[int], keys: dict) -> Setting:
    """Flow A at the station that writes `qokeeody qokeody qokeody qokar`: of the dials that do, the best read back."""
    best = None
    for dial in flow.single_signs(wheel):
        for tail in ("lastrow", "droprow"):
            config = flow.Config("A", 4, dial, "firstrow", tail, "item")
            words = flow.table(wheel, config)
            for state in range(flow.PLACES):
                if not {"qokeeody", "qokeody", "qokar"} <= set(words[state]):
                    continue
                masks = flow.unique_masks(flow.numbered(words))
                for key in keys:
                    windows, _, lost = flow.unique_shares(masks, sign_weights(plain, keys[key]))
                    for q in range(4):
                        if not {"qokeeody", "qokeody"} <= set(words[state][17 * q : 17 * q + 17]):
                            continue
                        one = Setting(
                            config,
                            state,
                            0,
                            f"q{q + 1}",
                            key,
                            float(windows[state, 17 * q]),
                            float(lost[state, 17 * q]),
                        )
                        if best is None or one.back > best.back:
                            best = one
    if best is None:
        raise ValueError("no setting of flow A writes f66r.54")
    return best


def enciphered(wheel: flow.Wheel, one: Setting, plain: list[int], keys: dict, start: int = 0) -> list[str]:
    signs = [keys[one.key][letter] for letter in plain]
    return flow.written(
        flow.table(wheel, one.config),
        one.config.family,
        one.state,
        one.step,
        one.policy,
        signs,
        random.Random(SEED),
        start,
    )


def print_where_lost(wheel: flow.Wheel, shown: list[tuple[str, Setting]], keys: dict) -> None:
    print("\n== 1b. where the reading back is lost: the table of each setting shown (quarter of word 0) ==")
    for title, one in shown:
        print(f"\n{title}\n  {one.name()}\n  back {one.back:.3f} lost {one.lost:.3f}")
        words = flow.table(wheel, one.config)
        letter_of = {sign: latin17.LETTERS17[letter] for letter, sign in enumerate(keys[one.key])}
        by_word = collections.defaultdict(list)
        for quarter in flow.quarters_of(one.policy, 0):
            for sign in range(flow.SIGNS):
                row, column = flow.cell(one.config.family, one.state, one.step, quarter * flow.SIGNS + sign, 0)
                by_word[words[row][column]].append(f"{letter_of[sign]}@{flow.place_name(quarter * flow.SIGNS + sign)}")
        for word, letters in sorted(by_word.items(), key=lambda pair: (-len({x[0] for x in pair[1]}), pair[0])):
            mark = "" if len({x[0] for x in letters}) == 1 else "   <- not one letter"
            print(f"    {word or '(nothing)':12} {' '.join(letters)}{mark}")


def print_samples(
    wheel: flow.Wheel,
    shown: list[tuple[str, Setting]],
    plain: list[int],
    keys: dict,
    lines: list[list[str]],
    book: frozenset[str],
) -> None:
    print(f"\n== 2. the enciphered Latin in the shape of f66r, {SAMPLE_LINES} lines, beside f66r ==")
    print("\nf66r (his reading), the first lines")
    for line in lines[:SAMPLE_LINES]:
        print("    " + " ".join(line))
    texts = {"f66r": lines}
    for title, one in shown:
        words = enciphered(wheel, one, plain[: sum(map(len, lines))], keys)
        checked = read_back(wheel, one, words, plain, keys)
        text, at = [], 0
        for line in lines:
            text.append([word or "_" for word in words[at : at + len(line)]])
            at += len(line)
        texts[title] = text
        print(f"\n{title}\n  {one.name()}\n  read back on this text {checked:.3f} (from the table {one.back:.3f})")
        print(
            "  plain: " + "".join(latin17.LETTERS17[letter] for letter in plain[: sum(map(len, lines[:SAMPLE_LINES]))])
        )
        for line in text[:SAMPLE_LINES]:
            print("    " + " ".join(line))

    print("\nfeatures (the whole page shape, 32 lines)")
    print(f"{'text':62} words dist  book  same  near  q!o   " + " ".join(f"-{e:5}" for e in ENDINGS) + " len")
    for title, text in texts.items():
        print(f"{title[:62]:62} {features(text, book)}")


def read_back(wheel: flow.Wheel, one: Setting, words: list[str], plain: list[int], keys: dict) -> float:
    """The share of the letters the reader gets back as one letter, by reading every word of the text."""
    table = flow.table(wheel, one.config)
    good = 0
    for t, (word, letter) in enumerate(zip(words, plain)):
        left = flow.read(table, one.config.family, one.state, one.step, one.policy, word, t)
        good += left == {keys[one.key][letter]}
    return good / len(words)


def features(text: list[list[str]], book: frozenset[str]) -> str:
    words = [word for line in text for word in line if word != "_"]
    pairs = [(a, b) for line in text for a, b in zip(line, line[1:]) if "_" not in (a, b)]
    q = sum(word.count("q") for word in words)
    q_other = sum(1 for word in words for k, c in enumerate(word) if c == "q" and word[k + 1 : k + 2] != "o")
    ends = " ".join(f"{sum(word.endswith(e) for word in words) / len(words):6.3f}" for e in ENDINGS)
    return (
        f"{len(words):5d} {len(set(words)):4d} {sum(word in book for word in words) / len(words):5.3f} "
        f"{sum(a == b for a, b in pairs) / len(pairs):5.3f} {sum(one_apart(a, b) for a, b in pairs) / len(pairs):5.3f} "
        f"{q_other}/{q:<3d} {ends} {statistics.fmean(map(len, words)):.2f}"
    )


def one_apart(a: str, b: str) -> bool:
    """One letter put in, left out or changed."""
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    short, long = sorted((a, b), key=len)
    return any(long[:k] + long[k + 1 :] == short for k in range(len(long)))


def print_redrawn(
    wheel: flow.Wheel, shown: list[tuple[str, Setting]], plain: list[int], keys: dict, lines: list[list[str]]
) -> None:
    print(
        f"\n== 3. the wheel redrawn: every item and sign of the row moved by up to +-share of a place, {REDRAWS} draws =="
    )
    print("share of the words of the sample (the page shape) that are another word on the redrawn wheel")
    print(f"{'setting':62} 0.10   0.25   0.50   0.50 (row as drawn)")
    n = sum(map(len, lines))
    for title, one in shown:
        mine = enciphered(wheel, one, plain[:n], keys)
        cells = []
        for share, row in ((0.1, True), (0.25, True), (0.5, True), (0.5, False)):
            moved = []
            for draw in range(REDRAWS):
                other = flow.redrawn(wheel, random.Random(SEED + draw), share, row)
                theirs = enciphered(other, one, plain[:n], keys)
                moved.append(sum(a != b for a, b in zip(mine, theirs)) / n)
                flow.forget(other)
            cells.append(f"{statistics.fmean(moved):.3f}")
        print(f"{title[:62]:62} " + "  ".join(cells))


def print_redrawn_by_kind(wheel: flow.Wheel) -> None:
    print(
        f"\nshare of ALL cells of the table that change at share 0.50, flow A, tail ring 4, dial the bare v of ring 4, {REDRAWS} draws"
    )
    others = [flow.redrawn(wheel, random.Random(SEED + draw), 0.5) for draw in range(REDRAWS)]
    for head in ("whole", "firstrow", "first3"):
        for tail in ("whole", "lastrow", "droprow", "last3"):
            config = flow.Config("A", 4, flow.V4, head, tail, "item")
            mine = np.array(flow.table(wheel, config))
            moved = [float((mine != np.array(flow.table(other, config))).mean()) for other in others]
            print(f"  head {head:8} tail {tail:8} {statistics.fmean(moved):.3f}")
    print("which item stands at a station at all (head whole / tail whole, the same draws):")
    config = flow.Config("A", 4, flow.V4, "whole", "whole", "item")
    mine = flow.standing_pieces(wheel, "whole", "item")
    print(
        f"  ring 1 over the row: {statistics.fmean(sum(a != b for a, b in zip(mine, flow.standing_pieces(other, 'whole', 'item'))) / flow.PLACES for other in others):.3f} of the 68 signs get another item or a gap"
    )
    mine = np.array([[cell[1] if cell else "" for cell in row] for row in flow.disc_pieces(wheel, 4, flow.V4, "whole")])
    moved = [
        float(
            (
                mine
                != np.array(
                    [[cell[1] if cell else "" for cell in row] for row in flow.disc_pieces(other, 4, flow.V4, "whole")]
                )
            ).mean()
        )
        for other in others
    ]
    print(f"  ring 4 under the row, its v on a sign: {statistics.fmean(moved):.3f} of the 68 x 68 cells")


if __name__ == "__main__":
    main()
