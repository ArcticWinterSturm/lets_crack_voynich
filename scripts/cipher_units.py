"""
What the ciphertext is built of: the manuscript cut into its recurring pieces without the wheel, whether the pieces
lie on the wheel of f57v, and which order of the row of seventeen the pieces themselves imply.

RemoteFox, 24 Oct 2026: "if the cipher takes the Latin letter a, you turn it round and at the end write, say,
aiin, what is that aiin made of? or qo, and then you keep getting different qokedy. can the Voynich text be taken
apart into the basic building blocks of the ciphertext, so that we see whether and where it sits on the wheel, or
which other wheel composes it?"

Said by RemoteFox: take the text apart into building blocks; see whether and where they sit on the wheel; which
wheel would compose them. Added by the agent (axes, not fixed choices): the method of cutting (an MDL unigram
segmentation), the nulls (the same items in another order / dealt into other rings), the measure of "sits on the
wheel" (a walk of steps forward along a ring or along a spoke, the extra steps over a contiguous read), the
reconstruction of the wheel (exact seriation of the ten signs the row shares with the text; rings 1, 3, 4 are not
reconstructed).

Reading  one loader, manuscript_texts(setting): box.sources (his readings of the scan where he made them, ZL
         elsewhere; --alphabet a profile), paragraph text, stack "without noise", every word the units of its main
         spelling (the a family one unit, ch = e e, a sign in a bench e + X + e in three orders, sh the bench with
         s, r, d or y, a bare c before a gallows the begun bench, k and t apart, f and p apart; with --rs-hook a
         bare r or s read as either; until 30 Oct 2026 corpus with sh as s, r or d). The
         reading of each word type is the one the inventory codes cheapest (per occurrence, as the canon asks: the
         word takes the reading that composes). The wheel's items go through the same function, first reading.

A  Inventory without the wheel. Hard-EM Viterbi segmentation under a unigram model of pieces (at most LMAX units),
   pruned by description length: a piece stays while its uses save more bits than it costs to spell it in the
   lexicon ((length + 1) * log2(units + 1)). Trained on word types (each once; with token counts a frequent word
   stays whole: 62 to 68 % of the words of a hand were one piece), the counts reported are in the running text. Texts: hands 1, 2, 3 apart; the five long pages read by
   RemoteFox (f66r, f49v, f58r, f85r1, f85r2) pooled. Output: the pieces with counts, where in the word they stand
   (whole word / start / middle / end), how many pieces a word has, the commonest cuts.
   Null: the same words with the units of every word type dealt anew inside it (one order per type, so the Zipf
   of the types stays), the same segmenter; bits saved per unit over the single-unit model, text against null.
   Check: texts made by known machines of the wheel (below, with local scribal errors and foreign pieces) - does
   the cut find the pieces the machine wrote (precision and recall of the cuts inside words, share of the
   machine's own pieces found whole)? And a Latin text in letters (the cut must find endings like -us, -um, -que).

B  Do the pieces sit on the wheel? The wheel as positions (every unit of every item of the four rings, at its
   angle); one step = the next unit along the ring (clockwise, across item borders) or the unit nearest in angle on
   the next ring in or out (a spoke); writing the same position again costs nothing. A piece of n units is placed
   at the positions of least total extra steps (a step beyond the first between two written units is extra;
   capped at CAP per gap). Measure on pieces of two units or more whose units all stand on the wheel, weighted by
   their count: the share placed with 0 extra steps (a contiguous read), with at most 2, and the mean extra.
   Nulls (DRAWS each, the same code): "order" the items of rings 1, 3, 4 shuffled among the slots of their ring and
   the seventeen places of the row permuted (one permutation for the four quarters, so f/p stays a place); "rings"
   the items of rings 1, 3, 4 dealt at random into the slots of all three. The contents of the items stay, so a
   piece inside one item is placed as well on a null wheel: the nulls ask whether the ARRANGEMENT of f57v composes
   the pieces. Verdict: z and p of the manuscript's measure against the null draws.
   Check: the walk machine (pieces read contiguously along a ring of f57v) must stand out of both nulls; the item
   machine (whole items) and the type-shuffled manuscript show what no-signal looks like.
   Whole items (the order nulls keep every item, so they are blind to a machine that writes whole items, as the
   item machine shows): the share of the pieces written (2+ units) that are a whole word of the wheel (an item of
   2+ units), against wheels whose such items are random words of the same text with as many units (drawn by
   count). Check: the item machine must stand out.

C  Which order of the row the pieces imply. The ten signs both the row and the text have (o l d r k m p t y e;
   f counted as p, the place it shares; r at place 4, place 12 is doubted). Three tables of directed pairs from
   the cut text: inside a piece, from a piece to the next piece in its word, and across the seam (the last unit of
   a word to the first of the next one in the line). Score of a directed cycle = sum of log lifts of its ten pairs.
   Exact search over all 9! cycles: the best cycle, how many of its pairs are pairs of the row's cycle
   (o l d r k m p t y e), with the exact p over all cycles; and the rank of the row's own cycle (and of the
   reversed row) among all cycles. Check: the row-walk machine (stretches of the row) must give back the row.

Machines of the check (all on f57v; plain text Latin, Platearius; shape of hand 2: the words per line of its
lines and the number of letters per word drawn from the pieces per word of hand 2's cut; letters run across word
borders; a turn per line, 0 to 16; foreign pieces F = FOREIGN, after each letter's piece a run of as many units
out of a random word of hand 2; scribal errors ERRORS per letter, local only: a wrong piece, a piece left out, one
unit miswritten - never a slipped state):
   item   a letter -> an item of ring 1, 3 or 4 (RemoteFox's example: a -> aiin), the item turn places on, written
          whole;
   walk   a letter -> a start on a ring of f57v and a length 1 to 3, written as the units read forward from the
          start turned on by the line's turn;
   row    the same on the row of seventeen only.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/cipher_units.py > cipher_units_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/cipher_units.py --rs-hook > cipher_units_rs_run.txt
"""

from __future__ import annotations

import re
import math
import random
import argparse
import itertools
import unicodedata
import numpy as np
from box import sources
from box.sources import ring_table
import canon_alphabet as canon
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

LMAX = 8
INIT_FLOOR = 3
PRUNE_SHARE = 0.2
UNSEEN_BITS = 30.0
MOST_READINGS = 81
CAP = 8
DRAWS = 200
SEED = 24
FOREIGN = 0.3
ERRORS = 0.04
SHOWN = 40
PLACED = 25
STACK = ("noise",)
HANDS = ("1", "2", "3")
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
LATIN = Path("period/latin_platearius_practica.txt")
LATIN_WORDS = 12000
ROW_CYCLE = ("o", "l", "d", "r", "k", "m", "p", "t", "y", "e")
FOLD = {"j": "i", "v": "u", "w": "u"}
PREDICTION = """\
Prediction (written before the run):
  A  the manuscript's inventory is short pieces: qo, o, k / t, e e (ch), e, d y / y, aiin / ain / ar / al / ol / or,
     s; most words are 2 to 3 pieces; the null of dealt units saves clearly fewer bits per unit. The check finds the
     walk and row machines' pieces with cut F1 >= 0.7; the item machine's long items are found less well.
  B  the manuscript's pieces are NOT placed better on f57v than on rearranged wheels: z within +-2 against both
     nulls (as I144 for the skeleton). The walk machine stands out (z > 5).
     (added after the first smoke run showed the order nulls blind to the item machine, before any full run:)
     whole items - the manuscript's pieces are words of the wheel no more often than random words of its own text
     (z <= 0: the wheel's words are rare in the book, I84); the item machine stands out.
  C  the best cycle of the manuscript shares 1 to 3 of the row's 10 pairs (chance 10/9 ~ 1.1), p > 0.05; the row's
     own cycle not in the top 5 % of cycles. The row machine gives the row back (>= 8 of 10 pairs)."""

Units = tuple[str, ...]
Position = tuple[Units, ...]
Key = tuple[Position, ...]


def main() -> None:
    args = parse_args()
    rng = random.Random(SEED)
    setting = sources.using("remotefox", args.alphabet)
    setting = setting.hooked() if args.rs_hook else setting
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, stack {STACK}, draws {args.draws}\n")
    print(PREDICTION)

    wheel = f57v_wheel()
    texts = manuscript_texts(setting)
    results = {name: segment(text) for name, text in texts.items()}
    shape = hand_shape(texts["hand 2"], results["hand 2"])
    texts["hand 2, units dealt"] = dealt(texts["hand 2"], rng)
    results["hand 2, units dealt"] = segment(texts["hand 2, units dealt"])
    plaintext = latin_letters()
    for machine in ("item", "walk", "row"):
        name = f"machine {machine}"
        texts[name] = machine_text(machine, wheel, plaintext, shape, texts["hand 2"], rng)
        results[name] = segment(texts[name])
    small = pages_shape(texts["five pages"])
    texts["machine walk, size of the pages"] = machine_text("walk", wheel, plaintext, small, texts["hand 2"], rng)
    results["machine walk, size of the pages"] = segment(texts["machine walk, size of the pages"])

    print("\n" + "=" * 100 + "\nA  inventory without the wheel")
    for name, result in results.items():
        report_inventory(name, texts[name], result)
    check_cuts(texts, results)
    latin_check()

    print("\n" + "=" * 100 + "\nB  do the pieces sit on the wheel (f57v against rearranged wheels)")
    nulls = {kind: [null_wheel(wheel, kind, rng) for _ in range(args.draws)] for kind in ("order", "rings")}
    for name, result in results.items():
        test_on_wheel(name, result, wheel, nulls)
        test_whole_items(name, texts[name], result, wheel, rng, args.draws)
    for name in ("hand 1", "hand 2", "hand 3", "five pages"):
        report_placements(name, results[name], wheel)
    pages_on_wheel(texts, results, wheel, nulls)

    print("\n" + "=" * 100 + "\nC  which order of the row the pieces imply (exact seriation over all 9! directed cycles)")
    cycles = all_cycles()
    for name, result in results.items():
        seriate(name, texts[name], result, cycles)

    print("\n" + "=" * 100 + "\nWords of the manuscript cut into pieces (hand inventory), in the wheel's alphabet")
    for name in ("hand 1", "hand 2", "hand 3", "five pages"):
        show_cut_words(name, texts[name], results[name], wheel)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--rs-hook", action="store_true", help="read a bare r or s as either (canon rule 6)")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--draws", type=int, default=DRAWS)
    return parser.parse_args()


def f57v_wheel() -> Wheel:
    rings = ring_table.load_rings()
    return Wheel({ring: [(first_reading(text), start, end) for text, start, end in rings[ring]] for ring in (1, 2, 3, 4)})


def first_reading(written: str) -> Units:
    return tuple(unit for position in canon.unit_readings(written) for unit in position[0])


def manuscript_texts(setting: sources.Sources) -> dict[str, Text]:
    """
    Hands 1, 2, 3 and the five pages under the setting (rs_hook: setting.hooked()), the text of paragraphs without
    noise, every word the units of its main spelling with all their readings.
    """
    out = {}
    for hand in HANDS:
        out[f"hand {hand}"] = Text(f"hand {hand}", [[word.units for word in line] for line in setting.lines(hands=hand, layers=STACK)])
    five = setting.pages(only=frozenset(PAGES), layers=STACK)
    lines, page_of = [], []
    for page in five:
        for line in page.lines():
            lines.append([word.units for word in line])
            page_of.append(page.name)
    out["five pages"] = Text("five pages", lines, page_of=page_of)
    return out


def word_key(glyphs: tuple[str, ...], rs_hook: bool) -> Key:
    """The key of a word as the loader before box.sources read it (ch e e, sh the bench with s, r or d, a bench gallows e X e)."""
    return tuple(canon.unit_readings("".join(glyphs), rs_hook=rs_hook, sh_bench=True, ch_bench=True, bench_split=True))


def readings_of(key: Key) -> list[Units]:
    out = []
    for combination in itertools.islice(itertools.product(*key), MOST_READINGS):
        out.append(tuple(unit for part in combination for unit in part))
    return out


def segment(text: Text) -> Segmentation:
    """
    The inventory of a text: hard-EM Viterbi under a unigram model of pieces, pruned by description length,
    trained on the word types (each type once, so a frequent word is not kept whole for its frequency alone);
    the counts of the pieces it returns are counts in the running text.
    """
    tokens = Counter(word for line in text.lines for word in line)
    types = dict.fromkeys(tokens, 1)
    readings = {key: readings_of(key) for key in types}
    counts: Counter = Counter()
    for key, f in types.items():
        share = f / len(readings[key])
        for units in readings[key]:
            for i in range(len(units)):
                for j in range(i + 1, min(len(units), i + LMAX) + 1):
                    counts[units[i:j]] += share
    singles = {m for m in counts if len(m) == 1}
    lexicon = {m for m, c in counts.items() if c >= INIT_FLOOR or len(m) == 1}
    alphabet = len(singles)
    spelling = math.log2(alphabet + 1)
    cost = {m: -math.log2(counts[m] / sum(counts[x] for x in lexicon)) for m in lexicon}

    while True:
        best: dict[Key, tuple[Units, list[Units], float]] = {}
        used: Counter = Counter()
        for key, f in types.items():
            best[key] = min((cut_reading(units, cost) for units in readings[key]), key=lambda found: found[2])
            for piece in best[key][1]:
                used[piece] += f
        total = sum(used.values())
        cost = {m: -math.log2(used[m] / total) if used[m] else UNSEEN_BITS for m in lexicon}
        dropped = [m for m in lexicon if len(m) > 1 and not used[m]]
        gains = []
        for m in lexicon:
            if len(m) == 1 or not used[m]:
                continue
            _, _, alternative = cut_reading(m, cost, without=m)
            gain = used[m] * (alternative - cost[m]) - (len(m) + 1) * spelling
            if gain < 0:
                gains.append((gain, m))
        gains.sort()
        dropped += [m for _, m in gains[: max(1, int(PRUNE_SHARE * len(lexicon)))]] if gains else []
        if not dropped:
            break
        lexicon -= set(dropped)
        cost = {m: cost[m] for m in lexicon}

    corpus_bits = sum(f * best[key][2] for key, f in types.items())
    lexicon_bits = sum((len(m) + 1) * spelling for m in lexicon if len(m) > 1 and used[m])
    units_total = sum(f * len(best[key][0]) for key, f in types.items())
    unit_counts = Counter()
    for key, f in types.items():
        for unit in best[key][0]:
            unit_counts[unit] += f
    baseline = -sum(c * math.log2(c / units_total) for c in unit_counts.values())
    written = Counter()
    for key, f in tokens.items():
        for piece in best[key][1]:
            written[piece] += f
    return Segmentation(written, best, corpus_bits + lexicon_bits, baseline, units_total)


def cut_reading(units: Units, cost: dict[Units, float], without: Units | None = None) -> tuple[Units, list[Units], float]:
    """The cheapest cut of one reading into pieces of the lexicon (a unit never seen costs UNSEEN_BITS)."""
    n = len(units)
    best = [0.0] + [math.inf] * n
    back = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(max(0, i - LMAX), i):
            piece = units[j:i]
            if piece == without:
                continue
            c = cost.get(piece)
            if c is None:
                if i - j > 1:
                    continue
                c = UNSEEN_BITS
            if best[j] + c < best[i]:
                best[i], back[i] = best[j] + c, j
    pieces = []
    i = n
    while i > 0:
        pieces.append(units[back[i] : i])
        i = back[i]
    return units, pieces[::-1], best[n]


def hand_shape(text: Text, result: Segmentation) -> Shape:
    pieces_per_word = Counter(len(result.best[word][1]) for line in text.lines for word in line)
    return Shape([len(line) for line in text.lines], pieces_per_word)


def pages_shape(text: Text) -> Shape:
    return Shape([len(line) for line in text.lines], Counter({1: 30, 2: 40, 3: 22, 4: 8}))


def dealt(text: Text, rng: random.Random) -> Text:
    """The words with the positions of every type dealt anew inside it, one order per type."""
    order: dict[Key, Key] = {}
    for line in text.lines:
        for word in line:
            if word not in order:
                positions = list(word)
                rng.shuffle(positions)
                order[word] = tuple(positions)
    return Text(f"{text.name}, units dealt", [[order[word] for word in line] for line in text.lines])


def latin_letters() -> list[str]:
    text = unicodedata.normalize("NFKD", LATIN.read_text(errors="ignore").lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return ["".join(FOLD.get(c, c) for c in word) for word in re.findall(r"[a-z]+", text)]


def machine_text(machine: str, wheel: Wheel, plaintext: list[str], shape: Shape, manuscript: Text, rng: random.Random) -> Text:
    """
    A text written by a known machine of f57v in the shape of a hand, with foreign pieces and local errors; the
    truth is the cut of every word into the pieces the machine wrote (foreign pieces are pieces too).
    """
    letters = [c for word in plaintext for c in word]
    alphabet = sorted(set(letters))
    write = machine_writer(machine, wheel, alphabet, rng)
    foreign_words = [readings_of(word)[0] for line in manuscript.lines for word in line]
    unit_pool = [u for units, _, _ in wheel.items() for u in units]
    sizes, weights = zip(*sorted(shape.pieces_per_word.items()))
    lines, truth, own = [], [], Counter()
    at = rng.randrange(len(letters) // 2)
    for length in shape.line_lengths:
        turn = rng.randrange(17)
        line, cuts = [], []
        for _ in range(length):
            pieces = []
            for _ in range(rng.choices(sizes, weights)[0]):
                letter = letters[at % len(letters)]
                at += 1
                roll = rng.random()
                if roll < ERRORS / 3:
                    continue
                piece = write(rng.choice(alphabet) if roll < 2 * ERRORS / 3 else letter, turn)
                if roll < ERRORS:
                    k = rng.randrange(len(piece))
                    piece = piece[:k] + (rng.choice(unit_pool),) + piece[k + 1 :]
                else:
                    own[piece] += 1
                pieces.append(piece)
                if rng.random() < FOREIGN:
                    source = rng.choice(foreign_words)
                    k = rng.randrange(max(1, len(source) - len(piece) + 1))
                    pieces.append(source[k : k + len(piece)])
            pieces = [p for p in pieces if p]
            if not pieces:
                continue
            units = tuple(u for p in pieces for u in p)
            line.append(tuple(((u,),) for u in units))
            cuts.append(frozenset(itertools.accumulate(len(p) for p in pieces[:-1])))
        if line:
            lines.append(line)
            truth.append(cuts)
    return Text(f"machine {machine}", lines, truth=truth, own=own)


def machine_writer(machine: str, wheel: Wheel, alphabet: list[str], rng: random.Random):
    """The machine's pieces: letter, turn -> units."""
    if machine == "item":
        places = [(ring, i) for ring in (1, 3, 4) for i in range(len(wheel.rings[ring]))]
        key = dict(zip(alphabet, rng.sample(places, len(alphabet))))

        def write(letter: str, turn: int) -> Units:
            ring, i = key[letter]
            return wheel.rings[ring][(i + turn) % len(wheel.rings[ring])][0]

        return write

    rings = (2,) if machine == "row" else (1, 2, 3, 4)
    sequences = {ring: [u for units, _, _ in wheel.rings[ring] for u in units] for ring in rings}
    key = {}
    for letter in alphabet:
        ring = rng.choice(rings)
        key[letter] = (ring, rng.randrange(len(sequences[ring])), rng.choice((1, 2, 3)))

    def write(letter: str, turn: int) -> Units:
        ring, start, length = key[letter]
        sequence = sequences[ring]
        return tuple(sequence[(start + turn + j) % len(sequence)] for j in range(length))

    return write


def report_inventory(name: str, text: Text, result: Segmentation) -> None:
    tokens = [word for line in text.lines for word in line]
    gain = (result.baseline_bits - result.bits) / result.units
    print(f"\n##### {name}: {len(tokens)} words, {len(set(tokens))} types, {result.units:.0f} units in the types; {len(result.lexicon)} pieces in use; bits per unit of the types: single units {result.baseline_bits / result.units:.3f}, cut {result.bits / result.units:.3f}, saved {gain:.3f}")
    where: dict[Units, Counter] = {}
    per_word = Counter()
    cuts = Counter()
    for word in tokens:
        pieces = result.best[word][1]
        per_word[len(pieces)] += 1
        cuts[tuple(pieces)] += 1
        for k, piece in enumerate(pieces):
            spot = "whole" if len(pieces) == 1 else "start" if k == 0 else "end" if k == len(pieces) - 1 else "middle"
            where.setdefault(piece, Counter())[spot] += 1
    total = sum(result.lexicon.values())
    print("  pieces per word: " + "  ".join(f"{k} {v / len(tokens):.0%}" for k, v in sorted(per_word.items())))
    print(f"  {'piece':<12}{'count':>7}{'share':>7}   whole  start middle   end")
    for piece, count in result.lexicon.most_common(SHOWN):
        spots = where[piece]
        n = sum(spots.values())
        print(f"  {show(piece):<12}{count:>7.0f}{count / total:>7.1%}   " + " ".join(f"{spots[s] / n:>5.0%}" for s in ("whole", "start", "middle", "end")))
    print("  commonest cuts: " + ",  ".join(f"{'|'.join(show(p) for p in cut)} {c}" for cut, c in cuts.most_common(15)))


def check_cuts(texts: dict[str, Text], results: dict[str, Segmentation]) -> None:
    print("\n##### check of A: the cut against the pieces the machine wrote (cuts inside words; own = the machine's own pieces, weighted by count, found as pieces of the inventory)")
    for name, text in texts.items():
        if text.truth is None:
            continue
        result = results[name]
        hit = found = true = 0
        for line, cuts in zip(text.lines, text.truth):
            for word, truth in zip(line, cuts):
                guessed = set(itertools.accumulate(len(p) for p in result.best[word][1][:-1]))
                hit += len(guessed & truth)
                found += len(guessed)
                true += len(truth)
        precision, recall = hit / max(found, 1), hit / max(true, 1)
        f1 = 2 * precision * recall / max(precision + recall, 1e-9)
        own = sum(c for piece, c in text.own.items() if result.lexicon[piece] >= 2) / sum(text.own.values())
        print(f"  {name:<36} cut precision {precision:.2f} recall {recall:.2f} F1 {f1:.2f};  own pieces found whole {own:.0%} ({len(text.own)} kinds)")


def latin_check() -> None:
    words = latin_letters()[:LATIN_WORDS]
    text = Text("Latin", [[tuple(((c,),) for c in word) for word in words[i : i + 8]] for i in range(0, len(words), 8)])
    result = segment(text)
    print(f"\n##### check of A on a period text: {LATIN.name}, first {len(words)} words in letters")
    endings = Counter()
    for line in text.lines:
        for word in line:
            pieces = result.best[word][1]
            if len(pieces) > 1:
                endings[pieces[-1]] += 1
    print("  commonest last pieces of cut words: " + "  ".join(f"-{''.join(p)} {c}" for p, c in endings.most_common(20)))
    print("  commonest pieces: " + "  ".join(f"{''.join(p)} {c:.0f}" for p, c in result.lexicon.most_common(25)))


def test_on_wheel(name: str, result: Segmentation, wheel: Wheel, nulls: dict[str, list[Wheel]]) -> None:
    pieces = {p: c for p, c in result.lexicon.items() if len(p) > 1}
    on = {p: c for p, c in pieces.items() if all(u in wheel.where for u in p)}
    total = sum(result.lexicon.values())
    print(f"\n##### {name}: pieces of 2+ units {sum(pieces.values()) / total:.0%} of the pieces written; of them with every unit on the wheel {sum(on.values()) / max(sum(pieces.values()), 1):.0%} ({len(on)} kinds)")
    observed = wheel_measure(on, wheel)
    print(f"  f57v: contiguous {observed[0]:.3f}, extra <= 2 {observed[1]:.3f}, mean extra {observed[2]:.2f}")
    for kind, draws in nulls.items():
        values = np.array([wheel_measure(on, null) for null in draws])
        cells = []
        for k, label in enumerate(("contiguous", "extra<=2", "mean extra")):
            mean, sd = values[:, k].mean(), values[:, k].std() or 1e-9
            better = (values[:, k] <= observed[k]).sum() if k == 2 else (values[:, k] >= observed[k]).sum()
            cells.append(f"{label} null {mean:.3f} +- {sd:.3f}, z {(observed[k] - mean) / sd:+.1f}, p {(better + 1) / (len(draws) + 1):.3f}")
        print(f"  null {kind:<6} " + ";  ".join(cells))


def test_whole_items(name: str, text: Text, result: Segmentation, wheel: Wheel, rng: random.Random, draws: int) -> None:
    """
    The share of the pieces written (2+ units) that are a whole item of the wheel, against wheels whose words of
    rings 1, 3, 4 are random words of the same text with as many units (drawn by their count in the text).
    """
    pieces = {p: c for p, c in result.lexicon.items() if len(p) > 1}
    weight = sum(pieces.values())
    words = [item for item in wheel.items() if len(item[0]) > 1]
    real = {units for units, _, _ in words}
    observed = sum(c for p, c in pieces.items() if p in real) / weight
    by_length: dict[int, list[Units]] = {}
    for line in text.lines:
        for word in line:
            units = result.best[word][0]
            by_length.setdefault(len(units), []).append(units)
    values = []
    for _ in range(draws):
        drawn = {rng.choice(by_length.get(len(units)) or [units]) for units, _, _ in words}
        values.append(sum(c for p, c in pieces.items() if p in drawn) / weight)
    values = np.array(values)
    better = (values >= observed).sum()
    print(f"  whole items: {observed:.3f} of the pieces written are a word of the wheel ({sum(1 for p in pieces if p in real)} kinds); null of words of the text {values.mean():.3f} +- {values.std():.3f}, z {(observed - values.mean()) / (values.std() or 1e-9):+.1f}, p {(better + 1) / (draws + 1):.3f}")


def wheel_measure(pieces: dict[Units, float], wheel: Wheel) -> tuple[float, float, float]:
    weight = sum(pieces.values())
    if not weight:
        return 0.0, 0.0, 0.0
    zero = two = mean = 0.0
    for piece, count in pieces.items():
        extra, _ = place(piece, wheel)
        zero += count * (extra == 0)
        two += count * (extra <= 2)
        mean += count * extra
    return zero / weight, two / weight, mean / weight


def place(piece: Units, wheel: Wheel) -> tuple[int, list[int]]:
    """The least total extra steps of a piece on the wheel and the positions that give it."""
    extra = wheel.extra()
    spots = [wheel.where[u] for u in piece]
    cost = np.zeros(len(spots[0]), dtype=np.int32)
    backs = []
    for prev, here in zip(spots, spots[1:]):
        total = cost[:, None] + extra[np.ix_(prev, here)]
        backs.append(total.argmin(axis=0))
        cost = total.min(axis=0)
    k = int(cost.argmin())
    chosen = [spots[-1][k]]
    for back, prev in zip(reversed(backs), reversed(spots[:-1])):
        k = int(back[k])
        chosen.append(prev[k])
    return int(cost.min()), chosen[::-1]


def null_wheel(wheel: Wheel, kind: str, rng: random.Random) -> Wheel:
    rings = {ring: list(items) for ring, items in wheel.rings.items()}
    if kind == "order":
        for ring in (1, 3, 4):
            contents = [units for units, _, _ in rings[ring]]
            rng.shuffle(contents)
            rings[ring] = [(units, start, end) for units, (_, start, end) in zip(contents, rings[ring])]
        places = list(range(17))
        rng.shuffle(places)
        old = rings[2]
        rings[2] = [(old[(i // 17) * 17 + places[i % 17]][0], start, end) for i, (_, start, end) in enumerate(old)]
    else:
        slots = [(ring, start, end) for ring in (1, 3, 4) for _, start, end in rings[ring]]
        contents = [units for ring in (1, 3, 4) for units, _, _ in rings[ring]]
        rng.shuffle(contents)
        for ring in (1, 3, 4):
            rings[ring] = []
        for units, (ring, start, end) in zip(contents, slots):
            rings[ring].append((units, start, end))
    return Wheel(rings)


def report_placements(name: str, result: Segmentation, wheel: Wheel) -> None:
    print(f"\n##### where the commonest pieces of {name} lie on f57v (ring: item[unit] per written unit; extra = steps beyond a contiguous read)")
    shown = 0
    for piece, count in result.lexicon.most_common():
        if shown == PLACED:
            break
        if len(piece) < 2:
            continue
        shown += 1
        if not all(u in wheel.where for u in piece):
            missing = " ".join(show((u,)) for u in piece if u not in wheel.where)
            print(f"  {show(piece):<10}{count:>6.0f}  not on the wheel (missing: {missing})")
            continue
        extra, chosen = place(piece, wheel)
        print(f"  {show(piece):<10}{count:>6.0f}  extra {extra}  " + " -> ".join(wheel.describe(p) for p in chosen))


def pages_on_wheel(texts: dict[str, Text], results: dict[str, Segmentation], wheel: Wheel, nulls: dict[str, list[Wheel]]) -> None:
    text, result = texts["five pages"], results["five pages"]
    print("\n##### the five pages one by one (pieces from the cut of the five pages pooled)")
    for page in PAGES:
        used = Counter()
        for line, at in zip(text.lines, text.page_of):
            if at != page:
                continue
            for word in line:
                for piece in result.best[word][1]:
                    used[piece] += 1
        test_on_wheel(f"page {page}", Segmentation(used, result.best, result.bits, result.baseline_bits, result.units), wheel, nulls)


def all_cycles() -> np.ndarray:
    tails = np.array(list(itertools.permutations(range(1, 10))), dtype=np.int8)
    return np.concatenate([np.zeros((len(tails), 1), dtype=np.int8), tails], axis=1)


def seriate(name: str, text: Text, result: Segmentation, cycles: np.ndarray) -> None:
    index = {s: i for i, s in enumerate(ROW_CYCLE)}
    tables = {kind: np.zeros((10, 10)) for kind in ("inside a piece", "piece to piece", "seam")}

    def add(kind: str, a: str, b: str) -> None:
        a, b = ("p" if a == "f" else a), ("p" if b == "f" else b)
        if a in index and b in index and a != b:
            tables[kind][index[a], index[b]] += 1

    for line in text.lines:
        cuts = [result.best[word][1] for word in line]
        for pieces in cuts:
            for piece in pieces:
                for a, b in zip(piece, piece[1:]):
                    add("inside a piece", a, b)
            for left, right in zip(pieces, pieces[1:]):
                add("piece to piece", left[-1], right[0])
        for left, right in zip(cuts, cuts[1:]):
            add("seam", left[-1][-1], right[0][0])

    row = np.zeros((10, 10), dtype=bool)
    for a, b in zip(ROW_CYCLE, ROW_CYCLE[1:] + ROW_CYCLE[:1]):
        row[index[a], index[b]] = True
    nxt = np.roll(cycles, -1, axis=1)
    shared_all = row[cycles, nxt].sum(axis=1)
    print(f"\n##### {name}")
    for kind, table in tables.items():
        if table.sum() < 50:
            print(f"  {kind:<15} {table.sum():.0f} pairs, too few")
            continue
        expected = table.sum(axis=1, keepdims=True) * table.sum(axis=0, keepdims=True) / table.sum()
        lift = np.log((table + 0.5) / (expected + 0.5))
        scores = lift[cycles, nxt].sum(axis=1)
        best = int(scores.argmax())
        shared = int(shared_all[best])
        p_shared = (shared_all >= shared).mean()
        row_score = lift[row].sum()
        reverse_score = lift[row.T].sum()
        rank = (scores >= row_score).mean()
        rank_reverse = (scores >= reverse_score).mean()
        order = " ".join(ROW_CYCLE[i] for i in cycles[best])
        print(f"  {kind:<15} {table.sum():>6.0f} pairs; best cycle {order}: {shared} of 10 pairs of the row (p {p_shared:.3f}); row's own cycle in the top {rank:.1%} of cycles, reversed row top {rank_reverse:.1%}")


def show_cut_words(name: str, text: Text, result: Segmentation, wheel: Wheel) -> None:
    tokens = Counter(word for line in text.lines for word in line)
    print(f"\n##### {name}: the commonest words of three pieces or more")
    shown = 0
    for word, count in tokens.most_common():
        units, pieces, _ = result.best[word]
        if len(pieces) < 3:
            continue
        shown += 1
        placed = []
        for piece in pieces:
            if len(piece) > 1 and all(u in wheel.where for u in piece):
                extra, chosen = place(piece, wheel)
                placed.append(f"{show(piece)} [extra {extra}: {wheel.describe(chosen[0])}]")
            else:
                placed.append(show(piece))
        print(f"  {show(units):<14}{count:>5}  {' | '.join(placed)}")
        if shown == 8:
            break


def show(units: Units) -> str:
    return "".join(f"({ord(u) - canon.PRIVATE_USE})" if len(u) == 1 and ord(u) >= canon.PRIVATE_USE else u for u in units)


@dataclass
class Text:
    name: str
    lines: list[list[Key]]
    truth: list[list[frozenset[int]]] | None = None
    own: Counter = field(default_factory=Counter)
    page_of: list[str] | None = None


@dataclass
class Segmentation:
    lexicon: Counter
    best: dict[Key, tuple[Units, list[Units], float]]
    bits: float
    baseline_bits: float
    units: float


@dataclass
class Shape:
    line_lengths: list[int]
    pieces_per_word: Counter


class Wheel:
    """The four rings as positions (every unit of every item at its angle) and the steps between them."""

    def __init__(self, rings: dict[int, list[tuple[Units, float, float]]]):
        self.rings = rings
        self.positions: list[tuple[int, int, int]] = []
        angles = []
        for ring, items in rings.items():
            for i, (units, start, end) in enumerate(items):
                span = (end - start) % 360
                for j in range(len(units)):
                    self.positions.append((ring, i, j))
                    angles.append((start + (j + 0.5) / len(units) * span) % 360)
        self.angles = np.array(angles)
        self.where: dict[str, list[int]] = {}
        for p, (ring, i, j) in enumerate(self.positions):
            self.where.setdefault(rings[ring][i][0][j], []).append(p)
        self._extra = None

    def items(self) -> list[tuple[Units, float, float]]:
        return [item for items in self.rings.values() for item in items]

    def extra(self) -> np.ndarray:
        """Extra steps between two written positions: max(0, shortest path - 1), capped at CAP."""
        if self._extra is not None:
            return self._extra
        n = len(self.positions)
        rows, cols = [], []
        of_ring = {ring: [p for p, (r, _, _) in enumerate(self.positions) if r == ring] for ring in self.rings}
        for ring, members in of_ring.items():
            for a, b in zip(members, members[1:] + members[:1]):
                rows.append(a)
                cols.append(b)
        for inner, outer in ((1, 2), (2, 3), (3, 4)):
            for source, target in ((inner, outer), (outer, inner)):
                targets = np.array(of_ring[target])
                for p in of_ring[source]:
                    gap = np.abs((self.angles[targets] - self.angles[p] + 180) % 360 - 180)
                    rows.append(p)
                    cols.append(int(targets[gap.argmin()]))
        graph = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
        steps = shortest_path(graph, directed=True, unweighted=True)
        steps[np.isinf(steps)] = CAP + 1
        self._extra = np.minimum(np.maximum(steps - 1, 0), CAP).astype(np.int32)
        return self._extra

    def describe(self, p: int) -> str:
        ring, i, j = self.positions[p]
        units = self.rings[ring][i][0]
        if len(units) == 1:
            return f"r{ring}:{show(units)}"
        return f"r{ring}:{show(units)}[{j + 1}]"


if __name__ == "__main__":
    main()
