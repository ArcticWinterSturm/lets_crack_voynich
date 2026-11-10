"""
Which explanation do the gallows benches (ckh, cth, cph, cfh) follow: the opener or the ligature?

Question  RemoteFox (1 Nov 2026): "musíme nějak vysvětlit že na kole nejsou znaky v lavici kromě sh a ch"; "na kole
          divné c/e ... vypadá to fakt jako začátek lavice"; on the two explanations "jsou to dobré vysvětlení a
          chtělo by to testovat obě". The wheel has no bench gallows. (1) opener: the c of the bench is the sign of
          row place 16 (ring 4 place 8 when ring 2 is an input only), X is taken from anywhere and the scribe goes
          on from there, the closing half of the bench is no piece of the wheel. (2) ligature: X stands on the wheel
          right next to ch or e e inside one item (okees okeey okeeod lkeeol: k e e; oteeody: t e e; tchor: t ch;
          pchchy: p ch; soefchees ofchey: f ch; X always first) and the bench is that run written over each other,
          taken as a piece that may run on into the word. (0) canon: e + X + e from wherever.
Measure   per bench token of the text, in the wheel alphabet of box.wheel.envelope in wheel_before_9nov (the mode
          that holds the opener and the ligature; sh, ch one letter each; the
          context is the unit before and after the bench in the word, its letter next to the bench):
          J2  (ligature) the bench read X e e or X ch (or e e X, ch X) together with the letter before it or the
              letter after it is one run of an item of the wheel (the ligature runs on into the word);
          J1x (opener) X and the letter after the bench are one run of an item (the piece after the opener starts
              at X and runs on), and the letter after does not continue a ligature (J2 on the right): what (1)
              explains and (2) does not.
          value = the share of the bench tokens with J; measured on runs of 2 to 4 letters that hold a gallows.
          E2, E1x = the share minus its exact expectation when the gallows are dealt among the tokens (each token
          takes each gallows with its share among them): the part of J that stands on which gallows the bench has.
Null      the same code against two nulls, many draws each:
          X null      the gallows of the bench tokens dealt again among the tokens (the contexts kept), value J:
                      the link of a gallows to its own context goes, the language of the text stays.
          wheel null  every ring's units dealt again over the slots of its items (the item lengths kept, the units
                      of every ligature X e e / X ch fixed in their place), value E: the inventory of units and of
                      ligatures stays, what stands next to what inside an item goes. The null of the brief, the
                      order of items within a ring shuffled, cannot move J at all (J reads letters inside items
                      only); the run counts it on 50 draws and prints it.
          Seen = p <= P_SEEN against both nulls, p = (1 + draws at or above the value) / (1 + draws), written as
          z rank = the normal quantile of 1 - p (the dealt wheels have a short tail: z undersells a value above
          all of them; the table prints z beside).
Control   planted texts on the real wheel, one bench word per bench token of the text (its length in units, the
          place of the bench, its gallows), the rest of the word pieces of items (whole with WHOLE, else a cut),
          ~SLIPS local slips per unit (a wrong unit or a dropped one); scribes: "ligature" (the bench from a
          ligature item, whole or a cut around it), "opener" (the bench, then the rest of an item from an X of
          the wheel), "canon" (the bench alone, the neighbours other pieces), and two that no letter can see,
          "ligature bare" (exactly the ligature cut) and "opener lone X" (X alone). Checks: the scribe of each
          explanation seen in >= 90 % of its texts against both nulls, the other two scribes not seen in >= 90 %.
Merged    nothing beyond the wheel alphabet: k t p f apart, r s apart, the a family spelled into its letters. One
          word per bench token in the plants (the book's words with two benches give two plant words).
Text      run 1: the four pages of the envelope catalogue (f49v, f58r, f85r1 his reading; f66r the lines of text
          from paper); run 2: the book, the text of paragraphs as box.sources reads it (his reading where he read
          the page, ZL elsewhere; the setting of the battery), because the four pages hold few bench tokens.
          Both with ring 2 an output ring (rings 1-4) and an input only (rings 1, 3, 4: plants and pieces without
          the row, the opener ring 4 place 8).

Run from data/:
mkdir -p results/2026-11-01_bench_ligature_opener && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_ligature_opener.py > results/2026-11-01_bench_ligature_opener/bench_ligature_opener_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

from box import result
from box import control
from box import sources
from box.sources import f66r
from box.sources import wheel
from box.wheel import envelope
from canon_alphabet import GALLOWS

COST = "heavy"
ALPHABET_AWARE = False
SEED = 1101
OUT = Path("results/2026-11-01_bench_ligature_opener")
DRAWS = 1000
PLANT_DRAWS = 200
PLANT_TEXTS = {"four pages": 20, "book": 6}
WHOLE = 0.5
SLIPS = 0.04
LONGEST = 4
BENCH = "bench"
P_SEEN = 0.01
HOLDS = f"z rank >= {statistics.NormalDist().inv_cdf(1 - P_SEEN):.4f}"
NOT_SEEN = f"z rank < {statistics.NormalDist().inv_cdf(1 - P_SEEN):.4f}"
FOUR_PAGES = "four pages"
BOOK = "book"
SETTINGS = {"ring 2 output": envelope.RINGS, "ring 2 input": (1, 3, 4)}
MECHANISMS = ("ligature", "opener", "canon", "ligature bare", "opener lone X")
HYPOTHESES = {"ligature": "J2", "opener": "J1x"}
EXCESS = {"J2": "E2", "J1x": "E1x"}
RIVALS = {"ligature": ("opener", "canon"), "opener": ("ligature", "canon")}
NULLS = ("wheel null", "X null")
PREDICTION = """(2) ligature: the planted ligature texts are seen (p <= 0.01) against both nulls in >= 90 % of
    them, the planted opener and canon in <= 10 %. On the manuscript the ligature holds when J2 is seen against
    both nulls: the benches run on into the letters that stand around X e e / X ch in okees okeey okeeod lkeeol
    oteeody tchor pchchy soefchees ofchey more than dealt gallows and dealt wheels allow.
(1) opener: the planted opener texts seen against both nulls, the ligature and canon plants not. The probe found
    the planted opener not seen against the wheel null even at ten times the four pages (p 0.02 to 0.12): a
    gallows on any dealt wheel runs on into the common letters too. So the opener's control is expected to fail:
    then (1) is undecided by this test (the shuffled wheel cannot tell it from chance), not false. Against the X
    null alone the planted opener is seen from the size of the book.
(0) canon: neither J2 nor J1x seen.
Neither explanation can be seen where its scribe takes no more than the bench (ligature bare, opener lone X).
Four pages: 53 benches; the planted ligature is seen at that size in the probe; the book is the second run.
Ring 2 has single glyphs only, so the runs of 2 to 4 letters J reads never stand on it: the manuscript's values
and its X null must not change between ring 2 output and input; plants and the wheel null may move a little.
Expectation of the agent (not part of the rule): J2 seen against the X null on the book (cth before o, ckh before
y as in tchor, oteeody, okeey), the wheel null open."""
CHANGES = """1 Nov 2026, two power probes on plants only (no manuscript row measured): (a) the wheel null on J itself had a
ceiling (planted ligature z 2.4 to 3.6, the level of J swings with every dealt wheel), so the wheel null takes the
excess E over a deal of the gallows; (b) on E the planted ligature still gave z 2 to 3.3 but lay above all 400
dealt wheels (p 0.002), so the verdict takes the rank (p <= 0.01, z rank) for both nulls instead of z >= 3."""


def main() -> None:
    args = parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    found = measure_all(sources.using(), args.draws, args.plant_draws, args.probe)
    if not args.probe:
        (out / "bench_ligature_opener_summary.json").write_text(
            json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )


def run(setting: sources.Sources) -> result.Result:
    """The battery: both texts, both settings of ring 2; the numbers of the four pages and the book."""
    found = measure_all(setting, DRAWS, PLANT_DRAWS, False)
    numbers = []
    for text in (FOUR_PAGES, BOOK):
        for hypothesis, statistic in HYPOTHESES.items():
            for null in NULLS:
                row = found["runs"][text]["ring 2 output"][hypothesis]["manuscript"][null]
                against = "kolu s rozdanými jednotkami" if null == "wheel null" else "rozdaným šibenicím"
                numbers.append(
                    result.Number(
                        f"z rank {hypothesis} {null} {text}",
                        row["z rank"],
                        "",
                        f"z z pořadí {statistic} ({hypothesis}) proti {against}, {text}",
                    )
                )
                numbers.append(
                    result.Number(
                        f"value {hypothesis} {null} {text}",
                        row[statistic],
                        "",
                        f"podíl lavic s {statistic} ({hypothesis}), {text}",
                    )
                )
    words = {
        (text, hypothesis): found["runs"][text]["ring 2 output"][hypothesis]
        for text in (FOUR_PAGES, BOOK)
        for hypothesis in HYPOTHESES
    }
    said = "; ".join(
        f"{hypothesis} {text}: {found['verdict']}{'' if found['control passed'] else ' (kontrola neprošla)'}"
        for (text, hypothesis), found in words.items()
    )
    ligature = words[FOUR_PAGES, "ligature"]
    return result.Result(
        name="bench_ligature_opener",
        title="Lavice s vysokým znakem: ligatura, nebo otvírák",
        question="Řídí se lavice s vysokým znakem ligaturou (X vedle ch / ee v položce kola), nebo otvírákem (c místa 16 řady + X)?",
        sentence=f"Verdikty po textech (prstenec 2 výstupem; verdikt řádku je ligatura na čtyřech stránkách): {said}.",
        numbers=tuple(numbers),
        null="jednotky prstence rozdané znovu po místech položek (ligatury pevně) a šibenice lavic rozdané mezi lavice",
        check=result.Check(
            ligature["control passed"],
            "zasazení písaři (ligatura, otvírák, kanon) na skutečném kole; ligatura vidí jen svého písaře",
        ),
        verdict=result.from_control(ligature["verdict"]) if ligature["control passed"] else "kontrola neprošla",
        reads="abeceda kola (sh, ch jako znaky kola), lavice s vysokým znakem jako žeton; čtyři stránky katalogu obálky a kniha",
        banner=found["banner"],
    )


def measure_all(setting: sources.Sources, draws: int, plant_draws: int, probe: bool) -> dict:
    texts = {FOUR_PAGES: four_pages(), BOOK: [manuscript_word(word.written) for word in setting.pages().words()]}
    banner = sources.banner(*catalogue_texts(), setting.pages())
    print(banner)
    tokens = {name: tokens_of(words) for name, words in texts.items()}
    describe_texts(texts, tokens)
    found: dict = {"banner": banner, "runs": {}}
    for text, words in texts.items():
        found["runs"][text] = {}
        for name, rings in SETTINGS.items():
            print(f"\n{'#' * 110}\nTEXT {text}, {name} (output rings {', '.join(map(str, rings))})", flush=True)
            found["runs"][text][name] = measure_setting(
                text, name, rings, words, tokens[text], draws, plant_draws, probe
            )
    if not probe:
        print_tokens(texts[FOUR_PAGES])
        print_examples()
    return found


def measure_setting(
    text: str,
    name: str,
    rings: tuple[int, ...],
    words: list[Word],
    tokens: list[Token],
    draws: int,
    plant_draws: int,
    probe: bool,
) -> dict:
    """Both explanations on one text and one setting of ring 2: plants, nulls, the manuscript (unless a probe)."""
    items = wheel_items(rings)
    real = pieces_of(items)
    null_wheels = [
        pieces_of(dealt_again(items, control.streams.rng(SEED, "wheel null", name, k))) for k in range(draws)
    ]
    order_moves = sum(
        pieces_of(items_reordered(items, control.streams.rng(SEED, "order", name, k))) != real for k in range(50)
    )
    print(
        f"wheel: {sum(map(len, items.values()))} items, {len(real)} runs of 2-{LONGEST} letters with a gallows; item order shuffled in 50 draws changes them in {order_moves}"
    )
    shapes = [shape for word in words for shape in shapes_of(word)]
    plants = {
        mechanism: [
            tokens_of(
                plant_text(mechanism, shapes, items, control.streams.rng(SEED, "plant", text, name, mechanism, k))
            )
            for k in range(PLANT_TEXTS[text])
        ]
        for mechanism in MECHANISMS
    }
    out = {}
    for hypothesis, statistic in HYPOTHESES.items():
        run = control.Control(
            f"bench_{hypothesis}",
            rule_of(hypothesis, statistic),
            measure,
            SEED,
            None,
            __file__,
            streams="row",
        )
        print(run.header(f"{text}, {name}: {len(tokens)} bench tokens"))
        for mechanism, planted in plants.items():
            for k, planted_tokens in enumerate(planted):
                add_rows(
                    run,
                    "candidate",
                    f"plant {mechanism}",
                    f"{mechanism} {k}",
                    planted_tokens,
                    real,
                    null_wheels[:plant_draws],
                    statistic,
                    plant_draws,
                )
        if not probe:
            add_rows(run, "manuscript", text, text, tokens, real, null_wheels, statistic, draws)
        verdict = run.verdict()
        print(run.report(verdict))
        out[hypothesis] = summary_of(run, verdict, statistic, text, probe)
    return out


def rule_of(hypothesis: str, statistic: str) -> control.Rule:
    own = tuple(f"plant {hypothesis} | {null}" for null in NULLS)
    checks = [control.Check(f"plant {hypothesis}", own, HOLDS, "at least 0.9")]
    for rival in RIVALS[hypothesis]:
        rows = tuple(f"plant {rival} | {null}" for null in NULLS)
        checks.append(control.Check(f"plant {rival}", rows, NOT_SEEN, "at least 0.9"))
    return control.Rule(
        holds=HOLDS,
        checks=tuple(checks),
        power=control.Power(effect="excess", sd="null sd", reference=f"plant {hypothesis} | X null", share=0.5),
        show=(statistic, EXCESS[statistic], "null mean", "null sd", "excess", "z", "p", "tokens"),
        prediction=PREDICTION,
        changes=CHANGES,
    )


def add_rows(
    run,
    kind: str,
    name: str,
    label: str,
    tokens: list[Token],
    real: frozenset,
    null_wheels: list[frozenset],
    statistic: str,
    draws: int,
) -> None:
    """A row against each null: the wheel null (dealt wheels, the excess E) and the X null (dealt gallows, J)."""
    for null in NULLS:
        row_name = f"{name} | {null}"
        if kind == "manuscript":
            row = run.manuscript(row_name, (tokens, real))
        else:
            row = run.candidate(row_name, label, (tokens, real))
        if null == "wheel null":
            null_of(row, ((tokens, pieces) for pieces in null_wheels[:draws]), EXCESS[statistic])
        else:
            rng = run.stream("X null", row_name, label)
            null_of(row, ((gallows_dealt(tokens, rng), real) for _ in range(draws)), statistic)


def null_of(row, data, value: str) -> None:
    """
    The null of a row as box.control's Control.null gives it (null mean, null sd, excess, z) and the rank: p = (1 +
    draws at or above the value) / (1 + draws), z rank = the normal quantile of 1 - p (the dealt wheels have a short
    tail, so z undersells a value above all of them; a value under all of them gets the quantile of half a draw).
    """
    xs = [measure(found, None)[value] for found in data]
    x = row.values[value]
    mean = statistics.fmean(xs)
    sd = statistics.stdev(xs)
    p = (1 + sum(other >= x for other in xs)) / (1 + len(xs))
    row.values.update(
        {
            "null mean": mean,
            "null sd": sd,
            "excess": x - mean,
            "z": (x - mean) / sd if sd else math.nan,
            "p": p,
            "z rank": z_rank(p, len(xs)),
            "null draws": len(xs),
        }
    )


def z_rank(p: float, draws: int) -> float:
    """The normal quantile of 1 - p; a value under every draw (p = 1) gets the quantile of half a draw."""
    return statistics.NormalDist().inv_cdf(max(1 - p, 0.5 / (1 + draws)))


def summary_of(run, verdict, statistic: str, text: str, probe: bool) -> dict:
    rows = {}
    for row in run.rows:
        rows.setdefault(row.kind, {}).setdefault(row.name, []).append({key: value for key, value in row.values.items()})
    manuscript = {name.split(" | ")[1]: values[0] for name, values in rows.get("manuscript", {}).items()}
    plants = {}
    for name, values in rows.get("candidate", {}).items():
        zs = sorted(value["z"] for value in values)
        plants[name] = {
            "texts": len(zs),
            "seen": sum(value["p"] <= P_SEEN for value in values),
            "median z": zs[len(zs) // 2],
            "median p": sorted(value["p"] for value in values)[len(values) // 2],
            "median value": sorted(value[statistic] for value in values)[len(values) // 2],
            "median null mean": sorted(value["null mean"] for value in values)[len(values) // 2],
        }
    units = {
        unit.unit: {"word": unit.word, "power": unit.power, "seen": unit.seen, "seen share": unit.seen_share}
        for unit in verdict.units
    }
    return {
        "statistic": statistic,
        "verdict": verdict.word if not probe else "probe",
        "control passed": not verdict.failed,
        "checks": [{"name": name, "passed": ok, "said": said} for name, ok, said in verdict.checks],
        "plants": plants,
        "manuscript": manuscript,
        "units": units,
    }


def measure(data: tuple[list[Token], frozenset], rng: random.Random) -> dict[str, float]:
    """
    The shares of bench tokens with J2 (the ligature runs on into a letter beside the bench), its left and right
    sides, J1 (X runs on into the letter after the bench) and J1x (J1 where the ligature does not run on to the
    right); E2 and E1x their excess over the same tokens with the gallows dealt among them, computed exactly (in a
    random deal every token takes each gallows with its share among the tokens). rng is not used: it is a count.
    """
    tokens, pieces = data
    size = len(tokens)
    shares = {gallows: count / size for gallows, count in Counter(token.gallows for token in tokens).items()}
    contexts = Counter((token.left, token.right) for token in tokens)
    counts = Counter()
    expected = Counter()
    for token, number in Counter(tokens).items():
        for key, value in joins(token.gallows, token.left, token.right, pieces).items():
            counts[key] += number * value
    for (left, right), number in contexts.items():
        for gallows, share in shares.items():
            for key, value in joins(gallows, left, right, pieces).items():
                expected[key] += number * share * value
    values = {key: counts[key] / size for key in ("J2", "J2 left", "J2 right", "J1", "J1x")}
    return values | {
        "E2": values["J2"] - expected["J2"] / size,
        "E1x": values["J1x"] - expected["J1x"] / size,
        "tokens": size,
    }


def joins(gallows: str, left: str | None, right: str | None, pieces: frozenset) -> dict[str, bool]:
    """What J sees for one bench: its gallows and the letters before and after it."""
    forms = ligature_forms(gallows)
    on_left = left is not None and any((left, *form) in pieces for form in forms)
    on_right = right is not None and any((*form, right) in pieces for form in forms)
    runs_on = right is not None and (gallows, right) in pieces
    return {
        "J2": on_left or on_right,
        "J2 left": on_left,
        "J2 right": on_right,
        "J1": runs_on,
        "J1x": runs_on and not on_right,
    }


def ligature_forms(gallows: str) -> tuple[tuple[str, ...], ...]:
    return ((gallows, "e", "e"), (gallows, "ch"), ("e", "e", gallows), ("ch", gallows))


def four_pages() -> list[Word]:
    return [manuscript_word(word.written) for page in catalogue_texts() for word in page.words()]


def catalogue_texts() -> list:
    """The four pages of the envelope catalogue as box.sources reads them (f66r: the lines of text from paper)."""
    pages = [sources.page(page) for page in envelope.PAGES if page != envelope.PAPER_PAGE]
    return [*pages, PaperText(f66r.lines("paper"))]


def manuscript_word(written: str) -> Word:
    """
    A word as written in units of the wheel alphabet (envelope.unit_options, wheel mode): a bench gallows is the
    unit (BENCH, X); any other unit its first reading spelled into letters (sh, ch one letter each).
    """
    out = []
    for options in envelope.unit_options(written, envelope.SPLIT_MODE):
        if any(option.reading == envelope.LIGATURE_FIRST for option in options):
            out.append((BENCH, options[-1].signs[1]))
            continue
        letters, _ = envelope.spell(options[0].signs)
        out.append(tuple(letters))
    return tuple(out)


def tokens_of(words: list[Word]) -> list[Token]:
    """Every bench of the words with its gallows and the letters next to it in the word (None at an edge or a bench)."""
    out = []
    for word in words:
        for at, unit in enumerate(word):
            if unit[0] != BENCH:
                continue
            before = word[at - 1] if at > 0 else None
            after = word[at + 1] if at + 1 < len(word) else None
            left = before[-1] if before and before[0] != BENCH else None
            right = after[0] if after and after[0] != BENCH else None
            out.append(Token(unit[1], left, right))
    return out


def shapes_of(word: Word) -> list[tuple[int, int, str]]:
    """Per bench of a word: (the word's length in units, the place of the bench, its gallows)."""
    return [(len(word), at, unit[1]) for at, unit in enumerate(word) if unit[0] == BENCH]


def wheel_items(rings: tuple[int, ...]) -> dict[int, list[Word]]:
    """
    The items of the output rings as units of the wheel alphabet (one reading each in the wheel mode).

    Raises:
        ValueError: A unit of the wheel with more than one reading in the wheel mode.
    """
    out = {}
    for ring in rings:
        items = []
        for item in wheel.glyphs(ring):
            units = []
            for unit in item.units:
                readings = envelope.unit_readings(unit, envelope.SPLIT_MODE)
                if len(readings) != 1:
                    raise ValueError(
                        f"ring {ring} place {item.place}: the unit {unit.eva!r} has {len(readings)} readings"
                    )
                letters, _ = envelope.spell(readings[0])
                units.append(tuple(letters))
            items.append(tuple(units))
        out[ring] = items
    return out


def pieces_of(items: dict[int, list[Word]]) -> frozenset[tuple[str, ...]]:
    """Every run of 2 to LONGEST letters inside an item that holds a gallows (all J ever looks up)."""
    out = set()
    for found in items.values():
        for item in found:
            letters = [letter for unit in item for letter in unit]
            for start in range(len(letters)):
                for end in range(start + 2, min(start + LONGEST, len(letters)) + 1):
                    run = tuple(letters[start:end])
                    if any(letter in GALLOWS for letter in run):
                        out.add(run)
    return frozenset(out)


def ligature_slots(item: Word) -> set[int]:
    """The units of an item that make a ligature: X e e, X ch (or e e X, ch X)."""
    out = set()
    for at, unit in enumerate(item):
        if len(unit) != 1 or unit[0] not in GALLOWS:
            continue
        if item[at + 1 : at + 3] == (("e",), ("e",)):
            out |= {at, at + 1, at + 2}
        if item[at + 1 : at + 2] == (("ch",),):
            out |= {at, at + 1}
        if at >= 2 and item[at - 2 : at] == (("e",), ("e",)):
            out |= {at - 2, at - 1, at}
        if at >= 1 and item[at - 1] == ("ch",):
            out |= {at - 1, at}
    return out


def dealt_again(items: dict[int, list[Word]], rng: random.Random) -> dict[int, list[Word]]:
    """The wheel null: within each ring the units outside ligatures dealt again over their slots."""
    out = {}
    for ring, found in items.items():
        fixed = [ligature_slots(item) for item in found]
        free = [unit for item, kept in zip(found, fixed, strict=True) for at, unit in enumerate(item) if at not in kept]
        rng.shuffle(free)
        dealt = iter(free)
        out[ring] = [
            tuple(unit if at in kept else next(dealt) for at, unit in enumerate(item))
            for item, kept in zip(found, fixed, strict=True)
        ]
    return out


def items_reordered(items: dict[int, list[Word]], rng: random.Random) -> dict[int, list[Word]]:
    """The null of the brief: the order of items within each ring shuffled."""
    return {ring: rng.sample(found, len(found)) for ring, found in items.items()}


def gallows_dealt(tokens: list[Token], rng: random.Random) -> list[Token]:
    """The X null: the gallows of the bench tokens dealt again among them, the contexts kept."""
    gallows = [token.gallows for token in tokens]
    rng.shuffle(gallows)
    return [Token(x, token.left, token.right) for x, token in zip(gallows, tokens, strict=True)]


def plant_text(
    mechanism: str, shapes: list[tuple[int, int, str]], items: dict[int, list[Word]], rng: random.Random
) -> list[Word]:
    """
    One planted text: a word per shape (length, place of the bench, gallows) written by the scribe of
    `mechanism` (see the module) on the real wheel, with local slips.
    """
    every = [item for found in items.values() for item in found]
    units = [unit for item in every for unit in item]
    ligatures = {gallows: [] for gallows in GALLOWS}
    places = {gallows: [] for gallows in GALLOWS}
    for item in every:
        for at, unit in enumerate(item):
            if unit in tuple((gallows,) for gallows in GALLOWS):
                places[unit[0]].append((item, at))
                end = (
                    at + 3
                    if item[at + 1 : at + 3] == (("e",), ("e",))
                    else at + 2 if item[at + 1 : at + 2] == (("ch",),) else None
                )
                if end is not None:
                    ligatures[unit[0]].append((item, at, end))
    out = []
    for length, at, gallows in shapes:
        before, after = around_bench(mechanism, gallows, ligatures, places, rng)
        before = fit_before(before, at, every, rng)
        after = fit_after(after, length - at - 1, every, rng)
        out.append(slipped((*before, (BENCH, gallows), *after), units, rng))
    return out


def around_bench(
    mechanism: str, gallows: str, ligatures: dict, places: dict, rng: random.Random
) -> tuple[list[Word], list[Word]]:
    """What the scribe of `mechanism` writes right before and after the bench (the rest is filled by fit_*)."""
    if mechanism == "ligature":
        item, start, end = rng.choice(ligatures[gallows])
        low, high = (0, len(item)) if rng.random() < WHOLE else (rng.randint(0, start), rng.randint(end, len(item)))
        return list(item[low:start]), list(item[end:high])
    if mechanism == "opener":
        item, start = rng.choice(places[gallows])
        high = len(item) if rng.random() < WHOLE else rng.randint(start + 1, len(item))
        return [], list(item[start + 1 : high])
    if mechanism in ("canon", "ligature bare", "opener lone X"):
        return [], []
    raise ValueError(f"unknown mechanism {mechanism!r}")


def fit_before(units: list[Word], size: int, every: list[Word], rng: random.Random) -> list[Word]:
    if len(units) >= size:
        return units[len(units) - size :]
    return pieces(size - len(units), every, rng) + units


def fit_after(units: list[Word], size: int, every: list[Word], rng: random.Random) -> list[Word]:
    if len(units) >= size:
        return units[:size]
    return units + pieces(size - len(units), every, rng)


def pieces(size: int, every: list[Word], rng: random.Random) -> list[Word]:
    """size units made of pieces of items: an item whole with WHOLE, else a cut of it."""
    out: list[Word] = []
    while len(out) < size:
        item = rng.choice(every)
        if rng.random() < WHOLE:
            out += item
            continue
        start = rng.randrange(len(item))
        out += item[start : rng.randint(start + 1, len(item))]
    return out[:size]


def slipped(word: Word, units: list[Word], rng: random.Random) -> Word:
    """Local slips of a scribe: each unit with SLIPS a wrong unit (half) or left out (half)."""
    out = []
    for unit in word:
        if rng.random() >= SLIPS:
            out.append(unit)
            continue
        if rng.random() < 0.5:
            out.append(rng.choice(units))
    return tuple(out)


def describe_texts(texts: dict[str, list[Word]], tokens: dict[str, list[Token]]) -> None:
    for name, words in texts.items():
        found = tokens[name]
        gallows = Counter(token.gallows for token in found)
        print(
            f"{name}: {len(words)} words, {len(found)} bench tokens (ckh {gallows['k']}, cth {gallows['t']}, cph {gallows['p']}, cfh {gallows['f']}); with a letter before {sum(t.left is not None for t in found)}, after {sum(t.right is not None for t in found)}"
        )


def print_tokens(words: list[Word]) -> None:
    """Every bench token of the four pages with its context and what J says on the real wheel."""
    pieces = pieces_of(wheel_items(envelope.RINGS))
    print("\nBENCH TOKENS OF THE FOUR PAGES (letters of the wheel alphabet; J on the real wheel, rings 1-4)")
    for token in tokens_of(words):
        values = measure(([token], pieces), control.streams.rng(SEED, "count, no draw"))
        print(
            f"  c{token.gallows}h  before {token.left or '-':3} after {token.right or '-':3}  J2 {int(values['J2'])} (left {int(values['J2 left'])}, right {int(values['J2 right'])})  J1 {int(values['J1'])}  J1x {int(values['J1x'])}"
        )


def print_examples() -> None:
    """Every bench word of the four pages: its cheapest decomposition read as the opener and as the ligature."""
    print("\nBENCH WORDS OF THE FOUR PAGES, CHEAPEST AS THE OPENER AND AS THE LIGATURE (wheel mode, rings 1-4)")
    for page in envelope.PAGES:
        for word in envelope.catalog(page, envelope.SPLIT_MODE).words():
            if not any(variant.readings for variant in word.variants):
                continue
            print(f"  {word.locus} {word.written}")
            for reading in (envelope.OPENER_READING, envelope.LIGATURE_FIRST):
                found = [
                    (variant, decomposition)
                    for variant, decomposition in word.decompositions()
                    if variant.readings and all(envelope.reading_class(x) == reading for x in variant.readings)
                ]
                if not found:
                    print(f"    {reading:17} none")
                    continue
                variant, decomposition = found[0]
                places = " + ".join(
                    piece.text
                    + (
                        ""
                        if len(piece.locations) > 3
                        else "(" + "; ".join(location.shown() for location in piece.locations) + ")"
                    )
                    for piece in decomposition.pieces
                )
                print(f"    {reading:17} {decomposition.size}p {decomposition.cuts}c  [{variant.text}] {places}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS, help="null draws of a manuscript row")
    parser.add_argument("--plant-draws", type=int, default=PLANT_DRAWS, help="null draws of a planted row")
    parser.add_argument(
        "--probe", action="store_true", help="plants and nulls only, no manuscript row (the power probe)"
    )
    parser.add_argument("--out", default=str(OUT), help="the folder of the summary")
    return parser.parse_args()


Word = tuple[tuple[str, ...], ...]


@dataclass(frozen=True, slots=True)
class Token:
    """A bench of a word: its gallows, the letter right before and right after it in the word (None: none)."""

    gallows: str
    left: str | None
    right: str | None


@dataclass(frozen=True, slots=True)
class PaperText:
    """The lines of text of f66r from paper as one text with words() and a source, like the pages of box.sources."""

    lines: list

    def words(self) -> list:
        return [word for line in self.lines for word in line]

    @property
    def source(self):
        return self.lines[0][0].source


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
