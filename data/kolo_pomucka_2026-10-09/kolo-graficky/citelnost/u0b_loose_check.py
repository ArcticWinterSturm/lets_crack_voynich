"""
Does the loose solver (several units one letter, with the charge for uneven letters) read a text whose letters
have one to four units each, and does the strict solver read a text written as forced syllables? Latin, a
stream of 21 000 letters held out from the model, as in u0_breaker_check; and the units of the book's ends in a
shuffled order, which must not read.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/u0b_loose_check.py
"""

from __future__ import annotations

import time
import random
import wrap
import breaker
from lm_gain import read_text

TEXT = "latin_herbarium_egerton747"
UNITS = 21000


def main() -> None:
    rng = random.Random(9)
    whole = breaker.language_stream(TEXT, False)
    half = len(whole) // 2
    model = breaker.model_of(whole[:half])
    held = [letter for letter in whole[half : half + UNITS] if letter in model.index]
    print(f"## {TEXT}: {len(held)} letters held out; plain {breaker.plain_score(model, held):.2f} bits a letter")
    for title, (cipher, truth) in (("one unit a letter", breaker.enciphered(held, rng)), ("one to four units a letter", breaker.with_doubles(held, rng))):
        started = time.time()
        score, key = breaker.solve_loose(model, cipher, rng)
        right = sum(key.get(unit) == truth[unit] for unit in cipher) / len(cipher)
        print(f"  {title}, {len(set(cipher))} units; loose solver: {score:.2f} bits, {right:.0%} of units right, {time.time() - started:.0f} s")
        print(f"    reads: {breaker.read_with(key, cipher[:90])}")
        if len(set(cipher)) > 30:
            continue
        score, key = breaker.solve_strict(model, cipher, rng)
        print(f"    strict solver: {score:.2f} bits; reads: {breaker.read_with(key, cipher[:60])}")

    mixed = list(breaker.with_doubles(held, rng)[0])
    rng.shuffle(mixed)
    score, key = breaker.solve_loose(model, mixed, rng)
    print(f"  one to four units a letter in a shuffled order; loose solver: {score:.2f} bits")
    print(f"    reads: {breaker.read_with(key, mixed[:90])}")

    words = read_text(TEXT)
    forced = wrap.forced_syllables(words)
    half = len(forced) // 2
    model = breaker.model_of(forced[:half])
    held = [letter for letter in forced[half : half + 2 * UNITS] if letter in model.index]
    cipher, truth = breaker.enciphered(held, rng)
    score, key = breaker.solve_strict(model, cipher, rng)
    right = sum(key.get(unit) == truth[unit] for unit in cipher) / len(cipher)
    print(f"## the same text as forced syllables, {len(held)} letters; plain {breaker.plain_score(model, held):.2f} bits")
    print(f"  strict solver: {score:.2f} bits, {right:.0%} of letters right")
    print(f"    reads: {breaker.read_with(key, cipher[:90])}")


if __name__ == "__main__":
    main()
