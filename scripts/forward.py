from __future__ import annotations

import re
import math
import random
import itertools
from pathlib import Path
from variants import merge
from collections import Counter
from q_marker import read_lines
from syllable_id import VOWELS
from syllable_id import syllabify
from variants import FREE_VARIANTS
from markov_match import plain_words
from markov_match import load_corpora

WORDS_IN = 14_000
TOKENS_OUT = 9_000
VOYNICH_UNITS = re.compile(r"c[ktpf]h|ch|i+|.")
EVA_UNITS = re.compile(r"c[ktpf]h|[cs]h|.")
FEATURES = (
    "bits_per_glyph",
    "glyphs_per_word",
    "word_length_sd",
    "positional_rigidity",
    "start_minus_end",
    "once_per_word",
    "near_certain",
    "type_token",
    "hapax_share",
    "repeat_rate",
    "boundary_mi",
    "neighbour_mi",
)
DESIGN_FEATURES = {"bits_per_glyph", "positional_rigidity", "start_minus_end", "once_per_word", "near_certain", "boundary_mi"}


def main() -> None:
    voynich_raw, voynich_merged = voynich_b()
    references = {"Voynich B merged": fingerprint(voynich_merged), "Voynich B raw EVA": fingerprint(voynich_raw)}

    corpora = load_corpora()
    plaintexts = {
        "Italian": corpora["Italian"][:WORDS_IN],
        "Latin": corpora["Latin"][:WORDS_IN],
        "Occitan": plain_words(Path("occitan.txt").read_text())[:WORDS_IN],
    }

    results = {}
    for language, words in plaintexts.items():
        for name, transform in hypotheses(language).items():
            rng = random.Random(408)
            results[language, name] = fingerprint(transform(words, rng))

    print_table("Italian", results, references)
    print_distances(results, references["Voynich B merged"])


def voynich_b() -> tuple[list[list[str]], list[list[str]]]:
    variants = dict(FREE_VARIANTS, sh="ch")
    words = [
        w
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == "B"
        for w in line.words
        if "?" not in w
    ]
    return [EVA_UNITS.findall(w) for w in words], [VOYNICH_UNITS.findall(merge(w, variants)) for w in words]


def hypotheses(language: str) -> dict:
    vowels = VOWELS[language]
    return {
        "H0 plain letters": lambda ws, rng: [list(w) for w in ws],
        "H1 reversed words": lambda ws, rng: [list(reversed(w)) for w in ws],
        "H2 rotated words": lambda ws, rng: [list(w[len(w) // 2 :] + w[: len(w) // 2]) for w in ws],
        "H3 swapped letter pairs": lambda ws, rng: [swap_pairs(list(w)) for w in ws],
        "H4 interleaved letters": lambda ws, rng: [list(w[0::2] + w[1::2]) for w in ws],
        "H5 run together, re-split": resplit,
        "H6 syllables as words": lambda ws, rng: [list(s) for w in ws for s in syllabify(w, vowels)],
        "H7 letter -> 2-glyph code": lambda ws, rng: verbose(ws, rng, homophones=False),
        "H8 letter -> 2-glyph code, 2 homophones": lambda ws, rng: verbose(ws, rng, homophones=True),
        "H9 la/ma padding": lambda ws, rng: [la_ma(w, vowels) for w in ws],
        "H10 syllable block script": lambda ws, rng: syllable_blocks(ws, vowels, rng, embellish=False),
        "H11 block script + variants + q-glue": lambda ws, rng: syllable_blocks(ws, vowels, rng, embellish=True),
        "H12 Naibbe-like chunks": naibbe_like,
        "H13 no vowels (abjad)": lambda ws, rng: [abjad(w, final_forms=False) for w in ws],
        "H14 abjad + final letter forms": lambda ws, rng: [abjad(w, final_forms=True) for w in ws],
        "H15 medieval contraction": lambda ws, rng: [contract(w) for w in ws],
        "H16 abjad + finals + half the letters as 2 glyphs": lambda ws, rng: verbose_abjad(ws, rng),
    }


def swap_pairs(letters: list[str]) -> list[str]:
    for i in range(0, len(letters) - 1, 2):
        letters[i], letters[i + 1] = letters[i + 1], letters[i]
    return letters


def resplit(words: list[str], rng: random.Random) -> list[list[str]]:
    """
    Run the text together and cut it again at random lengths with the original mean word length.
    """
    stream = "".join(words)
    mean = len(stream) / len(words)
    output, position = [], 0
    while position < len(stream):
        length = max(1, min(12, round(rng.gauss(mean, 1.5))))
        output.append(list(stream[position : position + length]))
        position += length
    return output


def verbose(words: list[str], rng: random.Random, homophones: bool) -> list[list[str]]:
    letters = sorted({c for w in words for c in w})
    glyphs = [f"g{i}" for i in range(22)]
    codes = [list(pair) for pair in itertools.product(glyphs, repeat=2)]
    rng.shuffle(codes)
    table = {c: (codes[2 * i], codes[2 * i + 1]) for i, c in enumerate(letters)}
    output = []
    for word in words:
        encoded = []
        for c in word:
            first, second = table[c]
            encoded.extend(second if homophones and rng.random() > 0.65 else first)
        output.append(encoded)
    return output


def la_ma(word: str, vowels: str) -> list[str]:
    output, pads = [], itertools.cycle(("la", "ma"))
    for c in word:
        if c in vowels:
            output.extend(next(pads))
        output.append(c)
    return output


def split_syllable(syllable: str, vowels: str) -> tuple[str, str, str]:
    match = re.search(f"[{vowels}]+", syllable)
    if not match:
        return syllable, "", ""
    return syllable[: match.start()], match.group(0), syllable[match.end() :]


def syllable_blocks(words: list[str], vowels: str, rng: random.Random, embellish: bool) -> list[list[str]]:
    """
    A learned syllabic script: every syllable is written as one "word" of three slots.

    Slot 1 is one glyph per onset (an empty onset gets its own glyph), slot 2 one
    glyph per vowel group, slot 3 one glyph per coda, with an open syllable
    getting a fixed final glyph. Each slot has its own glyph set, which is what
    fixes glyph positions. With `embellish`, the onset glyph has two free
    variants chosen by writing habit, the vowel glyph is sometimes doubled, and
    an extra prefix glyph is often written after an open syllable.
    """
    onsets, nuclei, codas = {}, {}, {}
    previous_variant, previous_open = 0, False
    output = []
    for word in words:
        for syllable in syllabify(word, vowels):
            onset, nucleus, coda = split_syllable(syllable, vowels)
            onset_glyph = "O" + str(onsets.setdefault(onset, len(onsets)))
            nucleus_glyph = "V" + str(nuclei.setdefault(nucleus, len(nuclei)))
            coda_glyph = "C" + str(codas.setdefault(coda, len(codas)))
            block = [onset_glyph, nucleus_glyph, coda_glyph]
            if embellish:
                variant = previous_variant if rng.random() < 0.3 else (0 if rng.random() < 0.65 else 1)
                previous_variant = variant
                block[0] = onset_glyph + ("a" if variant == 0 else "b")
                if rng.random() < 0.35:
                    block.insert(2, nucleus_glyph)
                if previous_open and rng.random() < 0.5:
                    block.insert(0, "Q")
            previous_open = coda == ""
            output.append(block)
    return output


def naibbe_like(words: list[str], rng: random.Random) -> list[list[str]]:
    """
    Cut the letter stream into 1- and 2-letter chunks at random; each chunk becomes one word.

    A unigram chunk is written as prefix + letter glyph + final; a bigram as
    first-letter glyph + second-letter glyph + final. One of three tables is
    picked at random per chunk (homophones), each with its own finals.
    """
    stream = "".join(words)
    letters = sorted(set(stream))
    tables = [{c: f"t{t}L{i}" for i, c in enumerate(letters)} for t in range(3)]
    output, position = [], 0
    while position < len(stream):
        size = 1 if rng.random() < 0.5 or position + 1 == len(stream) else 2
        chunk = stream[position : position + size]
        t = rng.randrange(3)
        if size == 1:
            output.append([f"P{t}", tables[t][chunk], f"F{t}"])
        else:
            output.append([tables[t][chunk[0]], "M", tables[t][chunk[1]], f"F{t}"])
        position += size
    return output


def abjad(word: str, final_forms: bool) -> list[str]:
    """
    Write a word like Hebrew script writes a European language: a, e, o are left out
    (an initial vowel becomes an aleph-like glyph), i and u become the consonant-like
    glyphs y and w. With `final_forms`, the last glyph has its own word-final shape.
    """
    glyphs = []
    for i, c in enumerate(word):
        if c in "aeoàèéòóáíú":
            if i == 0:
                glyphs.append("ALEF")
            continue
        glyphs.append({"i": "YOD", "u": "VAV", "ì": "YOD", "ù": "VAV"}.get(c, c))
    glyphs = glyphs or ["ALEF"]
    if final_forms:
        glyphs[-1] += "_final"
    return glyphs


def verbose_abjad(words: list[str], rng: random.Random) -> list[list[str]]:
    """
    Abjad with final forms, where every second letter of the alphabet is written as a fixed two-glyph group.
    """
    letters = sorted({g for w in words for g in abjad(w, final_forms=False)})
    doubled = set(letters[1::2])
    output = []
    for word in words:
        glyphs = []
        for glyph in abjad(word, final_forms=False):
            glyphs.extend([glyph + "1", glyph + "2"] if glyph in doubled else [glyph])
        glyphs[-1] += "_final"
        output.append(glyphs)
    return output


def contract(word: str) -> list[str]:
    """
    Medieval contraction: a word longer than five letters keeps its first two and last two letters with a mark.
    """
    if len(word) <= 5:
        return list(word)
    return [*word[:2], "~", *word[-2:]]


def fingerprint(words: list[list[str]]) -> dict[str, float]:
    words = [w for w in words if w][:TOKENS_OUT]
    stream = ["#"]
    for word in words:
        stream.extend(word)
        stream.append("#")

    pairs = Counter(zip(stream, stream[1:]))
    previous = Counter(stream[:-1])
    n = len(stream) - 1
    bits = -sum(c / n * math.log2(c / previous[a]) for (a, _), c in pairs.items())
    glyph_pairs = [(a, b) for a, b in zip(stream, stream[1:]) if b != "#"]
    near_certain = sum(1 for a, b in glyph_pairs if pairs[a, b] / previous[a] > 2**-0.5) / len(glyph_pairs)

    lengths = [len(w) for w in words]
    mean_length = sum(lengths) / len(lengths)
    sd = math.sqrt(sum((x - mean_length) ** 2 for x in lengths) / len(lengths))

    tokens = ["".join(w) for w in words]
    counts = Counter(tokens)
    return {
        "bits_per_glyph": bits,
        "glyphs_per_word": mean_length,
        "word_length_sd": sd,
        "positional_rigidity": positional_rigidity(words),
        "start_minus_end": entropy(Counter(w[0] for w in words)) - entropy(Counter(w[-1] for w in words)),
        "once_per_word": once_per_word(words),
        "near_certain": near_certain,
        "type_token": len(counts) / len(tokens),
        "hapax_share": sum(1 for c in counts.values() if c == 1) / len(counts),
        "repeat_rate": sum(1 for a, b in zip(tokens, tokens[1:]) if a == b) / (len(tokens) - 1),
        "boundary_mi": mutual_information([(a[-1], b[0]) for a, b in zip(words, words[1:])]),
        "neighbour_mi": neighbour_dependence(tokens),
    }


def positional_rigidity(words: list[list[str]]) -> float:
    slots: dict[str, Counter] = {}
    for word in words:
        if len(word) < 2:
            continue
        for i, glyph in enumerate(word):
            slot = "initial" if i == 0 else "final" if i == len(word) - 1 else "medial"
            slots.setdefault(glyph, Counter())[slot] += 1

    total = sum(sum(c.values()) for c in slots.values())
    return sum(max(c.values()) for c in slots.values()) / total


def once_per_word(words: list[list[str]]) -> float:
    """
    For the glyph that best behaves like a slot: of the words that contain it, the share containing it exactly once.

    Only glyphs present in at least 20 % of words qualify.
    """
    once, more = Counter(), Counter()
    for word in words:
        for glyph, count in Counter(word).items():
            (once if count == 1 else more)[glyph] += 1

    qualifying = [g for g in once | more if (once[g] + more[g]) / len(words) >= 0.2]
    return max((once[g] / (once[g] + more[g]) for g in qualifying), default=0.0)


def neighbour_dependence(tokens: list[str]) -> float:
    top = {w for w, _ in Counter(tokens).most_common(200)}
    labels = [t if t in top else "<other>" for t in tokens]
    real = mutual_information(list(zip(labels, labels[1:])))
    rng = random.Random(1)
    shuffled = []
    for _ in range(3):
        mixed = rng.sample(labels, len(labels))
        shuffled.append(mutual_information(list(zip(mixed, mixed[1:]))))
    return 1000 * (real - sum(shuffled) / len(shuffled))


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def print_table(language: str, results: dict, references: dict) -> None:
    rows = [(name, values) for name, values in references.items()]
    rows += [(name, values) for (lang, name), values in results.items() if lang == language]
    short = ("bits", "len", "len_sd", "rigid", "st-end", "once", "certain", "ttr", "hapax", "repeat", "bnd_mi", "nb_mi")
    print(f"== fingerprints, plaintext {language}")
    print(f"  {'':<40}" + "".join(f"{s:>8}" for s in short))
    for name, values in rows:
        print(f"  {name:<40}" + "".join(f"{values[f]:8.2f}" if f != "neighbour_mi" else f"{values[f]:8.0f}" for f in FEATURES))


def print_distances(results: dict, target: dict[str, float]) -> None:
    """
    Rank hypotheses by distance to Voynich, per feature scaled by the spread of that feature over all outputs.

    Reported twice: over all features, and over only the features the H11 design did not use.
    """
    spread = {}
    for feature in FEATURES:
        values = [v[feature] for v in results.values()] + [target[feature]]
        spread[feature] = (max(values) - min(values)) or 1.0

    def distance(values: dict[str, float], features) -> float:
        return sum(abs(values[f] - target[f]) / spread[f] for f in features) / len(features)

    held_out = [f for f in FEATURES if f not in DESIGN_FEATURES]
    ranked = sorted(results.items(), key=lambda item: distance(item[1], FEATURES))
    print("\n== distance to Voynich B merged (0 = identical fingerprint); all features | only features not used to design H11")
    for (language, name), values in ranked:
        print(f"  {language:<8} {name:<40} {distance(values, FEATURES):.3f}   {distance(values, held_out):.3f}")


if __name__ == "__main__":
    main()
