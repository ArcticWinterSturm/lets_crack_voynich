"""
The period languages as bigram models over the 17 classes of the row, the way the blind reading scores them.

Every language of box.sources.corpora that keeps at least readback.LANG_MIN_LETTERS letters after the fold into the
17 classes (box.plaintext.latin17.fold; scripts without Latin letters fall out), its first readback.LANG_LETTERS
letters (readback.LanguageModels.trained, the same loop), with the plants' texts held out of their languages:
Latin without latin17.PLANT_TEXT (as every wave), and the second plant's language without SECOND_PLANT. That second
held-out text is why this is not readback.LanguageModels.trained itself (it holds out Latin's alone).

`pooled` is the mean of the languages' conditional bigrams and unigrams: the first stage of the search picks the
settings under it, blind to the language (README.md, "Hledání").

The models go to the pool as scripts/f58r_blind_languages.json (`python -m bruteforcers.f58r_blind.languages
build` from data/, 28 s); the file carries the fingerprint of the reading layer and the held-out texts, and `load`
refuses a file built under other ones.
"""

from __future__ import annotations

import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import sources
from box.wheel import readback
from box.plaintext import latin17

BUNDLE = "f58r_blind_languages.json"
SECOND_PLANT = ("enhg", "enhg_bergrecht_johann_von_gelnhausen_ubersetzer")
HELD_OUT = {"latin": latin17.PLANT_TEXT, SECOND_PLANT[0]: SECOND_PLANT[1]}


@dataclass
class Languages:
    """Rows = languages: log2 unigram [L, 17] and log2 bigram [L, 17, 17] (row = the letter before)."""

    names: list[str]
    log_unigram: np.ndarray
    log_bigram: np.ndarray

    def index(self, name: str) -> int:
        return self.names.index(name)

    def pooled(self) -> tuple[np.ndarray, np.ndarray]:
        """The mean of the languages' probabilities, as log2 (unigram, bigram)."""
        uni = np.exp2(self.log_unigram.astype(np.float64)).mean(0)
        bi = np.exp2(self.log_bigram.astype(np.float64)).mean(0)
        return np.log2(uni / uni.sum()), np.log2(bi / bi.sum(1, keepdims=True))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("build", "show"))
    p.add_argument("--out", default=f"../scripts/{BUNDLE}")
    args = p.parse_args()
    if args.command == "build":
        built = train()
        Path(args.out).write_text(json.dumps(as_json(built), separators=(",", ":")) + "\n")
        print(f"{len(built.names)} languages -> {args.out}")
        return
    got = load()
    for k, name in enumerate(got.names):
        entropy = -(np.exp2(got.log_bigram[k]) * got.log_bigram[k]).sum(1) @ np.exp2(got.log_unigram[k])
        print(f"{name:16s} H(letter | letter before) {entropy:.2f} bits")


def train() -> Languages:
    names, unigrams, bigrams = [], [], []
    for language in sources.corpora.languages():
        counts = np.full((latin17.NPLACE, latin17.NPLACE), 0.5)
        single = np.full(latin17.NPLACE, 0.5)
        previous, taken, read = None, 0, 0
        for line in sources.corpora.words(language, tokenizer="model", held_out=HELD_OUT.get(language)):
            text = "".join(line)
            read += len(text)
            for letter in latin17.fold(text):
                single[letter] += 1
                if previous is not None:
                    counts[previous, letter] += 1
                previous = letter
                taken += 1
            if taken >= readback.LANG_LETTERS or read >= readback.LANG_CHARACTERS:
                break
        if taken < readback.LANG_MIN_LETTERS:
            continue
        names.append(language)
        unigrams.append(np.log2(single / single.sum()))
        bigrams.append(np.log2(counts / counts.sum(1, keepdims=True)))
    return Languages(names, np.array(unigrams, dtype=np.float64), np.array(bigrams, dtype=np.float64))


def as_json(languages: Languages) -> dict:
    return {
        "fingerprint": sources.fingerprint(),
        "held_out": HELD_OUT,
        "letters": readback.LANG_LETTERS,
        "names": languages.names,
        "log_unigram": np.round(languages.log_unigram, 6).tolist(),
        "log_bigram": np.round(languages.log_bigram, 6).tolist(),
    }


def load() -> Languages:
    """
    The bundled models.

    Raises:
        ValueError: A file built under another reading layer or other held-out texts.
    """
    data = json.loads(job.bundle_file(BUNDLE).read_text())
    if data["held_out"] != HELD_OUT:
        raise ValueError(f"{BUNDLE}: held out {data['held_out']}, expected {HELD_OUT}: rebuild it")
    if data["fingerprint"] != sources.fingerprint():
        raise ValueError(f"{BUNDLE}: built under another reading layer: rebuild it")
    return Languages(data["names"], np.array(data["log_unigram"]), np.array(data["log_bigram"]))


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
