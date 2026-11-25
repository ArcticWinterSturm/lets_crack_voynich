"""
Are the fifteen words on the margin of f66r what the wheel of f57v gives when it is set by the signs of their blocks?
(A hypothesis of the wheel agent, 25 Nov 2026, not RemoteFox's words; the family of margin_common.)

Measure   one member (Setting + Copy) for all fifteen blocks: how many words it writes exactly, and how many letters
          it gives at their place (margin_common, Score); the best member of the family for each of the two.
Nulls     the best member searched by the same code:
          signs  the tuples of signs dealt among the blocks;
          wheel  the wheel dealt matched (box.wheel.dealt_items; rings 1, 3, 4, the row and the marks stay);
          book   instead of the words fifteen words of the lines of f66r of the same lengths (letters the words
                 share with the wheel whatever the signs; only words written in single glyphs of the wheel).
          p = share of draws >= the true best; p max = the largest of the three, on the words written exactly.
Control   planted words: one member writes fifteen "words" from the true signs of the blocks, one glyph miscopied
          in each of two words (local slips, nothing that moves the state):
          plant aim      a member that aims the thread with the first sign, not carried;
          plant carried  a member with the state carried and a step;
          plant 8 of 15  the first member writes eight blocks, the other seven keep their true words (the strength
                         asked of the manuscript);
          plant from dealt signs  the first member writes from signs dealt among the blocks, measured with the
                         true signs: it must not hold.
          Registered: the planted member is not beaten (rank 1) and p max <= 0.05, each in at least 0.8 of the
          full plants; 8 of 15 p max <= 0.05 in at least 0.8; from dealt signs in at most 0.2. If a check fails the
          manuscript row is not a verdict.
Show      --show: the blocks sals saly salf rary dary fary qor saiin under the best members and under the member
          named before the run (PLANTED[0]).
Merged    195 is read as 172, 169 as 169v of the row.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba:../workbench/b0/2026-11-25_okraj ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_okraj/margin_test.py [--plants N] [--null-draws N] [--manuscript-draws N] [--dealt N] [--show]
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
from pathlib import Path

import margin_common as margin
from box import report
from box import control
from box import sources
from box.sources import f66r
from box.wheel import thread

HOLDS = "p max <= 0.05"
PLANTED = (
    ("plant aim", margin.Setting("1|2|34", "row_stands", "thread", "thread_turn", "nearest", False, "none"), "r1 whole + r4 sign"),
    ("plant carried", margin.Setting("1|2|3|4", "spare_row", "beak3", "turn_thread", "first", True, "r1+"), "r1 whole + r4 sign"),
)
SHOWN = ("sals", "saly", "salf", "rary", "dary", "fary", "qor", "saiin")
PROGRESS: report.Progress | None = None
FAMILY: tuple[margin.Setting, ...] = ()
DEALT: tuple[tuple[margin.MarginWheel, dict], ...] = ()
DRAWN_KEYS: dict = {}


def main() -> None:
    global PROGRESS, FAMILY, DEALT, DRAWN_KEYS
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=2, help="planted texts per kind (one for the carried and the dealt one)")
    parser.add_argument("--null-draws", type=int, default=19, help="draws of the signs and of the book null per planted row")
    parser.add_argument("--manuscript-draws", type=int, default=39, help="draws of the signs and of the book null for the manuscript")
    parser.add_argument("--dealt", type=int, default=19, help="dealt wheels (the same for every row)")
    parser.add_argument("--show", action="store_true", help="the eight blocks under the best members")
    args = parser.parse_args()

    FAMILY = margin.settings()
    blocks = margin.blocks()
    signs = tuple(block.signs for block in blocks)
    words = tuple(block.letters for block in blocks)
    if args.show:
        show(blocks)
        return

    full = tuple(name for name, _, _ in PLANTED)
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("found", full, "rank <= 1", "at least 0.8"),
            control.Check("above", full, HOLDS, "at least 0.8"),
            control.Check("eight", "plant 8 of 15", HOLDS, "at least 0.8"),
            control.Check("dealt signs", "plant from dealt signs", HOLDS, "at most 0.2"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference="plant 8 of 15", share=1.0),
        show=("value", "null mean", "null sd", "p signs", "p wheel", "p book", "p max", "letters", "p letters", "rank"),
        prediction=(
            "the full plants give 13 words or more and stand above the three nulls, the plant of 8 of 15 too; the plant"
            " from dealt signs does not. Manuscript: seen before this run on the drawn wheel while the code was timed:"
            " the best member writes 2 of 15 (saly and saiin, whole items of ring 1) and one dealing of the signs gave"
            " 1, one dealt wheel 2; it is expected NOT to hold."
        ),
        changes="the family was cut for time before any null: a copy of three parts takes four kinds of part instead of six, ring 3 is not stepped; the two planted members were chosen by what they write from the true signs (varied words), not by any number of the manuscript",
    )
    run = control.Control("margin_examples", rule, measure, seed=1125, script=__file__, streams="row")
    print(f"f66r: {len(blocks)} blocks; {len(FAMILY)} settings x {len(margin.copies()[0])} copies = {len(FAMILY) * len(margin.copies()[0])} members")
    print("blocks: " + "; ".join(f"{block.word} [{' '.join(block.signs)}]" for block in blocks))
    module = f"margin_common.py sha256 {hashlib.sha256(Path(margin.__file__).read_bytes()).hexdigest()[:16]}"
    print(run.header(sources.banner(*f66r.blocks("paper")[0].provenance), f"modules: {module}"))

    DRAWN_KEYS = margin.all_keys(margin.drawn(), FAMILY, signs)
    wheels = [margin.dealt(seed) for seed in range(args.dealt)]
    DEALT = tuple((wheel, margin.all_keys(wheel, FAMILY, signs)) for wheel in wheels)
    margin.after_signs.cache_clear()

    plant_rows = 2 * args.plants + 2
    total = plant_rows * (1 + 2 * args.null_draws + args.dealt) + 1 + 2 * args.manuscript_draws + args.dealt
    PROGRESS = report.Progress(report.job_name(), total=total, part="row", unit="search")

    name, setting, copy = PLANTED[0]
    for k in range(args.plants):
        made = planted(setting, copy, signs, words, 15, run.stream(name, k))
        report_row(run, name, f"{name} {k}", made, signs, (setting, copy), args.null_draws)
    name_2, setting_2, copy_2 = PLANTED[1]
    made = planted(setting_2, copy_2, signs, words, 15, run.stream(name_2, 0))
    report_row(run, name_2, f"{name_2} 0", made, signs, (setting_2, copy_2), args.null_draws)
    for k in range(args.plants):
        made = planted(setting, copy, signs, words, 8, run.stream("eight", k))
        report_row(run, "plant 8 of 15", f"plant 8 of 15 {k}", made, signs, None, args.null_draws)
    rng = run.stream("dealt signs", 0)
    made = planted(setting, copy, deranged(signs, rng), words, 15, rng)
    report_row(run, "plant from dealt signs", "plant from dealt signs 0", made, signs, None, args.null_draws)

    row = run.manuscript("f66r", ("f66r", words, signs, None, args.manuscript_draws))
    print(f"  f66r: {brief(row.values)}")
    best = margin.search(margin.drawn(), FAMILY, coded(words), signs, keys_of=DRAWN_KEYS)
    print(f"best on f66r: {best.exact} words exact ({len(best.exact_at)} members listed), {best.letters} letters of {sum(map(len, words))}")
    print(run.report())
    if best.exact >= 8 and row.values["p max"] <= 0.05:
        print("a member writes 8 words or more above the nulls: run it unchanged on the lines of f66r")
    else:
        print("no member writes 8 words above the nulls: the lines of f66r are not run")
    PROGRESS.finish()


def report_row(run: control.Control, kind: str, name: str, made: tuple, signs: tuple, member: tuple | None, draws: int) -> None:
    print(f"  {name}: words {' '.join(''.join(word) or '-' for word in made)}")
    row = run.candidate(kind, name, (name, made, signs, member, draws))
    print(f"  {name}: {brief(row.values)}", flush=True)


def measure(data, rng: random.Random) -> dict:
    """The best member on the words against the best on dealt signs, dealt wheels and words of the book."""
    name, words, signs, member, draws = data
    numbers = coded(words)
    drawn = margin.drawn()
    own = None
    if member is not None:
        setting, copy = member
        _, exact = margin.totals(drawn, numbers, DRAWN_KEYS[setting])
        own = int(exact[margin.copy_numbers()[copy]])
    best = margin.search(drawn, FAMILY, numbers, signs, count_above=own, keys_of=DRAWN_KEYS)
    PROGRESS.advance(1, name)

    by_signs, by_wheel, by_book = [], [], []
    for _ in range(draws):
        by_signs.append(margin.search(drawn, FAMILY, numbers, tuple(rng.sample(signs, len(signs)))))
        PROGRESS.advance(1, f"{name}, dealt signs")
    for wheel, keys in DEALT:
        by_wheel.append(margin.search(wheel, FAMILY, numbers, signs, keys_of=keys))
        margin.scores.cache_clear()
        PROGRESS.advance(1, f"{name}, dealt wheel")
    for _ in range(draws):
        by_book.append(margin.search(drawn, FAMILY, coded(book_words(words, rng)), signs, keys_of=DRAWN_KEYS))
        PROGRESS.advance(1, f"{name}, words of the book")
    margin.scores.cache_clear()

    p = {kind: share([found.exact for found in null], best.exact) for kind, null in (("signs", by_signs), ("wheel", by_wheel), ("book", by_book))}
    p_letters = max(share([found.letters for found in null], best.letters) for null in (by_signs, by_wheel, by_book))
    null = [found.exact for found in by_signs + by_wheel + by_book]
    return {
        "value": best.exact,
        "null mean": statistics.fmean(null),
        "null sd": statistics.stdev(null),
        "excess": best.exact - statistics.fmean(null),
        "p signs": p["signs"],
        "p wheel": p["wheel"],
        "p book": p["book"],
        "p max": max(p.values()),
        "letters": best.letters,
        "null letters": statistics.fmean(found.letters for found in by_signs + by_wheel + by_book),
        "p letters": p_letters,
        "rank": float("nan") if own is None else 1 + best.above,
    }


def share(null: list[int], value: int) -> float:
    return (1 + sum(x >= value for x in null)) / (1 + len(null))


def coded(words: tuple[tuple[str, ...], ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(margin.coded(word) for word in words)


def planted(setting: margin.Setting, copy: str, signs: tuple, words: tuple, count: int, rng: random.Random) -> tuple[tuple[str, ...], ...]:
    """
    What the member writes for `count` of the blocks (the others keep their words), one glyph miscopied in each of
    two of the written words.
    """
    wheel = margin.drawn()
    keys = margin.keys(wheel, setting, signs)
    rule = margin.copy_numbers()[copy]
    chosen = sorted(rng.sample(range(len(words)), count))
    out = list(words)
    for k in chosen:
        out[k] = margin.written(wheel, keys[k], rule)
    letters = sorted(margin.alphabet())
    for k in rng.sample([k for k in chosen if out[k]], 2):
        at = rng.randrange(len(out[k]))
        wrong = rng.choice([letter for letter in letters if letter != out[k][at]])
        out[k] = out[k][:at] + (wrong,) + out[k][at + 1 :]
    return tuple(out)


def deranged(signs: tuple, rng: random.Random) -> tuple:
    """The tuples of signs dealt so that no block keeps a tuple equal to its own."""
    while True:
        found = tuple(rng.sample(signs, len(signs)))
        if all(mine != other for mine, other in zip(found, signs)):
            return found


def book_words(words: tuple[tuple[str, ...], ...], rng: random.Random) -> tuple[tuple[str, ...], ...]:
    """For every word a word of the lines of f66r of the same length (the nearest length there is), none twice."""
    pool = dict(book_pool())
    out = []
    for word in words:
        size = min(pool, key=lambda size: (abs(size - len(word)), size))
        found = rng.choice(pool[size])
        pool[size] = [other for other in pool[size] if other != found] or pool[size]
        out.append(found)
    return tuple(out)


def book_pool() -> dict[int, list[tuple[str, ...]]]:
    known = margin.alphabet()
    pool: dict[int, set[tuple[str, ...]]] = {}
    for line in f66r.lines("remotefox"):
        for word in line:
            letters = tuple(word.written)
            if all(letter in known for letter in letters):
                pool.setdefault(len(letters), set()).add(letters)
    return {size: sorted(found) for size, found in pool.items()}


def brief(values: dict) -> str:
    return (
        f"exact {values['value']} (null {values['null mean']:.2f} +- {values['null sd']:.2f}; p signs {values['p signs']:.3f}, wheel {values['p wheel']:.3f},"
        f" book {values['p book']:.3f}), letters {values['letters']} (null {values['null letters']:.1f}, p {values['p letters']:.3f}), rank {values['rank']}"
    )


def show(blocks: tuple[margin.Block, ...]) -> None:
    wheel = margin.drawn()
    signs = tuple(block.signs for block in blocks)
    words = coded(tuple(block.letters for block in blocks))
    best = margin.search(wheel, FAMILY, words, signs)
    print(f"f66r: best {best.exact} words exact, best {best.letters} letters of {sum(len(block.letters) for block in blocks)}")
    print(f"members with {best.exact} words exact (first {len(best.exact_at)}):")
    for setting, rule in best.exact_at[:12]:
        print(f"  {setting.name()} copy={margin.copy_name(rule)}")
    shown = [
        ("the member named before the run", PLANTED[0][1], margin.copy_numbers()[PLANTED[0][2]]),
        ("a best member by words exact", *best.exact_at[0]),
        ("a best member by letters", *best.letters_at[0]),
    ]
    for title, setting, rule in shown:
        states = margin.states(wheel, setting, signs)
        letters, exact = margin.totals(wheel, words, margin.keys(wheel, setting, signs))
        print(f"\n{title}: {setting.name()} copy={margin.copy_name(rule)}: {int(exact[rule])} words exact, {int(letters[rule])} letters")
        for block, (turns, theta) in zip(blocks, states):
            key = margin.key_of(wheel, turns, theta)
            out = "".join(margin.written(wheel, key, rule))
            if block.word not in SHOWN:
                print(f"  {block.word:<7} [{' '.join(block.signs)}]: writes {out or '-'}")
                continue
            moved = ", ".join(f"r{ring} {thread.signed(turn):+.1f}" for ring, turn in zip(margin.RINGS, turns) if turn) or "as drawn"
            print(f"  {block.word:<7} [{' '.join(block.signs)}]: {moved}; thread at {theta:.1f}")
            print("          under the thread: " + "; ".join(f"r{ring} {cut_shown(wheel, ring, *key[ring - 1])}" for ring in margin.RINGS))
            print(f"          writes {out or '-'} ({'the word' if out == ''.join(block.letters) else 'not ' + block.word})")


def cut_shown(wheel: margin.MarginWheel, ring: int, place: int, glyph: int) -> str:
    left, _, _, right, _, sign = wheel.parts(ring, place, glyph)
    return f"{place}:{''.join(left)}[{''.join(sign)}]{''.join(right)}"


if __name__ == "__main__":
    main()
