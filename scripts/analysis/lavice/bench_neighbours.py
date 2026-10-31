"""
The bench and its neighbours (T3 and T4 of the bench readings, 26 Oct 2026, RemoteFox: "the first letter I copy
on its own from ring 2/4 I put into a bench to stress it"): does a benched high sign stand where the word turns
from a copied piece to single signs of the row, and is the plume bench (sh) the same device?

Question  For every high sign (k t p f) of the paragraph text: benched (ckh cth cph cfh in EVA) or plain, and what
          follows it in the word, read as the canon reads (ch = ee, sh and a benched sign = e + sign + e): only
          signs of the row (o l d r v x k m f p t s y e) or a piece (the a-family, q, n, i); and which row place
          the first sign after it has. The same for the plume: sh against plain
          s r d. The written EVA form is needed (the canon reads the bench as e + sign + e), so the data are the
          written words of box.sources, hand by hand, the first 10 000 tokens.
Measure   value   = share of benched high signs followed only by row signs minus the same share of plain ones
          first   = share with the first following sign at the row's ends (y e o, places 15 16 1), benched minus plain
          step4   = share of place differences equal to +4 (mod 17) in the run of row signs after it, benched minus plain
          plume   = share of sh followed only by row signs minus the same for plain s r d
          Every value against its own null: the bench flags dealt anew among the occurrences of the same sign
          within the hand (DRAWS = 200 draws), so what is tested is whether the bench depends on what follows at all. A null
          that deals words among the pages leaves all four values exactly as they are (they live inside the word)
          and is not used.
Plant     The hand's own text with the benches taken off the high signs and put back on a share of them so that
          benched minus plain = d (d 0.2 and 0.4, the counts kept); the plume likewise on s r d. Negative: the same
          number of benches put back at random (d 0). The rule: plant 0.2 found in every hand (z >= 3), the random
          one under (|z| < 2).
Prediction (written before the run, from the probes of 26 Oct with ch = ee: pooled hands 87 % after a benched
          sign against 63 % after a plain one, first strongly positive, step4 nothing, 86 % after sh against
          21 / 11 / 63 % after plain s / r / d): every hand value >= 0.15 and z >= 3; first z >= 3; step4 z under 3
          (the +4 of t -> y is k -> y, +8, for ckh); plume z >= 3; plant 0.2 z >= 3, random |z| < 2.
Changes   The first registered run (7b99b823) read the continuation in EVA with ch as a piece (value 0.41 / 0.48 /
          0.53, 86 % against 42 % pooled); a side reader pointed out that the canon reads ch as ee, two row signs.
          Re-registered with the canon's reading after that look; the plants and nulls unchanged.
          30 Oct 2026 (battery, phase 3a): the null 20 -> 200 draws. With 20 the sd of the null was an estimate from
          20 values and K2 (the random benches |z| < 2 in every hand) failed under ZL on one hand at z -2.08; 200
          draws first, under the old single stream: K2 worst |z| 1.03 under ZL, 1.96 under his reading, the hands
          z 7.1 / 14.3 / 12.2 (ZL). Then every row, its null and its plant from their own stream (box.control
          streams="row"), so a hand's numbers do not hang on the hands drawn before it. K2 is "every hand of three
          under |z| < 2": a faultless null fails it about once in seven runs (0.95^3); its margin is printed.
Not here  Whether the bench marks the transition or records the position (T1b, the page conditional on what
          follows); the angles of the pieces around the bench (T2).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_neighbours.py > bench_neighbours_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import statistics
from dataclasses import dataclass

from box import result
from box import control
from box import sources

COST = "light"
ALPHABET_AWARE = False
SEED = 26102026
SIZE = 10000
HANDS = ("1", "2", "3")
DRAWS = 200
STRENGTHS = (0.2, 0.4)
ROW = set("oldrvxkmfptsye")
EDGE = set("yeo")
PLACE = {c: i + 1 for i, c in enumerate("o l d r v x k m f - t r - - y e -".split())}
PLACE.update({"p": 9, "s": 12})
HIGH = "ktpf"
PLUME = "srd"
GALLOWS = re.compile(r"c([ktpf])h|(?<!c)([ktpf])(?!h)")
GALLOWS_BENCH = re.compile(r"c([ktpf])h")
PLUMES = re.compile(r"sh|s(?!h)|r|d")
RULE = control.Rule(
    holds="z >= 3",
    checks=(
        control.Check("K1 plant", "plant 0.2", "z >= 3", "every"),
        control.Check("K2 random", "random", "|z| < 2", "every"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="plant 0.2", share=0.5),
    show=("value", "z", "first", "first z", "step4", "step4 z", "plume", "plume z", "benched", "after y", "after e"),
    prediction=__doc__.split("Prediction (written before the run, ")[1].split("\nChanges")[0],
    changes=__doc__.split("Changes   ")[1].split("\nNot here")[0],
)


def main() -> None:
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; per hand the four values and their z as numbers."""
    control_run, verdict, banner = measure_all(setting)
    numbers = []
    for h in HANDS:
        row = f"hand {h}"
        for key, z, label in (("value", "z", "jen znaky řady po lavici minus po holém"), ("first", "first z", "první znak na konci řady"), ("step4", "step4 z", "krok +4"), ("plume", "plume z", "jen znaky řady po `sh` minus po holém s r d")):
            numbers += [result.Number(f"{key} {h}", result.row_value(control_run, row, key), "", f"{label}, ruka {h}"), result.Number(f"{z} {h}", result.row_value(control_run, row, z), "", f"z ({label}), ruka {h}")]
    plant_z, random_z = result.row_value(control_run, "plant 0.2", "z"), result.row_value(control_run, "random", "z")
    random_worst = max(abs(float(row.values["z"])) for row in control_run.rows if row.name == "random")
    passed = result.control_passed(verdict)
    values = " / ".join(result.czech(result.row_value(control_run, f"hand {h}", "value")) for h in HANDS)
    zs = " / ".join(result.czech(result.row_value(control_run, f"hand {h}", "z")) for h in HANDS)
    plumes = " / ".join(result.czech(result.row_value(control_run, f"hand {h}", "plume z")) for h in HANDS)
    steps = " / ".join(result.czech(result.row_value(control_run, f"hand {h}", "step4 z")) for h in HANDS)
    return result.Result(
        name="bench_neighbours",
        title="Lavice a její sousedé",
        question="Stojí vysoký znak v lavici tam, kde slovo přechází z kusu na samotné znaky řady, a je `sh` totéž zařízení?",
        sentence=f"Podíl výskytů, po kterých jdou ve slově už jen znaky řady, je po vysokém znaku v lavici o {values} vyšší než po holém (ruce 1 / 2 / 3, z {zs}); totéž u `sh` proti holému s r d z {plumes}; krok +4 po řadě z {steps}.",
        numbers=tuple(numbers),
        null=f"příznak lavice rozdaný mezi výskyty téhož znaku v ruce ({DRAWS} losů)",
        check=result.Check(passed, f"zasazená lavice o síle 0,2 má vyjít se z ≥ 3 (medián z {result.czech(plant_z)}), náhodně vrácené lavice v každé ruce pod |z| < 2 (medián z {result.czech(random_z)}, nejhorší |z| {result.czech(random_worst)}; nula {DRAWS} losů)" + (", prošla." if passed else ", neprošla."), (result.Number("plant z", plant_z, "", "z zasazené lavice 0,2"), result.Number("random z", random_z, "", "z náhodných lavic"), result.Number("random worst z", random_worst, "", "nejhorší |z| náhodných lavic")), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I215",),
        reads="zapsané EVA slova (lavice čtená jako e + znak + e jen pro test řady; profil abecedy se neuplatní), prvních 10 000 slov ruky",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[control.Control, control.Verdict, str]:
    texts = {f"hand {h}": written_words(h, setting) for h in HANDS}
    run = control.Control("bench_neighbours", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(t for t, _ in texts.values()))
    print(run.header(banner))
    print(f"tokens per hand: {', '.join(f'{name} {len(words)}' for name, (_, words) in texts.items())}; null draws {DRAWS}; the written EVA words of box.sources (his reading where he read the page)")

    for name, (_, words) in texts.items():
        for d in STRENGTHS:
            run.candidate(f"plant {d}", name, rebench(words, d, run.stream("plant", d, name)))
        run.candidate("random", name, rebench(words, 0.0, run.stream("random", name)))
    for name, (_, words) in texts.items():
        run.manuscript(name, words)
    verdict = run.verdict()
    print(run.report(verdict))
    for row in run.rows:
        if row.kind == "manuscript":
            v = row.values
            print(f"  {row.name}: after a benched high sign the first sign is y in {v['after y']:.0%}, e in {v['after e']:.0%}; benched high signs {v['benched']}")
    return run, verdict, banner


def written_words(hand: str, setting: sources.Sources) -> tuple[sources.Text, list[str]]:
    """The written EVA words of a hand's paragraph text, the first SIZE tokens."""
    text = setting.pages(hands=hand, layers=("noise",))
    words = [w.written for w in text.words()][:SIZE]
    return text, words


@dataclass(frozen=True)
class Occurrence:
    sign: str
    benched: bool
    after: str

    @property
    def row_only(self) -> bool:
        """Only row signs follow, read as the canon reads: ch = ee, sh and a benched sign = e + sign + e."""
        rest = canon(self.after)
        return rest != "" and all(c in ROW for c in rest)

    @property
    def at_edge(self) -> bool:
        return self.after != "" and self.after[0] in EDGE

    def steps(self) -> list[int]:
        """Row-place differences mod 17 along the sign and the row signs after it (only when all are row signs)."""
        if not self.row_only:
            return []
        places = [PLACE[self.sign]] + [PLACE[c] for c in self.after if c in PLACE]
        return [(b - a) % 17 for a, b in zip(places, places[1:])]


def canon(text: str) -> str:
    """EVA to the signs of the canon for the row test: a benched sign e + sign + e, ch = ee, sh = e s e."""
    return GALLOWS_BENCH.sub(r"e\1e", text).replace("ch", "ee").replace("sh", "ese")


def occurrences(words: list[str]) -> tuple[list[Occurrence], list[Occurrence]]:
    """The high signs and the plume signs of the words with their bench flag and what follows in the word."""
    high, plume = [], []
    for word in words:
        for m in GALLOWS.finditer(word):
            high.append(Occurrence(m.group(1) or m.group(2), m.group(1) is not None, word[m.end():]))
        for m in PLUMES.finditer(word):
            sign = m.group(0)
            plume.append(Occurrence("s" if sign == "sh" else sign, sign == "sh", word[m.end():]))
    return high, plume


def share(items: list[Occurrence], flag: bool, key) -> float:
    chosen = [o for o in items if o.benched == flag]
    return statistics.fmean(key(o) for o in chosen) if chosen else float("nan")


def step4_share(items: list[Occurrence], flag: bool) -> float:
    steps = [s for o in items if o.benched == flag for s in o.steps()]
    return steps.count(4) / len(steps) if steps else float("nan")


def statistics_of(high: list[Occurrence], plume: list[Occurrence]) -> dict[str, float]:
    return {
        "value": share(high, True, lambda o: o.row_only) - share(high, False, lambda o: o.row_only),
        "first": share(high, True, lambda o: o.at_edge) - share(high, False, lambda o: o.at_edge),
        "step4": step4_share(high, True) - step4_share(high, False),
        "plume": share(plume, True, lambda o: o.row_only) - share(plume, False, lambda o: o.row_only),
    }


def dealt(items: list[Occurrence], rng: random.Random) -> list[Occurrence]:
    """The bench flags dealt anew among the occurrences of the same sign (counts kept)."""
    out = list(items)
    for sign in sorted({o.sign for o in items}):
        at = [k for k, o in enumerate(items) if o.sign == sign]
        flags = [items[k].benched for k in at]
        rng.shuffle(flags)
        for k, flag in zip(at, flags):
            out[k] = Occurrence(items[k].sign, flag, items[k].after)
    return out


def measure(words: list[str], rng: random.Random) -> dict[str, float]:
    high, plume = occurrences(words)
    real = statistics_of(high, plume)
    draws = [statistics_of(dealt(high, rng), dealt(plume, rng)) for _ in range(DRAWS)]
    out: dict[str, float] = {}
    for key, x in real.items():
        xs = [d[key] for d in draws]
        mean, sd = statistics.fmean(xs), statistics.stdev(xs)
        z = (x - mean) / sd if sd else float("nan")
        label = "" if key == "value" else f"{key} "
        out.update({key: x, f"{label}z": z})
        if key == "value":
            out.update({"null mean": mean, "null sd": sd, "excess": x - mean})
    benched = [o for o in high if o.benched]
    out["benched"] = len(benched)
    out["after y"] = statistics.fmean(o.after.startswith("y") for o in benched) if benched else float("nan")
    out["after e"] = statistics.fmean(o.after.startswith("e") for o in benched) if benched else float("nan")
    return out


def rebench(words: list[str], d: float, rng: random.Random) -> list[str]:
    """
    The words with every bench taken off and the same number put back: on the high signs with probability p1
    where only row signs follow and p0 elsewhere, p1 - p0 = d, the count kept; the plume (sh -> s) likewise.
    """
    stripped = [GALLOWS.sub(lambda m: m.group(1) or m.group(2), w).replace("sh", "s") for w in words]
    high, plume = occurrences(words)
    wanted = {True: sum(o.benched for o in high), False: sum(o.benched for o in plume)}
    flags = {}
    for is_high, items in ((True, high), (False, plume)):
        n_row = sum(1 for o in items if o.row_only)
        n_other = len(items) - n_row
        n = wanted[is_high]
        p0 = max(0.0, (n - d * n_row) / (n_row + n_other))
        p1 = min(1.0, p0 + d)
        chosen = set()
        candidates = list(range(len(items)))
        rng.shuffle(candidates)
        for k in candidates:
            if len(chosen) >= n:
                break
            if rng.random() < (p1 if items[k].row_only else p0):
                chosen.add(k)
        flags[is_high] = chosen
    out = []
    counters = {True: 0, False: 0}
    for word in stripped:
        rebuilt = []
        k = 0
        while k < len(word):
            c = word[k]
            if c in HIGH:
                rebuilt.append(f"c{c}h" if counters[True] in flags[True] else c)
                counters[True] += 1
            elif c in PLUME:
                rebuilt.append("sh" if counters[False] in flags[False] else c)
                counters[False] += 1
            else:
                rebuilt.append(c)
            k += 1
        out.append("".join(rebuilt))
    return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
