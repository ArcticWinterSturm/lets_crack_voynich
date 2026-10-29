"""
What is left when the start of every word is taken off: how many different rests there are, how they are
built, which written words become one rest, and how big a rest is next to a letter, a syllable and a word of
four languages of the period.

Levels   word      the word as written
         rest      the start taken off (word_parts: qo, o, q, d, y, s when something follows)
         plain     the rest with the project's free forms brought together (t as k, f as p, sh as ch, cth as
                   ckh, cfh as cph, a run of strokes as one stroke)
         bare      plain, and the two changes the three writings of the opening show between hands: a run of
                   e as one e, and d before a last y dropped (otey / oteedy, opchey / opchedy)
Counted  tokens, different forms, share of forms written once, bits a form carries (plug-in entropy), and how
         many of the commonest forms cover half and nine tenths of the tokens. Every hand in every one of the
         six forms of the corpus; the build of a rest (head, run of e, tail by glue.cut_rest) in the form
         'clean' (noise and line letters off).
Beside   The same counts for letters, syllables (a run of consonants and the vowels after it; consonants at
         the end of a word go to its last syllable) and words of period texts, the first SIZE words of each.
No null: these are counts, not a test.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > rests_run.txt
"""

from __future__ import annotations

import re
import math
import glue
import corpus
import lm_gain
import metrics
import word_parts
import label_pages
from collections import Counter

HANDS = ("1", "2", "3")
SIZE = 20000
SHOWN = 30
PERIOD = ("latin_herbarium_egerton747", "latin_platearius_practica", "italian_cennini_libro_dellarte", "italian_libro_di_sidrach", "enhg_hortus_sanitatis_johann_wonnecke_von_cube_kaub", "mhg_herbort_von_fritzlar_liet_von", "oldczech_zenske_lekarstvi_sbirka_pojednani", "oldczech_gesta_romanorum")
SYLLABLE = re.compile(r"[^aeiouy]*[aeiouy]+(?:[^aeiouy]+$)?|[^aeiouy]+$")
E_RUN = re.compile(r"e+")
LAST_DY = re.compile(r"dy$")


def main() -> None:
    print("########## how many forms: every hand in every form of the corpus (first", SIZE, "words of the hand)")
    print(f"{'corpus':10} {'hand':4} {'level':6} {'tokens':>7} {'forms':>6} {'once':>6} {'bits':>6} {'half':>5} {'9/10':>5}")
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            words = ["".join(word) for paragraph in corpus.paragraphs(layers, hands=hand) for line in paragraph for word in line][:SIZE]
            for level, forms in levels(words).items():
                print(f"{stack:10} {hand:4} {level:6} " + counted(forms))

    print("\n########## the same for units of period texts (first", SIZE, "words)")
    print(f"{'text':52} {'unit':9} {'tokens':>7} {'forms':>6} {'once':>6} {'bits':>6} {'half':>5} {'9/10':>5}")
    for name in PERIOD:
        words = lm_gain.read_text(name)[:SIZE]
        units = {"letter": [char for word in words for char in word], "syllable": [syllable for word in words for syllable in SYLLABLE.findall(word)], "word": words}
        for unit, forms in units.items():
            print(f"{name[:52]:52} {unit:9} " + counted(forms))

    clean = {hand: ["".join(word) for paragraph in corpus.paragraphs(metrics.STACKS["clean"], hands=hand) for line in paragraph for word in line] for hand in HANDS}
    everything = [word for hand in HANDS for word in clean[hand]]

    print("\n########## the build of a rest (form 'clean'): head, run of e, tail")
    for name, words in list(clean.items()) + [("123", everything)]:
        build(f"hand {name}", words)

    print("\n########## written words that become one rest (form 'clean', hands 1, 2 and 3): the commonest rests")
    by_rest: dict[str, Counter] = {}
    for word in everything:
        by_rest.setdefault(glue.start_and_rest(word)[1], Counter())[word] += 1
    ranked = sorted(by_rest.items(), key=lambda item: -sum(item[1].values()))
    for rest, written in ranked[:SHOWN]:
        print(f"   {rest or '0':8} {sum(written.values()):5}  " + "  ".join(f"{word} {times}" for word, times in written.most_common(7)))
    merged_types = sum(1 for _, written in ranked if len(written) > 1)
    merged_tokens = sum(sum(written.values()) for _, written in ranked if len(written) > 1)
    print(f"   rests written in more than one way: {merged_types} of {len(ranked)} rests, {merged_tokens} of {len(everything)} tokens ({merged_tokens / len(everything):.0%})")

    print("\n########## leaf f66r, the 32 lines of text")
    leaf = ["".join(word) for line in label_pages.read()["f66r"].lines if line.kind.startswith("P") for word in line.words]
    for level, forms in levels(leaf).items():
        print(f"   {level:6} " + counted(forms))
    build("leaf f66r", leaf)
    seen = Counter(glue.start_and_rest(word)[1] for word in leaf)
    print("   rests on the leaf more than once: " + "  ".join(f"{rest or '0'} {times}" for rest, times in seen.most_common() if times > 1))


def levels(words: list[str]) -> dict[str, list[str]]:
    rests = [glue.start_and_rest(word)[1] for word in words]
    plain = [glue.dress_off(rest) for rest in rests]
    return {"word": words, "rest": rests, "plain": plain, "bare": [bare(rest) for rest in plain]}


def bare(plain: str) -> str:
    return LAST_DY.sub("y", E_RUN.sub("e", plain))


def counted(forms: list[str]) -> str:
    seen = Counter(forms)
    total = len(forms)
    bits = -sum(times / total * math.log2(times / total) for times in seen.values())
    once = sum(1 for times in seen.values() if times == 1) / len(seen)
    return f"{total:7} {len(seen):6} {once:6.0%} {bits:6.2f} {covering(seen, 0.5):5} {covering(seen, 0.9):5}"


def covering(seen: Counter, share: float) -> int:
    total, covered = sum(seen.values()), 0
    for place, (_, times) in enumerate(seen.most_common(), 1):
        covered += times
        if covered >= share * total:
            return place
    return len(seen)


def build(name: str, words: list[str]) -> None:
    fronts, heads, runs, tails = Counter(), Counter(), Counter(), Counter()
    outside = 0
    for word in words:
        start, rest = glue.start_and_rest(word)
        cut = glue.cut_rest(rest)
        if cut is None:
            outside += 1
            continue

        head, run, tail = cut
        fronts[start + head] += 1
        heads[head or "0"] += 1
        runs[len(run)] += 1
        tails[tail or "0"] += 1
    inside = len(words) - outside
    print(f"\n   {name}: {len(words)} words, {inside} ({inside / len(words):.0%}) go into head + run of e + tail")
    for label, seen in (("front piece with the start (the old cut)", fronts), ("head (start off)", heads), ("tail", tails)):
        above = [f"{piece} {times / inside:.1%}" for piece, times in seen.most_common() if times / inside >= 0.01]
        top17 = sum(times for _, times in seen.most_common(17)) / inside
        print(f"   {label}: {len(seen)} different, {len(above)} above 1 %, the 17 commonest cover {top17:.1%}, bits {entropy(seen):.2f}")
        print("      " + "  ".join(above))
    print("   run of e: " + "  ".join(f"{length} {times / inside:.1%}" for length, times in sorted(runs.items())) + f"  bits {entropy(runs):.2f}")


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(times / total * math.log2(times / total) for times in seen.values())


if __name__ == "__main__":
    main()
