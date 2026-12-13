"""Confront the identical-input reading with adjacent folded Latin words."""

from collections import Counter
from itertools import pairwise
from pathlib import Path

from latin_probe import Lexicon, corpora, fold, spell
from seam_crib import Discs, Split, close, cut, fragments, layout
from words17 import signature


def main():
    words = next(w for l, w in fragments() if l == "f83r.4")
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    _, pairs = close(r, words)
    patterns = {(len(ch), signature((4, 4, 11) + ch)) for ch, q, k in pairs if q == (0, 0, 7) and k == 4}
    example = (3, signature((4, 4, 11, 0, 1, 14)))
    print("patterns", sorted(patterns))
    paircounts = Counter()
    matches = Counter()
    observed = Counter()
    first = Counter()
    vocab = Counter()
    for doc in corpora.texts("latin"):
        raw = [tuple(fold(w)) for row in corpora.words("latin", tokenizer="model", only=doc.name) for w in row]
        text = [w for w in raw if w]
        vocab.update(text)
        for a, b in pairwise(text):
            if len(a) != 3 or signature(a) != (0, 0, 1):
                continue
            first[spell(a)] += 1
            shape = (len(b), signature(a + b))
            if shape in patterns:
                if shape == example:
                    observed[a, b] += 1
                paircounts[shape] += 1
                matches[spell(a), spell(b)] += 1
    print("words", sum(vocab.values()), "AAB before any word", sum(first.values()), first.most_common(12))
    print("matching pairs", sum(matches.values()), len(matches), matches.most_common(12))
    print("witness shape", paircounts[example])
    print("counts by shape", sorted(paircounts.items()))
    rows = Path(__file__).with_name("seam_replay_run.txt").read_text().splitlines()
    forms = Counter(tuple(map(int, x.split()[1].split(","))) for x in rows if not x.startswith(("f83r.", "verified")))
    repeated = sorted(x for x, n in forms.items() if n > 1)
    lex = Lexicon(vocab, 1)
    for (a, b), n in sorted(observed.items()):
        mapping = dict(zip((4, 4, 11, 0, 1, 14), a + b))
        assert len(set(mapping.values())) == 5
        print(
            "witness pair",
            spell(a),
            spell(b),
            n,
            "dictionary extension to repeated sequences",
            next(lex.search(repeated, mapping), None) is not None,
        )
    print("repeated sequences", repeated, "joint dictionary fit", next(lex.search(repeated, {}), None) is not None)
    for key in ("ahisdlucortfbemgn", "abislmehurtcofgdn"):
        hits = set()
        for ch, q, k in pairs:
            if q != (0, 0, 7) or k != 4:
                continue
            for i in range(17):
                a, b = ["".join(key[(c + i) % 17] for c in z) for z in [(4, 4, 11), ch]]
                if matches[a, b]:
                    hits.add((a, b))
        print(key, sorted(hits))


if __name__ == "__main__":
    main()
