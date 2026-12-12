"""
Capacity before anything is built: can a word of the manuscript be one syllable of the plain text, and can such a
key be learned from the text there is?

Question  How many kinds of syllable do Latin and Italian have and how many bits does one carry; how many kinds of
          word and bits per word does a stretch of the manuscript have; how much of a held-out part is written with
          words the learning part has seen (a catalogue word -> syllable can read nothing else).
Measure   language: kinds of syllable in the training text, the kinds that cover 0.9 and 0.99 of it, letters per
          syllable, bits per syllable of the held-out text under the unigram and under the bigram of the model
          (box.battery.syllable_key.trained) and their difference = what the ORDER of syllables gives a search;
          manuscript: words, kinds of word, entropy of the word, kinds of stem N4 and of edit
          (box.battery.edit_digits), share of the words whose kind stands once, share of the held-out words whose
          kind (stem, edit) the learning part has at least 1, 3 times;
          key: bits to name a catalogue (kinds x log2 of the syllables that cover 0.99) against the bits the order
          gives over the learning part (words x order bits).
          word bits: the entropy of the word (plug-in) of both hands as they are, with the `l`-words cut, without
          the first lines, with both; beside it the same number of words cut at a RANDOM inner place instead (20
          draws: what any cut of that many words does to the entropy) and the entropy of as many syllables of the
          held-out Latin and Italian. The cut looks at one word at a time, so a text with its words in another
          order gives the same numbers.
Null      none: counts (the random cut is a reference, not a null of a reading).
Control   none: counts; the cut of syllables is tested in tests/box/battery/test_syllable_key.py.
Merged    the first reading of box.sources; `clean` = `ljoint nofirst` of unit_common (a word cut after `l`, the
          first line of a paragraph out).

Run from data/:
    W=../workbench/b0; env PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice:$W/2026-12-08_jednotky:$W/2026-12-09_slabiky ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_capacity.py > results/2026-12-09_syllable_reader/capacity_run.txt
"""

from __future__ import annotations

import collections

import numpy as np

import syll_text
from box import sources
from box.battery import edit_digits
from box.battery import syllable_key
from box.plaintext import folded17

LANGUAGES = ("latin", "italian")
HELD_SYLLABLES = 20000


def main() -> None:
    print(sources.banner(*[sources.page(name) for name in ("f57r", "f66r", "f88v")]))
    orders = show_languages()
    show_manuscript(orders)
    show_word_bits()
    show_neighbours()


def show_languages() -> dict[str, float]:
    print(
        "\nLANGUAGES (17 letters of box.plaintext.folded17; training text of about 3 000 000 letters, the held-out text read)"
    )
    print("language cut      kinds  cover0.9 cover0.99 kept  letters/syll  unigram  bigram  order bits/syll  other")
    orders = {}
    for language in LANGUAGES:
        for across in (True, False):
            chains = []
            taken = 0
            held = folded17.held_out_text(language)
            for block in syllable_key.language_syllables(language, across, held_out=held):
                chains.append(block)
                taken += sum(map(len, block))
                if taken >= syllable_key.TRAIN_LETTERS:
                    break
            counts = collections.Counter(s for chain in chains for s in chain)
            ranked = np.array(sorted(counts.values(), reverse=True))
            covered = np.cumsum(ranked) / ranked.sum()
            model = syllable_key.trained(language, across)
            plain = syllable_key.plain(language, across, HELD_SYLLABLES)
            ids = model.ids(plain)
            unigram = -model.unigram_bits(ids) / len(ids)
            bigram = -model.bits(ids) / len(ids)
            orders[f"{language} {'across' if across else 'words'}"] = unigram - bigram
            print(
                f"{language:8} {'across' if across else 'words':7} {len(ranked):6d} {int(np.searchsorted(covered, 0.9)) + 1:8d} "
                f"{int(np.searchsorted(covered, 0.99)) + 1:9d} {len(model.syllables):5d} {taken / ranked.sum():12.2f} "
                f"{unigram:8.2f} {bigram:7.2f} {unigram - bigram:15.2f} {float((ids == model.other).mean()):6.3f}"
            )
    return orders


def show_manuscript(orders: dict[str, float]) -> None:
    print("\nMANUSCRIPT (learning = the 1st, 3rd, ... page; f57r+f88v>f66r: learning f57r and f88v)")
    print(
        "stretch                         clean           pages words kinds  H(word) once  stems edits | learn held  "
        "held seen>=1 >=3  stem>=3 edit>=3 | catalogue bits  order bits (latin across)"
    )
    latin = syllable_key.trained("latin", True)
    for name in syll_text.STRETCHES:
        for clean in ("", syll_text.CLEAN):
            text = syll_text.manuscript(name, clean)
            words = list(text.units)
            counts = collections.Counter(words)
            stems = [edit_digits.stem(word) for word in words]
            edits = [edit_digits.edit(word) for word in words]
            learning = syll_text.learning(text)
            seen = collections.Counter(w for w, kept in zip(words, learning) if kept)
            seen_stems = collections.Counter(s for s, kept in zip(stems, learning) if kept)
            seen_edits = collections.Counter(e for e, kept in zip(edits, learning) if kept)
            held = [at for at, kept in enumerate(learning) if not kept]
            share = np.array(list(counts.values())) / len(words)
            print(
                f"{name:31} {clean or 'raw':15} {len(text.pages):5d} {len(words):5d} {len(counts):5d} "
                f"{float(-(share * np.log2(share)).sum()):8.2f} {sum(c == 1 for c in counts.values()) / len(words):5.2f} "
                f"{len(set(stems)):5d} {len(set(edits)):5d} | {int(learning.sum()):5d} {len(held):5d} "
                f"{np.mean([seen[words[at]] >= 1 for at in held]):11.2f} {np.mean([seen[words[at]] >= 3 for at in held]):4.2f} "
                f"{np.mean([seen_stems[stems[at]] >= 3 for at in held]):8.2f} {np.mean([seen_edits[edits[at]] >= 3 for at in held]):7.2f} | "
                f"{len(seen) * np.log2(len(latin.syllables)):14.0f}  {int(learning.sum()) * orders['latin across']:10.0f}"
            )


def show_word_bits() -> None:
    print("\nWORD BITS (plug-in entropy; a syllable sample as long as the cleaned stretch)")
    print(
        "stretch | as it is | ljoint | nofirst | ljoint nofirst | random cut of as many words (mean, low, high) | latin syllables | italian syllables"
    )
    rng = np.random.default_rng(20261209)
    for name in ("hand 2", "hand 3", "hand 2 all", "hand 3 all"):
        texts = {
            clean: list(syll_text.manuscript(name, clean).units) for clean in ("", "ljoint", "nofirst", syll_text.CLEAN)
        }
        cuts = len(texts["ljoint"]) - len(texts[""])
        long = [at for at, word in enumerate(texts[""]) if len(word) > 1]
        random_cut = []
        for _ in range(20):
            chosen = set(rng.choice(long, size=min(cuts, len(long)), replace=False).tolist())
            words = []
            for at, word in enumerate(texts[""]):
                if at in chosen:
                    where = int(rng.integers(1, len(word)))
                    words += [word[:where], word[where:]]
                else:
                    words.append(word)
            random_cut.append(plug_in(words))
        size = len(texts[syll_text.CLEAN])
        syllables = [plug_in(syllable_key.plain(language, True, size)) for language in LANGUAGES]
        print(
            f"{name} | {plug_in(texts['']):.2f} ({len(texts[''])} words) | {plug_in(texts['ljoint']):.2f} ({cuts} cuts) | "
            f"{plug_in(texts['nofirst']):.2f} | {plug_in(texts[syll_text.CLEAN]):.2f} ({size} words) | "
            f"{np.mean(random_cut):.2f}, {min(random_cut):.2f}, {max(random_cut):.2f} | {syllables[0]:.2f} | {syllables[1]:.2f}"
        )


def show_neighbours() -> None:
    """
    The same word next to itself: under a catalogue the same word is the same syllable, so a text written by one
    cannot have more such neighbours than the language has neighbouring syllables that are the same.
    """
    print("\nTHE SAME NEIGHBOUR (share of the pairs of neighbours that are the same; the manuscript inside lines)")
    for language in LANGUAGES:
        for across in (True, False):
            same = pairs = 0
            for block in syllable_key.language_syllables(language, across, held_out=folded17.held_out_text(language)):
                same += sum(a == b for a, b in zip(block, block[1:]))
                pairs += len(block) - 1
                if pairs >= 1_000_000:
                    break
            print(f"{language} syllables {'across' if across else 'words'}: {same / pairs:.4f} of {pairs}")
    for name in syll_text.STRETCHES:
        for clean in ("", syll_text.CLEAN):
            text = syll_text.manuscript(name, clean)
            inside = np.flatnonzero(text.line[1:] == text.line[:-1])
            same = sum(text.units[at] == text.units[at + 1] for at in inside)
            print(f"{name} | {clean or 'raw'}: {same / len(inside):.4f} of {len(inside)}")


def plug_in(items: list) -> float:
    share = np.array(list(collections.Counter(items).values()), dtype=float) / len(items)
    return float(-(share * np.log2(share)).sum())


if __name__ == "__main__":
    main()
