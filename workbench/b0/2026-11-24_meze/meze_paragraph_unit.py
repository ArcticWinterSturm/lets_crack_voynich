"""
The paragraph as the unit of the setting: is it set at the paragraph's start and held, does the start foretell the
rest, and is the paragraph's border a border of the setting or of the text?

Question  (the coordinator's brief of 24 Nov 2026, after line_centre: the gallows is held by a stretch of text with a
          real break at a paragraph, +0.056; RemoteFox 10 Nov: "pismeno je realne nejaky nastaveni, ktery ti rika at
          pretocis kola na tohle ... casto byva na zacatku odstavce a kdybych to delal ja, tak si udelam nastaveni
          presne tam".)
(1) border two words of a page d words apart (d 1 .. DISTANCES): agreement above each pair's own page, in one
          paragraph against across a paragraph's border at the same d (all words, and without the first and last word
          of every line); and by the distance in words from the paragraph's start: agreement of a word with the words
          of its paragraph's first line (a setting given at the start and held: flat; a drift: falling).
(2) start  does the start foretell the rest beyond the page? Features: the first unit of the paragraph, its first
          word, the mode of its first line (gallows, run); target: the mode of the gallows and of the run over the
          paragraph's other lines. Plug-in mutual information over the paragraphs, against the starts dealt among the
          paragraphs of the same page (NULL_DRAWS), and of the same hand; ZL, A and B apart (I392: f / p goes with
          hand and language).
(0) head  first, before (1) and (2): the border's difference of the gallows (above each pair's own page) with the
          first 1, 2, 3, 5 words of every paragraph out and with its whole first line out. If it goes when the first
          line goes, the border is the paragraph's head, not its setting. Control: `head`, only the paragraph's first
          word set to `p` / `f`, the rest as around it, against `held`.
(3) control on ZL's words dealt in their page (no paragraphs left), POWER_SEEDS plants a kind and hold: (i) `held`:
          the paragraph's first word begins with `p` or `f` and its setting (k or t) is held by every word's gallows
          with the hold; (ii) `drifting`: the same start, the setting flipping at every word with DRIFT; (iii) `by
          words`: a setting walking along the page's words whatever the paragraphs, no start. (1) and (2) must find
          (i), (ii) less, (iii) not; a measure whose control fails is not read.
(4) f66r  its paragraphs (from the source): the start, the gallows and runs in it, the column's word and sign at its
          first line (geometric line k = f66r.(49 + k)); five paragraphs, a picture, not a test.
(5) what  the border's drop for the places that hold (gallows, run, prefix, ch / sh) against the content (first unit,
          ending, the whole word): a border of the setting drops only the first; a border of the text (another
          subject, another vocabulary) drops the content and the whole word too.
Registered with box.control before any measurement (the header); the computation is the module's own.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_paragraph_unit.py > results/2026-11-24_paragraph_unit/paragraph_unit_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import collections
from dataclasses import replace

import numpy as np

from box import control
from box import sources

import meze_line_centre as centre_probe
import meze_line_state as state_probe

SEED = 20261124
DISTANCES = 30
NULL_DRAWS = 200
POWER_SEEDS = 5
HOLDS = (0.3, 0.5)
DRIFT = 0.05
WORD_DRIFT = 0.035
SETTING_PLACES = ("gallows", "erun", "prefix", "chsh")
CONTENT_PLACES = ("start", "ending", "word")
FROM_START = ((0, 10), (10, 20), (20, 40), (40, 80), (80, 10_000))
PREDICTION = """\
(1) the gallows agrees more inside a paragraph than across its border at the same distance (z >= 3 on ZL, as line_centre's
    +0.056), the run less or not; agreement with the first line falls with the distance from the start (a drift
    inside the paragraph, not a setting given at the start and held).
(2) the first unit of the paragraph says little about the rest beyond the page (z < 3 against the starts dealt in the
    page); the first line's gallows mode says more (z >= 3), since it is part of the same stretch.
(3) the plants held and drifting are found by (1) and (2) at hold 0.5; the drift by words is not found by (2).
(5) the border drops the gallows and not the first unit, the ending or the whole word: a border of the setting."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(
        control.Check("plant held, border", ("held 0.5",), "z >= 3", "at least 0.8"),
        control.Check("plant held, start", ("held 0.5 start",), "z >= 3", "at least 0.8"),
        control.Check("drift by words, start", ("by words 0.5 start",), "|z| < 3", "at least 0.8"),
    ),
    power=None,
    show=("value", "z"),
    prediction=PREDICTION,
    changes="the measure of the border is line_unit's (agreement above each pair's own page), changed there after a first look",
)
Line = centre_probe.Line


def main() -> None:
    run = control.Control("paragraph_unit", RULE, border_difference, SEED, None, __file__)
    print(
        run.header(
            sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages())))
        ),
        flush=True,
    )
    rng = random.Random(SEED)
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
    hands = {page.name: page.hand for page in sources.pages("zl")}

    print(
        "\n(0) the head or the setting: the border's difference of the gallows with the paragraph's first words left out"
    )
    for name in ("ZL all", "ZL A", "ZL B", "his four pages"):
        print(describe_head(name, texts[name]), flush=True)
    dealt0 = centre_probe.dealt_in_pages(zl, random.Random(SEED + 1))
    for kind in ("head", "held"):
        print(describe_head(f"control {kind} 0.5", planted(dealt0, kind, 0.5, random.Random(SEED + 2))), flush=True)

    print("\n(3) control first: plants on ZL's words dealt in their page")
    dealt = centre_probe.dealt_in_pages(zl, rng)
    print(describe_power(dealt, hands, rng), flush=True)

    print(
        "\n(1) and (5) the border: in one paragraph minus across its border, same distances, above each pair's own page"
    )
    for name, lines in texts.items():
        print(describe_border(name, lines), flush=True)
    print(describe_border("control: dealt, no plant", dealt), flush=True)

    print(
        "\n(1) by the distance from the paragraph's start: agreement with the words of its first line, above the page"
    )
    for name in ("ZL all", "ZL A", "ZL B"):
        print(describe_from_start(name, texts[name]), flush=True)
    for kind in ("held", "drifting"):
        print(describe_from_start(f"control {kind} 0.5", planted(dealt, kind, 0.5, rng)), flush=True)

    print(
        "\n(2) does the start foretell the rest: MI over paragraphs, starts dealt among the paragraphs of the page / of the hand"
    )
    for name in ("ZL all", "ZL A", "ZL B", "ZL hand 1", "ZL hand 2", "ZL hand 3"):
        print(describe_start(name, texts[name], hands, rng), flush=True)

    print("\n(4) f66r")
    print(describe_f66r())


def gallows_value(word: tuple[str, ...], place: str) -> str | None:
    if place == "word":
        return "".join(word)
    raw = centre_probe.value(word, place)
    if raw is None:
        return None
    return state_probe.GALLOWS_OF[raw] if place == "gallows" else raw


def paragraphs_of(lines: list[Line]) -> list[list[Line]]:
    out, key = [], None
    for line in lines:
        if (line.page, line.paragraph) != key:
            out.append([])
            key = (line.page, line.paragraph)
        out[-1].append(line)
    return out


def border_difference(
    lines: list[Line], place: str, inner: bool = False, skip: int | str = 0
) -> tuple[float, float, int]:
    """
    In one paragraph minus across a paragraph's border, same distances, above each pair's own page: (difference, z,
    pairs across). inner: the first and last word of every line out; skip: the first `skip` words of every paragraph
    out, or "line": its whole first line (their distances kept).
    """
    sums = {kind: np.zeros((DISTANCES + 1, 3)) for kind in ("in", "across")}
    for page_lines in centre_probe.by_page(lines).values():
        stream, at, key = [], 0, None
        for line in page_lines:
            if line.paragraph != key:
                at, key, first_line = 0, line.paragraph, True
            for i, w in enumerate(line.words):
                out = (
                    (inner and (i == 0 or i == len(line.words) - 1))
                    or (skip == "line" and first_line)
                    or (isinstance(skip, int) and at < skip)
                )
                stream.append((line.paragraph, None if out else gallows_value(w, place)))
                at += 1
            first_line = False
        values = [v for _, v in stream if v is not None]
        tally = collections.Counter(values)
        n = len(values)
        own = sum(c * (c - 1) for c in tally.values()) / max(1, n * (n - 1))
        for i, (para_i, v_i) in enumerate(stream):
            if v_i is None:
                continue
            for d in range(1, DISTANCES + 1):
                if i + d >= len(stream):
                    break
                para_j, v_j = stream[i + d]
                if v_j is None:
                    continue
                kind = "in" if para_i == para_j else "across"
                sums[kind][d] += (v_i == v_j, 1, (v_i == v_j) - own)
    total = weight = var = 0.0
    across = 0
    for d in range(1, DISTANCES + 1):
        (sa, na, ea), (sb, nb, eb) = sums["in"][d], sums["across"][d]
        across += int(nb)
        if na < 20 or nb < 20:
            continue
        pa, pb = sa / na, sb / nb
        w = min(na, nb)
        total += w * (ea / na - eb / nb)
        weight += w
        var += w * w * (pa * (1 - pa) / na + pb * (1 - pb) / nb)
    if not weight:
        return float("nan"), float("nan"), across
    return total / weight, (total / weight) / (math.sqrt(var) / weight), across


def describe_head(name: str, lines: list[Line]) -> str:
    cells = []
    for skip in (0, 1, 2, 3, 5, "line"):
        diff, z, _ = border_difference(lines, "gallows", skip=skip)
        inner, inner_z, _ = border_difference(lines, "gallows", inner=True, skip=skip)
        cells.append(
            f"{'first line' if skip == 'line' else f'first {skip}'} {diff:+.4f} (z {z:+.1f}; inner {inner:+.4f}, z {inner_z:+.1f})"
        )
    return f"  {name}: " + "; ".join(cells)


def describe_border(name: str, lines: list[Line]) -> str:
    rows = [f"  {name}:"]
    for group in (SETTING_PLACES, CONTENT_PLACES):
        cells = []
        for place in group:
            diff, z, _ = border_difference(lines, place)
            inner, inner_z, _ = border_difference(lines, place, inner=True)
            cells.append(f"{place} {diff:+.4f} (z {z:+.1f}; inner {inner:+.4f}, z {inner_z:+.1f})")
        rows.append("    " + "; ".join(cells))
    return "\n".join(rows)


def describe_from_start(name: str, lines: list[Line]) -> str:
    """Agreement of the gallows of a word with the gallows of its paragraph's first line, above the page, by its distance in words from the start."""
    sums = collections.defaultdict(lambda: [0.0, 0])
    for page_lines in centre_probe.by_page(lines).values():
        values = [gallows_value(w, "gallows") for l in page_lines for w in l.words]
        values = [v for v in values if v is not None]
        tally = collections.Counter(values)
        n = len(values) or 1
        share = {v: c / n for v, c in tally.items()}
        for paragraph in paragraphs_of(page_lines):
            first = [gallows_value(w, "gallows") for w in paragraph[0].words]
            first = [v for v in first if v is not None]
            if not first:
                continue
            first_share = collections.Counter(first)
            at = len(paragraph[0].words)
            for line in paragraph[1:]:
                for w in line.words:
                    v = gallows_value(w, "gallows")
                    if v is not None:
                        b = next(k for k, (lo, hi) in enumerate(FROM_START) if lo <= at < hi)
                        sums[b][0] += first_share[v] / len(first) - share.get(v, 0)
                        sums[b][1] += 1
                    at += 1
    return f"  {name}: " + " ".join(
        f"words {lo}..{hi if hi < 10_000 else ''} {sums[b][0] / max(1, sums[b][1]):+.4f} ({sums[b][1]})"
        for b, (lo, hi) in enumerate(FROM_START)
    )


def mutual_information(pairs: list[tuple]) -> float:
    joint = collections.Counter(pairs)
    left = collections.Counter(a for a, _ in pairs)
    right = collections.Counter(b for _, b in pairs)
    n = len(pairs) or 1
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def features(paragraph: list[Line]) -> dict[str, str | None]:
    first_word = paragraph[0].words[0]
    first_line = Line(paragraph[0].words, paragraph[0].page, paragraph[0].paragraph, True, paragraph[0].locus)
    return {
        "first unit": first_word[0],
        "first word": "".join(first_word),
        "first line gallows": state_probe.mode_of(first_line, "gallows"),
        "first line run": state_probe.mode_of(first_line, "erun"),
    }


def targets(paragraph: list[Line]) -> dict[str, str | None]:
    rest = Line(
        tuple(w for l in paragraph[1:] for w in l.words),
        paragraph[0].page,
        paragraph[0].paragraph,
        False,
        paragraph[0].locus,
    )
    if not rest.words:
        return {"gallows": None, "erun": None}
    return {"gallows": state_probe.mode_of(rest, "gallows"), "erun": state_probe.mode_of(rest, "erun")}


def start_information(
    lines: list[Line], hands: dict[str, str], rng: random.Random, feature: str, target: str, draws: int = NULL_DRAWS
) -> tuple[float, float, float, float, int]:
    """MI(feature; target) over paragraphs, and its excess and z against the starts dealt in the page and in the hand."""
    rows = []
    for paragraph in paragraphs_of(lines):
        if len(paragraph) < 2:
            continue
        f, t = features(paragraph)[feature], targets(paragraph)[target]
        if f is not None and t is not None:
            rows.append((paragraph[0].page, hands.get(paragraph[0].page, "?"), f, t))
    observed = mutual_information([(f, t) for _, _, f, t in rows])
    out = [observed]
    for key in (0, 1):
        groups = collections.defaultdict(list)
        for at, row in enumerate(rows):
            groups[row[key]].append(at)
        nulls = []
        for _ in range(draws):
            dealt = [f for _, _, f, _ in rows]
            for members in groups.values():
                values = [dealt[at] for at in members]
                rng.shuffle(values)
                for at, v in zip(members, values):
                    dealt[at] = v
            nulls.append(mutual_information([(f, t) for f, (_, _, _, t) in zip(dealt, rows)]))
        out += [observed - float(np.mean(nulls)), (observed - float(np.mean(nulls))) / (float(np.std(nulls)) or 1e-9)]
    return observed, out[1], out[2], out[4] if len(out) > 4 else float("nan"), len(rows)


def describe_start(name: str, lines: list[Line], hands: dict[str, str], rng: random.Random) -> str:
    rows = [f"  {name}:"]
    for feature in ("first unit", "first word", "first line gallows", "first line run"):
        cells = []
        for target in ("gallows", "erun"):
            observed, beyond_page, z_page, z_hand, n = start_information(lines, hands, rng, feature, target)
            cells.append(
                f"rest {target} MI {observed:.4f}, beyond the page {beyond_page:+.4f} (z {z_page:+.1f}), z against the hand {z_hand:+.1f}"
            )
        rows.append(f"    {feature:18s} ({n} paragraphs): " + "; ".join(cells))
    return "\n".join(rows)


def planted(lines: list[Line], kind: str, hold: float, rng: random.Random) -> list[Line]:
    """(module, (3)): a paragraph's setting from its start, held or drifting, or a drift by words with no start."""
    swap = {"k": "t", "t": "k", "ckh": "cth", "cth": "ckh"}
    out = []
    for page_lines in centre_probe.by_page(lines).values():
        setting = rng.choice(("k", "t"))
        for paragraph in paragraphs_of(page_lines):
            if kind != "by words":
                setting = rng.choice(("k", "t"))
            if kind == "head":
                first = paragraph[0]
                words = list(first.words)
                words[0] = ("p" if setting == "k" else "f",) + words[0][1:]
                out.append(replace(first, words=tuple(words)))
                out += paragraph[1:]
                continue
            for k, line in enumerate(paragraph):
                words = []
                for i, word in enumerate(line.words):
                    if kind == "drifting" and rng.random() < DRIFT or kind == "by words" and rng.random() < WORD_DRIFT:
                        setting = "t" if setting == "k" else "k"
                    if kind != "by words" and k == 0 and i == 0:
                        word = (("p",) if setting == "k" else ("f",)) + word[1:]
                    at = next((j for j, u in enumerate(word[:3]) if u in state_probe.GALLOWS_OF), None)
                    unit = word[at] if at is not None else None
                    if unit in swap and rng.random() < hold and centre_probe.BARE[unit] != setting:
                        word = word[:at] + (swap[unit],) + word[at + 1 :]
                    words.append(word)
                out.append(replace(line, words=tuple(words)))
    return out


def describe_power(dealt: list[Line], hands: dict[str, str], rng: random.Random) -> str:
    rows = [
        "  found of planted (border: in one paragraph minus across, gallows, z >= 3; start: first unit -> rest gallows beyond the page, z >= 3):"
    ]
    for kind in ("held", "drifting", "by words"):
        for hold in HOLDS:
            border = start = 0
            values = []
            for _ in range(POWER_SEEDS):
                text = planted(dealt, kind, hold, rng)
                diff, z, _ = border_difference(text, "gallows")
                _, beyond, z_start, _, _ = start_information(text, hands, rng, "first unit", "gallows", draws=50)
                border += z >= 3
                start += z_start >= 3
                values.append((diff, z, beyond, z_start))
            v = np.array(values)
            rows.append(
                f"    {kind:9s} hold {hold}: border {border} of {POWER_SEEDS} (difference {v[:, 0].mean():+.4f}, z {v[:, 1].mean():+.1f});"
                f" start {start} of {POWER_SEEDS} (MI beyond the page {v[:, 2].mean():+.4f}, z {v[:, 3].mean():+.1f})"
            )
    rows.append(
        f"    no plant: border {border_difference(dealt, 'gallows')[0]:+.4f} (z {border_difference(dealt, 'gallows')[1]:+.1f})"
    )
    return "\n".join(rows)


def describe_f66r() -> str:
    lines = centre_probe.lines_of("remotefox", ("f66r",), None)
    column = collections.defaultdict(list)
    for sign in sources.f66r.column():
        column[sign.line].append(f"{sign.kind} {sign.table}")
    out = []
    for paragraph in paragraphs_of(lines):
        gallows = collections.Counter(
            v for l in paragraph for w in l.words if (v := gallows_value(w, "gallows")) is not None
        )
        runs = collections.Counter(v for l in paragraph for w in l.words if (v := gallows_value(w, "erun")) is not None)
        first = paragraph[0]
        number = int(first.locus.split(".")[1])
        out.append(
            f"  {first.locus} .. {paragraph[-1].locus} ({len(paragraph)} lines): starts `{''.join(first.words[0])}`; gallows "
            + " ".join(f"{g} {n}" for g, n in gallows.most_common())
            + "; runs "
            + " ".join(f"{r} {n}" for r, n in sorted(runs.items()))
            + f"; column at its first line: {', '.join(column.get(number - 49, ['-']))}"
        )
    out.append("  five paragraphs: a picture, not a test")
    return "\n".join(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
