"""
Reverse search for three labels on one path of the rosettes (RemoteFox 26 Oct 2026: "ytedar above, ddss{sh}x
under it and daldas under that, on the same path; the strangest thing, something must be reversible from it";
"where did the x come out of the wheel and why, and why the doubled letters"): which Latin plain text would the
wheel f57v give them under one setting and a human step?

Words     his reading: ytedar (fRos.13), ddss{sh}x (fRos.14, ZL [d:?]dsschx; the last sign x), daldas (fRos 2:13,
          ZL daldar). Units are the EVA glyphs with sh as one unit.
Machine   every unit is an element of the wheel: a mark of rings 1, 3, 4 (a single glyph item), a sign of the row,
          or a whole item whose text is a span of units (ar, dar, dal ...). The element stands on a ray; the row
          place under that ray (tolerance TOL places) names the plain letter: the alphabet of 17 letters
          (geo_readback.LETTERS17) laid on the row from an origin place in one of two directions. Rings 3 and 4
          turn together by sigma places (discs 12|34, his bet); rings 1 and 2 stand. Steps after every unit
          (his human moves): none, one place either way, a quarter either way, or the beak aligned with the
          previous plain letter's place. The path: one setting for the three labels, with the step carried on
          across them (one line).
Doubles   mode "same": a sign that repeats in a word is taken from the same element of the wheel every time (the
          scribe copies the same mark), so dd under step 0 is a doubled plain letter and under step k two letters
          k places apart on the row (RemoteFox); mode "free": every occurrence may come from any element (the
          atlas's way). Both are run; "same" is the reading his argument asks for.
Score     log2 P(plain) under the Latin bigram of 17 classes (geo_readback.LatinModel, box.sources.corpora),
          the best plain text by Viterbi over the candidate letters of every unit, for all 34 alphabets at once;
          per word the maximum over settings and steps; for the path the sum over the three words under one
          setting and step.
Null      (a) NULL_LABELS random labels of the rosettes with the same unit lengths (random triples for the path),
          (b) NULL_SHUFFLES deals of the words' units; the same search. A word or the path counts only above the
          largest null score (printed), the box's z beside.
Eyes      the TOP best (setting, step, segmentation, plain text, score) of every word and of the path; for the
          best five where every sign was taken (ring, angle, row place, plain letter), which plain letters would
          write x under that setting, and what the doubles say; the Roman-numeral reading of the signs as a note.
Limits    one disc setting (rings 1 and 2 fixed); the quarter of the row is not read (the letter is the place
          mod 17); no slips; words only as marks and whole items, no halves cut by a thread.
Prediction (written before the run) the path inside the nulls in both modes; single words too (six letters
          against 68 x 34 x 6 settings give any six-letter word a Latin-looking reading); if anything is above, it
          is the path under one setting in mode "same", not a word in mode "free".
Changes   30 Oct 2026 (battery, phase 3a): the null labels from the battery's setting (the transcription; the three
          words are fixed EVA cut here, so the alphabet profile does not reach them); the nulls of every word and
          mode from their own stream (box.control streams="row"; before, one stream through all of them). The
          battery runs both modes, the words and the path.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/popisky/rosette_path_reverse.py > rosette_path_reverse_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import random
import itertools
import numpy as np
from box.plaintext import latin17
from dataclasses import dataclass
from collections import Counter

from box import report
from box import result
from box import control
from box import sources
from box.sources import wheel as W

COST = "heavy"
ALPHABET_AWARE = False
SEED = 2611
TOL = 1
TOP = 20
NULL_LABELS = 40
NULL_SHUFFLES = 40
WORDS = {"ytedar": ["y", "t", "e", "d", "a", "r"], "ddss{sh}x": ["d", "d", "s", "s", "sh", "x"], "daldas": ["d", "a", "l", "d", "a", "s"]}
PATH = ("ytedar", "ddss{sh}x", "daldas")
STEPS = {"none": 0, "+1": 1, "-1": -1, "+quarter": 17, "-quarter": -17, "align": None}
MODES = ("same", "free")
CLICK = 360 / 68
ROMAN = {"d": 500, "x": 10, "l": 50, "m": 1000, "i": 1, "v": 5}
UNIT = re.compile(r"sh|ch|@\d+;|[a-z]")
NEG = -1e9
RULE = control.Rule(
    holds="excess > 0",
    checks=(),
    power=None,
    show=("value", "null max", "excess", "z", "plain", "setting"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\n\nRun from")[0],
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)


def main() -> None:
    args = parse_args()
    measure_all(sources.using(), args.modes, [name for name in WORDS if not args.words or name in args.words], args.path, args.nulls)


def run(setting: sources.Sources) -> result.Result:
    """The battery: both modes, the three words and the path; per row the best score, the null maximum and z."""
    control_run, verdict, banner = measure_all(setting, list(MODES), list(WORDS), True, NULL_LABELS)
    numbers = []
    said = []
    for mode in MODES:
        for name in (*WORDS, "path"):
            row = f"{name} [{mode}]"
            excess, z = result.row_value(control_run, row, "excess"), result.row_value(control_run, row, "z")
            numbers += [
                result.Number(f"best {name} {mode}", result.row_value(control_run, row, "value"), "bitu", f"nejlepší latinský text, `{name}`, {mode}"),
                result.Number(f"excess {name} {mode}", excess, "bitu", f"nad maximem nuly, `{name}`, {mode}"),
                result.Number(f"z {name} {mode}", z, "", f"z, `{name}`, {mode}"),
            ]
            said.append(f"`{name}` {mode} {result.czech(excess)} (z {result.czech(z)})")
    return result.Result(
        name="rosette_path_reverse",
        title="Obrácené hledání: tři popisky na jedné cestě růžic",
        question="Dá kolo f57v popiskům `ytedar`, `ddss{sh}x`, `daldas` (jedna cesta mapy růžic) pod jedním nastavením a lidským krokem latinský otevřený text líp než náhodným popiskům?",
        sentence="Nejlepší latinský text (bigram, bity) minus maximum nul: " + "; ".join(said) + ".",
        numbers=tuple(numbers),
        null=f"(a) {NULL_LABELS} náhodných popisků růžic stejné délky, (b) {NULL_SHUFFLES} zamíchání jednotek slova; stejné hledání",
        check=result.Check(None, "žádná zasazená cesta; bez síly, verdikt nanejvýš slabé."),
        verdict=result.from_control(verdict.word),
        reads="tři slova pevně v EVA (jeho čtení ze skenu), jednotky EVA se `sh` jako jednou jednotkou (profil abecedy se neuplatní); nula z popisků fRos",
        banner=banner,
    )


def measure_all(setting: sources.Sources, modes: list[str], chosen: list[str], with_path: bool, nulls: int) -> tuple[control.Control, control.Verdict, str]:
    wheel = Wheel.load()
    lm = latin17.LatinModel.trained(latin17.PLANT_TEXT)
    labels = rosette_labels(setting)
    run = control.Control("rosette_path_reverse", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(labels[0])
    print(run.header(banner))
    print(f"wheel elements {len(wheel.elements)} (marks and items of rings 1, 3, 4; row signs), settings sigma 68 x alphabet 34 x steps {len(STEPS)}, modes {modes}; rosette labels {len(labels)}; nulls {nulls} labels + {nulls} deals; words {chosen}{' + path' if with_path else ''}")
    progress = report.Progress(report.job_name(), total=len(modes) * (len(chosen) + int(with_path)) * (2 + 2 * nulls), part="search", unit="search")
    for mode in modes:
        for name in chosen:
            units = WORDS[name]
            row = run.manuscript(f"{name} [{mode}]", (wheel, lm, [units], mode))
            progress.advance(1, f"{name} {mode}")
            rng = run.stream("null", row.name)
            texts = [(wheel, lm, [random_units(labels, len(units), rng, wheel)], mode) for _ in range(nulls)] + [(wheel, lm, [dealt(units, rng)], mode) for _ in range(nulls)]
            null(run, row, texts, progress, f"{name} {mode} null")
            print(table(f"{name} [{mode}]", row, wheel, lm, [units], mode), flush=True)
            progress.advance(1, f"{name} {mode} eyes")
        if with_path:
            path = [WORDS[w] for w in PATH]
            row = run.manuscript(f"path [{mode}]", (wheel, lm, path, mode))
            progress.advance(1, f"path {mode}")
            rng = run.stream("null", row.name)
            texts = [(wheel, lm, [random_units(labels, len(u), rng, wheel) for u in path], mode) for _ in range(nulls)] + [(wheel, lm, [dealt(u, rng) for u in path], mode) for _ in range(nulls)]
            null(run, row, texts, progress, f"path {mode} null")
            print(table(f"path {' > '.join(PATH)} [{mode}]", row, wheel, lm, path, mode), flush=True)
            progress.advance(1, f"path {mode} eyes")
    print(roman_note())
    verdict = run.verdict()
    print(run.report(verdict))
    progress.finish()
    return run, verdict, banner


def parse_args():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--modes", nargs="+", default=list(MODES), choices=MODES)
    parser.add_argument("--words", nargs="*", default=None, choices=list(WORDS), help="which words (default all); an empty list = none")
    parser.add_argument("--path", action="store_true", default=False, help="the three labels as one path under one setting")
    parser.add_argument("--nulls", type=int, default=NULL_LABELS, help="draws per null family (labels, deals)")
    return parser.parse_args()


def null(run: control.Control, row, texts: list, progress: report.Progress, what: str) -> None:
    """The box's null (mean, sd, z) and the largest null score, each null text searched once."""
    scores = []
    for data in texts:
        scores.append(float(measure(data, None)["value"]))
        progress.advance(1, what)
    row.values.update({"null mean": sum(scores) / len(scores), "null sd": float(np.std(scores, ddof=1)), "null draws": len(scores)})
    row.values["z"] = (float(row.values["value"]) - row.values["null mean"]) / row.values["null sd"] if row.values["null sd"] else float("nan")
    row.values["null max"] = max(scores)
    row.values["excess"] = float(row.values["value"]) - max(scores)


def measure(data, rng) -> dict:
    wheel, lm, words, mode = data
    top = search(wheel, lm, words, mode)[0]
    return {"value": top.score, "plain": " ".join(top.plain), "setting": top.describe()}


@dataclass(frozen=True)
class Element:
    text: str
    ring: int
    angle: float
    places: tuple[int, ...]


@dataclass
class Wheel:
    elements: list[Element]
    row_starts: np.ndarray
    by_text: dict[str, list[Element]]

    @classmethod
    def load(cls) -> Wheel:
        rings = W.rings()
        row = W.row()
        starts = np.array([item.start % 360 for item in row])
        elements = [Element(item.text.replace("'", ""), 2, (item.start + item.end) / 2 % 360, (k,)) for k, item in enumerate(row)]
        for r in (1, 3, 4):
            for item in rings[r]:
                elements.append(Element(item.text.replace("'", ""), r, ((item.start + item.end) / 2) % 360, ()))
        by_text: dict[str, list[Element]] = {}
        for e in elements:
            by_text.setdefault(e.text, []).append(e)
        return cls(elements, starts, by_text)

    def place(self, angle: float) -> int:
        a = angle % 360
        later = np.nonzero(self.row_starts <= a)[0]
        return int(later[-1]) if len(later) else 67

    def places_of(self, element: Element, sigma: int) -> tuple[int, ...]:
        if element.ring == 2:
            return element.places
        p = self.place(element.angle - (sigma * CLICK if element.ring in (3, 4) else 0))
        return tuple((p + d) % 68 for d in range(-TOL, TOL + 1))


Trace = tuple[str, int, float, int, str]


@dataclass(frozen=True)
class Candidate:
    score: float
    plain: tuple[str, ...]
    sigma: int
    origin: int
    direction: int
    step: str
    segments: tuple
    trace: tuple[Trace, ...] = ()

    def describe(self) -> str:
        return f"sigma {self.sigma} origin {latin17.LETTERS17[self.origin]} dir {'cw' if self.direction == 1 else 'ccw'} step {self.step} | " + " | ".join("+".join("".join(piece) for piece in word) for word in self.segments)

    def where(self) -> str:
        return "; ".join(f"{text}<-{'row' if ring == 2 else 'ring ' + str(ring)} {angle:.0f}° place {place % 17 + 1}{'/q' + str(place // 17 + 1) if ring != 2 else ''}={letter}" for text, ring, angle, place, letter in self.trace)


def segmentations(wheel: Wheel, units: list[str]) -> list[tuple[tuple[str, ...], ...]]:
    out = []

    def rec(at: int, done: list) -> None:
        if at == len(units):
            out.append(tuple(done))
            return
        for stop in range(at + 1, len(units) + 1):
            if "".join(units[at:stop]) in wheel.by_text:
                rec(stop, done + [tuple(units[at:stop])])

    rec(0, [])
    return out


def assignments(wheel: Wheel, seg: tuple, mode: str) -> list[dict[str, Element | None]]:
    """Mode same: one element per repeated text (every choice); mode free: no constraint."""
    counts = Counter("".join(span) for span in seg)
    repeated = [text for text, n in counts.items() if n >= 2]
    if mode == "free" or not repeated:
        return [{}]
    return [dict(zip(repeated, choice)) for choice in itertools.product(*(wheel.by_text[t] for t in repeated))]


def search(wheel: Wheel, lm: latin17.LatinModel, words: list[list[str]], mode: str, top: int = TOP) -> list[Candidate]:
    """The best candidates over settings and steps: one setting and step for all the words, the step carried across them."""
    segs = [segmentations(wheel, u) for u in words]
    found: list[Candidate] = []
    for sigma in range(68):
        for step_name, step in STEPS.items():
            totals = np.zeros(34)
            parts: list[list] = [[] for _ in range(34)]
            t = 0
            for word, options in zip(words, segs):
                if not options:
                    totals[:] = NEG
                    break
                best_word = [None] * 34
                for seg in options:
                    for fixed in assignments(wheel, seg, mode):
                        for a, result in enumerate(best_over_alphabets(wheel, lm, seg, sigma, step, t, fixed)):
                            if result is not None and (best_word[a] is None or result[0] > best_word[a][0]):
                                best_word[a] = result + (seg,)
                for a in range(34):
                    if best_word[a] is None:
                        totals[a] = NEG
                    elif totals[a] > NEG:
                        totals[a] += best_word[a][0]
                        parts[a].append(best_word[a])
                t += len(options[0])
            for a in range(34):
                if totals[a] > NEG / 2:
                    origin, direction = a % 17, 1 if a < 17 else -1
                    found.append(Candidate(float(totals[a]), tuple(p[1] for p in parts[a]), sigma, origin, direction, step_name, tuple(p[3] for p in parts[a]), tuple(tr for p in parts[a] for tr in p[2])))
    found.sort(key=lambda c: -c.score)
    return found[:top]


def best_over_alphabets(wheel: Wheel, lm: latin17.LatinModel, seg: tuple, sigma: int, step: int | None, t0: int, fixed: dict) -> list:
    """For every alphabet (origin, direction): the best plain text of one word, as (score, plain, trace) or None."""
    if step is None:
        return best_align(wheel, lm, seg, sigma, fixed)
    cands: list[list[tuple[int, Element]]] = []
    for k, span in enumerate(seg):
        text = "".join(span)
        elements = [fixed[text]] if text in fixed else wheel.by_text[text]
        turn = (sigma + step * (t0 + k)) % 68
        cands.append([(p, e) for e in elements for p in wheel.places_of(e, turn)])
    out = []
    for a in range(34):
        origin, direction = a % 17, 1 if a < 17 else -1
        letters = [{((p % 17) - origin) * direction % 17: (p, e) for p, e in c} for c in cands]
        out.append(viterbi(lm, seg, letters))
    return out


def viterbi(lm: latin17.LatinModel, seg: tuple, letters: list[dict[int, tuple[int, Element]]]):
    n = len(seg)
    score = np.full(17, NEG)
    for letter in letters[0]:
        score[letter] = lm.unigram[letter]
    back = np.zeros((n, 17), dtype=int)
    for k in range(1, n):
        mask = np.full(17, NEG)
        for letter in letters[k]:
            mask[letter] = 0.0
        total = score[:, None] + lm.bigram
        back[k] = total.argmax(0)
        score = total.max(0) + mask
    if score.max() <= NEG / 2:
        return None
    last = int(score.argmax())
    plain = [last]
    for k in range(n - 1, 0, -1):
        plain.append(int(back[k][plain[-1]]))
    plain.reverse()
    trace = tuple(("".join(seg[k]), letters[k][c][1].ring, letters[k][c][1].angle, letters[k][c][0], latin17.LETTERS17[c]) for k, c in enumerate(plain))
    return float(score[last]), "".join(latin17.LETTERS17[c] for c in plain), trace


def best_align(wheel: Wheel, lm: latin17.LatinModel, seg: tuple, sigma: int, fixed: dict) -> list:
    """The beak aligned with the previous letter's place after every piece: the state is the place of the last letter."""
    out = []
    for a in range(34):
        origin, direction = a % 17, 1 if a < 17 else -1
        states: dict[tuple[int, int], tuple[float, list[int], list[Trace]]] = {}
        for k, span in enumerate(seg):
            text = "".join(span)
            elements = [fixed[text]] if text in fixed else wheel.by_text[text]
            new: dict[tuple[int, int], tuple[float, list[int], list[Trace]]] = {}
            previous = states.items() if k else [((None, sigma), (0.0, [], []))]
            for (prev_letter, prev_place), (score, plain, trace) in previous:
                for e in elements:
                    for p in wheel.places_of(e, prev_place):
                        letter = ((p % 17) - origin) * direction % 17
                        gain = float(lm.unigram[letter] if prev_letter is None else lm.bigram[prev_letter, letter])
                        cand = (score + gain, plain + [letter], trace + [(text, e.ring, e.angle, p, latin17.LETTERS17[letter])])
                        if (letter, p) not in new or cand[0] > new[(letter, p)][0]:
                            new[(letter, p)] = cand
            states = new
            if not states:
                break
        if not states:
            out.append(None)
            continue
        score, plain, trace = max(states.values(), key=lambda v: v[0])
        out.append((score, "".join(latin17.LETTERS17[c] for c in plain), tuple(trace)))
    return out


def rosette_labels(setting: sources.Sources) -> list:
    text = setting.pages(kind="L", layers=("noise",))
    return [w for w in text.words() if w.page == "fRos"]


def random_units(labels: list, n: int, rng: random.Random, wheel: Wheel) -> list[str]:
    """Units of a random rosette label of n units that the wheel can cut into elements (else n random rosette units)."""
    same = [UNIT.findall(w.written) for w in labels if len(UNIT.findall(w.written)) == n]
    same = [u for u in same if segmentations(wheel, u)]
    pool = [u for w in labels for u in UNIT.findall(w.written) if u in wheel.by_text]
    return list(rng.choice(same)) if same else [rng.choice(pool) for _ in range(n)]


def dealt(units: list[str], rng: random.Random) -> list[str]:
    out = list(units)
    rng.shuffle(out)
    return out


def table(name: str, row, wheel: Wheel, lm: latin17.LatinModel, words: list[list[str]], mode: str) -> str:
    v = row.values
    lines = [f"\n{name}: best {v['value']:.1f} bits, null max {v['null max']:.1f}, excess {v['excess']:+.1f}, z {v['z']:+.1f} (null mean {v['null mean']:.1f}, sd {v['null sd']:.1f})", f"  {'bits':>7}  plain                    setting"]
    best = search(wheel, lm, words, mode)
    for c in best:
        lines.append(f"  {c.score:7.1f}  {' '.join(c.plain):24} {c.describe()}")
    lines.append("  where every sign was taken, best five (sign<-ring angle place/quarter=plain letter):")
    for c in best[:5]:
        lines.append(f"    {' '.join(c.plain)}: {c.where()}")
        lines.append(f"      {x_note(wheel, c)}")
    return "\n".join(lines)


def x_note(wheel: Wheel, c: Candidate) -> str:
    xs = [f"{latin17.LETTERS17[((p % 17) - c.origin) * c.direction % 17]} (ring {e.ring} {e.angle:.0f}°)" for e in wheel.by_text.get("x", []) for p in wheel.places_of(e, c.sigma)]
    out = ["x under this setting would stand for " + ", ".join(dict.fromkeys(xs))]
    pairs = [(a, b) for (ta, _, _, _, a), (tb, _, _, _, b) in zip(c.trace, c.trace[1:]) if ta == tb]
    if pairs:
        out.append("doubles = plain " + ", ".join(f"{a}{b}" for a, b in pairs) + f" (step {c.step})")
    return "; ".join(out)


def roman_note() -> str:
    out = ["\nRoman-numeral reading (his idea; a note, no claim): d x l m as D X L M, other signs are not numerals:"]
    for name, units in WORDS.items():
        values = [ROMAN.get(u) for u in units]
        out.append(f"  {name:10} -> {' '.join(str(x) if x else '?' for x in values)}" + (f" = {sum(x for x in values if x)} with the unknown signs dropped" if any(values) else ""))
    return "\n".join(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
