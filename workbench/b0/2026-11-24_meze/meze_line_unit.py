"""
Is it the LINE that holds the gallows and the run of `e`, or a stretch of text that drifts whatever the lines?

Question  (the wheel agent through the coordinator, 24 Nov 2026, after line_centre / I394: the line's agreement on the
          gallows is 0.430 against 0.387 in the page, small, and the lines broken elsewhere keep 75 to 85 % of it;
          decide it by distance.) Two words the same number of words apart along a page: do they agree more when
          they stand in one line than when a line's break lies between them? And a paragraph's break against a
          line's break at the same distance?
Measure   along every page's words in reading order (paragraph text), for every distance d in 1 .. DISTANCES the
          pairs of words that both have the place (meze_line_centre.value, benches as their gallows): the share with
          the same value, by where they stand: one line / across one line's break inside a paragraph / across a
          paragraph's break. held = (share - page) / (1 - page), page = the agreement of two words of the page drawn
          at random (the page's own counts, no draws). The decision: the pooled difference one line minus across a
          line's break, over the distances where both kinds exist, weighted by the smaller count; z by the binomial
          spread; made again on the agreement above each pair's own page (pairs far apart in one line come mostly
          from pages with long lines, and the pages differ).
Inner     the decision again with the first and the last word of every line out of the pairs (the edge words have
          their own gallows and runs, I208, I255; the distances counted with them).
Controls  the words of ZL dealt in their page, then (i) every line a hidden setting of the gallows k / t held with
          HOLD, flipped between lines with FLIP (meze_line_centre.planted_text): a line's setting; (ii) a setting
          walking along the page's words, flipped at every word with FLIP / WORDS_A_LINE (the same mean length,
          blind to the lines): a drift. (i) must give one line > across a break, (ii) not.
(1') the prefix qo / y with the run, the first word of every line left out (I388: an initial `y` is an extra sign):
          meze_line_state.describe_joint on the lines without their first words.
Texts     ZL all, Currier A, B, hands 1 to 3; his four pages.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_line_unit.py > results/2026-11-24_line_centre/line_unit_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import collections
from dataclasses import replace

import numpy as np

from box import sources

import meze_line_state as state_probe
import meze_line_centre as centre_probe

SEED = 20261124
DISTANCES = 10
HOLD = 0.4
FLIP = 0.3
WORDS_A_LINE = 8.5
PLACES = ("gallows", "erun")
KINDS = ("line", "break", "paragraph")
PREDICTION = """\
Prediction (written before the run):
  the plant of a line's setting gives one line > across a break by z >= 3; the drift by words gives about 0.
  The manuscript: one line a little above across a break (the line's agreement is mostly the drift: the lines
  broken elsewhere kept 85 %), z between 0 and 3; a paragraph's break below a line's break.
  (1') without the first words the qo / y x run information is not above the modes dealt among the lines."""


def main() -> None:
    rng = random.Random(SEED)
    print(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages()))))
    print(
        f"line_unit: distances 1 .. {DISTANCES}; places {', '.join(PLACES)}; controls hold {HOLD}, flip {FLIP}; seed {SEED}"
    )
    print(PREDICTION, flush=True)
    zl = centre_probe.lines_of("zl", None, None)
    language = {page.name: page.language for page in sources.pages("zl")}
    texts = {
        "ZL all": zl,
        "ZL A": [l for l in zl if language.get(l.page) == "A"],
        "ZL B": [l for l in zl if language.get(l.page) == "B"],
    }
    for hand in ("1", "2", "3"):
        texts[f"ZL hand {hand}"] = centre_probe.lines_of("zl", None, hand)
    texts["his four pages"] = centre_probe.lines_of("remotefox", sources.read_pages(), None)
    dealt = centre_probe.dealt_in_pages(zl, rng)
    texts["control (i): a line's setting"] = centre_probe.planted_text(dealt, rng, HOLD)
    texts["control (ii): a drift by words"] = drifted(dealt, rng)
    texts["control: dealt, no plant"] = dealt

    for place in PLACES:
        print(
            f"\n== {place}: held by distance d (one line / across a line's break / across a paragraph's break; pairs)"
        )
        for name, lines in texts.items():
            print(describe(name, lines, place), flush=True)
    for place in PLACES:
        print(
            f"\n== {place}, the first and the last word of every line left out of the pairs (I208's rule; their distances kept)"
        )
        for name, lines in texts.items():
            print(
                describe(name, lines, place, inner=True).split("\n", 1)[0]
                + "\n"
                + describe(name, lines, place, inner=True).rsplit("\n", 2)[-1],
                flush=True,
            )

    print("\n(1') qo / y with the run, the first word of every line left out")
    for name in ("ZL all", "ZL A", "ZL B", "his four pages"):
        trimmed = [replace(l, words=l.words[1:]) for l in texts[name] if len(l.words) > 1]
        print(state_probe.describe_joint(f"{name}, without first words", trimmed, rng), flush=True)


def gallows_of(word: tuple[str, ...], place: str) -> str | None:
    raw = centre_probe.value(word, place)
    if raw is None:
        return None
    return state_probe.GALLOWS_OF[raw] if place == "gallows" else raw


def describe(name: str, lines: list[centre_probe.Line], place: str, inner: bool = False) -> str:
    counts = {kind: np.zeros((DISTANCES + 1, 3)) for kind in KINDS}
    page_same = page_total = 0.0
    for page_lines in centre_probe.by_page(lines).values():
        stream = [
            (k, line.paragraph, None if inner and (i == 0 or i == len(line.words) - 1) else gallows_of(w, place))
            for k, line in enumerate(page_lines)
            for i, w in enumerate(line.words)
        ]
        values = [v for _, _, v in stream if v is not None]
        tally = collections.Counter(values)
        n = len(values)
        own = sum(c * (c - 1) for c in tally.values()) / max(1, n * (n - 1))
        page_same += own * n * (n - 1)
        page_total += n * (n - 1)
        for i, (line_i, para_i, v_i) in enumerate(stream):
            if v_i is None:
                continue
            for d in range(1, DISTANCES + 1):
                if i + d >= len(stream):
                    break
                line_j, para_j, v_j = stream[i + d]
                if v_j is None:
                    continue
                kind = "line" if line_j == line_i else "paragraph" if para_j != para_i else "break"
                counts[kind][d] += (v_i == v_j, 1, (v_i == v_j) - own)
    page = page_same / max(1, page_total)
    held = lambda c: ((c[0] / c[1]) - page) / (1 - page) if c[1] else float("nan")
    rows = [f"  {name}: page agreement {page:.4f}"]
    for kind in KINDS:
        rows.append(
            f"    {kind:9s} "
            + " ".join(f"{held(counts[kind][d][:2]):+.3f}({int(counts[kind][d][1])})" for d in range(1, DISTANCES + 1))
        )
    diff, z = pooled(counts["line"], counts["break"])
    para_diff, para_z = pooled(counts["break"], counts["paragraph"])
    own_diff, own_z = pooled(counts["line"], counts["break"], own_page=True)
    own_para, own_para_z = pooled(counts["break"], counts["paragraph"], own_page=True)
    rows.append(
        f"    one line minus across a line's break, same distances: {diff:+.4f} (z {z:+.1f}); a line's break minus a paragraph's break: {para_diff:+.4f} (z {para_z:+.1f})"
    )
    rows.append(
        f"    the same against each pair's own page: one line minus across a break {own_diff:+.4f} (z {own_z:+.1f}); a line's break minus a paragraph's break {own_para:+.4f} (z {own_para_z:+.1f})"
    )
    return "\n".join(rows)


def pooled(a: np.ndarray, b: np.ndarray, own_page: bool = False) -> tuple[float, float]:
    """
    The difference of the shares a - b over the distances both have, weighted by the smaller count, and its z;
    own_page: of the agreement above each pair's own page (pages with long lines weigh no more in one kind).
    """
    total = weight = var = 0.0
    for d in range(1, DISTANCES + 1):
        (sa, na, ea), (sb, nb, eb) = a[d], b[d]
        if na < 20 or nb < 20:
            continue
        pa, pb = sa / na, sb / nb
        if own_page:
            w = min(na, nb)
            total += w * (ea / na - eb / nb)
            weight += w
            var += w * w * (pa * (1 - pa) / na + pb * (1 - pb) / nb)
            continue
        w = min(na, nb)
        total += w * (pa - pb)
        weight += w
        var += w * w * (pa * (1 - pa) / na + pb * (1 - pb) / nb)
    if not weight:
        return float("nan"), float("nan")
    return total / weight, (total / weight) / (math.sqrt(var) / weight)


def drifted(lines: list[centre_probe.Line], rng: random.Random) -> list[centre_probe.Line]:
    """A setting of the gallows k / t walking along the page's words, flipped at every word with FLIP / WORDS_A_LINE, held with HOLD."""
    swap = {"k": "t", "t": "k", "ckh": "cth", "cth": "ckh"}
    out = []
    for page_lines in centre_probe.by_page(lines).values():
        setting = rng.choice(("k", "t"))
        for line in page_lines:
            words = []
            for word in line.words:
                if rng.random() < FLIP / WORDS_A_LINE:
                    setting = "t" if setting == "k" else "k"
                at = next((k for k, u in enumerate(word[:3]) if u in state_probe.GALLOWS_OF), None)
                unit = word[at] if at is not None else None
                if unit in swap and rng.random() < HOLD and centre_probe.BARE[unit] != setting:
                    word = word[:at] + (swap[unit],) + word[at + 1 :]
                words.append(word)
            out.append(replace(line, words=tuple(words)))
    return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
