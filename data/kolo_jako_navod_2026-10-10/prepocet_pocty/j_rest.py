"""
Second count, the rest of the table from the text of the report 'pocty'.

  in a line    e against ee right after k or t: two such runs of one line agreeing, against the runs of the
               page dealt anew among their places
  by unit      share of ee after k, t against share of ee after ch, sh by page and by sheet; share of ee after
               k, t against share of aiin among ain and aiin; the sheets of the stroke correlation dealt anew
  otey         otey, oteey, oty and okey, okeey by hand

Text: raw transcription (label_pages.read), paragraph loci.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import math
import random
import label_pages
from collections import Counter
from collections import defaultdict

DEALS = 100
SHUFFLES = 1000
FLOOR = 10


def main() -> None:
    pages = label_pages.read()
    rng = random.Random(5)

    print("## in a line: e against ee right after k or t")
    for hand in ("1", "2", "3"):
        by_page = defaultdict(list)
        for page in pages.values():
            if page.hand != hand:
                continue

            for line in page.lines:
                if line.kind.startswith("P"):
                    by_page[page.name].append([len(run) for word in line.words for run in re.findall(r"(?<=[kt])e+", "".join(word)) if len(run) in (1, 2)])
        pairs, same = agreeing(by_page)
        dealt = []
        for _ in range(DEALS):
            mixed = {}
            for name, lines in by_page.items():
                pool = [run for line in lines for run in line]
                rng.shuffle(pool)
                mixed[name] = [[pool.pop() for _ in line] for line in lines]
            dealt.append(agreeing(mixed)[1])
        print(f"  hand {hand}: pairs in one line {pairs}, agreeing {same} ({same / pairs:.1%}); dealt anew inside the page {sum(dealt) / DEALS:.1f} ({sum(dealt) / DEALS / pairs:.1%})")
    print()

    print("## by unit")
    for hand_set in ("2", "3", "23", "1"):
        for unit in ("page", "sheet"):
            tall, bench, strokes_n, strokes_r = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
            for page in pages.values():
                if page.hand not in hand_set:
                    continue

                key = page.name if unit == "page" else page.sheet
                for line in page.lines:
                    if not line.kind.startswith("P"):
                        continue

                    for word in line.words:
                        text = "".join(word)
                        for run in re.findall(r"(?<=[kt])e+", text):
                            tall[key][min(len(run), 3)] += 1
                        for run in re.findall(r"(?<=[cs]h)e+", text):
                            bench[key][min(len(run), 3)] += 1
                        found = re.search(r"a(i*)([nr])$", text)
                        if found:
                            (strokes_n if found.group(2) == "n" else strokes_r)[key][len(found.group(1))] += 1
            ee_tall = {key: c[2] / (c[1] + c[2]) for key, c in tall.items() if c[1] + c[2] >= FLOOR}
            ee_bench = {key: c[2] / (c[1] + c[2]) for key, c in bench.items() if c[1] + c[2] >= FLOOR}
            aiin = {key: c[2] / (c[1] + c[2]) for key, c in strokes_n.items() if c[1] + c[2] >= FLOOR}
            air = {key: (c[1] + c[2]) / (c[0] + c[1] + c[2]) for key, c in strokes_r.items() if c[0] + c[1] + c[2] >= FLOOR}
            told = []
            for label, one, other in (("ee after k, t x ee after ch, sh", ee_tall, ee_bench), ("ee after k, t x aiin of ain and aiin", ee_tall, aiin), ("aiin of ain and aiin x air, aiir of the forms with r", aiin, air)):
                keys = sorted(set(one) & set(other))
                xs, ys = [one[key] for key in keys], [other[key] for key in keys]
                r = pearson(xs, ys)
                as_far = sum(abs(pearson(xs, rng.sample(ys, len(ys)))) >= abs(r) for _ in range(SHUFFLES)) if len(keys) >= 3 else 0
                told.append(f"{label}: r {r:+.2f} ({len(keys)} units; {as_far} of {SHUFFLES} shuffles as far)")
            print(f"  hands {hand_set} by {unit}: " + "; ".join(told))
    print()

    print("## otey: forms by hand, paragraph loci | all loci")
    for hand in ("1", "2", "3", "4", "5"):
        told = []
        for kinds in ("P", ""):
            found = Counter("".join(word) for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith(kinds) for word in line.words)
            told.append(" ".join(f"{text} {found[text]}" for text in ("otey", "oteey", "oty", "okey", "okeey")))
        print(f"  hand {hand}: " + " | ".join(told))


def agreeing(by_page: dict[str, list[list[int]]]) -> tuple[int, int]:
    pairs = same = 0
    for lines in by_page.values():
        for forms in lines:
            for i, a in enumerate(forms):
                for b in forms[i + 1 :]:
                    pairs += 1
                    same += a == b
    return pairs, same


def pearson(xs: list[float], ys: list[float]) -> float:
    if len(xs) < 3:
        return float("nan")

    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float("nan")


if __name__ == "__main__":
    main()
