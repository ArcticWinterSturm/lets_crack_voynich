"""
The wheel as Alberti's disc: the row of seventeen (ring 2) is a plain alphabet written in order, the fourth ring
(the inner wheel) carries the cipher signs, and a sign is read as the letter standing above it. Does any turn of
the inner wheel, with any start of the alphabet in the row, make the words of the column of f66r (or of the
wheel's text rings) words of a language? (RemoteFox, 12 Oct 2026: "když předpokládáš, že na kole by normální
člověk psal v té 4x abecedě věc abcdefg", "v tom lamači šifry": the 1:1 of ring 2 on ring 4 as the mapping.)

Mapping: for a turn t (0..360 by half degrees) every single sign of ring 4 (a-family forms `aiin`, `ar` count as
single signs) gets the place 1..17 of the row sign above its centre; a sign standing at several places gets
several letters (homophones). The row is the Latin alphabet of 23 letters in order (no j, w, v=u: a b c d e f
g h i k l m n o p q r s t u x y z) starting at any of its letters, read round. Words are tokenised with the
a-family as one sign (ai*[nrlm]) and benches as one glyph; a word with a sign that is not on ring 4 cannot be
read. Score of a set of words: how many become lexicon words (any choice among homophones); the best over all
turns and starts is reported. Lexicons as in scripts/f66r_column_languages.py.

Sets: the column of f66r (15), ring 1 in two halves (15, 14), ring 3 (17), ring 4 words with the centre (17).
Null: 20 sets of distinct paragraph words with the column's lengths. Control: 10 sets of 15 lexicon words
enciphered through the wheel at a random turn and start (homophones chosen at random); the search must get at
least 13 of 15 back.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_wheel_alphabet.py latin oldczech mhg italianmed castilian > f66r_wheel_alphabet_run.txt
"""

from __future__ import annotations

import itertools
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f57v_reading import joined  # noqa: E402
from f66r_column_languages import lexicon_of  # noqa: E402
from f66r_column_latin import COLUMN, book_words  # noqa: E402
from f66r_wheel_languages import RING1, RING3, RING4_CENTRE  # noqa: E402

ALPHABET = "abcdefghiklmnopqrstuxyz"
TOKEN = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")
STEP = 0.5
SETS = {
    "sloupec f66r": COLUMN,
    "prstenec 1, první půlka": RING1[:15],
    "prstenec 1, druhá půlka": RING1[15:],
    "prstenec 3": RING3,
    "prstenec 4 a střed": RING4_CENTRE,
}


def ring_items() -> dict:
    import csv

    with Path("f57v_prstence.tsv").open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    return {f"prstenec{ring}": [(r["text"], float(r["uhel_zacatku"]), float(r["uhel_konce"])) for r in rows if r["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}


def tokens(word) -> tuple:
    if isinstance(word, tuple):
        return word
    return tuple("f" if g == "p" else g for g in TOKEN.findall(word))


def wheel() -> tuple[list, list]:
    items = joined(ring_items())
    row = [(text, (start + end) / 2 % 360, start, end) for text, start, end in items["prstenec2"]]
    assert len(row) == 68 and row[0][0] == "o", (len(row), row[0])
    inner = []
    for text, start, end in items["prstenec4"]:
        if len(tokens(text)) == 1:
            inner.append(("f" if text == "p" else text, (start + end) / 2 % 360))
    return row, inner


def place_above(row: list, angle: float) -> int:
    """Place 1..17 of the row sign whose span holds the angle, else the nearest sign's place."""
    best, best_d = 0, 999.0
    for i, (_, mid, start, end) in enumerate(row):
        d = min(abs((angle - mid + 180) % 360 - 180), 999)
        if d < best_d:
            best, best_d = i, d
    return best % 17 + 1


def mappings(row: list, inner: list):
    """For every turn: sign -> set of places."""
    out = []
    t = 0.0
    while t < 360:
        m: dict = defaultdict(set)
        for sign, mid in inner:
            m[sign].add(place_above(row, (mid + t) % 360))
        out.append((t, dict(m)))
        t += STEP
    return out


def readings(signs: tuple, m: dict, start: int) -> list:
    options = []
    for s in signs:
        if s not in m:
            return []
        options.append(sorted(ALPHABET[(p - 1 + start) % len(ALPHABET)] for p in m[s]))
    if any(not o for o in options):
        return []
    combos = 1
    for o in options:
        combos *= len(o)
        if combos > 256:
            return []
    return ["".join(c) for c in itertools.product(*options)]


def score(words: list, m: dict, start: int, lexicon: set) -> tuple[int, list]:
    hits, read = 0, []
    for w in words:
        found = next((r for r in readings(tokens(w), m, start) if r in lexicon), None)
        if found:
            hits += 1
        read.append(found or "-")
    return hits, read


def best_over_wheel(words: list, maps: list, lexicon: set):
    best = (-1, None, None, None)
    for t, m in maps:
        for start in range(len(ALPHABET)):
            h, read = score(words, m, start, lexicon)
            if h > best[0]:
                best = (h, t, start, read)
    return best


def main() -> None:
    groups = sys.argv[1:]
    row, inner = wheel()
    maps = mappings(row, inner)
    signs_on_inner = sorted({s for s, _ in inner})
    print(f"row: 68 signs; inner single signs: {len(inner)} items, {len(signs_on_inner)} kinds: {signs_on_inner}")
    print(f"turns {len(maps)} x starts {len(ALPHABET)} = {len(maps) * len(ALPHABET)} mappings\n")
    for name, s in SETS.items():
        missing = sorted({g for w in s for g in tokens(w)} - set(signs_on_inner))
        unreadable = [w for w in s if any(g not in signs_on_inner for g in tokens(w))]
        print(f"{name}: signs not on ring 4: {missing}; words that cannot be read: {len(unreadable)}/{len(s)} {unreadable}")
    print()

    words = book_words()
    by_len: dict = defaultdict(set)
    for w in words:
        if "?" not in w:
            by_len[len(tokens(w))].add(w)
    by_len = {k: sorted(v) for k, v in by_len.items()}
    rng = random.Random(1)
    col_lengths = [len(tokens(w)) for w in COLUMN]
    null_sets = []
    while len(null_sets) < 20:
        sample = [rng.choice(by_len[n]) for n in col_lengths]
        if len(set(sample)) == 15:
            null_sets.append(sample)

    for group in groups:
        lexicon = set(lexicon_of(group))
        print(f"== {group}: {len(lexicon)} lexicon words")
        t0 = time.time()
        for name, s in SETS.items():
            h, t, start, read = best_over_wheel(s, maps, lexicon)
            print(f"   {name:<26} best {h}/{len(s)} at turn {t}°, row starts with '{ALPHABET[start]}' at o: {' '.join(read)}")
        null = [best_over_wheel(sample, maps, lexicon)[0] for sample in null_sets]
        print(f"   null, 20 sets of book words: {dict(sorted(Counter(null).items()))}; reaching 13+: {sum(h >= 13 for h in null)}/20")
        # control: lexicon words enciphered through the wheel
        inv_by_place: dict = defaultdict(list)
        lex_by_len: dict = defaultdict(list)
        for w in lexicon:
            lex_by_len[len(w)].append(w)
        control = []
        for _ in range(10):
            t, m = rng.choice(maps)
            start = rng.randrange(len(ALPHABET))
            letter_to_signs: dict = defaultdict(list)
            for sign, places in m.items():
                for p in places:
                    letter_to_signs[ALPHABET[(p - 1 + start) % len(ALPHABET)]].append(sign)
            usable = [w for n in col_lengths for w in lex_by_len[n] if all(ch in letter_to_signs for ch in w)]
            if len(set(usable)) < 15:
                control.append(None)
                continue
            sample = rng.sample(sorted(set(usable)), 15)
            enc = [tuple(rng.choice(letter_to_signs[ch]) for ch in w) for w in sample]
            h, _, _, _ = best_over_wheel(enc, maps, lexicon)
            control.append(h)
        print(f"   control, enciphered through the wheel: {[h for h in control]} ({time.time()-t0:.0f}s)\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
