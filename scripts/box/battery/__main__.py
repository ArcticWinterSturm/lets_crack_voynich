"""
The decryption battery from the command line. Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.battery build     # the bundled models (models.py)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.battery time      # seconds per candidate of every test
"""

import sys
import time
import argparse

import numpy as np

from box.battery import models
from box.battery import decrypt


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    p.add_argument("command", choices=("build", "time"))
    p.add_argument("--letters", type=int, default=500, help="time: letters of the planted Latin (f58r reads about 500)")
    args = p.parse_args()
    if args.command == "build":
        models.build()
        return
    timings(args.letters)


def timings(letters: int) -> None:
    """Every test once on planted Latin and on noise of the same shape, one core: seconds per candidate."""
    reading, truth = decrypt.latin_plant(0, letters)
    rng = np.random.default_rng(7)
    noise = decrypt.Reading([[tuple(int(x) for x in rng.integers(0, 17, len(w))) for w in s] for s in reading.sections])
    print(f"{reading.letters()} letters, {len(reading.words())} words, {len(models.languages17().names)} languages: {', '.join(models.languages17().names)}")
    for name, text in (("plant", reading), ("noise", noise)):
        clock = {}
        started = time.perf_counter()
        for _ in range(20):
            decrypt.languages(text, "bigram")
        clock["A bigram"] = (time.perf_counter() - started) / 20
        started = time.perf_counter()
        for _ in range(20):
            decrypt.languages(text, "trigram")
        clock["A trigram"] = (time.perf_counter() - started) / 20
        started = time.perf_counter()
        solution = decrypt.solve(text)
        clock["B solver"] = time.perf_counter() - started
        decrypt.dictionary()
        started = time.perf_counter()
        for _ in range(20):
            decrypt.d1_isomorphs(text)
            decrypt.d3_repeats(text)
        clock["d1 + d3"] = (time.perf_counter() - started) / 20
        started = time.perf_counter()
        for _ in range(20):
            decrypt.d2_alphagrams(text, solution)
        clock["d2"] = (time.perf_counter() - started) / 20
        started = time.perf_counter()
        split = decrypt.segment(solution, text)
        clock["E split"] = time.perf_counter() - started
        decrypt.corpus_pairs()
        started = time.perf_counter()
        decrypt.word_pairs(split)
        clock["F pairs"] = time.perf_counter() - started
        back = f", letters back {decrypt.letters_back(text, solution, truth):.2f}" if name == "plant" else ""
        print(f"{name}: " + ", ".join(f"{k} {v * 1000:.2f} ms" for k, v in clock.items()) + back)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
