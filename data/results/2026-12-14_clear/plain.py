"""Supply fixed Latin plaintext and complete wheel choices to the inverse search."""

import itertools
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from bipartition import encode
from box.plaintext import latin17
from box.sources import corpora
from class_forecast import RINGS, Discs, cut, layout, shuffle, transitions

TRAIN = ["latin_macer_floridus", "latin_herbarium_egerton747"]
LIMIT = 4096
TEST = 32768
DEALS = 39
BUDGET = 600


def compact(seq):
    return [v for i, v in enumerate(seq) if not i or v != seq[i - 1] or v not in (4, 7)]


def targets(core=False):
    pages = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+)>\s*<!", line)
        if p:
            pages.add(p[1])
        entry = re.match(r"^<(f(\d+)\w*)\.\d+[^>]*>\s+(.+)$", line)
        if not entry or entry[1] not in pages or entry[1] == "f57v":
            continue
        text = re.sub(r"<[^>]*>", "", entry[3])
        text = re.sub(r"\[([^:\]]*)(?::[^\]]*)?\]", r"\1", text)
        text = re.sub(r"\{[^}]*\}|@\d+;?|[!%*]", "", text)
        words = re.split("[.,]", text.strip())
        # Preserve glyph tokenization at written gaps, count adjacency across them.
        # In the reduced score mark all benches as members of a masked class.
        content = [re.sub("c[ktpf]h", "e", w) for w in words] if core else words
        row = compact([c for w in content for c in encode(w)])
        if len(row) > 1:
            yield int(entry[2]) % 2, entry[1], row, words


def source(book, start, n):
    stream = (v for line in corpora.words("latin", tokenizer="model", only=book) for w in line for v in latin17.fold(w))
    data = list(itertools.islice(stream, start, start + n))
    assert len(data) == n
    return data


def inputs(fold):
    tr = source(TRAIN[fold], 0, LIMIT)
    te = source(latin17.PLANT_TEXT, fold * TEST, TEST)
    rng = np.random.default_rng(140620 + fold)
    return [(tr, te), (list(rng.permutation(tr)), list(rng.permutation(te)))]


def letters(seq):
    return "".join(chr(65 + int(i)) for i in seq)


def differences(seq):
    return [(i - j) % 17 for i, j in zip(seq, [0] + seq)]


def rings():
    device = Discs.drawn()
    items = {r: cut.ring_atoms(r, cut.UNIT) for r in RINGS}
    rng = np.random.default_rng(140618)
    for n in range(DEALS + 1):
        yield layout(device, cut.UNIT, False, inscriptions=shuffle(items, rng) if n else items)


def graph(slots):
    # At zero absolute rotation of ring 3, ring 4 is at g.
    lookup = {}
    for s in range(136):
        g, last = divmod(s, 2)
        previous = g if last else 0
        outer = previous + (32 if last else 13)
        for x in range(17):
            valid = 0
            for choice in range(8):
                copy, ring = divmod(choice, 2)
                p = (previous + x + 17 * copy) % 68
                head = slots[1][(p - outer) % 68][0]
                w = head + slots[3 + ring][(p - g * ring) % 68][int(bool(head))]
                if not w or "@" in w:
                    yield "-1 -"
                    continue
                dst = 2 * (p if ring else (g - p) % 68) + ring
                if w not in lookup:
                    assert not w.startswith("h") and not w.endswith("c") and not re.search("c[ktpf]h", w)
                    lookup[w] = letters(encode(w))
                valid += 1
                yield f"{dst} {lookup[w]}"
            assert valid


def planted():
    return np.random.default_rng(140619).integers(8, size=34).tolist()


def main():
    fold = int(sys.argv[2])
    core = "--core" in sys.argv
    sample = list(targets(core))
    lines = [f"{fold} {BUDGET} {DEALS + 1} {int(core)}"]
    for pair in inputs(fold):
        for seq in pair:
            lines.append(letters(differences(seq)))
    for part in (1 - fold, fold):
        c = transitions(row for parity, page, row, w in sample if parity == part)
        lines.append(" ".join(map(str, c.ravel())))
    lines.append(" ".join(map(str, planted())))
    for wheel in rings():
        lines.append("\n".join(graph(wheel)))
    subprocess.run([sys.argv[1]], input="\n".join(lines) + "\n", text=True, check=True)


if __name__ == "__main__":
    main()
