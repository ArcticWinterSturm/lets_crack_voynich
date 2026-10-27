"""
The check of word_link.py (the link word -> next word inside a line against the in-line permutation, with the guard
of diversity and the band of period languages), its value on the manuscript, and the retro reading of the finished
runs (RemoteFox, 23 Oct 2026: put it everywhere, just to verify).

Question  (check) does the link fall with the decipherment going wrong, and is it ~0 at 0 %? Does the guard call
          periodic goulash degenerate and real languages language? (manuscript) is the link of the manuscript's
          words ~0, on the five pages and the whole book? (retro) do the readings of the finished brute force
          runs have a link, and of what class?
Measure   word_link.judge: excess of the observed MI over the in-line permutation (DRAWS draws) for whole words,
          their inner part (edges off: they carry the seam), length, the TOP words + other; diversity; the band of
          the period languages of the same shape; the class degenerate / garbage / language / none.
Check     (a) the guard: fresh windows of every language in the shape of the five pages, natural words and their
          letters recut into the manuscript's word lengths (goulash of half-words), against their own band:
          expected language; periodic texts (`aiai aiaia`, runs of i, `_ n e n n` from four symbols and an empty
          word) expected degenerate; a cycle of 400 distinct words read in order (diverse, every word fixes the
          next) expected garbage.
          (b) the machines planted in the sieve (sieve_grammar.plants(): 23 programs x rules x unit C, RemoteFox's
          examples first) encipher a language of data/period in the shape of the five pages, F = 0.3 nulls
          inside the words, 4 % local errors of the scribe (half a wrong piece, half a copy error of one unit; the
          state never slips); the plain chunk of one cipher word is one unit C (sieve_grammar.generate). The
          reader cuts the cipher words at the true pieces (generous) and reads every piece at a turn through the
          inverse table of that turn (the true cell when several write it: generous again). Two axes:
            key    the share of cells read as their true letter; the others' letters deranged among them;
            state  the share of words read at the true turn; the others at a random wrong turn (one per word).
          "key X %" in the table = X % of both; then key 0 % at the true state and state 0 % with the true key.
Prediction (written before the numbers) the excess falls with "key X %" and is ~0 at 0 %; key 0 % at the true
          state keeps it (the measure is blind to a relabelling of letters, see word_link); state 0 % kills it.
          For C = word the readings are words and the excess is large; C = letter gives letter bigrams as
          "words", also large; group and syllable (goulash) smaller but above the null. The cipher text itself:
          near 0 for machines turning inside a line, clearly above for C = word with a fixed turn (a substitution).
          Manuscript: inner ~0 on every page and the book; whole words a little above 0 through the seam.
Manuscript (also with the null "seam" of word_link: every word swapped for a word with the same first and last
          unit, the seam kept; the measuring rules want a null that keeps what is known) ZL through the canon (sieve_targets.coarse_word: canonical reading, coarse alphabet, benches one
          symbol; rs_hook as a second variant, canon rule 6), stack bucket; RemoteFox's readings of the pages
          he has read replace ZL with --reading remotefox.
Retro     the printed readings of lamac_hruba_read (data/try/, data/*hruba_read*_run.txt, and the readings of the best
          s3b programs, data/word_link_retro_read*_run.txt, whose own `word link` line is on the whole reading): every `   -> ` line is
          a line of read words (`_` an empty word, `?` a word without a turn, which splits the line); the band
          of each file's own shape. Only the printed lines (10 to 15 a page), not the whole sample.

Sieve     (sieve) the conditions M28 (inner), M28c (core) and M28w (whole words) of sieve_targets.py on the machine's CIPHER text,
          checked as sieve_grammar.check checks floor 2: every planted machine's own text is its "manuscript", the
          band its value +- the tol of sieve_targets.json; SIEVE_DRAWS draws of a new key and language, each at every
          F of the grid, pass when the text at ANY F is inside (F an axis); a condition is usable when every plant
          passes >= 95 %. Then what it would cut: SIEVE_RANDOM random machines of the grammar (lengths 2 and 3, a
          random rule and C, sieve_grammar.random_machine), one text each at a random F, outside the manuscript's
          band of hand 2 (sieve_axes.bands) for M28, M28w, and M13 (the old whole-word condition) beside them.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/word_link_check.py check > word_link_check_run.txt
(--parts guard / machines / manuscript runs a part alone, --workers 1 for one worker)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/word_link_check.py sieve > word_link_sieve_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/word_link_check.py retro > word_link_retro_run.txt
"""

from __future__ import annotations

import sys
import glob
import math
import random
import argparse
from pathlib import Path
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import pool_outputs  # noqa: E402
import word_link as wl  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402

PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
CHECK_LANGUAGES = ("latin", "oldczech", "mhg")
F_NULLS = 0.3
ERRORS = 0.04
LEVELS = (1.0, 0.5, 0.25, 0.0)
GUARD_WINDOWS = 3
BAND_WINDOWS = 2
BAND_DRAWS = 8
SEED = 23
SIEVE_CODES = ("M28", "M28c", "M28w", "M13")
SIEVE_DRAWS = 10
SIEVE_RANDOM = 120


def main() -> None:
    corpus.reading_from_argv()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("check", "retro", "sieve"))
    p.add_argument("--parts", default="guard,machines,manuscript", help="check: the parts to run (guard, machines, manuscript)")
    p.add_argument("--workers", type=int, default=2)
    args = p.parse_args()
    if args.mode == "check":
        check(args.workers, args.parts.split(","))
    elif args.mode == "sieve":
        sieve(args.workers)
    else:
        retro()


def check(workers: int, parts: list[str]) -> None:
    five = manuscript_pages(PAGES, False)
    shape_lines = [line for page in five.values() for line in page]
    print("CHECK of word_link (word -> next word in a line, MI over the in-line permutation; excess in bits, z over the null)")
    print(f"text shape: the five pages {' '.join(PAGES)}, {len(shape_lines)} lines, {sum(map(len, shape_lines))} words; band: {len(wl.LANGUAGES)} languages x {BAND_WINDOWS} windows x 2 cuts, slack {wl.SLACK}")
    print("PREDICTION (before the numbers): (a) language windows -> language, periodic goulash -> degenerate, the word cycle -> garbage;")
    print("  (b) the excess falls with key X % (key and state both) and is ~0 at 0 %; key 0 % at the true state keeps it (blind to a")
    print("  relabelling), state 0 % kills it; C word and letter large, group and syllable smaller; cipher text ~0 where the turn moves")
    print("  inside the line; manuscript inner ~0, whole words a little above 0 (seam).", flush=True)

    if "guard" in parts:
        print("\n== (a) the guard")
        guard(shape_lines)
    if "machines" in parts:
        machines(workers)
    if "manuscript" in parts:
        print("\n== (c) the manuscript (ZL through the canon, coarse alphabet; stack bucket)")
        manuscript_report()


def machines(workers: int) -> None:
    print("\n== (b) machines of the sieve: plain -> cipher -> read on two axes (key, state); excess word / inner / top, class")
    jobs = [(i, CHECK_LANGUAGES[i % len(CHECK_LANGUAGES)]) for i in range(len(sg.plants()))]
    with Pool(workers) as pool:
        rows = pool.map(machine_job, jobs)
    summary: dict[str, list[float]] = {}
    for row in rows:
        print(f"\n  {row['machine']}  [{row['lang']}, {row['lost']:.0%} letters lost]")
        for name, text in row["texts"].items():
            print(f"    {name:<26} {text}")
        for name, v in row["inner"].items():
            summary.setdefault(name, []).append(v)
    print("\n  summary over the machines, excess of the inner variant (median, share with class language):")
    for name, xs in summary.items():
        langs = sum(1 for r in rows if r["labels"].get(name) == "language")
        print(f"    {name:<26} median {sorted(xs)[len(xs) // 2]:+.3f}   language {langs}/{len(rows)}   word median {sorted(r['word'][name] for r in rows)[len(rows) // 2]:+.3f}")


def guard(shape_lines: list[list[tuple]]) -> None:
    rng = random.Random(SEED)
    shape = [[len(w) for w in line] for line in shape_lines]
    counts: Counter = Counter()
    for group in wl.LANGUAGES:
        words = wl.period_words(group)
        for _ in range(GUARD_WINDOWS):
            for cut in wl.CUTS:
                text = wl.period_text(words, shape, cut, rng)
                v = wl.judge(text, seed=rng.randrange(1 << 30), band_windows=BAND_WINDOWS, band_draws=BAND_DRAWS)
                counts[cut, v.label] += 1
                print(f"  {group:<10} {cut:<7} {wl.describe(v)}", flush=True)
    for cut in wl.CUTS:
        print(f"  {cut}: " + ", ".join(f"{label} {n}" for (c, label), n in sorted(counts.items()) if c == cut))
    for name, text in degenerate_plants(shape_lines, rng).items():
        v = wl.judge(text, seed=1, band_windows=BAND_WINDOWS, band_draws=BAND_DRAWS)
        print(f"  plant {name:<14} {wl.describe(v)}", flush=True)


def degenerate_plants(shape_lines: list[list[tuple]], rng: random.Random) -> dict[str, list[list[str]]]:
    """Periodic goulash and a deterministic word cycle in the shape of the five pages."""
    periodic, iii, nene, cycle = [], [], [], []
    ring = ["".join(rng.choice("abcdefghilmnoprstu") for _ in range(rng.randint(3, 8))) for _ in range(400)]
    at = 0
    for line in shape_lines:
        n = len(line)
        periodic.append([("aiai", "aiaia")[j % 2] for j in range(n)])
        iii.append(["i" * rng.randint(1, 5) for _ in range(n)])
        nene.append([rng.choice(("", "n", "e", "n", "nn")) for _ in range(n)])
        cycle.append([ring[(at + j) % len(ring)] for j in range(n)])
        at += n
    return {"aiai aiaia": periodic, "runs of i": iii, "_ n e n n": nene, "word cycle": cycle}


def machine_job(job: tuple[int, str]) -> dict:
    index, group = job
    machine = sg.plants()[index]
    device = sg.Device(sg.wheel(), machine.program)
    rng = random.Random(SEED * 1000 + index)
    shape = [len(line) for page in manuscript_pages(PAGES, False).values() for line in page]
    lines, lost, key = encipher(device, machine, group, shape, rng)
    inverse = inverse_tables(device)
    settings = [(f"key {lv:.0%}", lv, lv) for lv in LEVELS] + [("key 0 %, true state", 0.0, 1.0), ("state 0 %, true key", 1.0, 0.0)]
    texts, inner, word, labels = {}, {}, {}, {}
    cipher = [[st.coarse(tuple(u for piece in w for u in piece[-1])) for w in line] for line in lines]
    v = wl.judge(cipher, seed=1, band_windows=BAND_WINDOWS, band_draws=BAND_DRAWS)
    texts["cipher text"] = wl.describe(v)
    inner["cipher text"], word["cipher text"], labels["cipher text"] = v.link["inner"].excess, v.link["word"].excess, v.label
    for name, key_ok, state_ok in settings:
        read = decipher(lines, key, inverse, key_ok, state_ok, random.Random(index * 31 + int(100 * key_ok) + 7 * int(100 * state_ok)))
        v = wl.judge(read, seed=1, band_windows=BAND_WINDOWS, band_draws=BAND_DRAWS)
        sample = " ".join(read[3][:8])
        texts[name] = f"{wl.describe(v)}\n{'':30}e.g. {sample}"
        inner[name], word[name], labels[name] = v.link["inner"].excess, v.link["word"].excess, v.label
    return {"machine": str(machine), "lang": group, "lost": lost, "texts": texts, "inner": inner, "word": word, "labels": labels}


def encipher(device: sg.Device, machine: sg.Machine, group: str, shape: list[int], rng: random.Random) -> tuple[list[list[list[tuple]]], float, dict[str, int]]:
    """
    The machine's text in `shape` (words per line), as sieve_grammar.generate without markers or q: every word a
    list of pieces, a piece (letter, cell, turn, units) or (None, None, turn, units) for a null; and the key.
    """
    key = sg.key_of(device, group, rng)
    letters = list(key)
    source = sg.foreign_source()
    chunks = sg.plain_chunks(group, machine.unit, rng)
    units_pool = sorted({u for w in source for u in w})
    lost = done = 0
    lines = []
    page_turn = rng.randrange(sg.STEPS)
    for line_no, n_words in enumerate(shape):
        setting = sg.Setting(device, machine, rng, page_turn, line_no)
        line = []
        while len(line) < n_words:
            setting.start_word()
            pieces: list[tuple] = []
            for _ in range(8):
                for c in next(chunks):
                    done += 1
                    turn = setting.current()
                    setting.advance()
                    cell = key.get(c)
                    roll = rng.random()
                    if roll < ERRORS / 2:
                        cell = key[rng.choice(letters)]
                    piece = written_piece(device, cell, turn, rng)
                    if not piece:
                        lost += 1
                        continue
                    if ERRORS / 2 <= roll < ERRORS:
                        i = rng.randrange(len(piece))
                        piece = piece[:i] + (rng.choice(units_pool),) + piece[i + 1 :]
                    pieces.append((c, key.get(c), turn, piece))
                    while rng.random() < F_NULLS:
                        src = rng.choice(source)
                        n = min(len(piece), len(src))
                        s = rng.randrange(len(src) - n + 1)
                        pieces.append((None, None, turn, tuple(src[s : s + n])))
                if pieces:
                    break
            if not pieces:
                pieces = [(None, None, setting.current(), tuple(rng.choice(source)))]
            setting.end_word(pieces[-1][-1][-1])
            line.append(pieces)
        lines.append(line)
    return lines, lost / max(1, done), key


def written_piece(device: sg.Device, cell: int | None, turn: int, rng: random.Random) -> tuple | None:
    if cell is None:
        return None
    positions = device.cells[cell]
    for pos in rng.sample(positions, len(positions)):
        piece = device.piece(pos, turn)
        if piece:
            return piece
    return None


def inverse_tables(device: sg.Device) -> list[dict[tuple, list[int]]]:
    """For every turn: the piece -> the cells with an item writing it at that turn."""
    out = []
    for turn in range(sg.STEPS):
        table: dict[tuple, list[int]] = {}
        for cell, positions in enumerate(device.cells):
            for pos in positions:
                piece = device.piece(pos, turn)
                if piece and cell not in table.get(piece, []):
                    table.setdefault(piece, []).append(cell)
        out.append(table)
    return out


def decipher(lines: list[list[list[tuple]]], key: dict[str, int], inverse: list[dict], key_ok: float, state_ok: float, rng: random.Random) -> list[list[str]]:
    """The reading of the cipher lines with key_ok of the cells' letters and state_ok of the words' turns right (module)."""
    letter_of: dict[int, str] = {}
    for letter, cell in key.items():
        letter_of.setdefault(cell, letter)
    cells = sorted(letter_of)
    wrong = rng.sample(cells, round((1 - key_ok) * len(cells)))
    if len(wrong) > 1:
        moved = [letter_of[c] for c in wrong]
        for c, letter in zip(wrong, moved[1:] + moved[:1]):
            letter_of[c] = letter
    out = []
    for line in lines:
        words = []
        for pieces in line:
            shift = 0 if rng.random() < state_ok else rng.randrange(1, sg.STEPS)
            read = []
            for _, cell, turn, units in pieces:
                found = inverse[(turn + shift) % sg.STEPS].get(units)
                if not found:
                    continue
                c = cell if cell in found and shift == 0 else found[0]
                if c in letter_of:
                    read.append(letter_of[c])
            words.append("".join(read))
        out.append(words)
    return out


def manuscript_report() -> None:
    for hook in (False, True):
        pages = manuscript_pages(PAGES, hook)
        sets = [(p, pages[p]) for p in PAGES] + [("five pages", [line for p in PAGES for line in pages[p]])]
        for hands in ("1", "2", "3", "123"):
            book = st.manuscript(metrics.STACKS["bucket"], hands, hook)
            sets.append((f"book, hands {hands}", [line for page in book for line in page]))
        for name, lines in sets:
            v = wl.judge(lines, seed=1, band_windows=BAND_WINDOWS, band_draws=BAND_DRAWS)
            print(f"  rs_hook {hook!s:<5} {name:<16} {sum(map(len, lines)):>6} words  {wl.describe(v)}", flush=True)
            seam = wl.word_link(lines, wl.VARIANTS, wl.DRAWS, 1, null="seam")
            print(f"  {'':30}{'':6}        null seam (words swapped for words with the same edges): " + " | ".join(f"{x} {k.excess:+.3f} (z {k.z:.1f})" for x, k in seam.items()) + " (excess, predict too)", flush=True)


def manuscript_pages(pages: tuple[str, ...], hook: bool) -> dict[str, list[list[tuple]]]:
    """The pages' lines of coarse words (sieve_targets.coarse_word), stack bucket, in the order of `pages`."""
    layers = metrics.STACKS["bucket"]
    out: dict[str, list[list[tuple]]] = {p: [] for p in pages}
    for paragraph in corpus.paragraph_tokens(pages=frozenset(pages)):
        for line in paragraph:
            words = [st.coarse_word("".join(w), hook) for token in line for w in corpus.words_of(token, layers)]
            words = [w for w in words if w]
            if words:
                out[line[0].page].append(words)
    return out


def sieve(workers: int) -> None:
    import sieve_axes as sx

    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    print("SIEVE CHECK of M28 / M28w (word link of the cipher text, in-line null) and M13 beside them")
    print(f"manuscript targets (plain): " + "; ".join(f"{c} median {targets[c]['median']:+.3f} band [{targets[c]['lo'] if targets[c]['lo'] is not None else '-inf'}, {targets[c]['hi']:.3f}] tol {targets[c]['tol']:.3f}" for c in SIEVE_CODES))
    print("PREDICTION (before the numbers): every plant passes M28 and M28w >= 95 % (the tol is wide, ~0.12); the random machines")
    print("  of C = word with a fixed turn fall outside the manuscript's band, the rest inside: M28 cuts a few %, mostly what M13 cuts.", flush=True)
    jobs = [(i, d) for i in range(len(sg.plants())) for d in range(SIEVE_DRAWS + 1)]
    with Pool(workers) as pool:
        texts = pool.map(sieve_plant_job, jobs)
    by_plant: dict[int, dict[int, list[dict]]] = {}
    for i, d, values in texts:
        by_plant.setdefault(i, {})[d] = values
    print(f"\n== plants ({len(by_plant)}), {SIEVE_DRAWS} draws x F grid {sg.F_GRID}, a draw passes at ANY F")
    usable = {c: True for c in SIEVE_CODES}
    for i, draws in sorted(by_plant.items()):
        centre = draws[0][0]
        row = []
        for c in SIEVE_CODES:
            lo, hi = sg.band_around(centre, targets, conditions, c)
            passed = sum(any(sg.inside(v[c], lo, hi) for v in draws[d]) for d in range(1, SIEVE_DRAWS + 1)) / SIEVE_DRAWS
            usable[c] &= passed >= sg.KEEP
            row.append(f"{c} {centre[c]:+.3f} pass {passed:.0%}")
        print(f"  {i:>2} {sg.plants()[i].name:<55} " + " | ".join(row), flush=True)
    print("  usable (every plant >= 95 %): " + ", ".join(f"{c} {'yes' if ok else 'NO'}" for c, ok in usable.items()))

    rng = random.Random(SEED)
    machines = [sg.random_machine(random_program(rng), rng) for _ in range(SIEVE_RANDOM)]
    with Pool(workers) as pool:
        values = pool.map(sieve_random_job, [(k, m) for k, m in enumerate(machines)])
    band = sx.bands()["2"]
    print(f"\n== {SIEVE_RANDOM} random machines (one text each, hand 2's band per condition: " + ", ".join(f"{c} [{band[c][0] if band[c][0] is None else round(band[c][0], 3)}, {round(band[c][1], 3)}]" for c in SIEVE_CODES) + ")")
    out = {c: [v for v in values if v and not sg.inside(v[c], *band[c])] for c in SIEVE_CODES}
    done = [v for v in values if v]
    for c in SIEVE_CODES:
        print(f"  outside {c}: {len(out[c])} of {len(done)}")
    both = sum(1 for v in done if not sg.inside(v["M28"], *band["M28"]) and sg.inside(v["M13"], *band["M13"]))
    print(f"  outside M28 but inside M13 (what M28 adds): {both} of {len(done)}")
    by_unit: Counter = Counter()
    for m, v in zip(machines, values):
        if v and not sg.inside(v["M28"], *band["M28"]):
            by_unit[m.unit, m.driver] += 1
    print("  outside M28 by unit C and driver: " + ", ".join(f"{u}/{d} {n}" for (u, d), n in by_unit.most_common()))


def random_program(rng: random.Random) -> sg.Program:
    """A program of the grammar of length 2 or 3 at random."""
    mids = tuple(rng.choice(sg.MIDS) for _ in range(rng.choice((0, 1))))
    return sg.Program((rng.choice(sg.RINGS), rng.choice(sg.GRAINS)), mids, (rng.choice(sg.RINGS), rng.choice(sg.OUT_MODES)))


def sieve_plant_job(job: tuple[int, int]) -> tuple[int, int, list[dict]]:
    """Plant i, draw d: d = 0 its own text (one F drawn), else one text per F of the grid with the draw's key and language."""
    i, d = job
    machine = sg.plants()[i]
    device = sg.Device(sg.wheel(), machine.program)
    if d == 0:
        rng = random.Random(sg.SEED * 1000 + i * 100)
        group, f = rng.choice(sg.LANGUAGES), rng.uniform(*sg.F_RANGE)
        pages, _ = sg.generate(device, machine, group, f, rng)
        return i, d, [st.measures(pages, rng, set(SIEVE_CODES))]
    out = []
    for f in sg.F_GRID:
        rng = random.Random(sg.SEED * 1000 + i * 100 + d)
        group = rng.choice(sg.LANGUAGES)
        pages, _ = sg.generate(device, machine, group, f, rng)
        out.append(st.measures(pages, rng, set(SIEVE_CODES)))
    return i, d, out


def sieve_random_job(job: tuple[int, sg.Machine]) -> dict | None:
    k, machine = job
    rng = random.Random(SEED * 7 + k)
    device = sg.Device(sg.wheel(), machine.program)
    pages, lost = sg.generate(device, machine, rng.choice(sg.LANGUAGES), rng.uniform(*sg.F_RANGE), rng)
    if lost > 0.9 or sum(len(line) for page in pages for line in page) < 100:
        return None
    return st.measures(pages, rng, set(SIEVE_CODES))


def retro() -> None:
    files = sorted(set(glob.glob("try/try_*hruba-read*.txt") + glob.glob("try/try_s3-read-try_*.txt") + [str(p) for p in pool_outputs.glob("*hruba_read*_run.txt")] + glob.glob("word_link_retro_read*_run.txt")))
    print("RETRO: word_link on the printed readings of lamac_hruba_read (`   -> ` lines; `_` an empty word, `?` splits the line)")
    print("PREDICTION (before the numbers): every reading degenerate (few distinct words, `_` the commonest), none language.")
    rows = []
    for path in files:
        head, lines, alphabet = read_printed(Path(path))
        if not lines:
            continue
        v = wl.judge(lines, seed=1, band_windows=BAND_WINDOWS, band_draws=BAND_DRAWS)
        rows.append((path, head, v, lines, alphabet))
        print(f"\n  {path}\n    {head}\n    {wl.describe(v)}")
        for a, r in list(zip(alphabet, lines))[:3]:
            print(f"      {a}\n      -> {' '.join('_' if w == '' else ('?' if w is None else w) for w in r)}")
    print("\n  summary: " + ", ".join(f"{label} {n}" for label, n in Counter(v.label for _, _, v, _, _ in rows).most_common()))
    best = sorted(rows, key=lambda r: -max(r[2].link[x].z for x in wl.CLASSIFIED if math.isfinite(r[2].link[x].z)))[:5]
    print("  highest z (any of word, inner, top):")
    for path, head, v, _, _ in best:
        print(f"    {Path(path).name}: {v.label}; " + ", ".join(f"{x} {v.link[x].excess:+.3f} z {v.link[x].z:.1f}" for x in wl.CLASSIFIED))


def read_printed(path: Path) -> tuple[str, list[list[str | None]], list[str]]:
    """The program line, the read lines and the cipher lines above them from a lamac_hruba_read output."""
    head, lines, alphabet, previous = "", [], [], ""
    for raw in path.read_text(errors="replace").splitlines():
        if raw.startswith("PLANT "):
            head = "PLANT: " + head
        if raw.startswith("word link "):
            head += "WHOLE READING: " + raw + " / "
        if raw.startswith(("run ", "single ", "s3")):
            head += raw[:160] + " / "
        if raw.startswith("   -> "):
            lines.append([None if w == "?" else ("" if w == "_" else w) for w in raw[6:].split(" ")])
            alphabet.append(previous.strip())
        previous = raw
    if not head.startswith("PLANT"):
        head = "MANUSCRIPT: " + head
    return head, lines, alphabet


if __name__ == "__main__":
    main()
