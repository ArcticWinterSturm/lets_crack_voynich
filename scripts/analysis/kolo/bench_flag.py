"""
Is the gallows bench (ckh, cth, cph, cfh) a flag on a high sign, after which the wheel takes its pieces elsewhere?

Question  RemoteFox (chat, 1 Nov 2026, after I250): "hm. možná je to prostě .. posun o kruh. jakože tím chce říct že
          ten znak vzal z jiného kruhu než normálně. třeba normálně bere z 4 kruhu, a když ho vezme z 2, tak dá znak do
          lavice. nebo možná použije znak z cleartextu, a aby zdůraznil že nebyl šifrovaný, tak ho dá do lavice. nebo
          přenastaví kolo na jiný znak, a dá ho do lavice, aby bylo jasné že se to stalo. nebo jde na další kvadrant na
          kole 2, tak ho dá do lavice." Then: "jakože .. minimálně to poslední by mělo být vidět na tom že se najednou
          změní .. odkud kolo pickuje slova, takže by mělo jít vidět že ty řádky najednou vypadají jinak ne?" and "jo,
          ale pokud považujeme prstenec 2 za vstup, tak víme že výstup bude někde na 1/3/4, vyjímečně 2. mělo by jít
          vidět že najednou dostáváme dkalas a jindy otal". The common core: the bench is no piece of the wheel but a
          FLAG on a high sign X. (1) X from ring 2 instead of the usual ring, the state runs on; (2) X a sign of the
          cleartext, the state runs on; (3) the wheel reset to another sign at the bench (a break, any shift); (4) the
          next quarter of ring 2 at the bench (a shift of 17 places of the row). (1) and (2) differ only in where X
          comes from, which no letter of the text shows: they are not told apart here.
Measure   the quarter profile of a stretch of text: every word fragment is decomposed into pieces that stand on the
          output rings (box.wheel.envelope.index in wheel_before_9nov, the wheel mode of its runs: sh and ch signs of
          the wheel, a bench gallows with its readings; the bench reading of 9 Nov has none), every decomposition
          weighted by its cost to a human (a piece PIECE_COST, a piece that stands only as a cut CUT_COST, a boundary
          inside an a-family sign or a piece only as an a-family cut A_CUT_COST, all as factors e^-cost: the
          catalogue's order fewest pieces, fewest cuts, fewest a-family cuts made soft), summed over all of them by
          forward-backward over the lattice; every letter gets the expected quarter of the place its piece stands
          at, each location of the piece on rings 1, 3, 4 with the same weight (ring 2 is the row, the same in every
          quarter: its locations carry no quarter and only lower the letter's mass). At a flagged point the WINDOW
          letters right before it and right after it (MARGIN letters next to it left out) are summed and normalised;
          a side with fewer letters (the stretch ends at the end of the paragraph or line and at the next flagged
          point) or less than MIN_MASS skips the point, so every point compares the same number of letters.
          D = the total variation between the two profiles, mean over the points (the text "suddenly looks
              different": variants 3 and 4);
          H = L2 - (L1 + L3) / 2, L_s = sum_q before[q] after[q + s]: a half turn as likely as a quarter move, mean
              over the points (a reset to anywhere, variant 3, not the next quarter, variant 4); Fq = -H is printed.
          The flagged unit is left out of both sides and splits its word; an unflagged bench is its X as a letter.
          Side measures, the same measure call: regularity = minus the sd of the gaps between flagged points on a
          page (in units, each gap over the mean gap of its page; pages with 3 flags or more): regular benches only
          under a wheel that moves on steadily (an assumption of this measure); break = minus the mean PMI of (the
          unit before, the unit after) a flagged point inside a word, from the table of all such skip pairs of the
          text: low where the bench breaks the run of a piece.
Null      the same code on dealt points. Gallows null (the verdict): the flags dealt again among the gallows positions
          (benches and bare gallows) of the same page, the same place in the word (initial, medial, final, alone) and
          the same gallows X (p and f stand on the wheel only in some quarters, so X itself moves the profile).
          Random null (a row beside, no verdict): among the other units of the same page and place in the word; it
          cannot hold X. Rank p = (1 + draws at or above) / (1 + draws), seen = p <= P_SEEN.
Control   planted texts on the real wheel in the shape of the manuscript (every word's length in units, its benches
          and bare gallows with their X exactly where the manuscript has them and nowhere else), ~SLIPS local slips
          per unit (a wrong unit or a dropped one, never a bench or a gallows). The scribe's state is a place o of
          the row (ring 2); a Latin letter picks a row place k (a random key per text), the row place o + k gives an
          angle, and the piece is a whole item (WHOLE) or a cut of the item that lies on that angle on ring 1, 3 or 4
          (cut before a gallows the shape does not have); with RING_2_SHARE the sign of the row there, with FOREIGN
          an item from anywhere. A bare gallows is a piece around its X from the items on the rays of the current
          quarter. Scribes: "quarter" (4: o + 17 at the bench), "reset" (3: o anywhere at the bench), "ring 2" (1)
          and "cleartext" (2: X alone, o runs on; the same scribe for every measure, drawn apart), "canon" (no flag:
          the bench is X inside a piece like a bare gallows). For regularity: "periodic" (the benches of a page every
          page length / benches units from a random phase, snapped to the nearest gallows position) and "random
          places". Checks on the gallows null: the scribes a hypothesis needs seen in >= 90 % of their texts, the
          others not seen in >= 90 %.
Merged    nothing beyond the wheel alphabet: k t p f apart, r s apart, the a family spelled into its letters; the
          first reading of every unit (his {a|b} and the ZL alternatives not taken), a bench as its X.
Text      run 1: the four pages of the envelope catalogue (f49v, f58r, f85r1 his reading; f66r the lines of text from
          paper, one paragraph); run 2: the book, the text of paragraphs as box.sources reads it (his reading where he
          read the page, ZL elsewhere). Main run: ring 2 an input only (rings 1, 3, 4 output; RemoteFox: "výstup bude
          někde na 1/3/4, vyjímečně 2") and the paragraph as the stretch (a window runs over the end of a line; a
          line holds two windows of WINDOW letters around few benches). Beside: the line, and ring 2 an output ring.

Run from data/:
mkdir -p results/2026-11-01_bench_flag && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_flag.py > results/2026-11-01_bench_flag/bench_flag_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import multiprocessing
import itertools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from box import control
from box import sources
from box.sources import f66r
from box.sources import wheel
from box.sources import corpora
from box.wheel import envelope
from canon_alphabet import GALLOWS

COST = "heavy"
SEED = 1102
OUT = Path("results/2026-11-01_bench_flag")
DRAWS = 1000
PLANT_DRAWS = 200
PLANT_TEXTS = {"four pages": 20, "book": 4}
JOBS = 12
WINDOW = 15
LOCALITY = 3000
MARGIN = 1
MIN_MASS = 2.0
PIECE_COST = math.log(4)
CUT_COST = math.log(2)
A_CUT_COST = math.log(2)
SKIP_COST = math.log(256)
LONGEST = 12
WHOLE = 0.5
SLIPS = 0.04
FOREIGN = 0.3
RING_2_SHARE = 0.1
ROW_PLACES = 17
LATIN_LETTERS = 400_000
ROW_ITEMS = 68
P_SEEN = 0.01
HOLDS = f"z rank >= {statistics.NormalDist().inv_cdf(1 - P_SEEN):.4f}"
NOT_SEEN = f"z rank < {statistics.NormalDist().inv_cdf(1 - P_SEEN):.4f}"
FOUR_PAGES = "four pages"
BOOK = "book"
INPUT = "ring 2 input"
OUTPUT = "ring 2 output"
SETTINGS = {INPUT: (1, 3, 4), OUTPUT: (1, 2, 3, 4)}
SCOPES = ("line", "paragraph")
MAIN = (INPUT, "paragraph")
COMBOS = (MAIN, (INPUT, "line"), (OUTPUT, "paragraph"))
QUARTER_RINGS = (1, 3, 4)
PLAIN = "plain"
BENCH = "bench"
BARE = "gallows"
MECHANISMS = ("quarter", "reset", "ring 2", "cleartext", "canon")
PLACED = ("periodic", "random places")
GALLOWS_NULL = "gallows null"
RANDOM_NULL = "random null"
HYPOTHESES = {
    "jump 4": ("D", ("quarter",), ("ring 2", "cleartext", "canon"), (RANDOM_NULL,)),
    "jump 3": ("D", ("reset",), ("ring 2", "cleartext", "canon"), (RANDOM_NULL,)),
    "half turn": ("H", ("reset",), ("quarter", "ring 2", "cleartext", "canon"), (RANDOM_NULL,)),
    "spacing": ("regularity", ("periodic",), ("random places",), ()),
    "coupling": ("break", ("quarter", "reset", "ring 2", "cleartext"), ("canon",), ()),
}
SIDE = ("jump 4", "jump 3", "half turn")
COUNTED = {"D": "points", "H": "points", "regularity": "gaps", "break": "pairs"}
PREDICTION = """jump 4 (D): the planted quarter scribe seen in >= 90 % of its texts, ring 2, cleartext and canon not seen in
    >= 90 % (probe: four pages 19 of 20, book 4 of 4, z about 4 and 20). jump 3 (D): the reset scribe likewise
    (probe: four pages 14 of 20, so its control is expected to fail there; book 4 of 4). half turn (H): the reset scribe
    seen, quarter not (probe: book z about 6 for reset, about -1.5 for quarter; four pages too weak). spacing: the
    periodic plant seen, random places not. coupling (break): every flag scribe (quarter, reset, ring 2, cleartext)
    seen on the book, canon not; on the four pages too weak.
On the manuscript (the gallows null): variant 4 holds when D is seen and H is not with power; variant 3 when D and H
    are seen; no jump (variants 1, 2 or no flag) when D is "no" with power. break seen = the bench breaks the run of a
    piece where a bare gallows does not (a flag of 1 to 4, not the canon); it cannot tell 3 or 4 from 1 or 2, and 1
    from 2 nothing here can.
Expectation of the agent (not part of the rule): D not seen on the book (I250: the letters around the benches look
    like those around bare gallows); break seen on the book."""
CHANGES = """1 Nov 2026, power probes on plants only, before this registration: (a) a window of up to 30 letters per side
let the place of the point in its line move D (canon and ring 2 plants z about +1 against dealt gallows): every point
now compares exactly WINDOW = 15 letters per side, the paragraph is the stretch (in a line 7 of 53 benches of the four
pages have room); (b) the gallows null keeps X (p, f stand only in some quarters); (c) Fq (a quarter move against a
half turn) did not see the quarter scribe (0 of 20, 1 of 4) but its negative saw the reset scribe (book z about -6):
the test of 3 against 4 is now H = -Fq for the reset scribe; (d) break was the plug-in mutual information, biased by
the number of pairs: now the mean skip-pair PMI; (e) the fill of the plants put gallows where the manuscript has none
(always inside a piece), which made canon look broken at its benches: the plants now have gallows only where the
manuscript has them; (f) coupling checks a flag (1 to 4) against canon, since every flag scribe breaks the run.
The random null moved beside the verdict (it cannot hold X). No manuscript row was measured against a null before this
registration; two timing checks printed the raw manuscript values of an earlier setting (four pages, window 30, line:
D 0.234 on 41 points; book, paragraph: D 0.206 on 967 points), never beside a null. This run repeats the full run of
the same rule once more after the post hoc locality rows were added (they are no check and no verdict); the
registered rows are drawn from the same streams."""


def main() -> None:
    args = parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    setting = sources.using()
    texts = {FOUR_PAGES: prepare(FOUR_PAGES, four_pages()), BOOK: prepare(BOOK, book_pages(setting))}
    banner = sources.banner(*catalogue_texts(), setting.pages())
    print(banner)
    describe_texts(texts)
    plant_texts = {name: min(count, args.plant_texts) for name, count in PLANT_TEXTS.items()}
    runs = registered_runs(texts, args.probe)
    found = measure_everything(texts, runs, args, plant_texts)
    summary = {"banner": banner, "runs": {}}
    for (text, setting_name, scope, hypothesis), run in runs.items():
        verdict = run.verdict()
        print(f"\n{'#' * 110}\nTEXT {text}, {setting_name}, scope {scope}: {hypothesis}")
        print(run.report(verdict))
        summary["runs"][f"{text} | {setting_name} | {scope} | {hypothesis}"] = summary_of(run, verdict, args.probe)
    if args.probe:
        return

    print_post_hoc(found["post hoc"])
    print_examples(texts[FOUR_PAGES])
    summary["post hoc"] = found["post hoc"]
    (out / "bench_flag_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", "utf-8")


def four_pages() -> list[Page]:
    pages = [page for name in envelope.PAGES if name != envelope.PAPER_PAGE for page in sources.page(name)]
    out = [page_of(page.name, page.paragraphs) for page in pages]
    return out + [page_of(envelope.PAPER_PAGE, [f66r.lines("paper")])]


def catalogue_texts() -> list:
    pages = [sources.page(page) for page in envelope.PAGES if page != envelope.PAPER_PAGE]
    return [*pages, PaperText(f66r.lines("paper"))]


def book_pages(setting: sources.Sources) -> list[Page]:
    return [page_of(page.name, page.paragraphs) for page in setting.pages()]


def page_of(name: str, paragraphs: list) -> Page:
    """A page of box.sources as paragraphs of lines of words of units (wheel alphabet, the first reading)."""
    return Page(name, [[[word_units(word.written) for word in line] for line in paragraph] for paragraph in paragraphs])


def word_units(written: str) -> list[Unit]:
    """
    A word as written in units of the wheel alphabet (envelope.unit_options, wheel mode): a bench gallows is the unit
    BENCH (its X); any other unit its first reading spelled into letters (sh, ch one letter each).
    """
    out = []
    for options in envelope.unit_options(written, envelope.SPLIT_MODE):
        if any(option.reading == envelope.LIGATURE_FIRST for option in options):
            out.append(Unit((options[-1].signs[1],), frozenset(), BENCH))
            continue
        letters, inner = envelope.spell(options[0].signs)
        out.append(unit_of(tuple(letters), frozenset(inner)))
    return out


def unit_of(letters: tuple[str, ...], inner: frozenset[int] = frozenset()) -> Unit:
    return Unit(letters, inner, BARE if len(letters) == 1 and letters[0] in GALLOWS else PLAIN)


def prepare(name: str, pages: list[Page]) -> Text:
    """The flat tables every measure call reads: units by key (page, line, unit), words, places, streams per scope."""
    text = Text(name, pages)
    word_id = 0
    for p, page in enumerate(pages):
        order = 0
        for paragraph_number, paragraph in enumerate(page.paragraphs):
            for line in paragraph:
                line_number = len(text.lines.setdefault(p, []))
                keys = []
                for word in line:
                    for at, unit in enumerate(word):
                        key = (p, line_number, len(keys))
                        text.units[key] = unit
                        text.word[key] = word_id
                        text.place[key] = place_in_word(at, len(word))
                        text.order[key] = order
                        order += 1
                        keys.append(key)
                    word_id += 1
                text.lines[p].append(keys)
                text.paragraph_of[(p, line_number)] = paragraph_number
        text.page_size[p] = order
    text.skip = skip_table(text)
    for scope in SCOPES:
        text.streams[scope] = streams_of(text, scope)
        text.where[scope] = {
            key: (s, at) for s, stream in enumerate(text.streams[scope]) for at, key in enumerate(stream.keys)
        }
    for key, unit in text.units.items():
        if unit.kind in (BENCH, BARE):
            text.strata.setdefault(("gallows", key[0], text.place[key], unit.letters[0]), []).append(key)
            text.strata.setdefault(("gallows", key[0], unit.letters[0]), []).append(key)
            text.strata.setdefault(("gallows", key[0]), []).append(key)
            continue
        text.strata.setdefault((PLAIN, key[0], text.place[key]), []).append(key)
        text.strata.setdefault((PLAIN, key[0]), []).append(key)
    return text


def place_in_word(at: int, size: int) -> str:
    if size == 1:
        return "alone"
    return "initial" if at == 0 else "final" if at == size - 1 else "medial"


def streams_of(text: Text, scope: str) -> list[Stream]:
    """The stretches a window may run over: every line, or every paragraph's lines one after another."""
    groups: dict[tuple[int, int], list] = {}
    for p, lines in text.lines.items():
        for line_number, keys in enumerate(lines):
            group = (p, line_number) if scope == "line" else (p, text.paragraph_of[(p, line_number)])
            groups.setdefault(group, []).extend(keys)
    out = []
    for keys in groups.values():
        words = [text.word[key] for key in keys]
        first = [0] * len(keys)
        last = [0] * len(keys)
        for at in range(len(keys)):
            first[at] = at if at == 0 or words[at - 1] != words[at] else first[at - 1]
        for at in range(len(keys) - 1, -1, -1):
            last[at] = at if at == len(keys) - 1 or words[at + 1] != words[at] else last[at + 1]
        out.append(Stream(keys, first, last))
    return out


def describe_texts(texts: dict[str, Text]) -> None:
    for name, text in texts.items():
        benches = [key for key, unit in text.units.items() if unit.kind == BENCH]
        gallows = Counter(text.units[key].letters[0] for key in benches)
        bare = sum(unit.kind == BARE for unit in text.units.values())
        lines = Counter(
            sum(text.units[key].kind == BENCH for key in keys) for p in text.lines for keys in text.lines[p]
        )
        print(
            f"{name}: {len(text.pages)} pages, {sum(map(len, text.lines.values()))} lines, {len(text.units)} units, "
            f"{len(benches)} benches (ckh {gallows['k']}, cth {gallows['t']}, cph {gallows['p']}, cfh {gallows['f']}), "
            f"{bare} bare gallows; lines by benches {dict(sorted(lines.items()))}"
        )


def registered_runs(texts: dict[str, Text], probe: bool) -> dict[tuple[str, str, str, str], control.Control]:
    """Every Control, its header printed before anything is measured."""
    runs = {}
    for text in texts:
        for setting_name, scope in COMBOS:
            for hypothesis in HYPOTHESES:
                if (setting_name, scope) != MAIN and hypothesis not in SIDE:
                    continue
                run = control.Control(
                    f"bench_flag {hypothesis}",
                    rule_of(hypothesis),
                    measure,
                    SEED,
                    None,
                    __file__,
                    streams="row",
                )
                print(run.header(f"{text}, {setting_name}, scope {scope}: {len(texts[text].units)} units"))
                runs[text, setting_name, scope, hypothesis] = run
    if probe:
        print("PROBE: plants and nulls only, no manuscript row")
    return runs


def rule_of(hypothesis: str) -> control.Rule:
    """The checks and the verdict stand on the gallows null; the random null is a row beside."""
    statistic, seen, unseen, _ = HYPOTHESES[hypothesis]
    checks = [control.Check(f"plant {name}", f"plant {name} | {GALLOWS_NULL}", HOLDS, "at least 0.9") for name in seen]
    checks += [
        control.Check(f"plant {name}", f"plant {name} | {GALLOWS_NULL}", NOT_SEEN, "at least 0.9") for name in unseen
    ]
    return control.Rule(
        holds=HOLDS,
        checks=tuple(checks),
        power=control.Power(effect="excess", sd="null sd", reference=f"plant {seen[0]} | {GALLOWS_NULL}", share=0.5),
        show=(statistic, "null mean", "null sd", "excess", "z", "p", COUNTED[statistic]),
        prediction=PREDICTION,
        changes=CHANGES,
    )


def measure_everything(texts: dict[str, Text], runs: dict, args, plant_texts: dict[str, int]) -> dict:
    """Plants first, then the manuscript (unless a probe), in worker processes; the rows go into the Controls."""
    global TEXTS
    TEXTS = texts
    tasks = [
        ("plant", text, mechanism, k, args.plant_draws, combo)
        for text in texts
        for mechanism in MECHANISMS
        for k in range(plant_texts[text])
        for combo in COMBOS
    ]
    tasks += [
        ("plant", text, mechanism, k, args.plant_draws, MAIN)
        for text in texts
        for mechanism in PLACED
        for k in range(plant_texts[text])
    ]
    if not args.probe:
        tasks += [("manuscript", text, "", 0, args.draws, combo) for text in texts for combo in COMBOS]
        tasks += [
            ("post hoc", text, part, 0, args.plant_draws, MAIN)
            for text in texts
            for part in post_hoc_parts(texts[text])
        ]
        tasks += [("locality", text, "manuscript", 0, 0, MAIN) for text in texts]
        tasks += [("locality", BOOK, mechanism, 0, 0, MAIN) for mechanism in ("canon", "quarter")]
    tasks.sort(key=lambda task: task[1] != BOOK)
    for rings in SETTINGS.values():
        profiler_of(rings)
    plant_wheel()
    latin_letters()
    with ProcessPoolExecutor(args.jobs, mp_context=multiprocessing.get_context("fork")) as pool:
        done = dict(zip(tasks, pool.map(run_task, tasks, chunksize=1), strict=True))
    post_hoc = {}
    for (kind, text, name, k, _, (setting_name, scope)), found in done.items():
        if kind == "post hoc":
            post_hoc.setdefault(text, {})[name] = found
            continue
        if kind == "locality":
            post_hoc.setdefault("locality", {})[f"{text} {name}"] = found
            continue
        for hypothesis, (statistic, seen, unseen, beside) in HYPOTHESES.items():
            run = runs.get((text, setting_name, scope, hypothesis))
            if run is None or (kind == "plant" and name not in (*seen, *unseen)):
                continue
            for null in (GALLOWS_NULL, *beside):
                if kind == "plant":
                    row = run.candidate(f"plant {name} | {null}", f"{name} {k}", found["value"], given)
                else:
                    row = run.manuscript(f"{text} | {null}", found["value"], given, verdict=null == GALLOWS_NULL)
                null_of(row, [draw[statistic] for draw in found[null]], statistic)
    return {"post hoc": post_hoc}


def given(values: dict, rng: random.Random) -> dict:
    """The values `measure` gave in a worker process (the same code): a row takes them as they are."""
    return values


def post_hoc_parts(text: Text) -> list[str]:
    """The four pages one by one; the book in two halves (pages alternately) and without its commonest bench word."""
    if text.name == FOUR_PAGES:
        return [f"page {page.name}" for page in text.pages]
    return ["half 1", "half 2", "without the commonest bench word"]


def run_task(task: tuple) -> dict:
    """One plant text, the manuscript or a post hoc part: values and nulls under every setting and scope it needs."""
    kind, name, mechanism, k, draws, combo = task
    text = TEXTS[name]
    if kind == "locality" and mechanism != "manuscript":
        text = prepare(
            name, plant_text(text, mechanism, plant_wheel(), control.streams.rng(SEED, "plant", name, mechanism, k))
        )
    if kind == "locality":
        return locality(text, combo, control.streams.rng(SEED, "locality", name, mechanism))
    if kind == "plant" and mechanism in PLACED:
        flags = placed_flags(text, mechanism, control.streams.rng(SEED, "placed", name, mechanism, k))
        return measured(text, flags, combo, draws, ("spacing",), (GALLOWS_NULL,), (name, mechanism, k))
    parts = ("profile", "spacing", "coupling") if combo == MAIN else ("profile",)
    if kind == "plant":
        rng = control.streams.rng(SEED, "plant", name, mechanism, k)
        text = prepare(name, plant_text(text, mechanism, plant_wheel(), rng))
        return measured(text, benches(text), combo, draws, parts, (GALLOWS_NULL, RANDOM_NULL), (name, mechanism, k))
    if kind == "manuscript":
        return measured(text, benches(text), combo, draws, parts, (GALLOWS_NULL, RANDOM_NULL), (name, "manuscript"))
    flags = part_flags(text, mechanism)
    found = measured(text, flags, MAIN, draws, ("profile",), (GALLOWS_NULL, RANDOM_NULL), (name, mechanism))
    out = {"points": found["value"]["points"]}
    for statistic in ("D", "H"):
        out[statistic] = found["value"][statistic]
        for null in (GALLOWS_NULL, RANDOM_NULL):
            xs = [draw[statistic] for draw in found[null]]
            out[f"{statistic} {null} mean"] = statistics.fmean(xs)
            out[f"{statistic} {null} p"] = (1 + sum(x >= found["value"][statistic] for x in xs)) / (1 + len(xs))
    return out


def measured(
    text: Text,
    flags: frozenset,
    combo: tuple[str, str],
    draws: int,
    parts: tuple[str, ...],
    nulls: tuple[str, ...],
    label: tuple,
) -> dict:
    """The value of `measure` on the flags and on `draws` dealt flags for every null."""
    setting_name, scope = combo
    profiler = profiler_of(SETTINGS[setting_name])
    out = {"value": measure(Measured(text, flags, scope, profiler, parts), None)}
    for null in nulls:
        rng = control.streams.rng(SEED, null, *label, setting_name, scope)
        deal = dealt_among_gallows if null == GALLOWS_NULL else dealt_among_units
        out[null] = [
            measure(Measured(text, deal(text, flags, rng), scope, profiler, parts), None) for _ in range(draws)
        ]
    return out


PROFILERS: dict = {}
TEXTS: dict = {}


def profiler_of(rings: tuple[int, ...]) -> Profiler:
    if rings not in PROFILERS:
        PROFILERS[rings] = Profiler(envelope.index(envelope.SPLIT_MODE, rings))
    return PROFILERS[rings]


def measure(data: Measured, rng: random.Random | None) -> dict[str, float]:
    """
    D, Fq and H (the quarter profiles before and after every flagged point), regularity (the spacing of the flags on a
    page) and break (the unit before and after a flag inside a word): see the module. rng is not used: it is a count.
    """
    text, flags, scope, profiler, parts = data.text, data.flags, data.scope, data.profiler, data.parts
    out: dict[str, float] = {"flags": len(flags)}
    if "profile" in parts:
        out |= profile_change(text, flags, scope, profiler)
    if "spacing" in parts:
        out |= spacing(text, flags)
    if "coupling" in parts:
        out |= coupling(text, flags)
    return out


def profile_change(text: Text, flags: frozenset, scope: str, profiler: Profiler) -> dict[str, float]:
    by_stream: dict[int, list[int]] = {}
    where = text.where[scope]
    for key in flags:
        s, at = where[key]
        by_stream.setdefault(s, []).append(at)
    ds = []
    fqs = []
    for s, points in by_stream.items():
        stream = text.streams[scope][s]
        points.sort()
        for i, at in enumerate(points):
            before = side_sum(text, scope, s, stream, at, points[i - 1] if i else -1, -1, profiler)
            after = side_sum(
                text, scope, s, stream, at, points[i + 1] if i + 1 < len(points) else len(stream.keys), 1, profiler
            )
            change = point_change(before, after)
            if change is None:
                continue
            ds.append(change[0])
            fqs.append(change[1])
    return {
        "D": statistics.fmean(ds) if ds else math.nan,
        "Fq": statistics.fmean(fqs) if fqs else math.nan,
        "H": -statistics.fmean(fqs) if fqs else math.nan,
        "points": len(ds),
    }


def side_sum(
    text: Text, scope: str, s: int, stream: Stream, at: int, stop: int, step: int, profiler: Profiler
) -> np.ndarray | None:
    """
    The quarter vectors of the WINDOW letters nearest to `at` on one side (MARGIN left out), up to `stop`; None when
    the side has fewer letters (every point compares the same number of letters, so the noise of D does not move with
    the place of the point in its line).
    """
    need = MARGIN + WINDOW
    rows = []
    got = 0
    j = at + step
    while j != stop and got < need:
        if step < 0:
            start, end = max(stop + 1, stream.first[j]), j
        else:
            start, end = j, min(stop - 1, stream.last[j])
        vectors = fragment_vectors(text, scope, s, stream, start, end, profiler)
        rows.append(vectors[::-1] if step < 0 else vectors)
        got += len(vectors)
        j = start - 1 if step < 0 else end + 1
    if got < need:
        return None
    return np.concatenate(rows)[MARGIN:need].sum(axis=0)


def fragment_vectors(
    text: Text, scope: str, s: int, stream: Stream, start: int, end: int, profiler: Profiler
) -> np.ndarray:
    """The quarter vector of every letter of the units start..end (one word) of a stream (cached by position)."""
    key = (id(profiler), scope, s, start, end)
    found = text.fragments.get(key)
    if found is not None:
        return found
    letters: list[str] = []
    inner: set[int] = set()
    for at in range(start, end + 1):
        unit = text.units[stream.keys[at]]
        inner |= {len(letters) + offset for offset in unit.inner}
        letters += unit.letters
    found = text.fragments[key] = profiler.letters(tuple(letters), frozenset(inner))
    return found


def point_change(before: np.ndarray | None, after: np.ndarray | None) -> tuple[float, float] | None:
    """D and Fq of one point, None when a side is short or holds less than MIN_MASS."""
    if before is None or after is None:
        return None
    mass_before = before.sum()
    mass_after = after.sum()
    if mass_before < MIN_MASS or mass_after < MIN_MASS:
        return None
    b = before / mass_before
    a = after / mass_after
    shifted = [float((b * np.roll(a, -shift)).sum()) for shift in range(4)]
    return 0.5 * float(np.abs(b - a).sum()), (shifted[1] + shifted[3]) / 2 - shifted[2]


def spacing(text: Text, flags: frozenset) -> dict[str, float]:
    by_page: dict[int, list[int]] = {}
    for key in flags:
        by_page.setdefault(key[0], []).append(text.order[key])
    normalised = []
    for places in by_page.values():
        if len(places) < 3:
            continue
        places.sort()
        gaps = [b - a for a, b in itertools.pairwise(places)]
        mean = statistics.fmean(gaps)
        normalised += [gap / mean for gap in gaps]
    return {
        "regularity": -statistics.pstdev(normalised) if len(normalised) > 1 else math.nan,
        "gaps": len(normalised),
    }


def coupling(text: Text, flags: frozenset) -> dict[str, float]:
    """
    break = minus the mean PMI of (the unit before, the unit after) over the flags inside a word, from the table of
    every such skip pair of the text (text.skip): a pair that stands in one piece of the wheel is a common skip pair.
    """
    pmis = []
    for key in flags:
        p, line, at = key
        left = (p, line, at - 1)
        right = (p, line, at + 1)
        if text.word.get(left) != text.word[key] or text.word.get(right) != text.word[key]:
            continue
        pmis.append(skip_pmi(text, text.units[left].letters, text.units[right].letters))
    return {"break": -statistics.fmean(pmis) if pmis else math.nan, "pairs": len(pmis)}


def skip_pmi(text: Text, left: tuple, right: tuple) -> float:
    pairs, lefts, rights, size = text.skip
    return math.log(pairs[left, right] * size / (lefts[left] * rights[right]))


def skip_table(text: Text) -> tuple[Counter, Counter, Counter, int]:
    """Every (unit before, unit after) around a unit inside a word, counted over the text."""
    pairs: Counter = Counter()
    for keys in itertools.chain.from_iterable(text.lines.values()):
        for before, middle, after in zip(keys, keys[1:], keys[2:], strict=False):
            if text.word[before] == text.word[middle] == text.word[after]:
                pairs[text.units[before].letters, text.units[after].letters] += 1
    lefts: Counter = Counter()
    rights: Counter = Counter()
    for (left, right), count in pairs.items():
        lefts[left] += count
        rights[right] += count
    return pairs, lefts, rights, sum(pairs.values())


def benches(text: Text) -> frozenset:
    return frozenset(key for key, unit in text.units.items() if unit.kind == BENCH)


def dealt_among_gallows(text: Text, flags: frozenset, rng: random.Random) -> frozenset:
    """The gallows null: the flags dealt among the gallows positions (benches and bare) of the same page, place, X."""
    return dealt(text, flags, "gallows", rng)


def dealt_among_units(text: Text, flags: frozenset, rng: random.Random) -> frozenset:
    """The random null: as many flags per (page, place in the word) among its other units."""
    return dealt(text, flags, PLAIN, rng)


def dealt(text: Text, flags: frozenset, kind: str, rng: random.Random) -> frozenset:
    """
    As many flags per stratum as `flags` have there: the gallows positions of the same page, place in the word and
    gallows (falling back to the page and gallows, then the page), or the other units of the same page and place.
    """
    counts = Counter(stratum_of(text, key, kind) for key in flags)
    out: set = set()
    for strata, count in sorted(counts.items()):
        for stratum in strata:
            pool = [key for key in text.strata.get(stratum, []) if key not in out]
            if len(pool) >= count:
                break
        out |= set(rng.sample(pool, min(count, len(pool))))
    return frozenset(out)


def stratum_of(text: Text, key: tuple, kind: str) -> tuple:
    page = key[0]
    if kind == PLAIN:
        return ((PLAIN, page, text.place[key]), (PLAIN, page))
    x = text.units[key].letters[0]
    return (("gallows", page, text.place[key], x), ("gallows", page, x), ("gallows", page))


def placed_flags(text: Text, mechanism: str, rng: random.Random) -> frozenset:
    """
    The flags of the spacing plants on the text's own gallows positions: "periodic" every page length / benches units
    from a random phase, each snapped to the nearest free gallows position; "random places" dealt anywhere on the page.
    """
    out = set()
    for p in range(len(text.pages)):
        positions = sorted((text.order[key], key) for key in text.strata.get(("gallows", p), []) if key[0] == p)
        count = sum(text.units[key].kind == BENCH for _, key in positions)
        if not count:
            continue
        if mechanism == "random places":
            out |= {key for _, key in rng.sample(positions, count)}
            continue
        gap = text.page_size[p] / count
        phase = rng.uniform(0, gap)
        free = dict(positions)
        for j in range(count):
            target = phase + j * gap
            nearest = min(free, key=lambda place: abs(place - target))
            out.add(free.pop(nearest))
    return frozenset(out)


def part_flags(text: Text, part: str) -> frozenset:
    flags = benches(text)
    if part.startswith("page "):
        p = [page.name for page in text.pages].index(part.removeprefix("page "))
        return frozenset(key for key in flags if key[0] == p)
    if part.startswith("half "):
        half = int(part.removeprefix("half ")) - 1
        return frozenset(key for key in flags if key[0] % 2 == half)
    words = Counter(bench_word(text, key) for key in flags)
    commonest = words.most_common(1)[0][0]
    return frozenset(key for key in flags if bench_word(text, key) != commonest)


def bench_word(text: Text, key: tuple) -> tuple:
    p, line, _ = key
    return tuple(text.units[other].letters for other in text.lines[p][line] if text.word[other] == text.word[key])


def plant_text(shape: Text, mechanism: str, wheel_: PlantWheel, rng: random.Random) -> list[Page]:
    """
    One planted text in the shape of `shape` written by the scribe of `mechanism` (see the module): a Latin letter
    picks a row place of the current quarter, the piece lies on its ray on ring 1, 3 or 4.
    """
    key = {letter: rng.randrange(ROW_PLACES) for letter in "abcdefghijklmnopqrstuvwxyz"}
    letters = latin_letters()
    stream = itertools.islice(itertools.cycle(letters), rng.randrange(len(letters)), None)
    scribe = Scribe(mechanism, wheel_, key, stream, rng)
    out = []
    for page in shape.pages:
        scribe.state = rng.choice(range(0, ROW_ITEMS, ROW_PLACES))
        out.append(
            Page(
                page.name,
                [[[scribe.word(word) for word in line] for line in paragraph] for paragraph in page.paragraphs],
            )
        )
    return out


LATIN: list[str] = []


def latin_letters() -> list[str]:
    if not LATIN:
        for words in corpora.words("latin"):
            LATIN.extend(letter for word in words for letter in word if "a" <= letter <= "z")
            if len(LATIN) >= LATIN_LETTERS:
                break
    return LATIN


PLANT_WHEEL: list = []


def plant_wheel() -> PlantWheel:
    """The real wheel for the scribe: items of rings 1-4 as units, the item on each ray of the row on rings 1, 3, 4."""
    if PLANT_WHEEL:
        return PLANT_WHEEL[0]
    items = {ring: [item_of(item) for item in wheel.glyphs(ring)] for ring in envelope.RINGS}
    row = items[wheel.ROW_RING]
    on_ray = []
    for row_item in row:
        angle = envelope.middle(row_item.start, row_item.end)
        on_ray.append(tuple(item_on_ray(items[ring], angle) for ring in QUARTER_RINGS))
    every = [item for ring in envelope.RINGS for item in items[ring] if not item.sign]
    with_gallows = {
        gallows: [(item, at) for item in every for at, unit in enumerate(item.units) if unit.letters == (gallows,)]
        for gallows in GALLOWS
    }
    PLANT_WHEEL.append(
        PlantWheel(
            every,
            on_ray,
            [None if item.sign else item for item in row],
            [unit for item in every for unit in item.units if unit.kind == PLAIN],
            with_gallows,
        )
    )
    return PLANT_WHEEL[0]


def item_of(item) -> PlantItem:
    """
    An item of the wheel as units of the wheel alphabet (one reading each in the wheel mode).

    Raises:
        ValueError: A unit of the wheel with more than one reading in the wheel mode.
    """
    units = []
    for unit in item.units:
        readings = envelope.unit_readings(unit, envelope.SPLIT_MODE)
        if len(readings) != 1:
            raise ValueError(f"ring {item.ring} place {item.place}: the unit {unit.eva!r} has {len(readings)} readings")
        letters, inner = envelope.spell(readings[0])
        units.append(unit_of(tuple(letters), frozenset(inner)))
    return PlantItem(
        item.ring, item.place, tuple(units), item.glyphs[0].start, item.glyphs[-1].end, item.kind == "sign"
    )


def item_on_ray(items: list[PlantItem], angle: float) -> PlantItem:
    """The item of a ring that the ray at `angle` crosses, else the nearest one."""
    for item in items:
        if (angle - item.start) % 360 <= (item.end - item.start) % 360:
            return item
    return min(
        items,
        key=lambda item: min(
            (angle - envelope.middle(item.start, item.end)) % 360, (envelope.middle(item.start, item.end) - angle) % 360
        ),
    )


def locality(text: Text, combo: tuple[str, str], rng: random.Random) -> dict[str, float]:
    """
    Does the text keep its quarter profile locally at all (the premise of D)? D of the two windows around LOCALITY
    random units against D of the window before one of them and the window after another on a different page.
    """
    setting_name, scope = combo
    profiler = profiler_of(SETTINGS[setting_name])
    keys = sorted(key for key, unit in text.units.items() if unit.kind == PLAIN)
    sides = []
    for key in rng.sample(keys, len(keys)):
        s, at = text.where[scope][key]
        stream = text.streams[scope][s]
        before = side_sum(text, scope, s, stream, at, -1, -1, profiler)
        after = side_sum(text, scope, s, stream, at, len(stream.keys), 1, profiler)
        if point_change(before, after) is None:
            continue
        sides.append((key[0], before / before.sum(), after / after.sum()))
        if len(sides) == LOCALITY:
            break
    adjacent = [0.5 * float(np.abs(before - after).sum()) for _, before, after in sides]
    apart = []
    for page, before, _ in sides:
        other = sides[rng.randrange(len(sides))]
        if other[0] != page:
            apart.append(0.5 * float(np.abs(before - other[2]).sum()))
    return {"points": len(sides), "adjacent": statistics.fmean(adjacent), "apart": statistics.fmean(apart)}


def print_post_hoc(found: dict) -> None:
    print(f"\n{'#' * 110}\nPOST HOC ({MAIN[0]}, {MAIN[1]}; not in a check or the verdict)")
    print(
        f"  locality: D of the windows around {LOCALITY} random units (adjacent) against windows of different pages (apart)"
    )
    for name, values in found.get("locality", {}).items():
        print(
            f"    {name:24} points {values['points']:5}  adjacent {values['adjacent']:.4f}  apart {values['apart']:.4f}  "
            f"apart - adjacent {values['apart'] - values['adjacent']:+.4f}"
        )
    print("  D and H by part")
    for text, parts in found.items():
        if text == "locality":
            continue
        for part, values in parts.items():
            print(
                f"  {text:10} {part:34} points {values['points']:5}  D {values['D']:.4f} (gallows null "
                f"{values['D gallows null mean']:.4f} p {values['D gallows null p']:.3f}, random null "
                f"{values['D random null mean']:.4f} p {values['D random null p']:.3f})  H {values['H']:.4f} "
                f"(p {values['H gallows null p']:.3f} / {values['H random null p']:.3f})"
            )


def print_examples(text: Text) -> None:
    """
    Every bench of the four pages in the main run (ring 2 input, paragraph): its line, the profiles, and the cheapest
    pieces of the words the windows read, with their places on rings 1, 3, 4 (r<ring>:<place>q<quarter>).
    """
    scope = MAIN[1]
    profiler = profiler_of(SETTINGS[MAIN[0]])
    print(f"\n{'#' * 110}\nBENCHES OF THE FOUR PAGES ({MAIN[0]}, {scope}): cheapest pieces of the windows")
    flags = benches(text)
    for s, stream in enumerate(text.streams[scope]):
        points = [at for at, key in enumerate(stream.keys) if key in flags]
        for i, at in enumerate(points):
            key = stream.keys[at]
            stop_before = points[i - 1] if i else -1
            stop_after = points[i + 1] if i + 1 < len(points) else len(stream.keys)
            before = side_sum(text, scope, s, stream, at, stop_before, -1, profiler)
            after = side_sum(text, scope, s, stream, at, stop_after, 1, profiler)
            change = point_change(before, after)
            said = "skipped" if change is None else f"D {change[0]:.2f} Fq {change[1]:+.2f}"
            print(f"  {text.pages[key[0]].name} line {key[1] + 1}: {shown_line(text, text.lines[key[0]][key[1]])}")
            print(
                f"    c{text.units[key].letters[0]}h  before {shown_profile(before)}  after {shown_profile(after)}  {said}"
            )
            low = window_end(text, stream, at, stop_before, -1)
            high = window_end(text, stream, at, stop_after, 1)
            print(f"      before: {shown_pieces(text, stream.keys, low, at, profiler)}")
            print(f"      after:  {shown_pieces(text, stream.keys, at + 1, high + 1, profiler)}")


def shown_line(text: Text, keys: list) -> str:
    out = []
    for at, key in enumerate(keys):
        if at and text.word[keys[at - 1]] != text.word[key]:
            out.append(" ")
        unit = text.units[key]
        out.append(f"[c{unit.letters[0]}h]" if unit.kind == BENCH else envelope.render(unit.letters))
    return "".join(out)


def window_end(text: Text, stream: Stream, at: int, stop: int, step: int) -> int:
    """The last unit (in the direction of `step`) of the words a window of MARGIN + WINDOW letters reads."""
    got = 0
    j = at
    while j + step != stop and got < MARGIN + WINDOW:
        j += step
        got += len(text.units[stream.keys[j]].letters)
    end = stream.first[j] if step < 0 else stream.last[j]
    return max(end, stop + 1) if step < 0 else min(end, stop - 1)


def shown_profile(vector: np.ndarray | None) -> str:
    if vector is None:
        return f"q- (under {WINDOW} letters)"
    mass = vector.sum()
    if mass <= 0:
        return "q- (mass 0)"
    return "q" + "/".join(f"{x / mass:.2f}" for x in vector) + f" (mass {mass:.1f})"


def shown_pieces(text: Text, keys: list, start: int, end: int, profiler: Profiler) -> str:
    out = []
    at = start
    while at < end:
        word = text.word[keys[at]]
        stop = at
        while stop + 1 < end and text.word[keys[stop + 1]] == word:
            stop += 1
        letters: list[str] = []
        inner: set[int] = set()
        for k in range(at, stop + 1):
            unit = text.units[keys[k]]
            inner |= {len(letters) + offset for offset in unit.inner}
            letters += unit.letters
        out.append(" + ".join(profiler.cheapest(tuple(letters), frozenset(inner))))
        at = stop + 1
    return " | ".join(out) if out else "-"


def summary_of(run, verdict, probe: bool) -> dict:
    rows = {}
    for row in run.rows:
        rows.setdefault(row.kind, {}).setdefault(row.name, []).append(dict(row.values))
    manuscript = {name.split(" | ")[1]: values[0] for name, values in rows.get("manuscript", {}).items()}
    plants = {}
    for name, values in rows.get("candidate", {}).items():
        plants[name] = {
            "texts": len(values),
            "seen": sum(value["p"] <= P_SEEN for value in values),
            "median z": statistics.median(value["z"] for value in values),
            "median p": statistics.median(value["p"] for value in values),
            "median excess": statistics.median(value["excess"] for value in values),
        }
    units = {
        unit.unit: {"word": unit.word, "power": unit.power, "seen": unit.seen, "seen share": unit.seen_share}
        for unit in verdict.units
    }
    return {
        "verdict": verdict.word if not probe else "probe",
        "control passed": not verdict.failed,
        "checks": [{"name": name, "passed": ok, "said": said} for name, ok, said in verdict.checks],
        "plants": plants,
        "manuscript": manuscript,
        "units": units,
    }


def null_of(row, xs: list[float], value: str) -> None:
    """
    The null of a row (null mean, null sd, excess, z) and the rank: p = (1 + draws at or above the value) / (1 +
    draws), z rank = the normal quantile of 1 - p (a value under every draw gets the quantile of half a draw).
    """
    xs = [x for x in xs if not math.isnan(x)]
    x = row.values[value]
    if len(xs) < 2 or math.isnan(x):
        row.values.update(dict.fromkeys(("null mean", "null sd", "excess", "z", "p", "z rank"), math.nan))
        return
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
            "z rank": statistics.NormalDist().inv_cdf(max(1 - p, 0.5 / (1 + len(xs)))),
            "null draws": len(xs),
        }
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS, help="null draws of a manuscript row")
    parser.add_argument("--plant-draws", type=int, default=PLANT_DRAWS, help="null draws of a planted row")
    parser.add_argument(
        "--plant-texts", type=int, default=max(PLANT_TEXTS.values()), help="at most this many plant texts"
    )
    parser.add_argument("--jobs", type=int, default=JOBS, help="worker processes")
    parser.add_argument("--probe", action="store_true", help="plants and nulls only, no manuscript row")
    parser.add_argument("--out", default=str(OUT), help="the folder of the summary")
    return parser.parse_args()


class Scribe:
    """A planted scribe: its state is a place of the row; a bench moves it as its mechanism says."""

    def __init__(self, mechanism: str, wheel_: PlantWheel, key: dict, letters, rng: random.Random) -> None:
        if mechanism not in MECHANISMS:
            raise ValueError(f"unknown mechanism {mechanism!r}")
        self.mechanism = mechanism
        self.wheel = wheel_
        self.key = key
        self.letters = letters
        self.rng = rng
        self.state = 0

    def word(self, shape: list[Unit]) -> list[Unit]:
        """A word of the shape's length with its benches and bare gallows in place, the rest pieces of the wheel."""
        size = len(shape)
        states = []
        for unit in shape:
            states.append(self.state)
            if unit.kind == BENCH:
                self.jump()
        out: list[Unit | None] = [None] * size
        marks = [at for at, unit in enumerate(shape) if unit.kind in (BENCH, BARE)]
        for at in marks:
            if shape[at].kind == BENCH and self.mechanism != "canon":
                out[at] = shape[at]
        for at in marks:
            if out[at] is None:
                self.around_gallows(out, shape, at, states[at], marks)
        at = 0
        while at < size:
            if out[at] is not None:
                at += 1
                continue
            end = at
            while end < size and out[end] is None:
                end += 1
            units = self.pieces(end - at, states[at])
            out[at:end] = units
            at = end
        return self.slipped(out, set(marks))

    def jump(self) -> None:
        if self.mechanism == "quarter":
            self.state = (self.state + ROW_PLACES) % ROW_ITEMS
        elif self.mechanism == "reset":
            self.state = self.rng.randrange(ROW_ITEMS)

    def around_gallows(self, out: list, shape: list[Unit], at: int, state: int, marks: list[int]) -> None:
        """A piece around the gallows X of the mark at `at` from the items on the rays of the current quarter."""
        x = shape[at].letters[0]
        found = {
            (id(item), k): (item, k)
            for place in range(ROW_PLACES)
            for item in self.wheel.on_ray[(state + place) % ROW_ITEMS]
            for k, unit in enumerate(item.units)
            if unit.letters == (x,)
        }
        choices = list(found.values())
        if self.rng.random() < FOREIGN or not choices:
            choices = self.wheel.with_gallows[x]
        item, k = self.rng.choice(choices)
        free_left = 0
        while at - free_left - 1 >= 0 and out[at - free_left - 1] is None and at - free_left - 1 not in marks:
            free_left += 1
        free_right = 0
        while at + free_right + 1 < len(out) and out[at + free_right + 1] is None and at + free_right + 1 not in marks:
            free_right += 1
        whole = self.rng.random() < WHOLE
        left = min(k if whole else self.rng.randint(0, k), free_left)
        right = min(len(item.units) - 1 - k if whole else self.rng.randint(0, len(item.units) - 1 - k), free_right)
        for offset in range(-left, right + 1):
            out[at + offset] = item.units[k + offset]
        out[at] = shape[at] if shape[at].kind == BENCH else item.units[k]

    def pieces(self, size: int, state: int) -> list[Unit]:
        out: list[Unit] = []
        while len(out) < size:
            place = (state + self.place()) % ROW_ITEMS
            draw = self.rng.random()
            item = None
            if draw < RING_2_SHARE:
                item = self.wheel.row[place]
            elif draw < RING_2_SHARE + FOREIGN:
                item = self.rng.choice(self.wheel.items)
            else:
                item = self.rng.choice(self.wheel.on_ray[place])
            if item is None or item.sign:
                continue
            if self.rng.random() < WHOLE:
                out += without_gallows(item.units)
                continue
            start = self.rng.randrange(len(item.units))
            out += without_gallows(item.units[start : self.rng.randint(start + 1, len(item.units))])
        return out[:size]

    def place(self) -> int:
        while True:
            letter = next(self.letters)
            if letter in self.key:
                return self.key[letter]

    def slipped(self, word: list[Unit], marks: set[int]) -> list[Unit]:
        """Local slips: each unit but a mark with SLIPS a wrong unit (half) or left out (half)."""
        out = []
        for at, unit in enumerate(word):
            if at in marks or self.rng.random() >= SLIPS:
                out.append(unit)
                continue
            if self.rng.random() < 0.5:
                out.append(self.rng.choice(self.wheel.units))
        return out


def without_gallows(units: tuple[Unit, ...]) -> tuple[Unit, ...]:
    """
    A piece of the fill cut where the shape of the manuscript has no gallows: the units before its first gallows, else
    those after its last one (a lone gallows gives nothing).
    """
    marks = [at for at, unit in enumerate(units) if unit.kind != PLAIN]
    if not marks:
        return units
    return units[: marks[0]] or units[marks[-1] + 1 :]


class Profiler:
    """The quarter profile of letters over the lattice of pieces of one index (see the module); caches by letters."""

    def __init__(self, index: envelope.Index) -> None:
        self.index = index
        self.found: dict = {}
        self.cache: dict = {}

    def piece(self, letters: tuple[str, ...]) -> tuple[float, np.ndarray, tuple] | None:
        """The cost of a piece, its quarter vector (rings 1, 3, 4; over all its locations), its locations."""
        if letters in self.found:
            return self.found[letters]
        locations = tuple(location for location in self.index.locations(letters) if not location.opener)
        out = None
        if locations:
            vector = np.zeros(4)
            for location in locations:
                if location.ring in QUARTER_RINGS:
                    vector[location.quarter - 1] += 1
            cut = not any(location.whole for location in locations)
            a_cut = all(location.a_cut for location in locations)
            out = (PIECE_COST + CUT_COST * cut + A_CUT_COST * a_cut, vector / len(locations), locations)
        self.found[letters] = out
        return out

    def edges(self, letters: tuple[str, ...], inner: frozenset[int]) -> list[list[tuple[int, float, np.ndarray]]]:
        """Per start, (end, weight, vector) of every piece; a letter on no piece of the wheel skips at SKIP_COST."""
        size = len(letters)
        out = []
        for start in range(size):
            found = []
            extra = A_CUT_COST if start in inner else 0.0
            for end in range(start + 1, min(size, start + LONGEST) + 1):
                piece = self.piece(letters[start:end])
                if piece is not None:
                    found.append((end, math.exp(-(piece[0] + extra)), piece[1]))
            if not any(end == start + 1 for end, _, _ in found):
                found.append((start + 1, math.exp(-(SKIP_COST + extra)), np.zeros(4)))
            out.append(found)
        return out

    def letters(self, letters: tuple[str, ...], inner: frozenset[int]) -> np.ndarray:
        """The expected quarter vector of every letter over all decompositions (forward-backward)."""
        key = (letters, inner)
        if key in self.cache:
            return self.cache[key]
        size = len(letters)
        edges = self.edges(letters, inner)
        forward = [0.0] * (size + 1)
        forward[0] = 1.0
        for start in range(size):
            for end, weight, _ in edges[start]:
                forward[end] += forward[start] * weight
        backward = [0.0] * (size + 1)
        backward[size] = 1.0
        for start in range(size - 1, -1, -1):
            backward[start] = sum(weight * backward[end] for end, weight, _ in edges[start])
        out = np.zeros((size, 4))
        total = forward[size]
        for start in range(size):
            for end, weight, vector in edges[start]:
                share = forward[start] * weight * backward[end] / total
                out[start:end] += share * vector
        self.cache[key] = out
        return out

    def cheapest(self, letters: tuple[str, ...], inner: frozenset[int]) -> list[str]:
        """The decomposition of the highest weight (Viterbi), every piece with its places on rings 1, 3, 4."""
        size = len(letters)
        edges = self.edges(letters, inner)
        best: list[tuple[float, int]] = [(-math.inf, -1)] * (size + 1)
        best[0] = (0.0, -1)
        for start in range(size):
            for end, weight, _ in edges[start]:
                score = best[start][0] + math.log(weight)
                if score > best[end][0]:
                    best[end] = (score, start)
        bounds = [size]
        while bounds[-1] > 0:
            bounds.append(best[bounds[-1]][1])
        out = []
        for start, end in itertools.pairwise(reversed(bounds)):
            piece = self.piece(letters[start:end])
            text = envelope.render(letters[start:end])
            if piece is None:
                out.append(f"{text}(nowhere)")
                continue
            places = [f"r{x.ring}:{x.place}q{x.quarter}" for x in piece[2] if x.ring in QUARTER_RINGS]
            shown = (
                ",".join(places)
                if len(places) <= 3
                else f"{len(places)} places q"
                + "/".join(str(sum(f"q{q}" in place for place in places)) for q in range(1, 5))
            )
            out.append(f"{text}({shown or 'row only'})")
        return out


@dataclass(frozen=True, slots=True)
class Unit:
    """A unit of a word: its letters (sh, ch one letter), the boundaries inside an a-family sign, its kind."""

    letters: tuple[str, ...]
    inner: frozenset[int]
    kind: str


@dataclass(frozen=True, slots=True)
class Page:
    name: str
    paragraphs: list[list[list[list[Unit]]]]


@dataclass(slots=True)
class Stream:
    """The keys of a line or a paragraph in order; per position the first and last position of its word."""

    keys: list[tuple[int, int, int]]
    first: list[int]
    last: list[int]


@dataclass(slots=True)
class Text:
    """A text as pages and its flat tables (see prepare); fragments caches quarter vectors by position."""

    name: str
    pages: list[Page]
    units: dict = field(default_factory=dict)
    word: dict = field(default_factory=dict)
    place: dict = field(default_factory=dict)
    order: dict = field(default_factory=dict)
    page_size: dict = field(default_factory=dict)
    lines: dict = field(default_factory=dict)
    paragraph_of: dict = field(default_factory=dict)
    streams: dict = field(default_factory=dict)
    where: dict = field(default_factory=dict)
    strata: dict = field(default_factory=dict)
    fragments: dict = field(default_factory=dict)
    skip: tuple = ()


@dataclass(frozen=True, slots=True)
class Measured:
    """What `measure` reads: the text, the flagged keys, the scope, the profiler (rings) and the parts to compute."""

    text: Text
    flags: frozenset
    scope: str
    profiler: Profiler
    parts: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PlantItem:
    ring: int
    place: int
    units: tuple[Unit, ...]
    start: float
    end: float
    sign: bool


@dataclass(frozen=True, slots=True)
class PlantWheel:
    """The scribe's wheel: every item but numbered signs, per row place the items on its ray (rings 1, 3, 4)."""

    items: list[PlantItem]
    on_ray: list[tuple[PlantItem, ...]]
    row: list[PlantItem | None]
    units: list[Unit]
    with_gallows: dict[str, list[tuple[PlantItem, int]]]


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
