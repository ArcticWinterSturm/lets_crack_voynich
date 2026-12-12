"""
One turn of the wheel per page (T6 of kolo_navod_tahy_navrh.md as RemoteFox's "outer wheel set per page", 6 Oct
2026): do the words of one page compose from pieces of f57v that lie a fixed number of places of the row apart, the
same number for the whole page, more than words dealt to pages at random would?

Question  The atlas (wheel_atlas.py) and the shared rules over it (wheel_atlas_rules.py) found no relation between
          the pieces of a word that holds across the words of f66r or of the book more than on a shuffled wheel. A
          turn set per page is weaker: every page may have its own offset k between the disks. For every word the
          row deltas k (places of the row of seventeen between the places of consecutive pieces, k in -8..8 but 0)
          some decomposition can satisfy for all its pairs; for every page the share of its tokens whose word admits
          one common k, the best k of the page.
Measure   Per page: best share = max over k of (tokens whose word admits k) / (tokens whose word admits any k).
          Token-weighted mean over the pages of a hand and of the book, the distribution of the pages' best k, the
          mean number of deltas a word admits (the permissiveness of the test). Words: the 200 commonest written
          words of the book (wheel_atlas.top_words over box.sources, every kind of locus), their tokens in the
          paragraph text (box.sources, layer unreadable); the transcription and alphabet as set (his reading where
          he has read the page by default; the battery passes its own; up to 29 Oct through corpus.py); pages with MIN_TOKENS such tokens or more.
          Two passes: single letters allowed (every sign stands on the wheel 5 times and more, so a word admits most
          deltas and a common k is cheap) and pieces of two units and more only (the sharp pass).
Null      Two. A: the tokens dealt to the pages anew within each hand (page sizes and the hand's word counts kept,
          the wheel untouched): breaks which words a page has. B: the words' sets of deltas permuted among the words
          (every page keeps its own words and their counts, the wheel's geometry is cut loose from the word): breaks
          only the tie between a word and its deltas, and so keeps what a page's own vocabulary alone gives to a
          common k (a page that repeats a few words has a high best share under any assignment of deltas). The
          verdict needs the real pages above both, DRAWS draws each; z against each.
Check     A plant: for a share PLANT_SHARE of every page's tokens the word is redrawn among the words that admit a
          k drawn for that page (one k per page), the rest kept; its mean best share must lie above the null by
          z >= 3 in both passes. A plant with the share 0: equal to the real text.
Prediction (written before the run) nothing above the null in either pass: the atlas's relations carry nothing
          across words (wheel_atlas_rules), and a common k per page adds a constraint, so the real pages share one k
          as often as pages of words dealt at random. With letters the best share is near 1 for real and null alike.
Caveat    The atlas has no turn; a row delta between two pieces stands for "the second piece lies k places on from
          the first" and the page's common k for one offset of the disks, with the frame of the word taken from the
          row and the core from an item k places on. A turn that changes along the page (T5c: the colour drifts
          over neighbouring lines) would not show as one k per page.
Changes   30 Oct 2026 (battery, phase 3a): the null A dealt the hands in the hash order of a set of strings from one
          stream, so its draws (and every z) changed from process to process; now the hands in sorted order, and A,
          B and the plant each from its own stream (box.control.streams).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_atlas_page_turn.py > wheel_atlas_page_turn_run.txt
"""

from __future__ import annotations

import random
import argparse
from box import result
from box import sources
from box.control import streams
from box.wheel import atlas
from collections import Counter
from collections import defaultdict
from analysis.kolo import wheel_atlas as wa
from analysis.kolo import wheel_atlas_rules as rules

COST = "light"
ALPHABET_AWARE = False
DRAWS = 20
SEED = 26102026
MIN_TOKENS = 15
PLANT_SHARE = 0.5
HANDS = ("1", "2", "3")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    args = parser.parse_args()
    measure_all(sources.using(), args.draws)


def run(setting: sources.Sources) -> result.Result:
    """The battery: both passes; the z of the book against both nulls and the plant's as numbers."""
    passes, banner = measure_all(setting, DRAWS)
    numbers = []
    for letters, (words, share, zs) in passes.items():
        tag = "letters" if letters else "pieces"
        said = "s písmeny" if letters else "jen kusy"
        numbers += [
            result.Number(f"words {tag}", words, "", f"slov připouští krok ({said})"),
            result.Number(f"best share {tag}", share, "", f"nejlepší podíl stránky ({said})"),
            result.Number(f"z A {tag}", zs["A"][0], "", f"z proti nule A ({said})"),
            result.Number(f"z B {tag}", zs["B"][0], "", f"z proti nule B ({said})"),
            result.Number(f"plant z A {tag}", zs["A"][1], "", f"z plantu proti A ({said})"),
            result.Number(f"plant z B {tag}", zs["B"][1], "", f"z plantu proti B ({said})"),
        ]
    sharp = passes[False][2]
    passed = all(z[1] > 3 for words, share, zs in passes.values() for z in zs.values())
    above = all(z[0] > 3 for z in sharp.values())
    return result.Result(
        name="wheel_atlas_page_turn",
        title="Jedno otočení kola na stránku",
        question="Skládají se slova jedné stránky z kusů kola, které leží o stejný počet míst řady od sebe, víc než slova rozdaná stránkám náhodně?",
        sentence=f"Bez samotných písmen sdílí stránka jeden krok řady s nejlepším podílem {result.czech(passes[False][1])}, proti tokenům rozdaným v ruce z {result.czech(sharp['A'][0])} a proti krokům permutovaným mezi slovy z {result.czech(sharp['B'][0])}; verdikt chce obě nad 3, jeden krok na stránku se tedy {'potvrdil' if above else 'nepotvrdil'}.",
        numbers=tuple(numbers),
        null=f"A tokeny rozdané stránkám znovu v ruce, B množiny kroků permutované mezi slovy ({DRAWS} losů)",
        check=result.Check(passed, "plant (polovina tokenů stránky přelosovaná na slova jednoho kroku) má být nad oběma nulami se z > 3 v obou průchodech" + (", prošla." if passed else ", neprošla."), bounds=tuple(result.bound(f"plant z {null} {'letters' if letters else 'pieces'}", z[1], "> 3", label=f"z plantu proti nule {null} ({'s písmeny' if letters else 'jen kusy'})", z=True) for letters, (words, share, zs) in passes.items() for null, z in zs.items())),
        verdict=(result.HOLDS if above else result.NO) if passed else result.CHECK_FAILED,
        facts=("I198",),
        reads="200 nejčastějších zapsaných slov knihy, jejich čtení skládá box.wheel.atlas (`sh` v devíti čteních, profil abecedy se neuplatní); tokeny v textu odstavců",
        banner=banner,
    )


def measure_all(setting: sources.Sources, draws: int) -> tuple[dict[bool, tuple[int, float, dict]], str]:
    wheel = atlas.load_wheel()
    index = atlas.PieceIndex(wheel)
    relations = rules.Relations(wheel)
    book = wa.book_text(setting)
    words = wa.top_words(book)
    pages, banner = page_tokens({word.eva for word in words}, setting)
    print(banner)
    print(f"text: {setting.describe()}")
    print("wheel_atlas_page_turn: one row delta per page over the 200 commonest words; real pages against tokens dealt to pages anew")
    print("prediction (written before the run): nothing above the null in either pass; with letters the best share is near 1 for real and null alike")
    print(f"tokens of the 200 words in the paragraph text: {sum(len(t) for t in pages.values())} on {len(pages)} pages; pages with >= {MIN_TOKENS} tokens admitting a delta are measured")
    passes = {}
    for letters in (True, False):
        admits = {}
        for word in words:
            run = wa.decompose(atlas.word_readings(word.variants, rs_hook=False), index, backward=False, letters=letters)
            if run.best is None or run.best[0] > 0 or run.best[1] < 2:
                continue
            deltas = rules.delta_mask(run.kept, index, relations)
            if deltas:
                admits[word.eva] = deltas
        sizes = [len(d) for d in admits.values()]
        print(f"\n-- {'single letters allowed' if letters else 'pieces of two units and more only (no single letters)'}: {len(admits)} words of 200 admit a delta; deltas per word mean {sum(sizes) / len(sizes):.1f} of {len(rules.ROW_DELTAS)}, all {len(rules.ROW_DELTAS)} for {sum(1 for n in sizes if n == len(rules.ROW_DELTAS))} words")
        real = score_pages(pages, admits)
        dealt_rng, permuted_rng, plant_rng = (streams.rng(SEED, letters, purpose) for purpose in ("dealt", "permuted", "plant"))
        draws_of = {"A tokens dealt within the hand": [score_pages(dealt(pages, dealt_rng), admits) for _ in range(draws)], "B deltas permuted among the words": [score_pages(pages, permuted(admits, permuted_rng)) for _ in range(draws)]}
        plant = score_pages(planted(pages, admits, plant_rng, PLANT_SHARE), admits)
        zs = report(real, draws_of, plant)
        passes[letters] = (len(admits), weighted_share(real), zs)
    return passes, banner


def page_tokens(kept: set[str], setting: sources.Sources) -> tuple[dict[tuple[str, str], list[str]], str]:
    """The tokens of the kept words in the paragraph text, by (hand, page), and the banner of the text."""
    text = setting.pages(layers=("unreadable",))
    out: dict[tuple[str, str], list[str]] = defaultdict(list)
    for word in text.words():
        if word.written in kept:
            out[(word.hand, word.page)].append(word.written)
    return dict(out), sources.banner(text)


def weighted_share(scores: dict) -> float:
    """The best share of the pages weighted by their tokens."""
    total = sum(n for n, _, _ in scores.values())
    return sum(n * share for n, share, _ in scores.values()) / total if total else float("nan")


def score_pages(pages: dict[tuple[str, str], list[str]], admits: dict[str, frozenset[int]]) -> dict[tuple[str, str], tuple[int, float, int]]:
    """Per page: tokens admitting a delta, the best share and the best k; pages under MIN_TOKENS left out."""
    out = {}
    for key, tokens in pages.items():
        counted = [admits[t] for t in tokens if t in admits]
        if len(counted) < MIN_TOKENS:
            continue
        by_k = Counter(k for deltas in counted for k in deltas)
        best_k, best = max(by_k.items(), key=lambda kv: (kv[1], -abs(kv[0])))
        out[key] = (len(counted), best / len(counted), best_k)
    return out


def dealt(pages: dict[tuple[str, str], list[str]], rng: random.Random) -> dict[tuple[str, str], list[str]]:
    """The same tokens dealt to the same pages anew within each hand (page sizes kept)."""
    out = {}
    for hand in sorted({h for h, _ in pages}):
        keys = [key for key in pages if key[0] == hand]
        pool = [t for key in keys for t in pages[key]]
        rng.shuffle(pool)
        start = 0
        for key in keys:
            out[key] = pool[start:start + len(pages[key])]
            start += len(pages[key])
    return out


def permuted(admits: dict[str, frozenset[int]], rng: random.Random) -> dict[str, frozenset[int]]:
    """The sets of deltas dealt anew among the words."""
    sets = list(admits.values())
    rng.shuffle(sets)
    return dict(zip(admits, sets))


def planted(pages: dict[tuple[str, str], list[str]], admits: dict[str, frozenset[int]], rng: random.Random, share: float) -> dict[tuple[str, str], list[str]]:
    """Every page gets its own k; a share of its tokens is redrawn among the words that admit that k."""
    by_k = defaultdict(list)
    for word, deltas in admits.items():
        for k in deltas:
            by_k[k].append(word)
    out = {}
    for key, tokens in pages.items():
        k = rng.choice(rules.ROW_DELTAS)
        out[key] = [rng.choice(by_k[k]) if by_k[k] and rng.random() < share else t for t in tokens]
    return out


def report(real: dict, nulls: dict[str, list[dict]], plant: dict) -> dict[str, tuple[float, float]]:
    def weighted(scores: dict, hand: str | None) -> float:
        rows = [(n, share) for (h, _), (n, share, _) in scores.items() if hand is None or h == hand]
        total = sum(n for n, _ in rows)
        return sum(n * share for n, share in rows) / total if total else float("nan")

    for name, draws in nulls.items():
        print(f"   null {name}")
        print(f"   {'hand':6} {'pages':>5} {'tokens':>6} {'real':>6} | {'null mean':>9} {'sd':>6} {'z':>6} {'best':>6} | {'plant':>6} {'z':>6}")
        for hand in (*HANDS, None):
            label = hand or "all"
            n_pages = sum(1 for (h, _) in real if hand is None or h == hand)
            n_tokens = sum(n for (h, _), (n, _, _) in real.items() if hand is None or h == hand)
            value = weighted(real, hand)
            values = [weighted(d, hand) for d in draws]
            mean = sum(values) / len(values)
            sd = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5
            z = (value - mean) / sd if sd else float("nan")
            planted_value = weighted(plant, hand)
            zp = (planted_value - mean) / sd if sd else float("nan")
            print(f"   {label:6} {n_pages:5d} {n_tokens:6d} {value:6.3f} | {mean:9.3f} {sd:6.3f} {z:6.1f} {max(values):6.3f} | {planted_value:6.3f} {zp:6.1f}")
    ks = Counter(k for (_, _, k) in real.values())
    print("   best k of the pages, real: " + ", ".join(f"{k:+d}:{n}" for k, n in sorted(ks.items())))
    for name, draws in nulls.items():
        null_ks = Counter(k for d in draws for (_, _, k) in d.values())
        print(f"   best k of the pages, null {name[0]} (per draw): " + ", ".join(f"{k:+d}:{n / len(draws):.1f}" for k, n in sorted(null_ks.items())))
    zs = {}
    for name, draws in nulls.items():
        values = [weighted(d, None) for d in draws]
        mean = sum(values) / len(values)
        sd = max(1e-9, (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5)
        zs[name[0]] = ((weighted(real, None) - mean) / sd, (weighted(plant, None) - mean) / sd)
    verdict = "above both nulls" if all(z[0] > 3 for z in zs.values()) else "within a null"
    plant_ok = "passes" if all(z[1] > 3 for z in zs.values()) else "FAILS"
    print(f"   verdict: real pages {verdict} (z A {zs['A'][0]:+.1f}, B {zs['B'][0]:+.1f}); plant {plant_ok} (z A {zs['A'][1]:+.1f}, B {zs['B'][1]:+.1f})")
    return zs


if __name__ == "__main__":
    main()
