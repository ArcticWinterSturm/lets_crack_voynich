"""
Known-text attack on the labels of the rosettes map (fRos; RemoteFox 26 Oct 2026): a medieval map carries a known
vocabulary (winds, directions, sun and moon, castles), and if all its labels share one key ("where would one set
it in three letters"), one setting of the wheel f57v must write many of them from that vocabulary at once.

Machine   as rosette_path_reverse: every piece of a label is an element of the wheel (a mark of rings 1, 3, 4, a
          row sign, or a whole item whose text is a span of units); the row place under the element (tolerance
          TOL, rings 3 and 4 turned by sigma clicks) is the plain letter under the alphabet (origin 17 x direction
          2); after every piece the turn steps by none, one click either way or a quarter either way. Mode same:
          a repeated piece text comes from one element. Setting = sigma 68 x step 5 x alphabet 34 = 11 560.
          Units by the canon: ch = e e, a bench with a sign = e sign e, sh as the wheel's own mark, a-family whole.
          Labels from ZL with every alternative spelling ([a:b] both), uncertain ones kept; RemoteFox's readings
          from the scan (26 Oct 2026) in place of ZL at fRos.14 ddss{sh}x, fRos.112 opa{sh}efchdy, fRos.114 o
          dar aiind (his "o d ar aiin d", cut into words as ZL does; aiird and aiisd his alternatives; HIS_READINGS). Labels the wheel cannot cut (ain, q, h, z, rare glyphs) are out and listed.
Candidates (registered before the run) directions oriens occidens septentrio meridies; winds aquilo boreas
          subsolanus vulturnus eurus euroauster auster notus africus libonotus favonius zephyrus corus caurus
          circius; bodies sol luna stella stellae sidus sidera caelum firmamentum; elements ignis aer aqua terra;
          seasons ver aestas autumnus hiems; planets saturnus iuppiter mars venus mercurius; the map castrum
          castellum civitas urbs turris mons mare flumen porta via murus pons insula fons domus templum; the
          Italian wind rose tramontana greco levante scirocco ostro libeccio ponente maestro sole vento torre.
          Folded to the 17 row letters as geo_readback (j y i, u v w, c k q, s x z, f p). A short label (body of
          1 or 2 pieces) is 1 or 2 plain letters: every letter and every pair is its candidate list (exhaustive).
Step 0    feasibility of ddss{sh}x (RemoteFox: "the most suspicious one, it says a lot about the wheel"): at
          which (sigma, step) does the wheel write it at all, from any plaintext, and how many plaintexts; the
          alphabet is a bijection and does not matter. Against other pages' labels of the same shape (6 units,
          AABBCD) and random 6-unit labels. Projection: the best setting of A among the feasible ones.
A         one key for the map: for every setting, the number of labels (body 3+ pieces) written exactly from a
          candidate (same mode); statistic = the maximum over settings. Second level: the maximum within one
          ZL group (one circle). Near hits (one wrong position, 5+ pieces, free mode) beside.
B         the key is the first sign: the first unit sets the turn (sigma + its row place), the rest is the body.
Null      (a) random Latin words of the corpus in place of the candidates, as many of every length, NULL_DRAWS
          times; (b) labels of other pages of the same lengths in place of the map's labels, NULL_DRAWS times.
          The verdict's excess = the map's maximum minus the larger null maximum (over draws).
Eyes      the best setting: every label it writes, the candidate, where on the wheel every piece came from; the
          readings of the short labels under it by ZL group; the same for the best null draw.
Changes   After the first run (registered machine: the best setting writes 67 labels, the nulls 67 and 81; every
          setting writes 4+; ddss{sh}x feasible at all 340 (sigma, step) from 66 000 plaintexts each): the test
          has no power under that machine. Two tighter machines added as post hoc rows, not in the verdict:
          tolerance 0; tolerance 0 with the row element alone for a sign the row carries (marks only for what
          the row lacks: s, sh, a-family, items). The fix of the projection (it read the feasible set from the
          short labels, 0 instead of 340), the clock lines and the count (a label with a short and a long
          segmentation had its exhaustive 1-2 letter "candidates" counted as hits on both sides) are code fixes.
          After the merge (controller, RemoteFox's older idea): ddss{sh}x as a Roman numeral under the strict
          machine, post hoc, against random six-unit labels (roman()).
          30 Oct 2026 (battery, phase 3a): the labels from the battery's setting (the transcription; the labels are
          cut into units from the written EVA by BENCHES here, the alphabet profile does not reach them); step 0,
          every campaign (machine and mode) and the Roman post hoc row draw from their own stream (box.control
          streams="row"; before, one stream through all of them in order).
Prediction (written before the run) the maximum over 11 560 settings is a few labels (3 to 6) for the map and
          the same for both nulls: excess around 0; ddss{sh}x feasible at a few dozen (sigma, step) like any
          doubled label. If the map stands 3+ labels above both nulls under one setting, that setting is the
          lead and the left column of f85v is read under it next.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/popisky/rosette_known_text.py > rosette_known_text_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import itertools
import numpy as np
from collections import Counter
from box.plaintext import latin17
from dataclasses import dataclass
from collections import defaultdict
from analysis.popisky import rosette_path_reverse as rp

from box import report
from box import result
from box import control
from box import sources
from box.sources import corpora

COST = "heavy"
ALPHABET_AWARE = False
SEED = 2612
NULL_DRAWS = 10
MAX_UNITS = 10
LONG = 3
STEP_LIST = ("none", "+1", "-1", "+quarter", "-quarter")
MODES = ("same", "first")
SUSPECT = "fRos.14"
MACHINES = (("registered: tolerance 1, every element", 1, False, NULL_DRAWS), ("tolerance 0, every element", 0, False, 5), ("tolerance 0, the row element where the row has the sign", 0, True, 5))
HIS_READINGS = {"fRos.14": (("ddssshx",),), "fRos.112": (("opashefchdy",),), "fRos.114": (("o",), ("dar",), ("aiind", "aiird", "aiisd"))}
UNIT = re.compile(r"@\d+;|sh|[a-z]")
BENCHES = {"ckh": "eke", "cth": "ete", "cph": "epe", "cfh": "efe", "ch": "ee", "c": "e", "j": "d", "g": "m"}
CANDIDATES = (
    "oriens occidens septentrio meridies aquilo boreas subsolanus vulturnus eurus euroauster auster notus africus libonotus favonius zephyrus corus caurus circius "
    "sol luna stella stellae sidus sidera caelum firmamentum ignis aer aqua terra ver aestas autumnus hiems saturnus iuppiter mars venus mercurius "
    "castrum castellum civitas urbs turris mons mare flumen porta via murus pons insula fons domus templum "
    "tramontana greco levante scirocco ostro libeccio ponente maestro sole vento torre"
).split()
RULE = control.Rule(
    holds="excess > 0",
    checks=(),
    power=None,
    show=("labels hit", "null a max", "null b max", "excess", "group max", "feasible", "feasible null"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\n\nRun from")[0],
    changes=__doc__.split("Changes   ")[1].split("\nPrediction")[0],
)
ALPHABETS = np.array([(origin, direction) for direction in (1, -1) for origin in range(17)])
SHORT_WORDS = {1: [latin17.LETTERS17[i] for i in range(17)], 2: ["".join(p) for p in itertools.product(latin17.LETTERS17, repeat=2)]}


def main() -> None:
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: per machine and mode the labels one setting writes against the larger null maximum."""
    control_run, verdict, banner = measure_all(setting)
    numbers = []
    said = []
    for k, (name, _, _, _) in enumerate(MACHINES):
        for mode in MODES:
            row = next(r for r in control_run.rows if (r.kind, r.name, r.text) == (("manuscript", f"fRos {mode}", f"fRos {mode}") if k == 0 else ("post hoc", f"{name} machine", f"fRos {mode}")))
            v = row.values
            key = f"m{k} {mode}"
            numbers += [
                result.Number(f"hit {key}", v["labels hit"], "", f"popisků z kandidátů pod nejlepším nastavením, stroj {k + 1}, {mode}"),
                result.Number(f"null {key}", max(v["null a max"], v["null b max"]), "", f"větší maximum nul, stroj {k + 1}, {mode}"),
                result.Number(f"excess {key}", v["excess"], "", f"nad nulou, stroj {k + 1}, {mode}"),
            ]
            said.append(f"stroj {k + 1} {mode} {v['labels hit']} proti {max(v['null a max'], v['null b max'])}")
    return result.Result(
        name="rosette_known_text",
        title="Útok známým textem na popisky mapy růžic",
        question="Napíše jedno nastavení kola f57v mnoho popisků mapy růžic (fRos) ze slovníku středověké mapy (větry, světové strany, tělesa, hrady) najednou?",
        sentence="Popisky mapy psané z kandidátů pod nejlepším z 11 560 nastavení proti většímu maximu nul (náhodná latinská slova; popisky jiných stránek): " + "; ".join(said) + " (stroj 1 registrovaný, tolerance 1; 2 tolerance 0; 3 tolerance 0 a znak řady napřed).",
        numbers=tuple(numbers),
        null=f"(a) náhodná latinská slova místo kandidátů, (b) popisky jiných stránek stejných délek ({NULL_DRAWS} losů u registrovaného stroje, 5 u přísných)",
        check=result.Check(None, "žádná zasazená mapa; registrovaný stroj podle výpisu sílu nemá (každé nastavení napíše 4 a víc popisků), přísné stroje jsou dodatečné řádky."),
        verdict=result.from_control(verdict.word),
        reads="popisky (lokusy L) jako zapsané EVA rozřezané na jednotky tady (BENCHES; profil abecedy se neuplatní), jeho čtení fRos.14, fRos.112, fRos.114 pevně ze skriptu",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[control.Control, control.Verdict, str]:
    wheel = rp.Wheel.load()
    text = setting.pages(kind="L")
    groups = zl_groups()
    labels = [Label.of(w, wheel, groups) for w in text.words() if w.page == "fRos" and w.locus not in HIS_READINGS]
    labels += [Label.his(locus, variants, wheel, groups) for locus, words in HIS_READINGS.items() for variants in words]
    others = [Label.of(w, wheel, {}) for w in text.words() if w.page != "fRos"]
    latin = latin_words()
    run = control.Control("rosette_known_text", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(text)
    print(run.header(banner, f"wheel: {len(wheel.elements)} elements, {len(wheel.by_text)} texts; settings {68 * len(STEP_LIST) * 34}"))
    cut = [l for l in labels if l.segs]
    print(f"map labels {len(labels)}, the wheel cuts {len(cut)} (out: {' '.join(sorted({l.written for l in labels if not l.segs}))})")
    print(f"candidates {len(CANDIDATES)} ({len(set(map(fold, CANDIDATES)))} distinct folded); Latin null words {sum(len(v) for v in latin.values())}; other pages' labels {len(others)}, cut {sum(1 for l in others if l.segs)}")
    progress = report.Progress(report.job_name(), total=len(MODES) * sum(1 + 2 * draws for _, _, _, draws in MACHINES), part="attack", unit="runs")

    for name, tolerance, row_first, draws in MACHINES:
        used = machine(wheel, tolerance, row_first)
        bits = place_bits(used)
        print(f"\n\n######## machine: {name}")
        feasible = feasibility(used, bits, labels, others, run.stream("feasibility", name))
        for mode in MODES:
            print(f"\n==== {name}, mode {mode}: " + ("one setting for the whole map" if mode == "same" else "the first sign sets the turn, the rest is the body"))
            real, nulls_a, nulls_b = campaign(bits, used, labels, others, latin, mode, draws, run.stream("campaign", name, mode), progress, f"{name} {mode}")
            data = (real, nulls_a, nulls_b, feasible)
            row = run.manuscript(f"fRos {mode}", data) if name == MACHINES[0][0] else run.post_hoc(f"{name} machine", f"fRos {mode}", data)
            print(f"\nfRos {mode} ({name}): " + ", ".join(f"{k} {v}" for k, v in row.values.items()))
            print(real.eyes("map x candidates", used, short=name != MACHINES[0][0]))
            if mode == MODES[0] and row_first:
                print(roman(used, bits, labels, others, run.stream("roman", name)))
            print(f"\n  projection through ddss{{sh}}x ({SUSPECT}): {len(feasible)} feasible (sigma, step) of 340; best setting among them writes {real.best(feasible)[0] if feasible else 0} labels (all settings {real.best()[0]})")
            print(clock(real, nulls_a + nulls_b))
            best_a = max(nulls_a, key=lambda r: r.best()[0])
            print(best_a.eyes("null a (best draw): map x random Latin words", used, short=True))
            best_b = max(nulls_b, key=lambda r: r.best()[0])
            print(best_b.eyes("null b (best draw): other pages' labels x candidates", used, short=True))
    verdict = run.verdict()
    print(run.report(verdict))
    progress.finish()
    return run, verdict, banner


def machine(wheel: rp.Wheel, tolerance: int, row_first: bool) -> rp.Wheel:
    """The wheel under a machine: the tolerance of places, and the row element alone for a text the row carries."""
    rp.TOL = tolerance
    if not row_first:
        return wheel
    by_text = {text: [e for e in elements if e.ring == 2] or elements for text, elements in wheel.by_text.items()}
    return rp.Wheel(wheel.elements, wheel.row_starts, by_text)


def campaign(bits: np.ndarray, wheel: rp.Wheel, labels: list[Label], others: list[Label], latin: dict, mode: str, draws: int, rng: random.Random, progress: report.Progress, what: str) -> tuple[Found, list[Found], list[Found]]:
    real = attack(bits, wheel, labels, CANDIDATES, mode)
    progress.advance(1, f"{what}: map")
    nulls_a, nulls_b = [], []
    for draw in range(draws):
        words = [rng.choice(latin[len(fold(c))]) for c in CANDIDATES if len(fold(c)) in latin]
        keep_best(nulls_a, attack(bits, wheel, labels, words, mode))
        progress.advance(1, f"{what}: null a {draw + 1}")
        picked = [matched_label(l, others, rng) for l in labels]
        keep_best(nulls_b, attack(bits, wheel, picked, CANDIDATES, mode))
        progress.advance(1, f"{what}: null b {draw + 1}")
    return real, nulls_a, nulls_b


def keep_best(nulls: list[Found], found: Found) -> None:
    """Append a null draw; only the best draw keeps its per-label hits (for the eyes), the rest keep the counts."""
    nulls.append(found)
    best = max(nulls, key=lambda r: r.best()[0])
    for r in nulls:
        if r is not best:
            r.hit, r.volume = {}, {}


def fold(word: str) -> tuple[int, ...]:
    return tuple(latin17.fold(word))


def letters_of(word: str) -> list[int]:
    """A candidate folded to the row letters; a short word (exhaustive list) is already in row letters."""
    if word in SHORT_WORDS[1] or word in SHORT_WORDS[2]:
        return [latin17.LETTERS17.index(x) for x in word]
    return list(fold(word))


def units_of(written: str) -> list[str]:
    s = re.sub(r"[{}'?]", "", written)
    for eva, canon in BENCHES.items():
        s = s.replace(eva, canon)
    return UNIT.findall(s)


@dataclass
class Label:
    written: str
    locus: str
    group: str
    units: list[str]
    segs: list[tuple]
    first_place: int | None

    @classmethod
    def of(cls, word, wheel: rp.Wheel, groups: dict[str, str]) -> Label:
        return cls.spelled(word.written, word.variants, word.locus, wheel, groups)

    @classmethod
    def his(cls, locus: str, variants: tuple[str, ...], wheel: rp.Wheel, groups: dict[str, str]) -> Label:
        """RemoteFox's reading of a label from the scan (26 Oct 2026) in place of ZL's, his first reading first."""
        return cls.spelled(variants[0], variants, locus, wheel, groups)

    @classmethod
    def spelled(cls, written: str, variants: tuple[str, ...], locus: str, wheel: rp.Wheel, groups: dict[str, str]) -> Label:
        segs: list[tuple] = []
        units: list[str] = []
        for spelling in dict.fromkeys(variants):
            u = units_of(spelling)
            if not u or len(u) > MAX_UNITS:
                continue
            found = rp.segmentations(wheel, u)
            if found and not units:
                units = u
            segs += [s for s in found if s not in segs]
        units = units or units_of(written)
        row = [e for e in wheel.by_text.get(units[0], []) if e.ring == 2] if units else []
        return cls(written, locus, groups.get(locus, "?"), units, segs, row[0].places[0] % 17 if row else None)

    def bodies(self, mode: str) -> list[tuple]:
        """The segmentations of what the setting writes: the whole label (same) or all but the first unit (first)."""
        if mode == "same":
            return self.segs
        if self.first_place is None or len(self.units) < 2:
            return []
        return [s[1:] for s in self.segs if len(s[0]) == 1]


def zl_groups() -> dict[str, str]:
    """ZL's <!group:position> of every label of the map (box.sources.locus_notes), keyed by locus (fRos.14)."""
    return {locus: note.split(":")[0] for locus, note in sources.locus_notes("fRos").items()}


def place_bits(wheel: rp.Wheel) -> np.ndarray:
    """bits[element, turn, place mod 17]: the row places an element stands over at every turn of rings 3 and 4."""
    bits = np.zeros((len(wheel.elements), 68, 17), bool)
    for i, e in enumerate(wheel.elements):
        for turn in range(68):
            for p in wheel.places_of(e, turn):
                bits[i, turn, p % 17] = True
    return bits


def turns(k: int, offset: int = 0) -> np.ndarray:
    """turn[sigma, step, position] of rings 3 and 4 after `position` pieces."""
    steps = np.array([rp.STEPS[s] for s in STEP_LIST])
    return (np.arange(68)[:, None, None] + offset + steps[None, :, None] * np.arange(k)[None, None, :]) % 68


def required(letters: np.ndarray) -> np.ndarray:
    """place[alphabet, candidate, position] the plain letters need under every alphabet."""
    return (ALPHABETS[:, 0][:, None, None] + ALPHABETS[:, 1][:, None, None] * letters[None, :, :]) % 17


def hits(bits: np.ndarray, wheel: rp.Wheel, seg: tuple, letters: np.ndarray, offset: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """
    Same mode: hit[sigma, step, alphabet, candidate] when every piece of the segmentation writes its letter and a
    repeated piece text comes from one element; matched[...] the number of positions written in free mode.
    """
    turn = turns(len(seg), offset)
    place = required(letters)
    index = {e: i for i, e in enumerate(wheel.elements)}
    same = np.ones((68, len(STEP_LIST), len(ALPHABETS), len(letters)), bool)
    matched = np.zeros(same.shape, np.int8)
    positions: dict[str, list[int]] = defaultdict(list)
    for k, span in enumerate(seg):
        positions["".join(span)].append(k)
    for text, ks in positions.items():
        rows = [index[e] for e in wheel.by_text[text]]
        t = turn[:, :, ks][:, :, None, None, :]
        r = place[:, :, ks][None, None, :, :, :]
        ok = np.zeros(same.shape, bool)
        for i in rows:
            ok |= bits[i][t, r].all(-1)
        same &= ok
        matched += bits[rows].any(0)[t, r].sum(-1, dtype=np.int8)
    return same, matched


@dataclass
class Found:
    """One attack: per label the settings that write it from which candidate."""

    mode: str
    labels: list[Label]
    hit: dict[int, tuple[list[str], np.ndarray]]
    near: dict[int, int]
    volume: dict[int, tuple[list[str], np.ndarray]]
    count: np.ndarray
    group_count: dict[str, np.ndarray]

    def best(self, settings: list[tuple[int, int]] | None = None) -> tuple[int, tuple[int, int, int]]:
        count = self.count
        if settings is not None:
            mask = np.zeros(count.shape, bool)
            for sigma, step in settings:
                mask[sigma, step] = True
            count = np.where(mask, count, -1)
        flat = int(count.argmax())
        return int(count.max()), tuple(int(x) for x in np.unravel_index(flat, count.shape))

    def group_max(self) -> tuple[int, str]:
        return max(((int(c.max()), g) for g, c in self.group_count.items()), default=(0, "-"))

    def eyes(self, name: str, wheel: rp.Wheel, settings: list[tuple[int, int]] | None = None, short: bool = False) -> str:
        n, (sigma, step, a) = self.best(settings)
        origin, direction = ALPHABETS[a]
        lines = [f"\n== {name}: best setting sigma {sigma} step {STEP_LIST[step]} origin {latin17.LETTERS17[origin]} dir {'cw' if direction == 1 else 'ccw'} writes {n} labels; settings writing 2+: {int((self.count >= 2).sum())}, 3+: {int((self.count >= 3).sum())}, 4+: {int((self.count >= 4).sum())}"]
        by_group: dict[str, list[str]] = defaultdict(list)
        readings: dict[str, list[str]] = defaultdict(list)
        for i, (words, h) in self.hit.items():
            label = self.labels[i]
            for c in np.nonzero(h[sigma, step, a])[0]:
                by_group[label.group].append(f"{label.written} ({label.locus}) <- {words[c]}: {self.where(label, words[c], sigma, step, a, wheel)}")
        for i, (words, h) in self.volume.items():
            label = self.labels[i]
            got = [words[c] for c in np.nonzero(h[sigma, step, a])[0]]
            readings[label.group].append(f"{label.written}={','.join(got) if got else '-'}")
        for g in sorted(by_group):
            lines.append(f"  group {g}:")
            lines += [f"    {x}" for x in by_group[g]]
        if not short:
            lines.append("  bodies of 1 or 2 pieces (every letter and pair) under this setting, by group:")
            for g in sorted(readings):
                lines.append(f"    group {g}: " + "  ".join(readings[g]))
        return "\n".join(lines)

    def where(self, label: Label, word: str, sigma: int, step: int, a: int, wheel: rp.Wheel) -> str:
        """Where every piece of the label came from under the setting, for the eyes (first element that fits)."""
        letters = letters_of(word)
        origin, direction = ALPHABETS[a]
        offset = label.first_place if self.mode == "first" else 0
        for seg in label.bodies(self.mode):
            if len(seg) != len(letters):
                continue
            trace = trace_pieces(wheel, seg, letters, sigma, offset, rp.STEPS[STEP_LIST[step]], origin, direction)
            if trace:
                return (f"[{label.units[0]} sets the turn] " if self.mode == "first" else "") + "; ".join(trace)
        return "?"


def trace_pieces(wheel: rp.Wheel, seg: tuple, letters: list[int], sigma: int, offset: int, step: int, origin: int, direction: int) -> list[str] | None:
    chosen: dict[str, rp.Element] = {}
    out = []
    for k, span in enumerate(seg):
        text = "".join(span)
        turn = (sigma + offset + step * k) % 68
        wanted = (origin + direction * letters[k]) % 17
        pool = [chosen[text]] if text in chosen else wheel.by_text[text]
        fit = next(((e, p) for e in pool for p in wheel.places_of(e, turn) if p % 17 == wanted), None)
        if fit is None:
            return None
        chosen.setdefault(text, fit[0])
        out.append(f"{text}<-{'row' if fit[0].ring == 2 else 'ring ' + str(fit[0].ring)} {fit[0].angle:.0f}° place {fit[1] % 17 + 1}={latin17.LETTERS17[letters[k]]}")
    return out


def attack(bits: np.ndarray, wheel: rp.Wheel, labels: list[Label], candidates: list[str], mode: str) -> Found:
    """Every label against the candidates of its body's length (hit) and, for a body of 1 or 2 pieces, every letter and pair (volume)."""
    by_len: dict[int, list[str]] = defaultdict(list)
    for c in dict.fromkeys(candidates):
        by_len[len(fold(c))].append(c)
    shape = (68, len(STEP_LIST), len(ALPHABETS))
    found = Found(mode, labels, {}, {}, {}, np.zeros(shape, int), defaultdict(lambda: np.zeros(shape, int)))
    for i, label in enumerate(labels):
        bodies = label.bodies(mode)
        offset = label.first_place if mode == "first" else 0
        long = [s for s in bodies if len(s) >= LONG]
        short = [s for s in bodies if len(s) < LONG]
        if long:
            words = [w for n in sorted({len(s) for s in long}) for w in by_len.get(n, [])]
            h, near = written(bits, wheel, long, words, offset, shape)
            if words:
                found.hit[i] = (words, h)
                any_hit = h.any(-1)
                found.count += any_hit
                found.group_count[label.group] += any_hit
                found.near[i] = int(near.sum())
        if short:
            words = [w for n in sorted({len(s) for s in short}) for w in SHORT_WORDS[n]]
            found.volume[i] = (words, written(bits, wheel, short, words, offset, shape)[0])
    return found


def written(bits: np.ndarray, wheel: rp.Wheel, segs: list[tuple], words: list[str], offset: int, shape: tuple) -> tuple[np.ndarray, np.ndarray]:
    """hit[setting, word] over the segmentations of one body; near[setting] = some word written but for one position (5+ pieces)."""
    h = np.zeros(shape + (len(words),), bool)
    near = np.zeros(shape, bool)
    for seg in segs:
        n = len(seg)
        cols = [j for j, w in enumerate(words) if len(letters_of(w)) == n]
        if not cols:
            continue
        same, matched = hits(bits, wheel, seg, np.array([letters_of(words[j]) for j in cols]), offset)
        h[..., cols] |= same
        if n >= 5:
            near |= (matched >= n - 1).any(-1)
    return h, near


def feasibility(wheel: rp.Wheel, bits: np.ndarray, labels: list[Label], others: list[Label], rng: random.Random) -> list[tuple[int, int]]:
    """Step 0, printed: at which (sigma, step) the wheel writes ddss{sh}x from any plaintext, and how many plaintexts."""
    suspect = next((l for l in labels if l.locus == SUSPECT), None)
    if suspect is None or not suspect.segs:
        print(f"\n== step 0: {SUSPECT} ({suspect.written if suspect else '-'}) is not a label the wheel cuts")
        return []
    lines = [f"\n== step 0: feasibility of {suspect.written} ({SUSPECT}, RemoteFox's reading ddss{{sh}}x; units {' '.join(suspect.units)}; segmentations {len(suspect.segs)})"]
    real = volumes(wheel, bits, suspect.segs)
    lines.append(f"  {suspect.written}: feasible at {int((real > 0).sum())} of {real.size} (sigma, step); plaintexts per feasible setting median {np.median(real[real > 0]) if (real > 0).any() else 0:.0f}, max {real.max()}")
    shape = [l for l in others if l.segs and len(l.units) == 6 and l.units[0] == l.units[1] and l.units[2] == l.units[3] and len(set(l.units)) == 4]
    six = [l for l in others if l.segs and len(l.units) == 6]
    for name, pool in (("other pages' labels of the shape AABBCD", shape), ("other pages' labels of 6 units", six)):
        picked = pool if len(pool) <= 12 else rng.sample(pool, 12)
        if not picked:
            lines.append(f"  {name}: none")
            continue
        counts = [int((volumes(wheel, bits, l.segs) > 0).sum()) for l in picked]
        lines.append(f"  {name} ({len(pool)}, {len(picked)} measured): feasible settings median {np.median(counts):.0f}, min {min(counts)}, max {max(counts)}: {' '.join(f'{l.written}={c}' for l, c in zip(picked, counts))}")
    feasible = [(int(s), int(t)) for s, t in zip(*np.nonzero(real))]
    lines.append(f"  feasible (sigma, step) of {suspect.written}: " + ", ".join(f"{s}/{STEP_LIST[t]}" for s, t in feasible[:60]) + (" ..." if len(feasible) > 60 else ""))
    if feasible:
        plain = plaintexts(wheel, bits, suspect.segs[0], feasible[0])
        lines.append(f"  e.g. sigma {feasible[0][0]} step {STEP_LIST[feasible[0][1]]}, alphabet origin a cw: {len(plain)}{'+' if len(plain) == 200 else ''} plaintexts, first {' '.join(plain[:12])}")
    print("\n".join(lines))
    return feasible


CLOCK = {"hands as directions 9 and 99 degrees": (2, 19), "hands as positions 336 and 147 degrees": (64, 28)}


def clock(real: Found, nulls: list[Found]) -> str:
    """
    Post hoc (not registered): Brumbaugh's clock in the map's corner (fRos.112-115) read as the wheel's setting
    (RemoteFox and the controller, 26 Oct 2026): sigma from the hands' angles (+-1 click), and steps of a quarter
    only (the hands make an L: "jump a quadrant").
    """
    lines = ["\n  beside (post hoc): the clock in the corner as the setting"]
    quarter = [k for k, s in enumerate(STEP_LIST) if "quarter" in s]
    for name, sigmas in CLOCK.items():
        near = sorted({(s + d) % 68 for s in sigmas for d in (-1, 0, 1)})
        every = [(s, t) for s in near for t in range(len(STEP_LIST))]
        only = [(s, t) for s in near for t in quarter]
        lines.append(f"    {name}: sigma {near}: best {real.best(every)[0]} labels (nulls max {max(r.best(every)[0] for r in nulls)}); quarter steps only {real.best(only)[0]} (nulls {max(r.best(only)[0] for r in nulls)})")
    only = [(s, t) for s in range(68) for t in quarter]
    lines.append(f"    any sigma, quarter steps only: best {real.best(only)[0]} labels (nulls max {max(r.best(only)[0] for r in nulls)})")
    return "\n".join(lines)


ROMAN = re.compile(r"^m{0,4}(cm|cd|d?c{0,4})(sc|sl|l?s{0,4})(is|iu|u?i{0,4})$")


def roman(wheel: rp.Wheel, bits: np.ndarray, labels: list[Label], others: list[Label], rng: random.Random) -> str:
    """
    Post hoc (RemoteFox: ddss{sh}x as a Roman numeral; the controller 26 Oct 2026): under this machine, does any
    (sigma, step) and alphabet write the label from a valid Roman numeral in the folded letters (u = v, s = x,
    additive forms up to four)? The
    number of such settings and the numerals, against 12 random labels of six units from other pages.
    """
    def numerals(label: Label) -> tuple[int, Counter]:
        settings, found = 0, Counter()
        where.clear()
        for sigma in range(68):
            for step in range(len(STEP_LIST)):
                base = plaintexts(wheel, bits, label.segs[0], (sigma, step), cap=1000) if label.segs else []
                got = set()
                for word in base:
                    places = [latin17.LETTERS17.index(x) for x in word]
                    for origin, direction in ALPHABETS:
                        text = "".join(latin17.LETTERS17[(direction * (q - origin)) % 17] for q in places)
                        if ROMAN.match(text):
                            got.add(text)
                settings += bool(got)
                found.update(got)
                if got:
                    where.append(f"sigma {sigma} step {STEP_LIST[step]}: {' '.join(sorted(got))}")
        return settings, found

    where: list[str] = []

    suspect = next((l for l in labels if l.locus == SUSPECT), None)
    if suspect is None or not suspect.segs:
        return "\n  roman (post hoc): the suspect label is not cut"
    settings, found = numerals(suspect)
    lines = [f"\n  beside (post hoc): {suspect.written} as a Roman numeral under this machine: {settings} of 340 (sigma, step) write it from a valid numeral; numerals {len(found)}: {' '.join(f'{n}x{k}' for n, k in found.most_common(12))}"]
    lines += [f"    {w}" for w in where[:12]]
    six = [l for l in others if l.segs and len(l.units) == 6]
    picked = rng.sample(six, min(12, len(six)))
    counts = [numerals(l) for l in picked]
    lines.append(f"    null, other pages' labels of 6 units: settings with a numeral median {np.median([c for c, _ in counts]):.0f}, min {min(c for c, _ in counts)}, max {max(c for c, _ in counts)}; numerals per label median {np.median([len(f) for _, f in counts]):.0f}: {' '.join(f'{l.written}={c}/{len(f)}' for l, (c, f) in zip(picked, counts))}")
    return "\n".join(lines)


def volumes(wheel: rp.Wheel, bits: np.ndarray, segs: list[tuple]) -> np.ndarray:
    """volume[sigma, step]: how many plaintexts (letter strings) the wheel writes the label from, same mode."""
    index = {e: i for i, e in enumerate(wheel.elements)}
    total = np.zeros((68, len(STEP_LIST)), np.int64)
    for seg in segs:
        turn = turns(len(seg))
        positions: dict[str, list[int]] = defaultdict(list)
        for k, span in enumerate(seg):
            positions["".join(span)].append(k)
        volume = np.ones((68, len(STEP_LIST)), np.int64)
        for text, ks in positions.items():
            rows = [index[e] for e in wheel.by_text[text]]
            if len(ks) > 3:
                volume *= np.prod([bits[rows].any(0)[turn[:, :, k]].sum(-1) for k in ks], axis=0)
                continue
            tuples = np.zeros((68, len(STEP_LIST)) + (17,) * len(ks), bool)
            for i in rows:
                outer = bits[i][turn[:, :, ks[0]]]
                for k in ks[1:]:
                    outer = outer[..., None] & bits[i][turn[:, :, k]].reshape(68, len(STEP_LIST), *([1] * (outer.ndim - 2)), 17)
                tuples |= outer
            volume *= tuples.reshape(68, len(STEP_LIST), -1).sum(-1)
        total += volume
    return total


def plaintexts(wheel: rp.Wheel, bits: np.ndarray, seg: tuple, setting: tuple[int, int], cap: int = 200) -> list[str]:
    """The plaintexts (alphabet origin a, clockwise) the wheel writes the segmentation from at one (sigma, step)."""
    sigma, step = setting
    index = {e: i for i, e in enumerate(wheel.elements)}
    positions: dict[str, list[int]] = defaultdict(list)
    for k, span in enumerate(seg):
        positions["".join(span)].append(k)
    allowed: list[tuple[list[int], list[tuple[int, ...]]]] = []
    for text, ks in positions.items():
        tuples: set[tuple[int, ...]] = set()
        for e in wheel.by_text[text]:
            per_k = [np.nonzero(bits[index[e], (sigma + rp.STEPS[STEP_LIST[step]] * k) % 68])[0] for k in ks]
            tuples |= set(itertools.product(*per_k))
        allowed.append((ks, sorted(tuples)))
    out = []
    for choice in itertools.product(*(t for _, t in allowed)):
        word = [0] * len(seg)
        for (ks, _), letters in zip(allowed, choice):
            for k, letter in zip(ks, letters):
                word[k] = int(letter)
        out.append("".join(latin17.LETTERS17[x] for x in word))
        if len(out) >= cap:
            break
    return out


def matched_label(label: Label, others: list[Label], rng: random.Random) -> Label:
    pool = [o for o in others if o.segs and len(o.units) == len(label.units)]
    pick = rng.choice(pool) if pool else label
    return Label(pick.written, pick.locus, label.group, pick.units, pick.segs, pick.first_place)


def latin_words() -> dict[int, list[str]]:
    """Latin words of the corpus by folded length, for the null in place of the candidates."""
    by_len: dict[int, set[str]] = defaultdict(set)
    banned = set(CANDIDATES)
    for text in corpora.texts("latin"):
        for word in re.findall(r"[a-z]+", text.path.read_text().lower()):
            n = len(fold(word))
            if LONG <= n <= MAX_UNITS and word not in banned:
                by_len[n].add(word)
    return {n: sorted(v) for n, v in by_len.items()}


def measure(data, rng) -> dict:
    real, nulls_a, nulls_b, feasible = data
    a = max(r.best()[0] for r in nulls_a)
    b = max(r.best()[0] for r in nulls_b)
    out = {"labels hit": real.best()[0], "null a max": a, "null b max": b}
    out["excess"] = out["labels hit"] - max(a, b)
    g, name = real.group_max()
    out["group max"] = g
    out["group"] = name
    out["null group max"] = max(r.group_max()[0] for r in nulls_a + nulls_b)
    out["near"] = sum(real.near.values())
    out["feasible"] = real.best(feasible)[0] if feasible else 0
    out["feasible null"] = max((r.best(feasible)[0] for r in nulls_a + nulls_b), default=0) if feasible else 0
    return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
