"""
Do the load-bearing properties of the manuscript appear in a known cipher (Naibbe) or in a text with no message?

Question  A property the manuscript shares with Naibbe (Greshko 2025: Latin by a substitution with tables and
          respacing, no wheel) or with a Markov chain over the manuscript's own words (no message) does not speak for
          the wheel or for a state. T167 did this with G9 for the wheel tests (I529, I530); here the same is done for
          I394 (a line holds its gallows and run of e), I395 (the border of the gallows at a paragraph lies in the
          first line), I441 (-y then qo- above the product of shares) and I448 (the same word next to itself).
Texts     manuscript ZL (text of paragraphs, all hands);
          Naibbe: the ciphertext of data/controls/naibbe read word by word in order and poured into the lines of ZL
          (the same pages, paragraphs, first lines and words per line), so the shape is the manuscript's and only
          the words are Naibbe's;
          Markov: a first-order chain over the words of ZL inside lines (a line's first word from the first words of
          lines), every line generated afresh with the length of its ZL line; no message, the manuscript's own
          neighbours.
Measures  the original probes' own functions (meze_line_centre.describe_held, meze_paragraph_unit.border_difference)
          with their nulls; the pair and the same-neighbour shares as in transcription_check.py.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze uv run --project .. python ../workbench/b0/2026-12-16_prepis/naibbe_facts.py > results/2026-12-16_transcription_check/naibbe_facts_run.txt
"""

from __future__ import annotations

import random
import hashlib
import collections
from pathlib import Path
from dataclasses import replace

from box import sources
from box.sources import alphabet

import meze_line_centre as centre_probe
import meze_paragraph_unit as paragraph_probe

SEED = 20261216
NAIBBE = Path("controls/naibbe/naibbe_ciphertext.txt")
Line = centre_probe.Line


def main() -> None:
    print(sources.banner(sources.pages("zl")), flush=True)
    print(f"naibbe: {NAIBBE} sha256 {hashlib.sha256(NAIBBE.read_bytes()).hexdigest()[:12]}; seed {SEED}")
    zl = centre_probe.lines_of("zl", None, None)
    naibbe = poured(zl, [first_reading(w) for w in NAIBBE.read_text().split()])
    markov = chained(zl, random.Random(SEED))
    texts = {"manuscript ZL": zl, "Naibbe in the lines of ZL": naibbe, "Markov over ZL words": markov}
    for name, lines in texts.items():
        print(f"  {name}: {sum(len(l.words) for l in lines)} words, {len({w for l in lines for w in l.words})} types")

    print("\nI394 the places a line holds, above its page (manuscript registered: gallows z +18.7, erun z +15.7)")
    for name, lines in texts.items():
        print(centre_probe.describe_held(name, lines, random.Random(centre_probe.SEED), broken=False), flush=True)

    print("\nI395 the border of the gallows at a paragraph: all words / without the first line (manuscript +0.0385 / +0.0004)")
    for name, lines in texts.items():
        cells = []
        for skip in (0, "line"):
            diff, z, _ = paragraph_probe.border_difference(lines, "gallows", skip=skip)
            cells.append(f"{diff:+.4f} (z {z:+.1f})")
        print(f"  {name:28s} {' / '.join(cells)}", flush=True)

    print("\nI441 and I448 inside lines: -y then qo- above the product of shares; the same word next to itself")
    for name, lines in texts.items():
        print(f"  {name:28s} {y_qo(lines)}; same neighbour {same_neighbour(lines)}", flush=True)


def first_reading(eva: str) -> tuple[str, ...]:
    return tuple(letter for unit in alphabet.units(eva) for letter in unit[0])


def poured(shape: list[Line], words: list[tuple[str, ...]]) -> list[Line]:
    """The words in order, line by line into the lines of `shape`; lines past the end of the words are dropped."""
    out, at = [], 0
    for line in shape:
        if at + len(line.words) > len(words):
            break
        out.append(replace(line, words=tuple(words[at : at + len(line.words)])))
        at += len(line.words)
    return out


def chained(shape: list[Line], rng: random.Random) -> list[Line]:
    """A first-order chain over the words inside lines of `shape`, every line generated with its own length."""
    starts = [line.words[0] for line in shape]
    following = collections.defaultdict(list)
    for line in shape:
        for a, b in zip(line.words, line.words[1:]):
            following[a].append(b)
    out = []
    for line in shape:
        words = [rng.choice(starts)]
        while len(words) < len(line.words):
            nxt = following.get(words[-1])
            words.append(rng.choice(nxt) if nxt else rng.choice(starts))
        out.append(replace(line, words=tuple(words)))
    return out


def y_qo(lines: list[Line]) -> str:
    pairs = [(a, b) for line in lines for a, b in zip(line.words, line.words[1:])]
    after_y = sum(a[-1:] == ("y",) for a, _ in pairs)
    qo = sum(b[:2] == ("q", "o") for _, b in pairs)
    both = sum(a[-1:] == ("y",) and b[:2] == ("q", "o") for a, b in pairs)
    return f"-y qo- {both / (after_y * qo / len(pairs)):.2f}x ({both} of {len(pairs)})" if after_y and qo else "-y qo- none"


def same_neighbour(lines: list[Line]) -> str:
    pairs = [(a, b) for line in lines for a, b in zip(line.words, line.words[1:])]
    return f"{sum(a == b for a, b in pairs) / len(pairs):.4f} of {len(pairs)}"


if __name__ == "__main__":
    main()
