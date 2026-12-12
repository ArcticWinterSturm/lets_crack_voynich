"""
Is the output ring a hidden state? RemoteFox 26 Oct 2026 ~11:50: "the scribe somehow chooses the ring that is used
as the output; sometimes by an algorithm (the transition graph in the centre? the wheel has 4 people pointing at
each other and 4 rings) ... sometimes you copy the letter m from ring 4 or 2, sometimes shes from the third, or
half of the word, or one letter of it; rather whole words". 11:45: "I thought it selects quarters, but maybe both,
or only the input / output ring". An HMM over the words of a line whose hidden state is a part of the wheel and
whose emission is a word composed of pieces of that part (the atlas of the wheel: wheel_atlas.py).

Question  Does a hidden state "which part of the wheel the scribe copies from" explain the words of the manuscript
          better than the same wheel with its items dealt anew between the rings, and do the transitions between
          the states of consecutive words follow the graph of the figures of the centre?
State     axis (coordinator, from RemoteFox's 11:45): A the output ring r (4 states); B the quarter of the row
          q (4; like I166, here in the alphabet of the wheel and over the atlas); C quarter x output ring (16; the
          graph on the quarters, the ring free); D input ring -> output ring (16; the input ring is where the plain
          letter is looked up, the output the item of the output ring on the same ray, i == o the item itself;
          the graph on the output ring, on the input ring beside). Side: A plus the centre and `dairal` as a
          fifth state (A5), free transitions only.
Emission  the scribe picks an item of the state's part (D: through the ray), then a piece of it: the whole item,
          a half (its start or its end, two units or more), a run inside, or one letter (one unit; every piece
          of a mark or a numbered sign is a letter, as in the atlas), the kind with weights renormalised over
          the kinds the item has; a word is one piece or more of the same state (another piece with probability
          c). Weights (whole, half, inside, letter): strong 0.6/0.2/0.05/0.15 ("rather whole words", the
          default), medium 0.4/0.25/0.1/0.25, flat 0.25 each; c 0.25 or 0.5; escape eps 0.01 or 0.1: with eps the
          word comes from a background model of the text (units i.i.d. by their share, geometric length), the
          same for every wheel. The 12 settings are chosen per variant on held-out lines with a mixture (no
          transitions), the same code on every wheel and text. Every reading of a word (canon point 2) and of an
          item counts: the probability is summed over the readings.
Moves     transitions between the words of a line: free (learned by EM), stay with p (runs), the graph of the
          hands (1 -> 2, 4; 2 -> 4; 3 -> 4, 2; 4 -> 3) or of the gazes (1 -> 2 -> 3 -> 4 -> 3), each without or
          with a loop on every state, the weights on the allowed edges learned. Which figure is which ring is not
          given: A and D take the best of the 24 maps (by the mass of the free fit on the graph's edges); B and C
          map the figure of quarter q to quarter q (where it is drawn). A start distribution per line.
Measures  held-out log-likelihood per word (EM on half the pages, scored on the other half, both ways; f66r and
          plants of one page: odd and even lines), z of the best variant against the wheel null, the share of
          words explained by one whole item / one half / without letters / by the escape (at the Viterbi state),
          the mean run of the same ring, the free transition matrix and the share of its transition mass on the
          edges of the hands' and the gazes' graph (z against the words shuffled in their lines), BIC beside.
Nulls     (1) the wheel: the items of rings 1 to 4 dealt anew over the places of all four rings (the count of
          items of every ring and the stock of pieces kept; what a ring holds broken; the geometry of the places
          kept, so quarters and rays stay), 20 draws for the manuscript, 10 for plants; (2) the text: the words
          shuffled in their lines (the sequence broken), 10 draws (plants 6).
Control   box.control (scripts/box/control/README.md), two registrations printed before anything is measured:
          EMISSION (holds z_wheel >= 3) and GRAPH (holds z_graph >= 3). Plants: Latin from box.sources.corpora,
          every plain letter one cipher word, written through the key letter -> item of the state's part (D: the
          item of the input ring, then its ray's item on the output ring), whole 0.7 / half 0.15 / one unit
          0.15, the graph component of the state walked along the hands' graph (figure k = ring / quarter k), the
          other component uniform; the seam start, local errors and the shape of hand 2 by box.control. Negatives
          in the plant's frame: the same key with the state drawn at random every word ("random"), the plant's
          words shuffled in their lines ("shuffled"), and plant W (no wheel) for the emission.
Merges    nothing beyond the canon (box.sources.CANON); r and s apart; the r/s hook beside on f66r.
Text      box.sources.pages, RemoteFox's reading where he read the page (f49v, f66r), ZL elsewhere, layer noise,
          text of paragraphs: hands 1, 2, 3 whole, and f66r alone. The wheel: box.sources.wheel (rings 1 to 4 in
          his reading, the centre); `dairal` from f57v_drawing.OUTSIDE (box.sources does not serve it).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_ring_state.py > wheel_ring_state_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import zlib
import random
import itertools
import statistics
import numpy as np
import f57v_drawing
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

from box import result
from box import control
from box import sources
from box.control import streams
from box.control.plant import write
from box.control.plant import Cipher
from box.control.plant import plants
from box.control.plant import PlantSpec
from box.control.negatives import negative
from box.control.negatives import null_text

COST = "heavy"
SEED = 26102026
KINDS = ("whole", "half", "inside", "letter")
KIND_WEIGHTS = {"strong": (0.6, 0.2, 0.05, 0.15), "medium": (0.4, 0.25, 0.1, 0.25), "flat": (0.25, 0.25, 0.25, 0.25)}
CONTINUE = (0.25, 0.5)
ESCAPE = (0.01, 0.1)
SETTINGS = [(k, c, e) for k in range(len(KIND_WEIGHTS)) for c in range(len(CONTINUE)) for e in range(len(ESCAPE))]
VARIANTS = ("A", "B", "C", "D")
HANDS_GRAPH = {0: (1, 3), 1: (3,), 2: (3, 1), 3: (2,)}
GAZE_GRAPH = {0: (1,), 1: (2,), 2: (3,), 3: (2,)}
GRAPHS = {"hands": HANDS_GRAPH, "gaze": GAZE_GRAPH}
PERMS = list(itertools.permutations(range(4)))
EM_ITERATIONS = 40
EM_TOLERANCE = 1e-5
SMOOTH = 1e-3
WHEEL_NULLS = 20
SHUFFLES = 10
PLANT_WHEEL_NULLS = 10
PLANT_SHUFFLES = 6
PLANT_WORDS = 6000
PLANT_PIECE = (0.7, 0.85)
RANDOM_GRAPHS = 200
CHANGES = (
    "After one dry run of this script (2 nulls, plants of 600 words; numbers not kept): EMISSION lost the check that\n"
    "random-ring negatives have z_wheel >= 3 (a wrong prediction: with the state drawn at random every word the\n"
    "mixture over the rings barely changes when the items are dealt anew); acc is measured on the component that\n"
    "walks the graph (D's input ring is not identifiable: whole-state accuracy 0.26 on a plant of 6000); graph_pct\n"
    "added beside z_graph (the shuffled null also rewards any sequence, not only the graph's).\n"
    "30 Oct 2026 (battery, phase 3a): the text and the shape hands from the battery's setting (transcription and\n"
    "alphabet; f66r rs_hook beside = the setting hooked); the book, the plants, every plant's writing, its shuffle and\n"
    "plant W from their own streams (box.control streams=\"row\"; before, one stream through them in order)."
)
HOLDS_EMISSION = "z_wheel >= 3"
HOLDS_GRAPH = "z_graph >= 3"


def main() -> None:
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: z_wheel (EMISSION) and z_graph (GRAPH) per hand and on f66r, the verdict of both registrations."""
    emission, graph, verdicts, banner = measure_all(setting)
    texts = ("hand 1", "hand 2", "hand 3", "f66r")
    numbers = []
    for name in texts:
        numbers += [
            result.Number(f"z_wheel {name}", result.row_value(emission, name, "z_wheel"), "", f"z emise proti kolu s rozdanými položkami, {name}"),
            result.Number(f"z_graph {name}", result.row_value(graph, name, "z_graph"), "", f"z grafu postav proti zamíchaným slovům, {name}"),
        ]
    words = {result.from_control(verdicts[0].word), result.from_control(verdicts[1].word)}
    verdict = words.pop() if len(words) == 1 else result.PARTLY if result.HOLDS in words else result.UNDECIDED
    best = {name: next(row.values["best"] for row in emission.rows if row.name == name) for name in texts}
    said_wheel = " / ".join(result.czech(result.row_value(emission, n, "z_wheel")) for n in texts)
    said_graph = " / ".join(result.czech(result.row_value(graph, n, "z_graph")) for n in texts)
    passed = [result.control_passed(v) for v in verdicts]
    return result.Result(
        name="wheel_ring_state",
        title="Výstupní prstenec jako skrytý stav",
        question="Vysvětlí skrytý stav „ze které části kola písař opisuje“ slova líp než kolo s položkami rozdanými mezi prstence, a jdou přechody mezi stavy sousedních slov po grafu postav středu?",
        sentence=f"Emise z jednoho prstence z {said_wheel} (ruce 1 / 2 / 3, f66r; nejlepší varianta {' / '.join(best[n] for n in texts)}); graf postav z {said_graph}; emise {result.from_control(verdicts[0].word)}, graf {result.from_control(verdicts[1].word)}.",
        numbers=tuple(numbers),
        null=f"položky prstenců 1 až 4 rozdané znovu ({WHEEL_NULLS} losů) a slova zamíchaná v řádku ({SHUFFLES} losů)",
        check=result.Check(None if None in passed else all(passed), f"zasazený text stroje s kolem (latina, 4 varianty stavu) a negativy v rámci plantu; EMISE {'prošla' if passed[0] else 'neprošla'}, GRAF {'prošla' if passed[1] else 'neprošla'}.", bounds=result.control_bounds(emission, 'EMISE') + result.control_bounds(graph, 'GRAF')),
        verdict=verdict,
        facts=("I211", "I212"),
        reads="všechna čtení slov v abecedě kola, text odstavců po rukou (vrstva noise) a f66r; vedle f66r s háčkem r/s",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[control.Control, control.Control, tuple[control.Verdict, control.Verdict], str]:
    RESULTS.clear()
    wheel = load_wheel()
    print(f"wheel: {len(wheel.slots)} places (rings 1-4 {sum(s.ring in (1, 2, 3, 4) for s in wheel.slots)}, centre and outside {sum(s.ring == 0 for s in wheel.slots)}); "
          f"quarters of the ring places {dict(sorted(Counter((s.ring, s.quarter) for s in wheel.slots if s.ring).items()))}")

    units = {f"hand {h}": setting.pages(hands=h, layers=("noise",)) for h in "123"}
    units["f66r"] = setting.page("f66r")
    beside = {"f66r rs_hook": setting.hooked().page("f66r")}
    shape_hands = control.hands(reading=setting.transcription, alphabet=setting.alphabet)
    spec = PlantSpec(language="latin", shape="hand 2", size=PLANT_WORDS, stride=6)
    banner = sources.banner(*units.values(), *shape_hands.values())

    emission = control.Control("wheel_ring_state EMISSION", emission_rule(), measure_emission, seed=SEED, spec=spec, script=__file__, alphabet=setting.alphabet, streams="row")
    graph = control.Control("wheel_ring_state GRAPH", graph_rule(), measure_graph, seed=SEED + 1, spec=spec, script=__file__, alphabet=setting.alphabet, streams="row")
    print(emission.header(banner))
    print(graph.header())
    sys.stdout.flush()

    book = control.Book.of(shape_hands, emission.stream("book"))
    plant_list = list(itertools.islice(plants(spec, book, shape_hands, emission.stream("plants")), len(VARIANTS)))
    for variant, plant in zip(VARIANTS, plant_list):
        for mode in ("plant", "random"):
            written, truth = write_wheel_plant(plant, variant, mode, wheel, book, spec, shape_hands[spec.shape], emission.stream("write", mode, variant))
            data = Data(f"{mode} {variant}", corpus_of_written(written), wheel, PLANT_WHEEL_NULLS, PLANT_SHUFFLES, variant, truth)
            emission.candidate(f"{mode} {variant}", plant.name, data)
            graph.candidate(f"{mode} {variant}", plant.name, data)
            if mode == "plant":
                shuffled = null_text(written, "words in line", emission.stream("shuffle", variant))
                data = Data(f"shuffled {variant}", corpus_of_written(shuffled), wheel, PLANT_WHEEL_NULLS, PLANT_SHUFFLES, None, None)
                graph.candidate(f"shuffled {variant}", plant.name, data)
    base = negative("base", plant_list[0], book, spec, emission.stream("base"))
    data = Data("plant W", corpus_of_written(base), wheel, PLANT_WHEEL_NULLS, PLANT_SHUFFLES, None, None)
    emission.candidate("plant W", plant_list[0].name, data)

    for name, text in units.items():
        data = Data(name, corpus_of_text(name, text), wheel, WHEEL_NULLS, SHUFFLES, None, None)
        emission.manuscript(name, data)
        graph.manuscript(name, data)
    for name, text in beside.items():
        data = Data(name, corpus_of_text(name, text), wheel, WHEEL_NULLS, SHUFFLES, None, None)
        emission.manuscript(name, data, verdict=False)
        graph.manuscript(name, data, verdict=False)

    print_details()
    verdicts = (emission.verdict(), graph.verdict())
    print(emission.report(verdicts[0]))
    print(graph.report(verdicts[1]))
    print_f66r_lines(wheel)
    return emission, graph, verdicts, banner


def emission_rule() -> control.Rule:
    plants_ = tuple(f"plant {v}" for v in VARIANTS)
    return control.Rule(
        holds=HOLDS_EMISSION,
        checks=(
            control.Check("POS", plants_, "z_wheel >= 3", "every"),
            control.Check("NEG_W", "plant W", "z_wheel < 3", "every"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference="plant A", share=0.25),
        show=("z_wheel", "excess", "null sd", "ll_A", "ll_B", "ll_C", "ll_D"),
        prediction=(
            "Plants A-D: z_wheel far above 3 (their words are items of the wheel and the rings hold different items);\n"
            "plant W (no wheel) under 3; the random-ring negatives near 0 (a mixture over the rings with the state\n"
            "drawn at random is nearly the same on the dealt wheel), reported, not a check.\n"
            "Manuscript: z_wheel of the hands between -2 and 5; I expect no clear gain: the letters stand on every ring,\n"
            "and few words are whole items (the atlas: most need letters). f66r: too short, weak.\n"
            "Axis A-D (rule for the whole axis, fixed now): a variant wins on a text when its held-out log-likelihood\n"
            "per word is the best of the four (lead > 0). The win counts on the manuscript only if (1) the variant's own\n"
            "plant leads on it (lead_V > 0 on plant V) and (2) the lead on the manuscript exceeds 0.005 nats per word.\n"
            "Expected: A and B tell apart; C and D are supersets of A and may not."
        ),
        changes=CHANGES,
    )


def graph_rule() -> control.Rule:
    plants_ = tuple(f"plant {v}" for v in VARIANTS)
    return control.Rule(
        holds=HOLDS_GRAPH,
        checks=(
            control.Check("POS", plants_, "z_graph >= 3", "every"),
            control.Check("SEQ", plants_, "acc >= 0.5", "every"),
            control.Check("RANDOM", tuple(f"random {v}" for v in VARIANTS), "z_graph < 3", "every"),
            control.Check("SHUFFLED", tuple(f"shuffled {v}" for v in VARIANTS), "z_graph < 3", "every"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference="plant A", share=0.25),
        show=("z_graph", "excess", "null sd", "mass", "graph_pct", "acc", "z_seq", "run", "run_null"),
        prediction=(
            "Plants: the free transition matrix puts its mass on the hands' graph (z_graph >= 3 against the words\n"
            "shuffled in the line) and Viterbi returns the state of at least half of the words (acc >= 0.5);\n"
            "(acc: of the component that walks the graph, the ring in A and D, the quarter in B and C);\n"
            "random-ring and shuffled negatives: z_graph under 3.\n"
            "Manuscript: z_graph under 3 in every hand (I101: the centre's graph is not a step along the line;\n"
            "I166: the quarters as an automaton no); runs of the same ring near the shuffled null.\n"
            "Rule fixed now: z_graph >= 3 counts as the figures' graph only with graph_pct >= 0.95 (the graph's mass\n"
            "above 95 % of 200 random loopless graphs with the same out-degrees, best map each, on the same fitted\n"
            "matrix); without it it is a sequence of another shape (z_seq says whether there is any)."
        ),
        changes=CHANGES,
    )


@dataclass
class Data:
    """What one row measures: the text, the wheel, how many nulls, and for plants the variant and its true states."""

    name: str
    corpus: Corpus
    wheel: Wheel
    wheel_nulls: int
    shuffles: int
    variant: str | None
    truth: list[list[int]] | None


RESULTS: dict[str, dict] = {}


def measure_emission(data: Data, rng: random.Random) -> dict:
    found = analyse(data)
    return {**found["summary"], "excess": found["summary"]["wheel_excess"], "null sd": found["summary"]["wheel_sd"]}


def measure_graph(data: Data, rng: random.Random) -> dict:
    found = analyse(data)
    return {**found["summary"], "excess": found["summary"]["graph_excess"], "null sd": found["summary"]["graph_sd"]}


def analyse(data: Data) -> dict:
    """Every number of one text, once (both registrations call it; the second call reads the first)."""
    if data.name in RESULTS:
        return RESULTS[data.name]

    started = time.time()
    rng = np.random.default_rng(streams.salted_seed(zlib.crc32(data.name.encode("utf-8"))))
    corpus = data.corpus
    real = fit_variants(corpus, data.wheel, rng, full=True)
    best = max(VARIANTS, key=lambda v: real[v].ll)
    null_best = []
    null_by_variant = {v: [] for v in VARIANTS}
    for k in range(data.wheel_nulls):
        dealt = data.wheel.dealt(rng)
        found = fit_variants(corpus, dealt, rng, full=False)
        for v in VARIANTS:
            null_by_variant[v].append(found[v].ll)
        null_best.append(max(found[v].ll for v in VARIANTS))
        progress(f"{data.name}: wheel null {k + 1}/{data.wheel_nulls}", started)

    shuffled_mass, shuffled_ll, shuffled_run = [], [], []
    for k in range(data.shuffles):
        mixed = corpus.shuffled(rng)
        fit = fit_variant(mixed, data.wheel, best, rng, full=True, graphs=False)
        shuffled_mass.append(fit.graph_best[1])
        shuffled_ll.append(fit.ll)
        shuffled_run.append(fit.run)
        progress(f"{data.name}: shuffle {k + 1}/{data.shuffles}", started)

    top = real[best]
    summary = {
        "best": best,
        "z_wheel": z_of(max(real[v].ll for v in VARIANTS), null_best),
        "wheel_excess": max(real[v].ll for v in VARIANTS) - statistics.fmean(null_best),
        "wheel_sd": statistics.stdev(null_best),
        "z_graph": z_of(top.graph_best[1], shuffled_mass),
        "graph_excess": top.graph_best[1] - statistics.fmean(shuffled_mass),
        "graph_sd": statistics.stdev(shuffled_mass),
        "graph": top.graph_best[0],
        "graph_pct": top.graph_pct,
        "mass": top.graph_best[1],
        "z_seq": z_of(top.ll, shuffled_ll),
        "run": top.run,
        "run_null": statistics.fmean(shuffled_run),
        "acc": math.nan,
    }
    for v in VARIANTS:
        summary[f"ll_{v}"] = real[v].ll
        summary[f"z_wheel_{v}"] = z_of(real[v].ll, null_by_variant[v])
        summary[f"lead_{v}"] = real[v].ll - max(real[w].ll for w in VARIANTS if w != v)
    if data.truth is not None:
        along = GRAPH_OF[data.variant]
        summary["acc"] = accuracy([[along(s) for s in line] for line in real[data.variant].viterbi], [[along(s) for s in line] for line in data.truth])
    summary.update(composable(corpus, data.wheel))
    RESULTS[data.name] = {"summary": summary, "real": real, "null_by_variant": null_by_variant, "null_best": null_best, "shuffled_mass": shuffled_mass, "shuffled_ll": shuffled_ll, "shuffled_run": shuffled_run, "corpus": corpus, "truth": data.truth, "variant": data.variant}
    progress(f"{data.name}: done", started, force=True)
    return RESULTS[data.name]


def fit_variants(corpus: Corpus, wheel: Wheel, rng: np.random.Generator, full: bool) -> dict[str, VariantFit]:
    out = {v: fit_variant(corpus, wheel, v, rng, full=full, graphs=full) for v in VARIANTS}
    if full:
        out["A5"] = fit_variant(corpus, wheel, "A5", rng, full=False, graphs=False)
    return out


def fit_variant(corpus: Corpus, wheel: Wheel, variant: str, rng: np.random.Generator, full: bool, graphs: bool) -> VariantFit:
    """
    One variant on one text and wheel: the emission setting chosen by a held-out mixture, the held-out
    log-likelihood per word of the free HMM; with full also the fit on all lines (its transition mass on the
    graphs, Viterbi, runs, shares); with graphs also the held-out fits restricted to the graphs and to staying.
    """
    weights = wheel.state_weights(variant)
    tables = wheel.piece_tables(weights)
    probs = type_probabilities(corpus.types, tables)
    background = corpus.background()
    setting = choose_setting(corpus, probs, background)
    emission = with_escape(probs, background, setting)
    shape = SHAPES[variant]
    fit = VariantFit(variant, setting)
    fit.ll = held_out(corpus, emission, Moves(shape, ("free",) * len(shape)))
    if not full:
        return fit

    model = em(corpus.batch(emission, corpus.all_lines()), Moves(shape, ("free",) * len(shape)))
    fit.model = model
    fit.masses = {}
    for comp in GRAPH_COMPONENTS[variant]:
        counts = component_counts(model.xi, shape, comp)
        for name, graph in GRAPHS.items():
            perms = PERMS if variant in ("A", "D", "A5") else [tuple(range(4))]
            fit.masses[(comp, name)] = max((graph_mass(counts, graph, perm), perm) for perm in perms)
        fit.masses[(comp, "stay")] = (float(np.trace(counts) / counts.sum()), None)
    main_comp = GRAPH_COMPONENTS[variant][0]
    fit.graph_best = max(((name, fit.masses[(main_comp, name)][0]) for name in GRAPHS), key=lambda x: x[1])
    perms = PERMS if variant in ("A", "D") else [tuple(range(4))]
    fit.graph_pct = graph_percentile(component_counts(model.xi, shape, main_comp), GRAPHS[fit.graph_best[0]], fit.graph_best[1], perms)
    fit.viterbi = viterbi(corpus, emission, model)
    fit.run = mean_run([[RING_OF[variant](s) for s in line] for line in fit.viterbi])
    if graphs:
        fit.shares = shares(corpus, tables, background, setting, fit.viterbi)
        fit.moves = {}
        n_words = corpus.n_words()
        free_k = Moves(shape, ("free",) * len(shape)).parameters()
        fit.moves["free"] = (fit.ll, bic(fit.ll, n_words, free_k), free_k)
        for comp in GRAPH_COMPONENTS[variant]:
            for name, graph in GRAPHS.items():
                perm = fit.masses[(comp, name)][1]
                for loop in (False, True):
                    kinds = ["free"] * len(shape)
                    kinds[comp] = ("mask", graph_mask(graph, perm, loop))
                    moves = Moves(shape, tuple(kinds))
                    ll = held_out(corpus, emission, moves)
                    fit.moves[f"{name}{'+loop' if loop else ''} on {COMPONENT_NAMES[variant][comp]}"] = (ll, bic(ll, n_words, moves.parameters()), moves.parameters())
            kinds = ["free"] * len(shape)
            kinds[comp] = "stay"
            moves = Moves(shape, tuple(kinds))
            ll = held_out(corpus, emission, moves)
            fit.moves[f"stay on {COMPONENT_NAMES[variant][comp]}"] = (ll, bic(ll, n_words, moves.parameters()), moves.parameters())
    return fit


SHAPES = {"A": (4,), "B": (4,), "C": (4, 4), "D": (4, 4), "A5": (5,)}
GRAPH_COMPONENTS = {"A": (0,), "B": (0,), "C": (0,), "D": (1, 0), "A5": ()}
COMPONENT_NAMES = {"A": ("ring",), "B": ("quarter",), "C": ("quarter", "ring"), "D": ("input", "output"), "A5": ("ring",)}
GRAPH_OF = {"A": lambda s: s, "B": lambda s: s, "C": lambda s: s // 4, "D": lambda s: s % 4}
RING_OF = {"A": lambda s: s, "B": lambda s: s, "C": lambda s: s % 4, "D": lambda s: s % 4, "A5": lambda s: s}


def type_probabilities(types: list[tuple[tuple[str, ...], ...]], tables: dict[tuple[str, ...], np.ndarray]) -> np.ndarray:
    """P(word | state) of the wheel part for every word type: (types, kind weights, continue, states), summed over readings."""
    n_states = next(iter(tables.values())).shape[-1]
    c = np.array(CONTINUE)[None, :, None]
    out = np.zeros((len(types), len(KIND_WEIGHTS), len(CONTINUE), n_states))
    summed = {x: t.sum(axis=1)[:, None, :] for x, t in tables.items()}
    for k, readings in enumerate(types):
        for units in readings:
            out[k] += reading_probability(units, summed, c)
    return out


def reading_probability(units: tuple[str, ...], summed: dict, c: np.ndarray) -> np.ndarray | float:
    n = len(units)
    f: list = [None] * (n + 1)
    for i in range(n):
        g = 1.0 if i == 0 else (None if f[i] is None else c * f[i])
        if g is None:
            continue

        for j in range(i + 1, n + 1):
            p = summed.get(units[i:j])
            if p is None:
                continue

            f[j] = g * p if f[j] is None else f[j] + g * p
    return 0.0 if f[n] is None else f[n] * (1 - c)


def choose_setting(corpus: Corpus, probs: np.ndarray, background: np.ndarray) -> tuple[int, int, int]:
    """The emission setting with the best held-out log-likelihood of a mixture of the states (no transitions)."""
    folds = corpus.fold_tokens()
    best, best_ll = None, -math.inf
    for setting in SETTINGS:
        emission = with_escape(probs, background, setting)
        total = 0.0
        for train, test in ((folds[0], folds[1]), (folds[1], folds[0])):
            weights = mixture_weights(emission[train])
            total += float(np.log(emission[test] @ weights).sum())
        if total > best_ll:
            best, best_ll = setting, total
    return best


def mixture_weights(emission: np.ndarray) -> np.ndarray:
    weights = np.full(emission.shape[1], 1 / emission.shape[1])
    for _ in range(EM_ITERATIONS):
        post = emission * weights
        post /= post.sum(axis=1, keepdims=True)
        weights = post.sum(axis=0) + SMOOTH
        weights /= weights.sum()
    return weights


def with_escape(probs: np.ndarray, background: np.ndarray, setting: tuple[int, int, int]) -> np.ndarray:
    k, c, e = setting
    eps = ESCAPE[e]
    return (1 - eps) * probs[:, k, c, :] + eps * background[:, None]


def held_out(corpus: Corpus, emission: np.ndarray, moves: Moves) -> float:
    """Log-likelihood per word of the lines of one fold under the model learned on the other, both ways."""
    total = 0.0
    for train, test in ((0, 1), (1, 0)):
        model = em(corpus.batch(emission, corpus.fold_lines(train)), moves)
        total += forward(corpus.batch(emission, corpus.fold_lines(test)), model.pi, model.transition)
    return total / corpus.n_words()


def em(batch: Batch, moves: Moves) -> Model:
    """Baum-Welch for the start and the transitions only (the emission is the wheel's, fixed)."""
    n = moves.n_states
    pi = np.full(n, 1 / n)
    transition = moves.initial()
    last = -math.inf
    for _ in range(EM_ITERATIONS):
        ll, gamma0, xi = forward_backward(batch, pi, transition)
        pi = gamma0 + SMOOTH
        pi /= pi.sum()
        transition = moves.update(xi)
        if ll - last < EM_TOLERANCE * batch.words:
            break

        last = ll
    ll, gamma0, xi = forward_backward(batch, pi, transition)
    return Model(pi, transition, xi, ll)


def forward(batch: Batch, pi: np.ndarray, transition: np.ndarray) -> float:
    return forward_backward(batch, pi, transition, need_xi=False)[0]


def forward_backward(batch: Batch, pi: np.ndarray, transition: np.ndarray, need_xi: bool = True) -> tuple[float, np.ndarray, np.ndarray]:
    e, m = batch.emission, batch.mask
    b, length, s = e.shape
    alpha = np.empty((b, length, s))
    scale = np.ones((b, length))
    a = pi[None, :] * e[:, 0]
    scale[:, 0] = a.sum(axis=1)
    alpha[:, 0] = a / scale[:, 0, None]
    for t in range(1, length):
        a = (alpha[:, t - 1] @ transition) * e[:, t]
        total = np.where(m[:, t], a.sum(axis=1), 1.0)
        alpha[:, t] = np.where(m[:, t, None], a / total[:, None], alpha[:, t - 1])
        scale[:, t] = total
    ll = float(np.log(scale).sum())
    if not need_xi:
        return ll, None, None

    beta = np.ones((b, length, s))
    xi = np.zeros((s, s))
    for t in range(length - 2, -1, -1):
        mt = m[:, t + 1]
        eb = e[:, t + 1] * beta[:, t + 1] / scale[:, t + 1, None]
        beta[:, t] = np.where(mt[:, None], eb @ transition.T, 1.0)
        xi += transition * ((alpha[:, t] * mt[:, None]).T @ eb)
    gamma0 = (alpha[:, 0] * beta[:, 0]).sum(axis=0)
    return ll, gamma0, xi


def viterbi(corpus: Corpus, emission: np.ndarray, model: Model) -> list[list[int]]:
    batch = corpus.batch(emission, corpus.all_lines())
    e = np.log(np.maximum(batch.emission, 1e-300))
    t_log = np.log(np.maximum(model.transition, 1e-300))
    b, length, s = e.shape
    delta = np.log(model.pi)[None, :] + e[:, 0]
    back = np.zeros((b, length, s), dtype=np.int64)
    for t in range(1, length):
        cand = delta[:, :, None] + t_log[None]
        back[:, t] = cand.argmax(axis=1)
        new = cand.max(axis=1) + e[:, t]
        delta = np.where(batch.mask[:, t, None], new, delta)
    out = []
    for k, n in enumerate(batch.lengths):
        state = int(delta[k].argmax())
        path = [state]
        for t in range(n - 1, 0, -1):
            state = int(back[k, t, state])
            path.append(state)
        out.append(path[::-1])
    return out


def component_counts(xi: np.ndarray, shape: tuple[int, ...], comp: int) -> np.ndarray:
    full = xi.reshape(shape + shape)
    d = len(shape)
    keep = (comp, d + comp)
    axes = tuple(a for a in range(2 * d) if a not in keep)
    return full.sum(axis=axes) if axes else full


def graph_mass(counts: np.ndarray, graph: dict[int, tuple[int, ...]], perm: tuple[int, ...]) -> float:
    """The share of the transition mass on the graph's edges (no loops), figure k mapped to state perm[k]."""
    total = sum(counts[perm[a], perm[b]] for a, targets in graph.items() for b in targets)
    return float(total / counts.sum())


def graph_percentile(counts: np.ndarray, graph: dict[int, tuple[int, ...]], mass: float, perms: list[tuple[int, ...]]) -> float:
    """The share of random loopless graphs with the graph's out-degrees whose best-mapped mass on the same matrix is under the graph's."""
    rng = random.Random(streams.salted_seed(SEED))
    under = 0
    for _ in range(RANDOM_GRAPHS):
        other = {a: tuple(rng.sample([b for b in range(4) if b != a], len(targets))) for a, targets in graph.items()}
        under += max(graph_mass(counts, other, perm) for perm in perms) < mass
    return under / RANDOM_GRAPHS


def graph_mask(graph: dict[int, tuple[int, ...]], perm: tuple[int, ...], loop: bool) -> np.ndarray:
    mask = np.zeros((4, 4), dtype=bool)
    for a, targets in graph.items():
        for b in targets:
            mask[perm[a], perm[b]] = True
    if loop:
        np.fill_diagonal(mask, True)
    return mask


def bic(ll_per_word: float, n_words: int, k: int) -> float:
    return -2 * ll_per_word * n_words + k * math.log(n_words)


def mean_run(paths: list[list[int]]) -> float:
    runs = [len(list(group)) for path in paths for _, group in itertools.groupby(path)]
    return statistics.fmean(runs) if runs else math.nan


def shares(corpus: Corpus, tables: dict, background: np.ndarray, setting: tuple[int, int, int], paths: list[list[int]]) -> dict[str, float]:
    """
    At the Viterbi state of every word, the expected share of its probability from one whole item, one half, a
    composition without letters, and the escape.
    """
    k, c_index, e = setting
    c = CONTINUE[c_index]
    eps = ESCAPE[e]
    totals = Counter()
    cache: dict[tuple[int, int], tuple[float, float, float, float]] = {}
    n_states = next(iter(tables.values())).shape[-1]
    full = [{x: float(t[k, :, s].sum()) for x, t in tables.items()} for s in range(n_states)]
    plain = [{x: float(t[k, :3, s].sum()) for x, t in tables.items()} for s in range(n_states)]
    n = 0
    for line, path in zip(corpus.all_lines_ids(), paths):
        for t, s in zip(line, path):
            key = (t, s)
            if key not in cache:
                cache[key] = word_shares(corpus.types[t], tables, full[s], plain[s], k, c, s, eps, background[t])
            whole, half, no_letter, escape = cache[key]
            totals["whole"] += whole
            totals["half"] += half
            totals["no letter"] += no_letter
            totals["escape"] += escape
            n += 1
    return {name: totals[name] / n for name in ("whole", "half", "no letter", "escape")}


def word_shares(readings, tables, full: dict, plain: dict, k: int, c: float, s: int, eps: float, background: float) -> tuple[float, float, float, float]:
    whole = half = all_ = no_letter = 0.0
    for units in readings:
        if units in tables:
            whole += float(tables[units][k, 0, s]) * (1 - c)
            half += float(tables[units][k, 1, s]) * (1 - c)
        all_ += scalar_reading(units, full, c)
        no_letter += scalar_reading(units, plain, c)
    total = (1 - eps) * all_ + eps * background
    if total == 0:
        return 0.0, 0.0, 0.0, 0.0
    return (1 - eps) * whole / total, (1 - eps) * half / total, (1 - eps) * no_letter / total, eps * background / total


def scalar_reading(units: tuple[str, ...], probs: dict, c: float) -> float:
    n = len(units)
    f = [0.0] * (n + 1)
    for i in range(n):
        g = 1.0 if i == 0 else c * f[i]
        if g == 0:
            continue

        for j in range(i + 1, n + 1):
            p = probs.get(units[i:j], 0.0)
            if p:
                f[j] += g * p
    return f[n] * (1 - c)


def composable(corpus: Corpus, wheel: Wheel) -> dict[str, float]:
    """
    Shares of tokens (any reading, any ring 1 to 4 of the real wheel): one whole item, one piece without letters
    (whole or half or inside), a composition without letters, a composition at all (else only the escape).
    """
    tables = wheel.piece_tables(wheel.state_weights("A"))
    rings = range(4)
    plain = [{x: 1.0 for x, t in tables.items() if t[0, :3, s].sum() > 0} for s in rings]
    full = [{x: 1.0 for x, t in tables.items() if t[0, :, s].sum() > 0} for s in rings]
    whole = [{x for x, t in tables.items() if t[0, 0, s] > 0} for s in rings]
    kinds = []
    for readings in corpus.types:
        kinds.append((
            any(units in whole[s] for units in readings for s in rings),
            any(units in plain[s] for units in readings for s in rings),
            any(scalar_reading(units, plain[s], 0.5) > 0 for units in readings for s in rings),
            any(scalar_reading(units, full[s], 0.5) > 0 for units in readings for s in rings),
        ))
    tokens = corpus.token_counts()
    names = ("tok_whole_item", "tok_one_piece", "tok_no_letters", "tok_composable")
    return {name: sum(kinds[t][k] for t in tokens) / len(tokens) for k, name in enumerate(names)}


def accuracy(paths: list[list[int]], truth: list[list[int]]) -> float:
    pairs = [(a, b) for p, q in zip(paths, truth) for a, b in zip(p, q)]
    return sum(a == b for a, b in pairs) / len(pairs)


def z_of(x: float, null: list[float]) -> float:
    sd = statistics.stdev(null)
    return (x - statistics.fmean(null)) / sd if sd else math.nan


LAST_STATUS = [0.0]


def progress(text: str, started: float, force: bool = False) -> None:
    now = time.time()
    if force or now - LAST_STATUS[0] > 20:
        print(f"[{time.strftime('%H:%M:%S')}] {text}, {now - started:.0f} s", file=sys.stderr, flush=True)
        LAST_STATUS[0] = now


def write_wheel_plant(plant, variant: str, mode: str, wheel: Wheel, book, spec: PlantSpec, shape: control.Written, rng: random.Random) -> tuple[control.Written, list[list[int]]]:
    """
    Latin letters written as words of the wheel: every plain letter one word, the item through the key of the
    state, a piece of it, the state walked along the hands' graph (mode plant) or drawn at random (mode random).
    """
    letters = [(c,) for word in plant.plain for c in word][:PLANT_WORDS]
    layout = control.lay_out(len(letters), shape)
    alphabet = sorted({c for (c,) in letters})
    key = plant_key(variant, alphabet, wheel, rng)
    flat: list[int] = []
    state: list[int] = [0, 0]

    def encode(token: tuple[str, ...], place) -> tuple[str, ...]:
        if mode == "random" or place.index == 0:
            state[0], state[1] = rng.randrange(4), rng.randrange(4)
        else:
            state[0] = rng.choice(HANDS_GRAPH[state[0]])
            state[1] = rng.randrange(4)
        slot = key[(state[0], state[1])][token[0]]
        flat.append(state_index(variant, state))
        return plant_piece(wheel.content_at(slot), rng)

    written = write(letters, layout, encode, cipher_for_wheel(plant.cipher, wheel, book, rng), book, spec, rng, name=f"{mode} {variant}")
    truth, at = [], 0
    for line in written.lines:
        truth.append(flat[at : at + len(line)])
        at += len(line)
    return written, truth


def cipher_for_wheel(cipher: Cipher, wheel: Wheel, book, rng: random.Random) -> Cipher:
    """The plant's seam rule extended to the units of the wheel the book lacks, drawn as Cipher.of draws a unit without a row."""
    rule = dict(cipher.rule)
    for unit in sorted({u for c in wheel.contents for units in c.readings for u in units} - set(rule)):
        rule[unit] = book.seam.draw(None, rng)
    return Cipher(cipher.letters, cipher.substitution, rule, cipher.first_letter, cipher.shift)


def state_index(variant: str, state: list[int]) -> int:
    """The graph component is state[0]: A the ring, B the quarter, C (quarter, ring), D (input, output) with the graph on the output."""
    if variant in ("A", "B"):
        return state[0]
    if variant == "C":
        return state[0] * 4 + state[1]
    return state[1] * 4 + state[0]


def plant_key(variant: str, alphabet: list[str], wheel: Wheel, rng: random.Random) -> dict[tuple[int, int], dict[str, int]]:
    """For every state (graph component, other component) the place of the wheel each plain letter writes."""
    key = {}
    for g, other in itertools.product(range(4), range(4)):
        if variant == "A":
            pool = wheel.places(ring=g + 1)
        elif variant == "B":
            pool = wheel.places(quarter=g + 1)
        elif variant == "C":
            pool = wheel.places(ring=other + 1, quarter=g + 1)
        else:
            pool = wheel.places(ring=other + 1)
        chosen = rng.sample(pool, len(alphabet)) if len(pool) >= len(alphabet) else [rng.choice(pool) for _ in alphabet]
        if variant == "D":
            chosen = [wheel.partner(slot, g + 1) for slot in chosen]
        key[(g, other)] = dict(zip(alphabet, chosen))
    return key


def plant_piece(content: Content, rng: random.Random) -> tuple[str, ...]:
    units = content.readings[0]
    n = len(units)
    roll = rng.random()
    if content.letterlike or n == 1 or roll < PLANT_PIECE[0]:
        return units
    if roll < PLANT_PIECE[1]:
        half = math.ceil(n / 2)
        return units[:half] if rng.random() < 0.5 else units[n - half :]
    k = rng.randrange(n)
    return units[k : k + 1]


def corpus_of_text(name: str, text) -> Corpus:
    lines, pages = [], []
    for page in text:
        for line in page.lines():
            words = [w.readings() for w in line if w.readings()]
            if words:
                lines.append(words)
                pages.append(page.name)
    return Corpus.of(name, lines, pages)


def corpus_of_written(written: control.Written) -> Corpus:
    lines = [[(tuple(w),) for w in line if w] for line in written.lines]
    keep = [k for k, line in enumerate(lines) if line]
    return Corpus.of(written.name, [lines[k] for k in keep], [written.pages[k] for k in keep])


def print_details() -> None:
    """Per text: the variants (held-out, z against the wheel null), the moves, the free matrix, shares, runs."""
    print("\n" + "=" * 110)
    print("DETAILS (held-out log-likelihood per word in nats; z against the wheel null; moves with BIC)")
    for name, found in RESULTS.items():
        s, real = found["summary"], found["real"]
        corpus = found["corpus"]
        print(f"\n--- {name}: {corpus.n_words()} words, {len(corpus.types)} types, {len(corpus.lines)} lines, {len(set(corpus.pages))} pages; best variant {s['best']}")
        for v in (*VARIANTS, "A5"):
            fit = real[v]
            kw = list(KIND_WEIGHTS)[fit.setting[0]]
            extra = f"  z_wheel {s[f'z_wheel_{v}']:+.2f}  lead {s[f'lead_{v}']:+.4f}" if v in VARIANTS else "  (centre and dairal as a fifth state; free moves; no null)"
            print(f"  {v:3} ll {fit.ll:.4f}  setting {kw}, c {CONTINUE[fit.setting[1]]}, eps {ESCAPE[fit.setting[2]]}{extra}")
        print(f"  tokens (real wheel, rings 1-4, any reading): one whole item {s['tok_whole_item']:.3f}, one piece without letters {s['tok_one_piece']:.3f}, "
              f"a composition without letters {s['tok_no_letters']:.3f}, composable at all {s['tok_composable']:.3f}")
        print(f"  wheel null: best-of-four mean {statistics.fmean(found['null_best']):.4f} sd {statistics.stdev(found['null_best']):.4f} ({len(found['null_best'])} draws); z_wheel {s['z_wheel']:+.2f}")
        for v in VARIANTS:
            fit = real[v]
            print(f"  {v}: best graph {fit.graph_best[0]} mass {fit.graph_best[1]:.3f}, above {fit.graph_pct:.2f} of random graphs of its out-degrees")
            print(f"  {v}: shares at the Viterbi state: " + ", ".join(f"{k} {x:.3f}" for k, x in fit.shares.items()) + f"; mean run {fit.run:.3f}")
            for key, (mass, perm) in fit.masses.items():
                comp, graph = key
                where = COMPONENT_NAMES[v][comp]
                shown = "" if perm is None else f" map figure->{'ring' if v in ('A', 'D') else 'quarter'} " + " ".join(f"{a + 1}->{b + 1}" for a, b in enumerate(perm))
                print(f"     mass on {graph:5} of {where:8} {mass:.3f}{shown}")
            free_ll = fit.moves["free"][0]
            for move, (ll, b, k) in sorted(fit.moves.items(), key=lambda kv: -kv[1][0]):
                print(f"     moves {move:28} ll {ll:.4f} ({ll - free_ll:+.4f} vs free)  BIC {b:.1f}  k {k}")
            print_matrix(fit, v)
        print(f"  shuffled words in line ({len(found['shuffled_mass'])} draws, variant {s['best']}): mass mean {statistics.fmean(found['shuffled_mass']):.3f} sd {statistics.stdev(found['shuffled_mass']):.3f}; "
              f"ll mean {statistics.fmean(found['shuffled_ll']):.4f}; run mean {statistics.fmean(found['shuffled_run']):.3f}; z_graph {s['z_graph']:+.2f}, z_seq {s['z_seq']:+.2f}")
        if found["truth"] is not None:
            full_acc = accuracy(real[found["variant"]].viterbi, found["truth"])
            print(f"  true variant {found['variant']}: Viterbi accuracy of the graph's component {s['acc']:.3f}, of the whole state {full_acc:.3f}")


def print_matrix(fit: VariantFit, variant: str) -> None:
    counts = component_counts(fit.model.xi, SHAPES[variant], GRAPH_COMPONENTS[variant][0])
    rows = counts / counts.sum(axis=1, keepdims=True)
    label = COMPONENT_NAMES[variant][GRAPH_COMPONENTS[variant][0]]
    print(f"     free matrix of the {label} (row = from, share of transitions; occupancy):")
    for a in range(4):
        print(f"       {a + 1}: " + " ".join(f"{x:.2f}" for x in rows[a]) + f"   ({counts[a].sum() / counts.sum():.2f})")


def print_f66r_lines(wheel: Wheel) -> None:
    """Every line of f66r word by word under the best variant: word -> state -> the pieces and the items they come from."""
    found = RESULTS["f66r"]
    best = found["summary"]["best"]
    for v in sorted({best, "A"}):
        fit = found["real"][v]
        corpus = found["corpus"]
        weights = wheel.state_weights(v)
        print("\n" + "=" * 110)
        print(f"f66r word by word, variant {v} (Viterbi of the free fit; word -> state -> pieces <- item)")
        for line, path in zip(corpus.all_lines_ids(), fit.viterbi):
            parts = []
            for t, s in zip(line, path):
                parts.append(f"{render(corpus.types[t][0])} -> {state_name(v, s)} -> {wheel.explain(corpus.types[t], weights, s, fit.setting)}")
            print("  " + " | ".join(parts))


def state_name(variant: str, s: int) -> str:
    if variant in ("A", "A5"):
        return f"ring {s + 1}" if s < 4 else "centre"
    if variant == "B":
        return f"quarter {s + 1}"
    if variant == "C":
        return f"q{s // 4 + 1} ring {s % 4 + 1}"
    return f"in {s // 4 + 1} out {s % 4 + 1}"


def render(units: tuple[str, ...]) -> str:
    return "".join(f"({ord(u[0]) - 0xE000})" if len(u) == 1 and ord(u[0]) >= 0xE000 else u for u in units)


def load_wheel() -> Wheel:
    """The places of rings 1 to 4 with their items (box.sources.wheel), the centre and dairal as places of ring 0."""
    rings = sources.wheel.rings()
    row = rings[2]
    bounds = []
    for k in (0, 17, 34, 51):
        before, first = row[k - 1], row[k]
        bounds.append((before.end + ((first.start - before.end) % 360) / 2) % 360)
    slots, contents = [], []
    for ring, items in rings.items():
        for item in items:
            slots.append(Slot(ring, item.start, item.end, quarter_of(arc_middle(item.start, item.end), bounds)))
            contents.append(Content(item.text, item.kind in ("mark", "sign"), flatten(item.units)))
    for item in sources.wheel.centre():
        slots.append(Slot(0, item.start, item.end, 0))
        contents.append(Content(item.text, False, flatten(item.units)))
    text, angle, _ = f57v_drawing.OUTSIDE
    slots.append(Slot(0, float(angle), float(angle), 0))
    contents.append(Content(text, False, flatten(sources.CANON.units(text))))
    return Wheel(slots, contents, list(range(len(contents))))


def flatten(units) -> tuple[tuple[str, ...], ...]:
    return tuple(dict.fromkeys(tuple(u for alternative in combo for u in alternative) for combo in itertools.product(*units)))


def arc_middle(start: float, end: float) -> float:
    return (start + ((end - start) % 360) / 2) % 360


def quarter_of(angle: float, bounds: list[float]) -> int:
    for q in range(4):
        lo, hi = bounds[q], bounds[(q + 1) % 4]
        if (angle - lo) % 360 < (hi - lo) % 360:
            return q + 1
    raise ValueError(f"angle {angle} in no quarter")


def overlap(a: Slot, b: Slot) -> float:
    """Degrees two arcs share (0 when apart)."""
    la, lb = (a.end - a.start) % 360, (b.end - b.start) % 360
    best = 0.0
    for shift in (-360, 0, 360):
        lo = max(a.start, b.start + shift)
        hi = min(a.start + la, b.start + shift + lb)
        best = max(best, hi - lo)
    return best


def clockwise(a: float, b: float) -> float:
    d = (b - a) % 360
    return d - 360 if d > 180 else d


@dataclass(frozen=True)
class Slot:
    """A place of the wheel: the ring (0 the centre and the word outside), its arc, its quarter of the row (0 none)."""

    ring: int
    start: float
    end: float
    quarter: int


@dataclass(frozen=True)
class Content:
    """What stands at a place: the text, whether every piece of it is a letter (a mark, a numbered sign), its readings in units."""

    text: str
    letterlike: bool
    readings: tuple[tuple[str, ...], ...]


class Wheel:
    """The places and what stands at each (assignment[slot] = index of its content); a null deals rings 1 to 4 anew."""

    def __init__(self, slots: list[Slot], contents: list[Content], assignment: list[int]) -> None:
        self.slots = slots
        self.contents = contents
        self.assignment = assignment
        self.ring_slots = [k for k, s in enumerate(slots) if s.ring in (1, 2, 3, 4)]
        self.partners = {(k, o): self.compute_partner(k, o) for k in self.ring_slots for o in (1, 2, 3, 4)}
        self.item_tables = [piece_table(c) for c in contents]

    def dealt(self, rng: np.random.Generator) -> Wheel:
        out = Wheel.__new__(Wheel)
        out.slots, out.contents, out.ring_slots, out.partners, out.item_tables = self.slots, self.contents, self.ring_slots, self.partners, self.item_tables
        assignment = list(self.assignment)
        moved = [assignment[k] for k in self.ring_slots]
        rng.shuffle(moved)
        for k, c in zip(self.ring_slots, moved):
            assignment[k] = c
        out.assignment = assignment
        return out

    def content_at(self, slot: int) -> Content:
        return self.contents[self.assignment[slot]]

    def places(self, ring: int | None = None, quarter: int | None = None) -> list[int]:
        return [k for k in self.ring_slots if (ring is None or self.slots[k].ring == ring) and (quarter is None or self.slots[k].quarter == quarter)]

    def partner(self, slot: int, ring: int) -> int:
        return self.partners[(slot, ring)]

    def compute_partner(self, slot: int, ring: int) -> int:
        """The place of `ring` on the same ray: the one sharing most of the arc, else the nearest by middle."""
        a = self.slots[slot]
        if a.ring == ring:
            return slot
        others = [k for k in self.ring_slots if self.slots[k].ring == ring]
        shared = max(others, key=lambda k: overlap(a, self.slots[k]))
        if overlap(a, self.slots[shared]) > 0:
            return shared
        mid = arc_middle(a.start, a.end)
        return min(others, key=lambda k: abs(clockwise(mid, arc_middle(self.slots[k].start, self.slots[k].end))))

    def state_weights(self, variant: str) -> np.ndarray:
        """(states, places): how the state picks a place, each row summing to 1."""
        n = len(self.slots)
        if variant == "A":
            w = np.array([[self.slots[k].ring == r for k in range(n)] for r in (1, 2, 3, 4)], dtype=float)
        elif variant == "A5":
            w = np.array([[self.slots[k].ring == r for k in range(n)] for r in (1, 2, 3, 4, 0)], dtype=float)
        elif variant == "B":
            w = np.array([[self.slots[k].ring and self.slots[k].quarter == q for k in range(n)] for q in (1, 2, 3, 4)], dtype=float)
        elif variant == "C":
            w = np.array([[self.slots[k].ring == r and self.slots[k].quarter == q for k in range(n)] for q in (1, 2, 3, 4) for r in (1, 2, 3, 4)], dtype=float)
        else:
            w = np.zeros((16, n))
            for i, o in itertools.product((1, 2, 3, 4), repeat=2):
                inputs = [k for k in self.ring_slots if self.slots[k].ring == i]
                for k in inputs:
                    w[(i - 1) * 4 + (o - 1), self.partners[(k, o)]] += 1 / len(inputs)
        return w / w.sum(axis=1, keepdims=True)

    def piece_tables(self, weights: np.ndarray) -> dict[tuple[str, ...], np.ndarray]:
        """P(piece, kind | state) for every piece: (kind weights, kinds, states)."""
        out: dict[tuple[str, ...], np.ndarray] = {}
        for slot in range(len(self.slots)):
            column = weights[:, slot]
            if not column.any():
                continue

            for piece, table in self.item_tables[self.assignment[slot]].items():
                add = table[:, :, None] * column[None, None, :]
                if piece in out:
                    out[piece] += add
                else:
                    out[piece] = add.copy()
        return out

    def explain(self, readings, weights: np.ndarray, state: int, setting: tuple[int, int, int]) -> str:
        """The likeliest decomposition of a word at a state: pieces, their kind, the item they come from."""
        k, c_index, _ = setting
        c = CONTINUE[c_index]
        best = None
        for units in readings:
            n = len(units)
            f: list = [None] * (n + 1)
            f[0] = (0.0, [])
            for i in range(n):
                if f[i] is None:
                    continue

                for j in range(i + 1, n + 1):
                    found = self.best_place(units[i:j], weights, state, k)
                    if found is None:
                        continue

                    p, label = found
                    score = f[i][0] + math.log(p) + (math.log(c) if i else 0.0)
                    if f[j] is None or score > f[j][0]:
                        f[j] = (score, f[i][1] + [label])
            if f[n] is not None and (best is None or f[n][0] > best[0]):
                best = f[n]
        return "escape (not composable here)" if best is None else " + ".join(best[1])

    def best_place(self, piece: tuple[str, ...], weights: np.ndarray, state: int, k: int) -> tuple[float, str] | None:
        best = None
        for slot in range(len(self.slots)):
            w = weights[state, slot]
            if not w:
                continue

            table = self.item_tables[self.assignment[slot]].get(piece)
            if table is None:
                continue

            kind = int(table[k].argmax())
            p = float(w * table[k].sum())
            if best is None or p > best[0]:
                content = self.contents[self.assignment[slot]]
                best = (p, f"`{render(piece)}` {KINDS[kind]} of `{content.text}` (ring {self.slots[slot].ring}, q{self.slots[slot].quarter})")
        return best


def piece_table(content: Content) -> dict[tuple[str, ...], np.ndarray]:
    """P(piece, kind | this item) for every kind-weight setting: (settings, kinds), summed over the readings of the item."""
    out: dict[tuple[str, ...], np.ndarray] = {}
    settings = np.array(list(KIND_WEIGHTS.values()))
    share = 1 / len(content.readings)
    for units in content.readings:
        spans: dict[int, list[tuple[str, ...]]] = {k: [] for k in range(len(KINDS))}
        n = len(units)
        for i in range(n):
            for j in range(i + 1, n + 1):
                spans[span_kind(content, i, j, n)].append(units[i:j])
        available = np.array([bool(spans[k]) for k in range(len(KINDS))])
        kind_share = settings * available[None, :]
        kind_share /= kind_share.sum(axis=1, keepdims=True)
        for k, pieces in spans.items():
            for piece in pieces:
                table = out.setdefault(piece, np.zeros((len(KIND_WEIGHTS), len(KINDS))))
                table[:, k] += share * kind_share[:, k] / len(pieces)
    return out


def span_kind(content: Content, i: int, j: int, n: int) -> int:
    if content.letterlike:
        return 3
    if i == 0 and j == n:
        return 0
    if j - i == 1:
        return 3
    if i == 0 or j == n:
        return 1
    return 2


@dataclass
class Corpus:
    """Lines of word types (every type all its readings), the page of every line, and the folds."""

    name: str
    types: list[tuple[tuple[str, ...], ...]]
    lines: list[list[int]]
    pages: list[str]
    folds: list[int] = field(default_factory=list)

    @classmethod
    def of(cls, name: str, lines: list[list[tuple]], pages: list[str]) -> Corpus:
        index: dict[tuple, int] = {}
        ids = [[index.setdefault(w, len(index)) for w in line] for line in lines]
        corpus = cls(name, list(index), ids, pages)
        order = list(dict.fromkeys(pages))
        if len(order) > 1:
            corpus.folds = [order.index(p) % 2 for p in pages]
        else:
            corpus.folds = [k % 2 for k in range(len(lines))]
        return corpus

    def n_words(self) -> int:
        return sum(len(line) for line in self.lines)

    def all_lines(self) -> list[int]:
        return list(range(len(self.lines)))

    def all_lines_ids(self) -> list[list[int]]:
        return self.lines

    def fold_lines(self, fold: int) -> list[int]:
        return [k for k, f in enumerate(self.folds) if f == fold]

    def fold_tokens(self) -> tuple[np.ndarray, np.ndarray]:
        out = ([], [])
        for line, f in zip(self.lines, self.folds):
            out[f].extend(line)
        return np.array(out[0]), np.array(out[1])

    def batch(self, emission: np.ndarray, which: list[int]) -> Batch:
        lines = [self.lines[k] for k in which]
        length = max(len(line) for line in lines)
        e = np.ones((len(lines), length, emission.shape[1]))
        m = np.zeros((len(lines), length), dtype=bool)
        for k, line in enumerate(lines):
            e[k, : len(line)] = emission[line]
            m[k, : len(line)] = True
        return Batch(e, m, [len(line) for line in lines], sum(len(line) for line in lines))

    def background(self) -> np.ndarray:
        """P(word) of the escape: units i.i.d. by their share in the text, geometric length; summed over readings."""
        counts = Counter(self.token_counts())
        units, lengths = Counter(), []
        for t, n in counts.items():
            readings = self.types[t]
            for units_ in readings:
                for u in units_:
                    units[u] += n / len(readings)
                lengths.append(len(units_))
        total = sum(units.values())
        p_stop = 1 / statistics.fmean(lengths)
        out = np.zeros(len(self.types))
        for t, readings in enumerate(self.types):
            out[t] = sum(math.prod(units[u] / total for u in r) * (1 - p_stop) ** (len(r) - 1) * p_stop for r in readings)
        return out

    def token_counts(self) -> list[int]:
        return [t for line in self.lines for t in line]

    def shuffled(self, rng: np.random.Generator) -> Corpus:
        lines = [list(rng.permutation(line)) for line in self.lines]
        return Corpus(self.name + " shuffled", self.types, [[int(t) for t in line] for line in lines], self.pages, self.folds)


@dataclass
class Batch:
    emission: np.ndarray
    mask: np.ndarray
    lengths: list[int]
    words: int


@dataclass
class Model:
    pi: np.ndarray
    transition: np.ndarray
    xi: np.ndarray
    ll: float


class Moves:
    """
    The transitions of a state made of components (4,) or (4, 4): each component free, staying with p, or masked
    by a graph (learned weights on the allowed edges); the transition of the state is their product.
    """

    def __init__(self, shape: tuple[int, ...], kinds: tuple) -> None:
        self.shape = shape
        self.kinds = kinds
        self.n_states = math.prod(shape)
        self.components = [self.initial_component(n, kind) for n, kind in zip(shape, kinds)]

    def initial_component(self, n: int, kind) -> np.ndarray:
        if kind == "stay":
            return stay_matrix(n, 0.5)
        if kind == "free":
            return np.full((n, n), 1 / n)
        mask = kind[1]
        return mask / mask.sum(axis=1, keepdims=True)

    def initial(self) -> np.ndarray:
        return self.product(self.components)

    def product(self, components: list[np.ndarray]) -> np.ndarray:
        out = components[0]
        for c in components[1:]:
            out = np.kron(out, c)
        return out

    def update(self, xi: np.ndarray) -> np.ndarray:
        components = []
        for comp, (n, kind) in enumerate(zip(self.shape, self.kinds)):
            counts = component_counts(xi, self.shape, comp)
            if kind == "stay":
                components.append(stay_matrix(n, float(np.trace(counts) / counts.sum())))
                continue

            mask = np.ones((n, n), dtype=bool) if kind == "free" else kind[1]
            m = (counts + SMOOTH) * mask
            components.append(m / m.sum(axis=1, keepdims=True))
        return self.product(components)

    def parameters(self) -> int:
        k = self.n_states - 1
        for n, kind in zip(self.shape, self.kinds):
            if kind == "stay":
                k += 1
            elif kind == "free":
                k += n * (n - 1)
            else:
                k += int((kind[1].sum(axis=1) - 1).sum())
        return k


def stay_matrix(n: int, p: float) -> np.ndarray:
    p = min(max(p, 1e-6), 1 - 1e-6)
    return np.full((n, n), (1 - p) / (n - 1)) + np.eye(n) * (p - (1 - p) / (n - 1))


@dataclass
class VariantFit:
    variant: str
    setting: tuple[int, int, int]
    ll: float = math.nan
    model: Model | None = None
    masses: dict = field(default_factory=dict)
    graph_best: tuple[str, float] = ("", math.nan)
    graph_pct: float = math.nan
    viterbi: list[list[int]] = field(default_factory=list)
    run: float = math.nan
    shares: dict = field(default_factory=dict)
    moves: dict = field(default_factory=dict)


if __name__ == "__main__":
    main()
