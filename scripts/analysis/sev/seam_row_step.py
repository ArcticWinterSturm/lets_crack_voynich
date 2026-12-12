"""
The step along the row of seventeen between neighbouring words of a line (RemoteFox and the controller, 21 Oct 2026):
on ring 3 the front frames of neighbouring words go okeeod -> lkeeol -> dkedar (and rkedam above it on ring 1),
o -> l -> d -> r, places 1 2 3 4 of the row of ring 2. Hypothesis: the outer layer of the cipher is a step along the
row, the first unit of the next word is the next place after the first unit of the word before (+1), the seam is a
by-product of that step, and a line starts again from the extra sign in front of it (d, s, y, p ...).

Question  Does the first unit of a word stand k places along the row after the first unit of the word before it on
          the line more often than the seam, the place in the line and the page give? Which k, and from where does a
          line start?
Measure   (1) direct: for neighbouring words inside a piece of writing (a line, or the part of a line on one side of
          a drawing: corpus part, A35, the scribe starts again behind a drawing) whose first units both stand on the
          row, the step d = (place(next) - place(before)) mod 17; the share of every d among the pairs on the row,
          and the share of pairs that fall on the row at all. A word whose first unit has several readings counts
          every reading with weight 1 / (number of readings of that unit) (a bench gallows k e e | e k e | e e k ->
          k 1/3, e 2/3; sh nine readings -> s r d 1/9 each, e 6/9; a bare c before a gallows -> e 3/4, the gallows
          1/4); a pair counts the product of the two weights. The same rule on the manuscript, the nulls and the
          plant. The line start apart: the extra sign in front of the first word (corpus layer letters, L: and P:)
          -> the first unit of the first word.
          (2) hidden position (the controller's addition): a position p on the row (17 states) under every word of a
          piece, p -> p + k mod 17 with probability 1 - eps and p drawn from pi otherwise (a slip of the scribe, or a
          word whose position does not follow), k = 0 .. 16, and the free model (eps = 1, positions independent) as
          its null; emission of the first unit: with probability lam_p the sign of place p, otherwise a background
          unit drawn from b (lam, b, pi, eps learned by EM, Baum-Welch); the observation of a word with several
          readings has the likelihood sum_u w_u e_p(u). Start: from the extra sign when it stands on the row (the
          extra sign is the position before the first word), free otherwise. Score: the gain of the model k over the
          free model, bits per word. With the emission tied to the row the k are told apart (with a free emission
          every k coprime to 17 would be the same model relabelled).
Nulls     the same code on: (a) the words dealt again inside every piece of writing; (b) holds the seam: words dealt
          among the places of the page whose word before has the same last unit (or none: the start of a piece) and
          whose own word has the same last unit, so that the sequence of last units and the table last unit ->
          next first unit stay exactly as they are (order_beyond_seam.seam_shuffle keeps the first unit of every
          place, the step cannot move under it, so this is its equivalent for a measure on first units); (c) holds
          the place in the piece and the page: words dealt among the places of the page with the same place in the
          piece. NULLS draws each for the direct measure, z of every share against each; HMM_NULLS draws of (b) and
          (c) for the hidden position. Line start: the extra signs dealt among the lines of the same page that have
          one. A step d counts as a finding only when it stands above (b) and (c), not only above (a).
          The hidden position needs (a) as well: the model carries its position along the whole line, so (b) and
          (c), which deal words across the lines of a page, also break how alike the words of one line are, and
          every k gains against them; only (a) keeps the line and breaks the order alone (--hmm-null-kinds).
Control   the plant, in the shape of the manuscript: lines of the manuscript (the same form, hand, words, last units)
          where every word with probability F gets the first unit one place further along the row than the position
          of the word before (start: the extra sign when on the row, otherwise the first word), and is left as it is
          otherwise; scribal errors: the step is 0 or +2 with probability SLIP each instead of +1, and a word is left
          out with probability OMIT (the next one then stands two places on). A position on a sign the book does not
          write (v, x, 169, 170, 171, 172) changes nothing in the word (the step is invisible there). F = 0.15 and
          0.3, and 0.02 and 0.05 for the edge. The prediction is printed before the manuscript is measured.
Merged    nothing beyond the canon: k and t apart, p and f apart as units (one place of the row, place 9: the row
          has f/p there); --merge-pf merges them as units too (matters only for the null that holds the last unit).
          r at place 4 (place 12 is read r? and is uncertain; --r-twelve splits r between 4 and 12). q stays as the
          first unit (off the row); --q-strip reads the unit after q instead.
          The r/s hook (RemoteFox 21 Oct 2026: the transcription often mixes r and s; r is place 4, s is off the
          row): the manuscript is read twice, without it and with canon_alphabet's rs_hook (a bare r or s read as
          either, both readings weighted as above); --rs-hook reads the whole run with it. A step that differs
          between the two is a distortion of the transcription, not a finding.
Reading   only in the alphabet of the wheel: box.sources under the battery's transcription and alphabet profile (his
          readings where he made them, ZL elsewhere, by default; the units of the main spelling: the a family one
          unit, ch -> e e, a bench gallows and sh as e + X + e in every order as alternatives, sh with s r d y,
          bare c before a gallows as the begun bench, g -> m, bare h -> e, j -> d, b -> i n, u -> an; --merge-pf
          and --rs-hook switch the profile); the words of the five forms of corpus.py (metrics.STACKS: written,
          clean, careful, loose, standing, and bucket; on his pages his own word division, box.sources.using),
          never the merged layer. The piece of writing and the extra sign in front of the line are box.sources
          Word.part and Word.sign. Until 30 Oct 2026 the words came from corpus.tokens() and canon_alphabet with sh
          as s, r or d; under ZL with that alphabet the pieces are the same (tests/test_seam_row_step.py).
Draws     one numpy generator per unit (a form, hand and plant share; a reading, form and hand; box.control.streams).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/sev/seam_row_step.py [--transcription zl] [--alphabet rs_hook] > seam_row_step_run.txt
In the battery: run(sources), the direct part only (the verdict of I146); the hidden position is a run of its own.
The hidden position takes about half a minute per text on a Raspberry Pi 5 (all 18 models at once); the direct part
alone: --no-hmm; the hidden position alone, in parts: --only-hmm --hands 2 3 --hmm-forms (the plant on the last cut,
F = HMM_PLANT_F, with null (b)), --only-hmm --no-hmm-plant --hmm-forms standing, ... --hmm-forms clean.
"""

from __future__ import annotations

import os
import sys
import math
import argparse
import dataclasses
from pathlib import Path
from collections import Counter

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # BLAS threads fight each other on a loaded Pi: 100 ms a draw instead of 3
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import metrics  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from box import result  # noqa: E402
from box import sources  # noqa: E402
from box.control import streams  # noqa: E402

COST = "heavy"
PLACES = 17
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "f/p", "169", "t", "r?", "170", "171", "y", "e", "172")
PLACE_OF = {"o": 0, "l": 1, "d": 2, "r": 3, "v": 4, "x": 5, "k": 6, "m": 7, "f": 8, "p": 8, "t": 10, "y": 14, "e": 15}
PLACE_OF.update({chr(canon.PRIVATE_USE + n): place for n, place in ((169, 9), (170, 12), (171, 13), (172, 16))})
WRITTEN_PLACES = frozenset((0, 1, 2, 3, 6, 7, 8, 10, 14, 15))
FORMS = tuple(metrics.STACKS)
LAST_CUT = "standing"
HANDS = ("2", "3", "1")
NULLS = 200
HMM_NULLS = 10
HMM_ITERATIONS = 30
HMM_FORMS = ("standing", "clean")
FINDING_Z = 3.0
PLANT_F = (0.02, 0.05, 0.15, 0.3)
HMM_PLANT_F = (0.05, 0.15, 0.3)
SLIP = 0.1
OMIT = 0.03
SEED = 2110
CHECK_F = 0.05

PREDICTION = """\
Prediction (written before the manuscript is measured, 21 Oct 2026):
  control, direct: the planted +1 stands out at d = 1 over null (b) with z >= 4 at F = 0.3 in hands 2 and 3 on every
    form, with z between 2 and 4 at F = 0.15 (the edge); over (a) and (c) about as much.
  control, hidden position: at F = 0.3 the best k is 1 and its gain is above every draw of null (b); at F = 0.15
    k = 1 is the best k at least in one of hands 2 and 3.
  manuscript: if the step +1 holds as stated, d = 1 stands above (b) and (c) with z >= 3 in hands 2 and 3 on the
    last cut and the hidden position puts k = 1 first above its nulls; if the seam alone carries the order of the
    first units, d may stand above (a) but not above (b).
Addendum (written after a smoke run that put F = 0.15 at z 21 over (b) and showed hand 2 of the last cut of the
manuscript): F = 0.02 and 0.05 added to find the edge; prediction: z(b) of d = 1 about 3 at F = 0.02, about 7 at
F = 0.05 (the response looked linear in F)."""




def run(setting: sources.Sources) -> result.Result:
    """The battery: the direct part (control, manuscript with and without the r/s hook, line start); no hidden position."""
    args = parse_args([])
    args.no_hmm = True
    found = analyse(setting, args)
    off = "r/s hook off"
    numbers = []
    for hand in ("1", "2", "3"):
        res = found["manuscript"][off, LAST_CUT, hand]
        numbers += [
            result.Number(f"d1 {hand}", float(res["share"][1]), "", f"podíl kroku d = 1 mezi dvojicemi na řadě, {LAST_CUT}, ruka {hand}"),
            result.Number(f"z b {hand}", float(res["z"]["b"][1]), "", f"z kroku d = 1 nad nulou se švem (b), ruka {hand}"),
            result.Number(f"z c {hand}", float(res["z"]["c"][1]), "", f"z kroku d = 1 nad nulou s místem v řádku (c), ruka {hand}"),
        ]
    plants = found["plants"]
    edge = min(z for (form, hand, f), z in plants.items() if f == CHECK_F)
    numbers.append(result.Number("plant z b min", edge, "", f"nejslabší z zasazeného kroku (F {result.czech(CHECK_F)}) nad (b) přes podoby a ruce"))
    hits = sorted({(form, hand) for (label, form, hand), res in found["manuscript"].items() if res["z"]["b"][1] >= FINDING_Z and res["z"]["c"][1] >= FINDING_Z})
    numbers.append(result.Number("d1 findings", len(hits), "", "podob a rukou, kde d = 1 stojí nad (b) i (c)"))
    passed = edge >= FINDING_Z
    said = " / ".join(result.czech(float(found["manuscript"][off, LAST_CUT, h]["z"]["b"][1])) for h in ("1", "2", "3"))
    return result.Result(
        name="seam_row_step",
        title="Krok +1 po řadě sedmnácti mezi slovy",
        question="Stojí první jednotka slova o k míst po řadě sedmnácti za první jednotkou slova před ním častěji, než dá šev, místo v řádku a stránka?",
        sentence=f"Krok d = 1 nad nulou se švem ({LAST_CUT}) z ruce 1 / 2 / 3 {said}; d = 1 nad (b) i (c) v {len(hits)} podobách a rukou; zasazený krok s F {result.czech(CHECK_F)} nejslabší z {result.czech(edge)}.",
        numbers=tuple(numbers),
        null="slova rozdaná v kusu psaní (a), mezi místy stránky se stejnou poslední jednotkou slova před i vlastní (b, drží šev), mezi místy se stejným místem v kusu (c); 200 losů",
        check=result.Check(passed, f"zasazený krok +1 v {result.czech(CHECK_F * 100)} % slov musí vyjít nad nulou se švem (z ≥ 3) v každé podobě a ruce (pravidlo baterie z čísel běhu 21. 10.)" + (": prošla." if passed else ": neprošla."), bounds=(result.bound("plant z b min", [z for (form, hand, f), z in plants.items() if f == CHECK_F], f">= {FINDING_Z}", label=f"nejslabší z zasazeného kroku (F {result.czech(CHECK_F)}) nad (b) přes podoby a ruce", summary="every", z=True),)),
        verdict=(result.NO if not hits else result.PARTLY) if passed else result.CHECK_FAILED,
        facts=("I146",),
        reads="jednotky hlavní podoby slova, šest podob korpusu (metrics.STACKS), kusy řádku a znak navíc z box.sources; přímá míra, bez skryté polohy",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args)


def analyse(setting: sources.Sources, args: argparse.Namespace) -> dict:
    """The whole run as the printout shows it; returns the direct rows of the manuscript and the plants' z of d = 1 over (b)."""
    table = Table(Reading(args.q_strip, args.canonical, args.r_twelve), profiled(setting, args.merge_pf, args.rs_hook))
    banner = sources.banner(table.setting.pages(hands="123"))
    say(banner)
    say(f"row of ring 2, places 1 to 17: {' '.join(ROW)}")
    say(f"reading: box.sources, {table.setting.describe()}, first-unit readings weighted {'canonical only' if args.canonical else '1/n'}, q {'stripped' if args.q_strip else 'kept'}, r at {'4 and 12' if args.r_twelve else '4'}, {table.label()}")
    say(f"nulls: {args.nulls} draws each (direct), {args.hmm_nulls} (hidden position); plant F {PLANT_F}, slip {SLIP} to 0 and to +2 each, omit {OMIT}; finding: z >= {FINDING_Z} over (b) and (c)")
    say("")
    say(PREDICTION)

    if args.only_hmm:
        hidden_position(table, args)
        return {"manuscript": {}, "plants": {}, "banner": banner}

    texts = {(form, hand): table.pieces(form, hand) for form in args.forms for hand in args.hands}
    say("\n== Control (direct): plant of the step +1, share of d = 1 among the pairs on the row, z against each null")
    say(f"{'form':<9} {'hand':<4} {'F':>5} {'pairs':>6} {'on row':>7} {'d=1':>6}   {'z(a)':>6} {'z(b)':>6} {'z(c)':>6}   best d over (b)")
    plants = {}
    for (form, hand), pieces in texts.items():
        for f in PLANT_F:
            rng = streams.np_rng(args.seed, "plant", form, hand, f)
            planted = table.plant(pieces, f, rng)
            res = direct(table, Slots(planted, table), args.nulls, rng)
            z = res["z"]
            best = int(np.argmax(z["b"]))
            plants[form, hand, f] = float(z["b"][1])
            say(f"{form:<9} {hand:<4} {f:>5.2f} {res['pairs']:>6} {res['on_row']:>7.1%} {res['share'][1]:>6.1%}   {z['a'][1]:>6.1f} {z['b'][1]:>6.1f} {z['c'][1]:>6.1f}   d={best} z {z['b'][best]:.1f}")

    readings = [table] + ([] if args.rs_hook or args.no_hook_supplement else [Table(table.reading, profiled(setting, args.merge_pf, True))])
    found = {}
    for t in readings:
        label = t.label()
        hooked = texts if t is table else {(form, hand): t.pieces(form, hand) for form in args.forms for hand in args.hands}
        say(f"\n== Manuscript (direct, {label}): share of every step d among neighbouring pairs on the row; null mean and z")
        for (form, hand), pieces in hooked.items():
            res = direct(t, Slots(pieces, t), args.nulls, streams.np_rng(args.seed, "manuscript", label, form, hand))
            found[label, form, hand] = res
            print_direct(form, hand, res)

        say(f"\n== Line start ({label}): the extra sign in front of the line -> first unit of the first word (forms with the letters layer)")
        say("   null: the extra signs dealt among the lines of the same page that have one")
        for (form, hand), pieces in hooked.items():
            if "letters" in metrics.STACKS[form]:
                print_line_start(form, hand, line_start(t, Slots(pieces, t), args.nulls, streams.np_rng(args.seed, "line start", label, form, hand)))

    if not args.q_strip:
        say(f"\n== Supplement: q stripped (the unit after q is the first unit), form {LAST_CUT}, {table.label()}")
        stripped = Table(Reading(True, args.canonical, args.r_twelve), table.setting)
        for hand in args.hands:
            print_direct(LAST_CUT, hand, direct(stripped, Slots(stripped.pieces(LAST_CUT, hand), stripped), args.nulls, streams.np_rng(args.seed, "q stripped", hand)))

    if not args.no_hmm:
        hidden_position(table, args)

    say("\n== Summary (direct): steps d with z >= %.0f over both (b) and (c)" % FINDING_Z)
    for (label, form, hand), res in found.items():
        hits = [d for d in range(PLACES) if res["z"]["b"][d] >= FINDING_Z and res["z"]["c"][d] >= FINDING_Z]
        low = [d for d in range(PLACES) if res["z"]["b"][d] <= -FINDING_Z and res["z"]["c"][d] <= -FINDING_Z]
        say(f"{label:<14} {form:<9} hand {hand}: above {hits or '-'}; below {low or '-'}")
    return {"manuscript": found, "plants": plants, "banner": banner}


def profiled(setting: sources.Sources, merge_pf: bool, rs_hook: bool) -> sources.Sources:
    """The setting with p and f merged and the r/s hook switched on when asked (on top of its profile)."""
    alphabet = dataclasses.replace(setting.alphabet, merge_pf=setting.alphabet.merge_pf or merge_pf, rs_hook=setting.alphabet.rs_hook or rs_hook)
    return dataclasses.replace(setting, alphabet=alphabet)


class Reading:
    """
    The reading parameters beyond the alphabet profile: q stripped, the canonical first-unit reading only, r on place
    12 too. p and f merged and the r/s hook (a bare r or s read as either; RemoteFox 21 Oct 2026: the transcription
    mixes them, and r is place 4 of the row while s is off it) are switches of the profile (Table.setting).
    """

    def __init__(self, q_strip: bool, canonical: bool, r_twelve: bool) -> None:
        self.q_strip, self.canonical, self.r_twelve = q_strip, canonical, r_twelve


class Piece:
    """A piece of writing: its page, the symbols of the extra sign in front of it (or None) and its word profiles."""

    def __init__(self, page: str, letter: tuple[tuple[int, float], ...] | None, words: list[int]) -> None:
        self.page, self.letter, self.words = page, letter, words


class Table:
    """
    Every word as a profile: the symbols of its first unit with their weights (a symbol is a row place 0..16 or an
    off-row unit, PLACES + n), the symbol of its canonical first unit and its last unit (canonical reading).
    """

    def __init__(self, reading: Reading, setting: sources.Sources) -> None:
        self.reading = reading
        self.setting = setting
        self.off_row: dict[str, int] = {}
        self.firsts: list[tuple[tuple[int, float], ...]] = []
        self.canon: list[int] = []
        self.last: list[int] = []
        self.lasts: dict[str, int] = {}
        self.ids: dict[tuple, int | None] = {}
        self._matrix: np.ndarray | None = None

    def symbols(self, unit: str) -> tuple[tuple[int, float], ...]:
        if unit == "r" and self.reading.r_twelve:
            return ((3, 0.5), (11, 0.5))
        if unit in PLACE_OF:
            return ((PLACE_OF[unit], 1.0),)
        return ((PLACES + self.off_row.setdefault(unit, len(self.off_row)), 1.0),)

    def label(self) -> str:
        return f"r/s hook {'on' if self.setting.alphabet.rs_hook else 'off'}"

    def word(self, word: sources.Word) -> int | None:
        key = ("w", word.written)
        if key in self.ids:
            return self.ids[key]

        units = list(word.units)
        if not units:
            self.ids[key] = None
            return None

        i = 1 if self.reading.q_strip and units[0] == (("q",),) and len(units) > 1 else 0
        readings = units[i][:1] if self.reading.canonical else units[i]
        weights: Counter = Counter()
        for r in readings:
            for s, w in self.symbols(r[0]):
                weights[s] += w / len(readings)
        return self.add(key, tuple(sorted(weights.items())), self.symbols(units[i][0][0])[0][0], units[-1][0][-1])

    def planted(self, place: int, last: int) -> int:
        key = ("p", place, last)
        if key not in self.ids:
            self.ids[key] = self.add_profile(((place, 1.0),), place, last)
        return self.ids[key]

    def add(self, key: tuple, firsts: tuple[tuple[int, float], ...], canon_symbol: int, last: str) -> int:
        self.ids[key] = self.add_profile(firsts, canon_symbol, self.lasts.setdefault(last, len(self.lasts)))
        return self.ids[key]

    def add_profile(self, firsts: tuple[tuple[int, float], ...], canon_symbol: int, last: int) -> int:
        self.firsts.append(firsts)
        self.canon.append(canon_symbol)
        self.last.append(last)
        return len(self.firsts) - 1

    def matrix(self) -> np.ndarray:
        """Profiles x symbols, the weights of the first unit."""
        shape = (len(self.firsts), PLACES + len(self.off_row))
        if self._matrix is None or self._matrix.shape != shape:
            m = np.zeros(shape)
            for i, firsts in enumerate(self.firsts):
                for s, w in firsts:
                    m[i, s] += w
            self._matrix = m
        return self._matrix

    def pieces(self, form: str, hand: str) -> list[Piece]:
        """
        The text of paragraphs of one hand in one form as pieces of writing (box.sources Word.part), the extra sign of
        the line on its first piece when the form takes it off (layer letters) and the word it stands on gives words.
        """
        layers = metrics.STACKS[form]
        letters = "letters" in layers
        out: list[Piece] = []
        for page in self.setting.pages(hands=hand, layers=layers):
            if page.name == "f57v":
                continue

            for line in page.lines():
                here = None
                for w in line:
                    profile = self.word(w)
                    if (w.locus, w.part) != here:
                        if profile is None:
                            continue
                        here = (w.locus, w.part)
                        letter = self.symbols(w.sign) if letters and w.sign else None
                        out.append(Piece(page.name, letter, []))
                    if profile is not None:
                        out[-1].words.append(profile)
        return out

    def plant(self, pieces: list[Piece], f: float, rng: np.random.Generator) -> list[Piece]:
        """The plant of the module docstring on these pieces."""
        out = []
        for pc in pieces:
            pos = place_of(pc.letter)
            words = []
            for w in pc.words:
                if pos is None:
                    pos = self.canon[w] if self.canon[w] < PLACES else None
                    words.append(w)
                    continue

                if rng.random() < f:
                    x = rng.random()
                    pos = (pos + (0 if x < SLIP else 2 if x < 2 * SLIP else 1)) % PLACES
                    if pos in WRITTEN_PLACES:
                        w = self.planted(pos, self.last[w])
                elif self.canon[w] < PLACES:
                    pos = self.canon[w]
                if rng.random() >= OMIT:
                    words.append(w)
            if words:
                out.append(Piece(pc.page, pc.letter, words))
        return out


def place_of(symbols: tuple[tuple[int, float], ...] | None) -> int | None:
    """The row place of an extra sign that stands on one place of the row, else None."""
    if symbols and symbols[0][0] < PLACES and symbols[0][1] >= 0.5:
        return symbols[0][0]
    return None


class Slots:
    """The words of a text as slots (page, piece, place in the piece) with the groups the nulls deal inside."""

    def __init__(self, pieces: list[Piece], table: Table) -> None:
        self.table = table
        self.pieces = pieces
        word, page, piece, pos, prev_last = [], [], [], [], []
        pages: dict[str, int] = {}
        self.first_slot, letter_rows, letter_pages = [], [], []
        for i, pc in enumerate(pieces):
            pid = pages.setdefault(pc.page, len(pages))
            if pc.letter is not None:
                self.first_slot.append(len(word))
                row = np.zeros(PLACES)
                for s, w in pc.letter:
                    if s < PLACES:
                        row[s] += w
                letter_rows.append(row)
                letter_pages.append(pid)
            for j, w in enumerate(pc.words):
                word.append(w)
                page.append(pid)
                piece.append(i)
                pos.append(j)
                prev_last.append(-1 if j == 0 else table.last[pc.words[j - 1]])
        self.word = np.array(word)
        piece_a = np.array(piece)
        own_last = np.array([table.last[w] for w in word])
        self.left = np.flatnonzero(piece_a[:-1] == piece_a[1:])
        self.right = self.left + 1
        self.groups = {
            "a": piece_a,
            "b": group_ids(np.array(page), np.array(prev_last), own_last),
            "c": group_ids(np.array(page), np.array(pos)),
        }
        self.first_slot = np.array(self.first_slot, dtype=int)
        self.letters = np.array(letter_rows).reshape(-1, PLACES)
        self.letter_pages = np.array(letter_pages, dtype=int)
        self.piece_of = piece_a
        self.pos = np.array(pos)


def group_ids(*columns: np.ndarray) -> np.ndarray:
    return np.unique(np.stack(columns, axis=1), axis=0, return_inverse=True)[1].ravel()


class Dealer:
    """Deals values again at random among the places of the same group (integer group ids)."""

    def __init__(self, groups: np.ndarray) -> None:
        self.groups = groups.astype(np.float64)
        self.base = np.argsort(groups, kind="stable")

    def __call__(self, values: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        order = np.argsort(self.groups + rng.random(len(self.groups)) * 0.5)
        out = np.empty_like(values)
        out[self.base] = values[order]
        return out


def dealt(groups: np.ndarray, values: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    return Dealer(groups)(values, rng)


STEP_OF = ((np.arange(PLACES)[None, :] - np.arange(PLACES)[:, None]) % PLACES).ravel()


def steps(rows_before: np.ndarray, rows_after: np.ndarray) -> np.ndarray:
    """The weight of every step d = place(after) - place(before) mod 17 summed over the pairs."""
    return np.bincount(STEP_OF, weights=(rows_before.T @ rows_after).ravel(), minlength=PLACES)


def direct(table: Table, slots: Slots, nulls: int, rng: np.random.Generator) -> dict:
    """The step distribution of the text and of every null, the z of every share."""
    row = table.matrix()[:, :PLACES]

    def measure(word: np.ndarray) -> tuple[np.ndarray, float]:
        hist = steps(row[word[slots.left]], row[word[slots.right]])
        return hist / max(1e-12, hist.sum()), hist.sum() / max(1, len(slots.left))

    share, on_row = measure(slots.word)
    out = {"pairs": len(slots.left), "share": share, "on_row": on_row, "mean": {}, "z": {}, "on_row_null": {}}
    for name, groups in slots.groups.items():
        deal = Dealer(groups)
        draws = [measure(deal(slots.word, rng)) for _ in range(nulls)]
        shares = np.array([s for s, _ in draws])
        out["mean"][name] = shares.mean(0)
        out["z"][name] = zscore(share, shares)
        out["on_row_null"][name] = float(np.mean([o for _, o in draws]))
    return out


def zscore(value: np.ndarray, draws: np.ndarray) -> np.ndarray:
    sd = draws.std(0, ddof=1)
    return np.where(sd > 0, (value - draws.mean(0)) / np.where(sd > 0, sd, 1), 0.0)


def print_direct(form: str, hand: str, res: dict) -> None:
    say(f"\n-- {form}, hand {hand}: {res['pairs']} pairs, on the row {res['on_row']:.1%} (nulls a/b/c {res['on_row_null']['a']:.1%} / {res['on_row_null']['b']:.1%} / {res['on_row_null']['c']:.1%})")
    say(f"   {'d':>3} {'ms':>6}   {'(a)':>6} {'z':>6}   {'(b)':>6} {'z':>6}   {'(c)':>6} {'z':>6}")
    for d in range(PLACES):
        cells = "   ".join(f"{res['mean'][n][d]:>6.1%} {res['z'][n][d]:>6.1f}" for n in "abc")
        say(f"   {d:>3} {res['share'][d]:>6.1%}   {cells}")


def line_start(table: Table, slots: Slots, nulls: int, rng: np.random.Generator) -> dict:
    """The step from the extra sign to the first unit of the first word, against the signs dealt within the page."""
    row = table.matrix()[:, :PLACES]
    first = row[slots.word[slots.first_slot]]

    def measure(letters: np.ndarray) -> tuple[np.ndarray, float]:
        hist = steps(letters, first)
        return hist / max(1e-12, hist.sum()), hist.sum() / max(1, len(first))

    share, on_row = measure(slots.letters)
    index = np.arange(len(slots.letters))
    deal = Dealer(slots.letter_pages)
    shares = np.array([measure(slots.letters[deal(index, rng)])[0] for _ in range(nulls)])
    letters_on_row = float(slots.letters.sum(1).mean()) if len(slots.letters) else 0.0
    return {"lines": len(first), "letters_on_row": letters_on_row, "on_row": on_row, "share": share, "mean": shares.mean(0), "z": zscore(share, shares)}


def print_line_start(form: str, hand: str, res: dict) -> None:
    top = np.argsort(-np.abs(res["z"]))[:4]
    shown = ", ".join(f"d={d} {res['share'][d]:.0%} ({res['mean'][d]:.0%}, z {res['z'][d]:+.1f})" for d in top)
    say(f"{form:<9} hand {hand}: {res['lines']} lines with an extra sign, sign on the row {res['letters_on_row']:.0%}, pair on the row {res['on_row']:.0%}; d=1 {res['share'][1]:.0%} ({res['mean'][1]:.0%}, z {res['z'][1]:+.1f}); largest |z|: {shown}")


def hidden_position(table: Table, args: argparse.Namespace) -> None:
    kinds = args.hmm_null_kinds
    say(f"\n== Hidden position ({table.label()}): gain of the model with step k over the free model, bits per word; eps = share of words off the step")
    say(f"   control first (plant, form {LAST_CUT}), then the manuscript; z against the nulls {', '.join(kinds)} drawn with the same code")
    for hand in [h for h in args.hands if h != "1" and not args.no_hmm_plant]:
        pieces = table.pieces(LAST_CUT, hand)
        for f in HMM_PLANT_F:
            rng = streams.np_rng(args.seed, "hidden plant", hand, f)
            slots = Slots(table.plant(pieces, f, rng), table)
            gains, eps, nulls = hmm_with_nulls(table, slots, kinds, args.hmm_nulls, rng)
            best = int(np.argmax(gains))
            cells = "; ".join(f"({n}) {v[:, 1].mean():+.4f} max {v[:, 1].max():+.4f} z {zscore(gains, v)[1]:+.1f}" for n, v in nulls.items())
            say(f"plant F {f:.2f} hand {hand}: best k {best} gain {gains[best]:+.4f} (eps {eps[best]:.2f}); k=1 gain {gains[1]:+.4f}; k=1 under {cells}")

    for form in args.hmm_forms:
        for hand in args.hands:
            slots = Slots(table.pieces(form, hand), table)
            gains, eps, nulls = hmm_with_nulls(table, slots, kinds, args.hmm_nulls, streams.np_rng(args.seed, "hidden", table.label(), form, hand))
            z = {n: zscore(gains, v) for n, v in nulls.items()}
            say(f"\n-- {form}, hand {hand}: {len(slots.word)} words, {len(slots.pieces)} pieces; best k {int(np.argmax(gains))}")
            say(f"   {'k':>3} {'gain':>8} {'eps':>5}" + "".join(f"   {'(' + n + ')':>8} {'z':>6}" for n in nulls))
            for k in range(PLACES):
                say(f"   {k:>3} {gains[k]:>+8.4f} {eps[k]:>5.2f}" + "".join(f"   {nulls[n][:, k].mean():>+8.4f} {z[n][k]:>6.1f}" for n in nulls))


def hmm_with_nulls(table: Table, slots: Slots, kinds: str, draws: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray, dict[str, np.ndarray]]:
    gains, eps = hmm_gains(table, slots, slots.word)
    nulls = {}
    for n in kinds:
        deal = Dealer(slots.groups[n])
        nulls[n] = np.array([hmm_gains(table, slots, deal(slots.word, rng))[0] for _ in range(draws)])
    return gains, eps, nulls


def hmm_gains(table: Table, slots: Slots, word: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The gain (bits per word) of the model with step k = 0..16 over the free model, and its learned eps."""
    full = table.matrix().astype(np.float32)
    lengths = np.bincount(slots.piece_of)
    order = np.argsort(-lengths, kind="stable")
    rank = np.empty_like(order)
    rank[order] = np.arange(len(order))
    obs = np.zeros((len(lengths), int(lengths.max()), full.shape[1]), dtype=np.float32)
    obs[rank[slots.piece_of], slots.pos] = full[word]
    start = np.array([-1 if (p := place_of(pc.letter)) is None else p for pc in slots.pieces])[order]
    active = np.array([(lengths > t).sum() for t in range(obs.shape[1])])
    ll, eps = fit_hidden(obs, active, start, HMM_ITERATIONS)
    return (ll[:PLACES] - ll[PLACES]) / math.log(2) / len(word), eps[:PLACES]


def fit_hidden(obs: np.ndarray, active: np.ndarray, start: np.ndarray, iterations: int) -> tuple[np.ndarray, np.ndarray]:
    """
    EM of the 17 step models and the free model at once (the hidden position of the module docstring) on lines
    sorted by length, longest first (active[t] lines have a word at t); returns the log-likelihood (nats) and eps
    of every model, the free one last.
    """
    f32 = np.float32
    n_models = PLACES + 1
    ks = np.array(list(range(PLACES)) + [0])
    free = np.arange(n_models) == PLACES
    n_lines, length, n_symbols = obs.shape
    row = obs[:, :, :PLACES]
    freq = obs.sum((0, 1)).astype(np.float64) + 1e-3
    lam = np.full((n_models, PLACES), 0.5)
    back = np.tile(freq / freq.sum(), (n_models, 1))
    pi = np.full((n_models, PLACES), 1 / PLACES)
    eps = np.where(free, 1.0, 0.5)
    ahead = ((np.arange(PLACES)[None, :] - ks[:, None]) % PLACES)[:, None, :]
    behind = ((np.arange(PLACES)[None, :] + ks[:, None]) % PLACES)[:, None, :]
    has_start = (start >= 0)[None, :, None]
    onehot = np.zeros((n_models, n_lines, PLACES), dtype=f32)
    lines = np.flatnonzero(start >= 0)
    for m, k in enumerate(ks):
        onehot[m, lines, (start[lines] + k) % PLACES] = 1.0
    ll = np.zeros(n_models)
    for it in range(iterations + 1):
        e1, e2 = eps.astype(f32)[:, None, None], (1 - eps).astype(f32)[:, None, None]
        pi32, lam32 = pi.astype(f32), lam.astype(f32)
        bw = np.einsum("lts,ms->mlt", obs, back.astype(f32))
        emit = lam32[:, None, None, :] * row[None] + (1 - lam32)[:, None, None, :] * bw[..., None]
        alpha = np.zeros((n_models, n_lines, length, PLACES), dtype=f32)
        scale = np.ones((n_models, n_lines, length), dtype=f32)
        prior = np.where(has_start, e2 * onehot + e1 * pi32[:, None, :], pi32[:, None, :])
        a = prior * emit[:, :, 0]
        scale[:, :, 0] = a.sum(2)
        alpha[:, :, 0] = a / scale[:, :, 0, None]
        for t in range(1, length):
            n = active[t]
            prev = alpha[:, :n, t - 1]
            a = (e2 * np.take_along_axis(prev, np.broadcast_to(ahead, prev.shape), 2) + e1 * pi32[:, None, :]) * emit[:, :n, t]
            scale[:, :n, t] = a.sum(2)
            alpha[:, :n, t] = a / scale[:, :n, t, None]
        ll = np.log(scale.astype(np.float64)).sum((1, 2))
        if it == iterations:
            return ll, eps

        beta = np.ones((n_models, n_lines, PLACES), dtype=f32)
        lam_num = np.zeros((n_models, PLACES))
        lam_den = np.zeros((n_models, PLACES))
        back_num = np.zeros((n_models, n_symbols))
        shift_total = np.zeros(n_models)
        pi_moves = np.zeros((n_models, PLACES))
        pi_starts = np.zeros((n_models, PLACES))
        for t in range(length - 1, -1, -1):
            n = active[t]
            b = beta[:, :n]
            g = alpha[:, :n, t] * b
            et = emit[:, :n, t]
            r = lam32[:, None, :] * row[None, :n, t, :] / et
            lam_num += (g * r).sum(1)
            lam_den += g.sum(1)
            back_num += np.einsum("ml,ls->ms", (g * (1 - r)).sum(2) / bw[:, :n, t], obs[:n, t, :])
            v = et * b / scale[:, :n, t, None]
            if t > 0:
                v_ahead = np.take_along_axis(v, np.broadcast_to(behind, v.shape), 2)
                shift_total += (e2 * alpha[:, :n, t - 1] * v_ahead).sum((1, 2))
                pi_moves += (e1 * pi32[:, None, :] * v).sum(1)
                beta[:, :n] = e2 * v_ahead + e1 * (pi32[:, None, :] * v).sum(2, keepdims=True)
            else:
                shift_total += np.where(has_start, e2 * onehot * v, 0.0).sum((1, 2))
                pi_moves += np.where(has_start, e1 * pi32[:, None, :] * v, 0.0).sum(1)
                pi_starts += np.where(has_start, 0.0, pi32[:, None, :] * v).sum(1)
        lam = np.clip(lam_num / np.maximum(lam_den, 1e-12), 1e-6, 1 - 1e-6)
        back = back * back_num + 1e-12
        back /= back.sum(1, keepdims=True)
        counts = pi_moves + pi_starts + 1e-9
        pi = counts / counts.sum(1, keepdims=True)
        eps = np.where(free, 1.0, np.clip(pi_moves.sum(1) / np.maximum(pi_moves.sum(1) + shift_total, 1e-12), 1e-6, 1.0))
    return ll, eps


def say(text: str) -> None:
    print(text, flush=True)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    p.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    p.add_argument("--forms", nargs="+", default=list(FORMS), choices=FORMS)
    p.add_argument("--hands", nargs="+", default=list(HANDS))
    p.add_argument("--nulls", type=int, default=NULLS)
    p.add_argument("--hmm-nulls", type=int, default=HMM_NULLS)
    p.add_argument("--no-hmm", action="store_true")
    p.add_argument("--only-hmm", action="store_true")
    p.add_argument("--hmm-forms", nargs="*", default=list(HMM_FORMS), choices=FORMS)
    p.add_argument("--no-hmm-plant", action="store_true")
    p.add_argument("--hmm-null-kinds", default="abc", help="which nulls the hidden position draws (a, b, c)")
    p.add_argument("--q-strip", action="store_true")
    p.add_argument("--canonical", action="store_true")
    p.add_argument("--merge-pf", action="store_true")
    p.add_argument("--r-twelve", action="store_true")
    p.add_argument("--rs-hook", action="store_true", help="read a bare r or s as either (canon_alphabet rs_hook) in the whole run")
    p.add_argument("--no-hook-supplement", action="store_true", help="skip the manuscript read again with the r/s hook")
    p.add_argument("--seed", type=int, default=SEED)
    return p.parse_args(argv)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
