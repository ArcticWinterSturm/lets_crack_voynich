from __future__ import annotations

import math
from markov_match import BLOCK
from markov_match import Block
from markov_match import match
from merge_test import interleave
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

LANGUAGES = ("Latin", "Old Czech", "Czech", "Italian", "Spanish")

ITALIAN_TO_SPANISH = {
    "di": {"de"},
    "e": {"e", "y"},
    "che": {"que"},
    "la": {"la"},
    "il": {"el"},
    "a": {"a"},
    "in": {"en"},
    "non": {"non", "no"},
    "per": {"por", "para"},
    "con": {"con"},
    "lo": {"lo"},
    "le": {"las", "les"},
    "i": {"los"},
    "gli": {"los", "les"},
    "come": {"commo", "como"},
    "ma": {"mas", "pero"},
    "se": {"si", "se"},
    "si": {"se"},
    "da": {"de"},
    "del": {"del"},
    "al": {"al"},
    "questo": {"esto", "este"},
}

LATIN_TO_ITALIAN = {
    "et": {"e", "ed"},
    "in": {"in"},
    "non": {"non"},
    "ad": {"a"},
    "cum": {"con"},
    "de": {"di", "de"},
    "qui": {"che", "chi"},
    "quod": {"che"},
    "est": {"è", "e"},
    "ab": {"da"},
    "per": {"per"},
    "ut": {"che", "acciò"},
    "sed": {"ma"},
    "si": {"se"},
    "atque": {"e"},
    "ex": {"di", "da"},
}


def main() -> None:
    corpora = load_corpora()
    halves = {name: interleave(corpora[name]) for name in LANGUAGES}
    halves["Voynich B"] = interleaved_voynich_b()
    blocks = {name: Block.from_words(name, even[:BLOCK]) for name, (even, _) in halves.items()}

    ceiling = {}
    for name, (even, odd) in halves.items():
        _, ceiling[name] = match(blocks[name], Block.from_words(name, odd[:BLOCK]))

    print("== 1) do cross-language pairings find real translations?")
    report_dictionary("Italian", "Spanish", ITALIAN_TO_SPANISH, blocks)
    report_dictionary("Latin", "Italian", LATIN_TO_ITALIAN, blocks)

    print("\n== 2) normalized similarity: score(X,Y) / sqrt(ceiling X * ceiling Y)")
    names = list(blocks)
    print(" " * 11 + "".join(f"{n[:9]:>10}" for n in names))
    for x in names:
        row = []
        for y in names:
            if x == y:
                row.append(f"{'1.00':>10}")
                continue

            _, score = match(blocks[x], blocks[y])
            row.append(f"{score / math.sqrt(ceiling[x] * ceiling[y]):10.2f}")
        print(f"{x:<11}" + "".join(row))

    print("\n== 3) Voynich B top words paired to each language")
    voynich = blocks["Voynich B"]
    targets = {name: match(voynich, blocks[name])[0] for name in ("Latin", "Italian", "Spanish")}
    print(f"  {'Voynich':<10}" + "".join(f"{name:>12}" for name in targets))
    for i in range(20):
        print(f"  {voynich.vocabulary[i]:<10}" + "".join(f"{blocks[name].vocabulary[m[i]]:>12}" for name, m in targets.items()))


def report_dictionary(source: str, target: str, dictionary: dict[str, set[str]], blocks: dict[str, Block]) -> None:
    a, b = blocks[source], blocks[target]
    mapping, _ = match(a, b)
    testable = [w for w, answers in dictionary.items() if w in a.index and answers & set(b.vocabulary)]
    hits = [w for w in testable if b.vocabulary[mapping[a.index[w]]] in dictionary[w]]
    print(f"  {source} → {target}: {len(hits)}/{len(testable)} function words paired with their translation")
    pairs = ", ".join(f"{w}→{b.vocabulary[mapping[a.index[w]]]}{'' if w in hits else '✗'}" for w in testable)
    print(f"    {pairs}")
    chance = sum(1 / len(b.vocabulary) for _ in testable)
    print(f"    chance level ≈ {chance:.2f} hits")


if __name__ == "__main__":
    main()
