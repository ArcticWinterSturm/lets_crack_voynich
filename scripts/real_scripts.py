from __future__ import annotations

import re
import sh
import random
import tarfile
from pathlib import Path
from forward import FEATURES
from forward import WORDS_IN
from forward import voynich_b
from forward import hypotheses
from forward import fingerprint
from markov_match import plain_words
from markov_match import load_corpora

HEBREW_FINALS = str.maketrans("ךםןףץ", "כמנפצ")
ARABIC_RIGHT_JOINING = set("اأإآدذرزوؤةى")
ARABIC_NON_JOINING = set("ء")


def main() -> None:
    hebrew = words_from_leipzig("heb_wikipedia_2021_10K", Path("hebrew.txt"), r"[א-ת]+", r"[֑-ׇ]")
    arabic = words_from_leipzig("ara_wikipedia_2021_10K", Path("arabic.txt"), r"[ء-ي]+", r"[ً-ٰٟـ]")

    _, voynich_merged = voynich_b()
    target = fingerprint(voynich_merged)
    results = previous_hypotheses()
    real = {
        ("Hebrew", "real: with final letter forms"): fingerprint([list(w) for w in hebrew]),
        ("Hebrew", "real: final forms folded"): fingerprint([list(w.translate(HEBREW_FINALS)) for w in hebrew]),
        ("Arabic", "real: positional letter forms"): fingerprint([arabic_forms(w) for w in arabic]),
        ("Arabic", "real: base letters only"): fingerprint([list(w) for w in arabic]),
    }
    results.update(real)

    short = ("bits", "len", "len_sd", "rigid", "st-end", "once", "certain", "ttr", "hapax", "repeat", "bnd_mi", "nb_mi")
    print(f"  {'':<44}" + "".join(f"{s:>8}" for s in short))
    rows = [("Voynich B merged", target)] + [(f"{l} {n}", v) for (l, n), v in real.items()]
    rows += [(f"{l} {n}", results[l, n]) for l, n in (("Italian", "H0 plain letters"), ("Italian", "H14 abjad + final letter forms"))]
    for name, values in rows:
        print(f"  {name:<44}" + "".join(f"{values[f]:8.2f}" if f != "neighbour_mi" else f"{values[f]:8.0f}" for f in FEATURES))

    spread = {}
    for feature in FEATURES:
        values = [v[feature] for v in results.values()] + [target[feature]]
        spread[feature] = (max(values) - min(values)) or 1.0
    distance = {key: sum(abs(v[f] - target[f]) / spread[f] for f in FEATURES) / len(FEATURES) for key, v in results.items()}
    ranked = sorted(distance, key=distance.get)
    print("\n== distance to Voynich B merged, top 12 of all hypotheses and real scripts")
    for key in ranked[:12]:
        print(f"  {key[0]:<8} {key[1]:<48} {distance[key]:.3f}")
    print("  real scripts: " + ", ".join(f"{k[0]} {k[1]} = #{ranked.index(k) + 1} ({distance[k]:.3f})" for k in real))


def words_from_leipzig(name: str, cache: Path, letters: str, marks: str) -> list[str]:
    if not cache.exists():
        archive_path = cache.with_suffix(".tar.gz")
        sh.curl("-sL", "--max-time", "120", "-o", str(archive_path), f"https://downloads.wortschatz-leipzig.de/corpora/{name}.tar.gz", _tty_out=False)
        with tarfile.open(archive_path, mode="r:gz") as archive:
            member = next(m for m in archive.getmembers() if m.name.endswith("-sentences.txt"))
            lines = archive.extractfile(member).read().decode("utf-8").splitlines()
        cache.write_text("\n".join(line.split("\t", 1)[1] for line in lines if "\t" in line))

    text = re.sub(marks, "", cache.read_text())
    return re.findall(letters, text)[:WORDS_IN]


def arabic_forms(word: str) -> list[str]:
    """
    Tag every letter with the shape it takes in joined writing: isolated, initial, medial or final.

    A letter joins to the next one unless it is right-joining (alif, dal, ra, waw …)
    or non-joining (hamza); it joins to the previous one if that one joins forward.
    """
    def joins_forward(letter: str) -> bool:
        return letter not in ARABIC_RIGHT_JOINING and letter not in ARABIC_NON_JOINING

    forms = []
    for i, letter in enumerate(word):
        back = i > 0 and joins_forward(word[i - 1]) and letter not in ARABIC_NON_JOINING
        ahead = i + 1 < len(word) and joins_forward(letter) and word[i + 1] not in ARABIC_NON_JOINING
        shape = "medial" if back and ahead else "final" if back else "initial" if ahead else "isolated"
        forms.append(f"{letter}:{shape}")
    return forms


def previous_hypotheses() -> dict:
    corpora = load_corpora()
    plaintexts = {
        "Italian": corpora["Italian"][:WORDS_IN],
        "Latin": corpora["Latin"][:WORDS_IN],
        "Occitan": plain_words(Path("occitan.txt").read_text())[:WORDS_IN],
    }
    results = {}
    for language, words in plaintexts.items():
        for name, transform in hypotheses(language).items():
            results[language, name] = fingerprint(transform(words, random.Random(408)))
    return results


if __name__ == "__main__":
    main()
