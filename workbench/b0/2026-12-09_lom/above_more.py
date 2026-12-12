"""
The addendum to above_run.py: the hypothesis from its break and the honesty of its one standing form. A description
with nulls, no reader, no registration.

Question  (1) is `ch-` after `-n` / `-l` the same stem of the wheel as `sh-` (`sher`, `sh`, `shkeal`)? Forecast,
              written before the run: with the starts on `ch` given the items on `sh` (above_common, Merged) the
              measure `bound` of the form "start" rises on the drawn wheel and does not on dealt wheels.
          (2) the form "start" is one of three: how often does the best of three forms of a DEALT wheel stand as
              high over the other dealt wheels as the drawn wheel stands over them?
          (3) where does the excess of the form "start" sit: at the turns 64 to 66 only? And is it there without
              the seams `-n` -> `sh-` (one pair of items, `daiin` under `sher`)?
Measure   `bound` of above_common (per hand and per paragraph), cleaned text.
          merged   per text, form and measure: plain and merged on the drawn wheel, their difference from every
                   null, and the rise (merged minus plain) against the rise of every draw
          price    per null of wheels, PRICE_DRAWS draws: the standing of a wheel = over the forms the highest,
                   over hand 2 and hand 3 the lower, share of the other draws it stands above; the drawn wheel's
                   standing and the share of draws that, each taken as the drawn one against the rest, stand as
                   high. The same for one hand alone.
          turns    form "start": `bound` per paragraph laid out by the turn the paragraphs take, and the lift of
                   the seams `rest` of the whole text turn by turn
          without  `bound` with the seams of an end on `n` before a start on `sh` left out of the measure, and
                   with every seam before a start on `sh` left out; plain text, every form
Null      above_common, Nulls, each with its own search of the turn.
Control   none beyond the nulls and the tests: this is a description.
Merged    `merged` only where the table says so.

Run from data/ (X = the path of above_run.py's docstring):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_lom/above_more.py all > results/2026-12-09_end_sets_next_start/more_run.txt
"""

from __future__ import annotations

import argparse
import functools
from collections.abc import Callable
from collections.abc import Iterator

import numpy as np

import above_common as above
from box.wheel import two_discs

WHEEL_DRAWS = 20
TEXT_DRAWS = 50
PRICE_DRAWS = 50
BOUND = ("bound hand", "bound stretch")
HANDS = ("hand 2", "hand 3")
TURN_TEXTS = ("hand 2", "hand 3", "book hand 2", "book hand 3")
SHOWN_TURNS = 8
LEFT_OUT = {"-n > sh-": ("n", "sh"), "any > sh-": ("", "sh")}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("table", choices=[*TABLES, "all"])
    args = parser.parse_args()

    for name in TABLES if args.table == "all" else [args.table]:
        for line in TABLES[name]():
            print(line, flush=True)
        print(flush=True)


def merged_starts() -> Iterator[str]:
    yield "(1) `ch-` given the items of ring 1 on `sh`: the measure `bound`, cleaned text"
    yield "per null: the drawn wheel minus the mean of the null (above how many draws); rise = merged minus plain, against the rise of every draw"
    for stretch in above.STRETCHES:
        text = above.manuscript(stretch, "clean")
        both = [above.worded(text, drawn(), merged) for merged in (False, True)]
        seams = [above.seams_of(text, words) for words in both]
        tables = [above.kept_table(drawn(), words.keys) for words in both]
        yield ""
        yield f"== {stretch} | seams with an end and a start: plain {int(seams[0].keyed.sum())}, merged {int(seams[1].keyed.sum())} of {len(seams[0].end)} neighbours"
        for form in above.FORMS:
            mine = [above.measured(tables[at], form, seams[at]) for at in (0, 1)]
            nulls = {
                null: [
                    [above.null_measured(null, draw, text, both[at], form, tables[at], None) for at in (0, 1)]
                    for draw in range(draws_of(null))
                ]
                for null in above.NULLS
            }
            for measure in BOUND:
                plain, merged = mine[0][measure], mine[1][measure]
                yield f"  form {form:<6} {measure:<13} plain {plain:+.3f} | merged {merged:+.3f} | rise {merged - plain:+.3f}"
                for null, found in nulls.items():
                    one = np.array([draw[0][measure] for draw in found])
                    two = np.array([draw[1][measure] for draw in found])
                    yield (
                        f"      {null:<14} plain {against(plain, one):<20} merged {against(merged, two):<20} "
                        f"rise {against(merged - plain, two - one)}"
                    )


def price_of_choice() -> Iterator[str]:
    yield f"(2) the price of choosing one form of three: {PRICE_DRAWS} draws of every null of wheels, cleaned text, plain starts"
    yield "standing = share of the reference draws a wheel stands above; over the forms the highest; `both` = the lower of hand 2 and hand 3 under the same form"
    yield "as high = the share of draws that, taken as the drawn wheel against the other draws, have a standing at least the drawn wheel's"
    values = {hand: bound_values(hand) for hand in HANDS}
    for null in above.WHEEL_NULLS:
        yield ""
        yield f"== {null}"
        for measure in BOUND:
            mine = np.array([values[hand]["drawn"][measure] for hand in HANDS])
            dealt = np.array([values[hand][null][measure] for hand in HANDS])
            for name, hands in (("both", [0, 1]), ("hand 2", [0]), ("hand 3", [1])):
                standing = best_standing(mine[hands], dealt[hands])
                others = [
                    best_standing(dealt[hands][:, draw], np.delete(dealt[hands], draw, axis=1))
                    for draw in range(PRICE_DRAWS)
                ]
                per_form = " ".join(
                    f"{form} {(mine[hands][:, at, None] > dealt[hands][:, :, at]).mean(axis=1).min():.2f}"
                    for at, form in enumerate(above.FORMS)
                )
                yield (
                    f"  {measure:<13} {name:<6} drawn standing {standing:.2f} ({per_form}) | dealt as high: "
                    f"{int(np.sum(np.array(others) >= standing))} of {PRICE_DRAWS} | dealt standing 1.00: "
                    f"{int(np.sum(np.array(others) >= 1.0))} of {PRICE_DRAWS}"
                )


def by_turns() -> Iterator[str]:
    discs = drawn()
    form = "start"
    under = set(above.under_turns(discs, form).tolist())
    yield f"(3a) form {form}: where the excess sits | turns that lay the start of oteeody under qokar: {' '.join(map(str, sorted(under)))}"
    yield "paragraphs: `bound` per paragraph by the turn the paragraphs take (their best turn for `-y` > `q-`); the lifts add up to the measure"
    yield "text: the share of `rest` kept at a turn minus the mean of all turns, over the whole text"
    for stretch in TURN_TEXTS:
        text = above.manuscript(stretch, "clean")
        words = above.worded(text, discs)
        seams = above.seams_of(text, words)
        found = above.kept(above.kept_table(discs, words.keys), form, seams)
        keyed = seams.keyed
        lift, taken, count = above.bound_by_turn(found, seams.yq[keyed], seams.paragraph[keyed])
        inside = sorted(under)
        yield ""
        yield (
            f"== {stretch} | bound stretch {lift.sum():+.4f} over {count} seams of rest | at turns "
            f"{inside[0]}-{inside[-1]}: {lift[inside].sum():+.4f} ({taken[inside].sum():.1f} of {taken.sum():.1f} paragraphs) | "
            f"elsewhere: {np.delete(lift, inside).sum():+.4f}"
        )
        yield "  paragraphs, the turns with most: " + "; ".join(
            f"turn {turn}{'*' if turn in under else ''} {taken[turn]:.1f} par. {lift[turn]:+.4f}"
            for turn in np.argsort(-taken)[:SHOWN_TURNS]
        )
        rest = found[:, ~seams.yq[keyed]]
        profile = rest.mean(axis=1) - rest.mean()
        order = np.argsort(-profile)
        yield "  text, the turns with the highest lift of rest: " + "; ".join(
            f"turn {turn}{'*' if turn in under else ''} {profile[turn]:+.3f}" for turn in order[:SHOWN_TURNS]
        )
        yield f"  text, the rank of the turns {inside[0]}-{inside[-1]} among 68: " + " ".join(
            f"{turn}: {int(np.flatnonzero(order == turn)[0]) + 1}." for turn in inside
        )


def left_out() -> Iterator[str]:
    yield "(3b) `bound` with seams left out of the measure, cleaned text, plain starts"
    yield "per null: the drawn wheel minus the mean of the null (above how many draws)"
    for stretch in above.STRETCHES:
        text = above.manuscript(stretch, "clean")
        words = above.worded(text, drawn())
        table = above.kept_table(drawn(), words.keys)
        seams = above.seams_of(text, words)
        changes: dict[str, Callable | None] = {"all seams": None} | {
            name: functools.partial(above.without, keys=words.keys, end_suffix=end, start_prefix=start)
            for name, (end, start) in LEFT_OUT.items()
        }
        yield ""
        yield f"== {stretch}"
        for name, change in changes.items():
            mine = seams if change is None else change(seams)
            yield f"  {name}: {int(mine.keyed.sum())} seams, rest {int((mine.keyed & ~mine.yq).sum())}"
            for form in above.FORMS:
                measured = above.measured(table, form, mine)
                nulls = {
                    null: [
                        above.null_measured(null, draw, text, words, form, table, None, change)
                        for draw in range(draws_of(null))
                    ]
                    for null in above.NULLS
                }
                for measure in BOUND:
                    cells = "  ".join(
                        f"{null} {against(measured[measure], [one[measure] for one in found])}"
                        for null, found in nulls.items()
                    )
                    yield f"    form {form:<6} {measure:<13} {measured[measure]:+.3f} | {cells}"


@functools.cache
def drawn() -> two_discs.Discs:
    return two_discs.Discs.drawn()


def bound_values(hand: str) -> dict[str, dict[str, np.ndarray]]:
    """Per wheel ("drawn" or a null of wheels) and measure of BOUND the values [form] or [draw][form] of a hand."""
    text = above.manuscript(hand, "clean")
    words = above.worded(text, drawn())
    seams = above.seams_of(text, words)
    table = above.kept_table(drawn(), words.keys)
    mine = [above.measured(table, form, seams) for form in above.FORMS]
    out = {"drawn": {measure: np.array([one[measure] for one in mine]) for measure in BOUND}}
    for null in above.WHEEL_NULLS:
        found = [
            [above.measured(above.wheel_table(null, draw, words.keys), form, seams) for form in above.FORMS]
            for draw in range(PRICE_DRAWS)
        ]
        out[null] = {measure: np.array([[one[measure] for one in draw] for draw in found]) for measure in BOUND}
    return out


def best_standing(mine: np.ndarray, reference: np.ndarray) -> float:
    """
    The standing of a wheel (module, price): `mine` [hand][form], `reference` [hand][draw][form]; per form the lower
    over the hands of the share of the reference draws it stands above, and the highest of the forms.
    """
    return float((mine[:, None, :] > reference).mean(axis=1).min(axis=0).max())


def draws_of(null: str) -> int:
    return WHEEL_DRAWS if null in above.WHEEL_NULLS else TEXT_DRAWS


def against(value: float, null: list[float] | np.ndarray) -> str:
    """The value minus the mean of the null and above how many of its draws it stands; `-` where either is undefined."""
    null = np.asarray(null, dtype=float)
    if np.isnan(value) or np.isnan(null).all():
        return "-"
    return f"{value - np.nanmean(null):+.3f} ({int((value > null).sum())} of {len(null)})"


TABLES = {"merged": merged_starts, "price": price_of_choice, "turns": by_turns, "without": left_out}

if __name__ == "__main__":
    main()
