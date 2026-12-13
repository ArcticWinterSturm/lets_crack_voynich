"""Model of two adjacent differences under an unknown cyclic alphabet."""

import itertools
import sys
from pathlib import Path

import numpy as np
from box.plaintext import latin17


def differences(text, key):
    a = key.index(text[0])
    for c in text[1:]:
        b = key.index(c)
        yield (b - a) % 17
        a = b


def main():
    directory = Path(sys.argv[1])
    model = latin17.LatinModel.trained(latin17.PLANT_TEXT)
    t = np.exp2(model.unigram[:, None, None] + model.bigram[:, :, None] + model.trigram)
    assert np.isclose(t.sum(), 1)
    np.savetxt(directory / "triples", t.reshape(-1, 17))
    for row in (directory / "fixed_info").read_text().splitlines():
        shift, _, _, key, _ = row.split()
        sample = np.zeros((17, 17))
        for line in (directory / f"answer-{shift}").read_text().splitlines():
            steps = list(differences(line, key))
            for a, b in itertools.pairwise(steps):
                sample[a, b] += 1
        np.savetxt(directory / f"plain-{shift}.pairs", sample)


if __name__ == "__main__":
    main()
