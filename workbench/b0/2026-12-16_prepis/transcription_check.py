"""
Do the load-bearing results hold on a second transcription of the text?

Question  Every fact of the repo stands on ZL (Zandbergen-Landini), or on RemoteFox's reading of a few pages.
          alxbouchard/voynich-research measures everything on ZL and on Takahashi's IT and finds results that hold
          on one and not the other. A fact that does not hold on IT may be a habit of the transcriber. Here the
          measuring functions of the original probes are imported, not written again, and run on ZL and IT side by
          side; ZL must give the registered numbers again.
Facts     I394  the gallows and the run of e held by a line above its page (meze_line_centre.describe_held, ZL all:
                gallows z +18.7, erun +15.7);
          I395  the border of the gallows at a paragraph, all words and without the first line
                (meze_paragraph_unit.border_difference: +0.0385 z +15.1, without the first line +0.0004);
          I396 / I534  p / f under the text of the line above and the room effect, words of the page after p>k f>t
                (misto_space_above: free 0.378, under 0.187, z +6.3; words of the page 0.120 / 0.141);
          I441  -y then qo- inside lines above the product of shares, whole hands, raw words (1.60, 1.68, 1.78 under
                the default reading);
          I448  the same word next to itself inside a line, whole hands 2 and 3, raw (0.0103 and 0.0078 under the
                default reading; Latin bound 0.0038 to 0.0048, Italian 0.0058 to 0.0062).
          I412 is checked apart (it_edit_capacity.py).
Nulls     those of the original probes, by their own code and seeds.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-12-16_misto uv run --project .. python ../workbench/b0/2026-12-16_prepis/transcription_check.py > results/2026-12-16_transcription_check/transcription_check_run.txt
"""

from __future__ import annotations

import random
import collections

from box import sources

import meze_line_centre as centre_probe
import meze_paragraph_unit as paragraph_probe
import misto_space_above as space

READINGS = ("zl", "it")
HANDS = ("1", "2", "3")


def main() -> None:
    print(sources.banner(sources.pages("zl"), sources.pages("it")), flush=True)
    lines = {reading: centre_probe.lines_of(reading, None, None) for reading in READINGS}

    print("\nI394 the places a line holds, above its page (ZL all registered: gallows z +18.7, erun z +15.7)")
    for reading in READINGS:
        print(centre_probe.describe_held(f"{reading} all", lines[reading], random.Random(centre_probe.SEED)), flush=True)

    print("\nI395 the border of the gallows at a paragraph (ZL registered: +0.0385 z +15.1; without the first line +0.0004 z +0.1)")
    for reading in READINGS:
        for label, skip in (("all words", 0), ("without the first line", "line")):
            diff, z, pairs = paragraph_probe.border_difference(lines[reading], "gallows", skip=skip)
            print(f"  {reading} {label:22s} {diff:+.4f} (z {z:+.1f}; {pairs} pairs across)", flush=True)

    print("\nI396 / I534 p / f of a paragraph's first line against the room above (ZL registered: free 0.378, under 0.187, z +6.3)")
    for reading in READINGS:
        print(describe_space(reading, lines[reading]), flush=True)

    print("\nI441 -y then qo- inside lines, raw words, above the product of shares (default reading registered: hands 1 / 2 / 3 1.60 / 1.68 / 1.78)")
    for reading in ("remotefox", *READINGS):
        print(f"  {reading:9s} " + "; ".join(f"hand {h} {y_qo(reading, h)}" for h in HANDS), flush=True)

    print("\nI448 the same word next to itself inside a line, raw words (default reading registered: hand 2 0.0103 of 9,615, hand 3 0.0078 of 10,574)")
    for reading in ("remotefox", *READINGS):
        print(f"  {reading:9s} " + "; ".join(f"hand {h} {same_neighbour(reading, h)}" for h in ("2", "3")), flush=True)


def describe_space(reading: str, lines: list[centre_probe.Line]) -> str:
    rng = random.Random(space.SEED)
    sites = space.sites_of(lines)
    first = [s for s in sites if lines[s.line].first_of_paragraph and s.above is not None]
    middle = [s for s in sites if not lines[s.line].first_of_paragraph]
    language = {page.name: page.language for page in sources.pages(reading)}
    rows = [space.describe(f"{reading} all", first, rng), space.describe(f"{reading} B", [s for s in first if language.get(s.page) == "B"], rng)]
    rest = space.page_vocabulary(lines)
    rows.append(space.describe_content(f"{reading} all, by the zone", first, rest, space.share(middle)))
    return "\n".join(rows)


def pairs_in_lines(reading: str, hand: str) -> list[tuple[str, str]]:
    return [(a.written, b.written) for line in sources.lines(reading, hands=hand) for a, b in zip(line, line[1:])]


def y_qo(reading: str, hand: str) -> str:
    pairs = pairs_in_lines(reading, hand)
    n = len(pairs)
    after_y = sum(a.endswith("y") for a, _ in pairs)
    qo = sum(b.startswith("qo") for _, b in pairs)
    both = sum(a.endswith("y") and b.startswith("qo") for a, b in pairs)
    return f"{both} pairs, {both / (after_y * qo / n):.2f}x"


def same_neighbour(reading: str, hand: str) -> str:
    pairs = pairs_in_lines(reading, hand)
    same = sum(a == b for a, b in pairs)
    return f"{same / len(pairs):.4f} of {len(pairs)}"


if __name__ == "__main__":
    main()
