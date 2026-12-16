"""Single I544 calibration. Run from data, once per pair."""
import csv
import random
import sys
from pathlib import Path

from box.battery import decrypt
from box.plaintext import latin17
from box.wheel import bench_reader as b
from layout import segments


def layout(pair):
    stream = segments()
    for _ in range(pair+1):
        left = 324
        lengths = []
        while left:
            size = min(left, len(next(stream)[2]))
            lengths.append(size)
            left -= size
    return lengths


def trial(pair):
    seed = 54401 + pair
    rng = random.Random(seed)
    key = list(range(17))
    rng.shuffle(key)
    plain = latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
    start = pair * 2000
    at = start
    truth = []
    for length in layout(pair):
        if truth:
            truth.append(())
        for _ in range(length):
            n = rng.randint(2, 4)
            truth.append(tuple(plain[at:at+n]))
            assert len(truth[-1]) == n
            at += n
    for writer in b.MODES:
        text, s = [], 0
        for word in truth:
            if word:
                code, s = b.encode(tuple(key[x] for x in word), s, writer)
                text.append(code)
            else:
                text.append(None)
                s = 0
        for reader in b.MODES:
            row, s, errors = [], 0, 0
            for code in text:
                if code is None:
                    row.append(None)
                    s = 0
                    continue
                offsets, s, err = b.project(code, s, reader)
                row.append(offsets)
                errors += err
            if reader == writer:
                assert not errors
                assert [tuple(key.index(x) for x in w or ()) for w in row] == truth
            reading = decrypt.Reading([row])
            fit = decrypt.measure(reading, null_draws=3, seed=seed, restarts=3,
                                  kicks=12, shifts=False, null="words")
            c = fit.measured["C_latin"]
            yield [seed, writer, reader, len(row)-323, at-start, errors,
                   decrypt.letters_back(reading, fit.solution, [truth]),
                   c.value, *c.nulls, "".join(latin17.LETTERS17[key.index(i)] for i in range(17)),
                   fit.solution.table(), " ".join(x or "|" for x in text[:13])]


if __name__ == "__main__":
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    for result in trial(int(sys.argv[1])):
        out.writerow(result)
        sys.stdout.flush()
