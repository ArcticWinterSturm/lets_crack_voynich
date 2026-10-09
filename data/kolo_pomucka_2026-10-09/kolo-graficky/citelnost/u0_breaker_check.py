"""
Does the solver break a plain substitution when the stream has no word spaces, and how long does one run take
on this machine? One Latin text, a stream as long as the streams of the unwrappings (one unit a word of the
book in hands 2 and 3 is about 21 000 units), and the same stream with its order shuffled.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/u0_breaker_check.py
"""

from __future__ import annotations

import time
import random
import breaker

TEXT = "latin_herbarium_egerton747"
UNITS = 21000


def main() -> None:
    rng = random.Random(9)
    for spaced in (False, True):
        whole = breaker.language_stream(TEXT, spaced)
        half = len(whole) // 2
        model = breaker.model_of(whole[:half])
        held = [letter for letter in whole[half : half + UNITS] if letter in model.index]
        print(f"## {TEXT}, spaces {'kept as a letter' if spaced else 'dropped'}: {len(held)} letters held out, {len(model.alphabet)} letters")
        print(f"  plain: {breaker.plain_score(model, held):.2f} bits a letter")

        cipher, truth = breaker.enciphered(held, rng)
        started = time.time()
        score, key = breaker.solve_strict(model, cipher, rng)
        right = sum(key.get(symbol) == truth[symbol] for symbol in cipher) / len(cipher)
        print(f"  strict solver: {score:.2f} bits, {right:.0%} of letters right, {time.time() - started:.0f} s")
        print(f"    reads: {breaker.read_with(key, cipher[:90])}")

        started = time.time()
        score, key = breaker.solve_loose(model, cipher, rng)
        right = sum(key.get(symbol) == truth[symbol] for symbol in cipher) / len(cipher)
        print(f"  loose solver:  {score:.2f} bits, {right:.0%} of letters right, {time.time() - started:.0f} s")
        print(f"    reads: {breaker.read_with(key, cipher[:90])}")

        mixed = list(cipher)
        rng.shuffle(mixed)
        score, key = breaker.solve_strict(model, mixed, rng)
        print(f"  the same letters in a shuffled order, strict solver: {score:.2f} bits")
        print(f"    reads: {breaker.read_with(key, mixed[:90])}")


if __name__ == "__main__":
    main()
