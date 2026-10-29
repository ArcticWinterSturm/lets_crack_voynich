"""
Parallel passages after the cut: do more of them line up, and is a glued word here two words there? (RemoteFox, 5 Oct 2026)

Questions:
1. docs/gramatika/PARALELY.md (scripts/parallels.py) found few places where a run of words comes back, and
   only half of the matched words the same to the letter. If a fifth of the written words is two words glued,
   a passage may have a glued word at one place and the same two words apart at the other; cutting the glued
   words should then make more passages line up and more of their words the same. Does it?
2. Direct evidence for "glued, not long": in pairs of passages found on the text as written, how often has one
   member XY where the other has X Y, against the count expected when the passages are paired at random?

Method:
search   parallels.search as it is (seeds: words written 2 to 12 times; windows of 7 words each side aligned
         word by word; weight = rarity of the matched words) on the text of paragraphs in the forms of
         cut_texts.FORMS, raw EVA as the original read it. Counted: passages at or above a weight; of the
         matched pairs of words of the passages at or above LITERAL, how many are the same to the letter; the
         longest run of the same words.
         Null: the same search on the text with the words shuffled inside every page (the original's control,
         same seed), in the same form (so the null is cut too).
glued    The passages found on the text as written. A case is a written word XY in one member and the two
         written neighbours X Y in the other. "anywhere": X Y stands anywhere in the other member. "in
         place": XY is aligned with X or with Y, or stands in a gap next to the words aligned with their
         neighbours. Nulls: (a) the first members paired with the second members of other passages at random
         (PAIRINGS times; only "anywhere" can be counted, a random pair has no alignment); (b) the passages
         that the search finds in the shuffled pages (parallels made of nothing, with their alignment).
         The cases in place are listed with their loci.
power    How many cases could there be? A pair is a piece and a word that the careful cut holds for two
         words (unglued.manuscript_cutter). Counted in the aligned words of the passages: pairs that come
         back glued at both places (the same written word XY aligned with itself), apart at both places
         (X Y aligned with X Y, where XY would be cut into X and Y), and mixed (the cases in place). If
         every place were glued or not by a toss of a coin with one share for all, the mixed cases would
         be 2g(1-g) of all, with g read off the three counts; that number stands beside the count.

planted  The known answer for "glued": in the text as written, in every passage at or above the lowest
         weight that has a pair glued at both places, the glued word of the second member is cut in two
         (as if the scribe had written it apart there). The search is run again and the cases in place are
         counted. A glued word is rare and is often the very seed that finds the passage; with the seed cut
         the passage may be lost. The share of the planted cases that the count gives back is the power of
         "no mixed cases".

coin     Since the count in the passages turned out blind (see the run), the same question on the whole
         text. A pair type is a piece X and a word Y; it is glued where the cut cuts a written word into X
         and Y, and apart where X and Y stand as two written neighbours. Pair types seen at least LEAST times.
         If gluing is a habit of spacing that does not look at the pair, the glued places of a type are the
         tosses of a coin with the share of its piece. Spread = mean of (glued - n g)^2 / (n g (1 - g)) over
         the pair types (1 for a coin); "one way" = share of the types that are always glued or always apart.
         Beside them the same numbers for coins tossed with those shares (mean ± sd of TOSSES), and the
         spread with the share taken by the piece and the first glyph of Y (a habit that looks at the next
         glyph). Known answers: a language glued by a coin and cut with the errors of the careful cut
         (cut_texts GO), glued by a habit that looks at the first letter of the next word (GH), and not glued
         but cut (WL: there XY is a word of its own, not X and Y written together).

Controls: the form written must give the counts of the table in PARALELY.md (the search and the seed are the
original's). The shuffled pages show what the search and the count of cases give where nothing comes back.
What this cannot see: a passage that comes back with the same gluing at both places.

Results are stored in cut_cache/; a stopped run goes on where it was.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cut_parallels.py > cut_parallels_run.txt
"""

from __future__ import annotations

import corpus
import random
import metrics
import statistics
from unglued import Cutter
from cut_texts import FORMS
from parallels import search
from cut_texts import language
from collections import Counter
from cut_texts import CUT_FORMS
from cut_texts import LANGUAGES
from cut_texts import manuscript
from cut_texts import stored_value
from collections import defaultdict
from unglued import manuscript_cutter

THRESHOLDS = (18, 20, 22, 24, 26, 28, 30)
LITERAL = 24
LEAST = 5
TOSSES = 200
PAIRINGS = 200
SHOWN = 40

Token = tuple


def main() -> None:
    found = {form: stored_value(f"parallels {form}", lambda: searched(form)) for form in FORMS}
    print("passages at or above a weight: text / the same text with the words shuffled inside every page")
    print(f"  {'form':<10}{'words':>7}" + "".join(f"{t:>12}" for t in THRESHOLDS))
    for form, row in found.items():
        print(f"  {form:<10}{row['words']:>7}" + "".join(f"{count(row['text'], t):>6} /{count(row['shuffled'], t):>4}" for t in THRESHOLDS))

    print(f"\nthe matched words of the passages at or above {LITERAL}: pairs, the same to the letter, the longest run of the same words (text; shuffled pages)")
    for form, row in found.items():
        cells = []
        for kind in ("text", "shuffled"):
            pairs = sum(p["matched"] for p in row[kind] if p["score"] >= LITERAL)
            same = sum(p["same"] for p in row[kind] if p["score"] >= LITERAL)
            run = max((p["run"] for p in row[kind] if p["score"] >= LITERAL), default=0)
            cells.append(f"{pairs:>5} pairs, {same / max(pairs, 1):>4.0%} the same, longest run {run}")
        print(f"  {form:<10}{cells[0]};   {cells[1]}")

    glued = stored_value("parallels glued", glued_against_apart)
    print("\nglued here, apart there (text as written): cases where one member has XY and the other X Y")
    print(f"  {'weight at least':<17}{'passages':>9}{'anywhere':>10}{'paired at random':>20}{'in place':>10}{'a passage':>11}   shuffled pages: {'passages':>9}{'anywhere':>10}{'in place':>10}{'a passage':>11}")
    for row in glued["rows"]:
        print(f"  {row['weight']:<17}{row['passages']:>9}{row['anywhere']:>10}{row['random'][0]:>13.1f} ± {row['random'][1]:<4.1f}{row['in place']:>10}{row['in place'] / max(row['passages'], 1):>11.3f}                   {row['shuffled passages']:>9}{row['shuffled anywhere']:>10}{row['shuffled in place']:>10}{row['shuffled in place'] / max(row['shuffled passages'], 1):>11.3f}")
    print("\n  pairs of a piece and a word that come back in the aligned words: glued at both places / apart at both / mixed (expected mixed if every place were glued by the toss of one coin)")
    for row in glued["rows"]:
        both, apart, mixed = row["both glued"], row["both apart"], row["in place"]
        total = both + apart + mixed
        share = (2 * both + mixed) / max(2 * total, 1)
        print(f"  {row['weight']:<17}{both:>6} /{apart:>4} /{mixed:>3}   ({2 * share * (1 - share) * total:.1f}; share glued {share:.0%})      shuffled pages: {row['shuffled both glued']} / {row['shuffled both apart']} / {row['shuffled in place']}")
    planted = stored_value("parallels planted", planted_cases)
    print(f"\n  planted: {planted['planted']} glued words cut in the second member of {planted['passages']} passages; the search on that text finds {planted['found passages']} passages at or above {THRESHOLDS[0]} and the count gives back {planted['in place']} cases in place ({planted['in place'] / max(planted['planted'], 1):.0%} of the planted), {planted['anywhere']} anywhere")
    print(f"\n  the cases in place, heaviest passages first ({len(glued['cases'])} in all; weight, the glued word and its locus, the two words and their locus)")
    for case in glued["cases"][:SHOWN]:
        print(f"    {case['weight']:>5.1f}  {case['glued']:<14}{case['glued locus']:<10} {case['apart']:<16}{case['apart locus']:<10}   {case['first']}  |  {case['second']}")

    print(f"\nis gluing the toss of a coin? pair types (piece, word) seen {LEAST} times and more, glued or apart")
    print(f"  {'text':<34}{'types':>6}{'places':>8}{'glued':>7}{'spread':>8}{'coin':>14}{'one way':>9}{'coin':>14}{'spread by the next glyph':>26}{'coin':>14}")
    texts = {f"manuscript {name} {form}": (lambda name=name, form=form: manuscript(form, language=name, merged=False)) for name in "BA" for form in CUT_FORMS}
    texts |= {f"{name.split('_')[0]} {name.split('_')[1][:14]} {condition}": (lambda name=name, condition=condition: language(name, condition)) for name in LANGUAGES for condition in ("GO", "GH", "WL")}
    for label, read in texts.items():
        row = stored_value(f"parallels coin {label}", lambda: coin(read(), label))
        cell = lambda name: f"{row[name][0]:.2f} ± {row[name][1]:.2f}"
        print(f"  {label:<34}{row['types']:>6}{row['places']:>8}{row['glued']:>7.0%}{row['spread']:>8.2f}{cell('spread coin'):>14}{row['one way']:>9.0%}{cell('one way coin'):>14}{row['spread by glyph']:>26.2f}{cell('spread by glyph coin'):>14}")
    for label in ("manuscript B careful",):
        row = stored_value(f"parallels coin {label}", lambda: {})
        print(f"\n  {label}: the commonest pair types, glued / apart: " + ", ".join(f"{x}+{y} {k}/{n - k}" for x, y, k, n in row["shown"]))


def searched(form: str) -> dict:
    tokens = tokens_in(form)
    return {"words": len(tokens), "text": described(tokens, search(tokens)), "shuffled": described(shuffled_pages(tokens), None)}


def tokens_in(form: str) -> list[Token]:
    """
    The words of the text of paragraphs in the shape parallels.read gives them: glyphs, page, locus, section, hand.
    """
    return [(word, token.page, f"{token.page}.{token.locus}", token.picture, token.hand) for token in corpus.tokens() if token.kind == "P" for word in corpus.words_of(token, metrics.STACKS[form])]


def shuffled_pages(tokens: list[Token]) -> list[Token]:
    """
    The control of parallels.main, with its seed: the words shuffled inside every page.
    """
    rng = random.Random(71)
    by_page = defaultdict(list)
    for token in tokens:
        by_page[token[1]].append(token)

    mixed = []
    for page_tokens in by_page.values():
        words = [token[0] for token in page_tokens]
        rng.shuffle(words)
        mixed += [(word,) + token[1:] for word, token in zip(words, page_tokens)]
    return mixed


def described(tokens: list[Token], found: list | None) -> list[dict]:
    found = search(tokens) if found is None else found
    out = []
    for score, _, _, pairs in found:
        both = [(tokens[i][0], tokens[j][0]) for i, j in pairs if i is not None and j is not None]
        run = longest = 0
        for i, j in pairs:
            run = run + 1 if i is not None and j is not None and tokens[i][0] == tokens[j][0] else 0
            longest = max(longest, run)
        out.append({"score": score, "matched": len(both), "same": sum(a == b for a, b in both), "run": longest, "pairs": pairs})
    return out


def count(passages: list[dict], weight: float) -> int:
    return sum(p["score"] >= weight for p in passages)


def glued_against_apart() -> dict:
    tokens = tokens_in("written")
    mixed = shuffled_pages(tokens)
    real = stored_value("parallels written", lambda: searched("written"))
    rng = random.Random(5)
    cutter = manuscript_cutter()
    rows, cases = [], []
    for weight in THRESHOLDS[::2]:
        passages = [p for p in real["text"] if p["score"] >= weight]
        nothing = [p for p in real["shuffled"] if p["score"] >= weight]
        spans = [members(p["pairs"]) for p in passages]
        random_counts = []
        for _ in range(PAIRINGS):
            order = rng.sample(range(len(spans)), len(spans))
            random_counts.append(sum(len(anywhere(tokens, spans[k][0], spans[other][1])) for k, other in enumerate(order) if k != other))
        rows.append({
            "weight": weight,
            "passages": len(passages),
            "anywhere": sum(len(anywhere(tokens, *span)) for span in spans),
            "random": [statistics.fmean(random_counts), statistics.pstdev(random_counts)],
            "in place": sum(len(in_place(tokens, p["pairs"])) for p in passages),
            "both glued": sum(returning(tokens, p["pairs"], cutter)[0] for p in passages),
            "both apart": sum(returning(tokens, p["pairs"], cutter)[1] for p in passages),
            "shuffled both glued": sum(returning(mixed, p["pairs"], cutter)[0] for p in nothing),
            "shuffled both apart": sum(returning(mixed, p["pairs"], cutter)[1] for p in nothing),
            "shuffled passages": len(nothing),
            "shuffled anywhere": sum(len(anywhere(mixed, *members(p["pairs"]))) for p in nothing),
            "shuffled in place": sum(len(in_place(mixed, p["pairs"])) for p in nothing),
        })

    for passage in sorted(real["text"], key=lambda p: -p["score"]):
        first, second = members(passage["pairs"])
        for glued, apart in in_place(tokens, passage["pairs"]):
            cases.append({
                "weight": passage["score"],
                "glued": "".join(tokens[glued][0]),
                "glued locus": tokens[glued][2],
                "apart": " ".join("".join(tokens[k][0]) for k in (apart, apart + 1)),
                "apart locus": tokens[apart][2],
                "first": " ".join("".join(tokens[k][0]) for k in first),
                "second": " ".join("".join(tokens[k][0]) for k in second),
            })
    return {"rows": rows, "cases": cases}


def coin(pages: list, label: str) -> dict:
    glued, apart = Counter(), Counter()
    for page in pages:
        for line in page:
            for unit in line:
                if len(unit) == 2 and len(unit[0]) <= len(unit[1]):
                    glued[unit] += 1
            for first, second in zip(line, line[1:]):
                if len(first) == 1 and len(second) == 1:
                    apart[first[0], second[0]] += 1

    types = {pair: (glued[pair], glued[pair] + apart[pair]) for pair in glued | apart if glued[pair] + apart[pair] >= LEAST and any(x == pair[0] for x, _ in glued)}
    rng = random.Random(label)
    out = {"types": len(types), "places": sum(n for _, n in types.values()), "glued": sum(k for k, _ in types.values()) / max(sum(n for _, n in types.values()), 1)}
    for name, group in (("spread", lambda pair: pair[0]), ("spread by glyph", lambda pair: (pair[0], pair[1][0]))):
        seen = defaultdict(lambda: [0, 0])
        for pair, (k, n) in types.items():
            seen[group(pair)][0] += k
            seen[group(pair)][1] += n
        share = {key: k / n for key, (k, n) in seen.items()}
        kept = {pair: (k, n, share[group(pair)]) for pair, (k, n) in types.items() if 0 < share[group(pair)] < 1}
        tossed = [{pair: (sum(rng.random() < g for _ in range(n)), n, g) for pair, (_, n, g) in kept.items()} for _ in range(TOSSES)]
        out[name] = spread(kept)
        out[f"{name} coin"] = [statistics.fmean(spread(run) for run in tossed), statistics.pstdev(spread(run) for run in tossed)]
        if name == "spread":
            out["one way"] = one_way(kept)
            out["one way coin"] = [statistics.fmean(one_way(run) for run in tossed), statistics.pstdev(one_way(run) for run in tossed)]
    out["shown"] = [("".join(x), "".join(y), k, n) for (x, y), (k, n) in sorted(types.items(), key=lambda item: -item[1][1])[:30]]
    return out


def spread(types: dict) -> float:
    return statistics.fmean((k - n * g) ** 2 / (n * g * (1 - g)) for k, n, g in types.values())


def one_way(types: dict) -> float:
    return sum(k in (0, n) for k, n, _ in types.values()) / len(types)


def planted_cases() -> dict:
    tokens = tokens_in("written")
    cutter = manuscript_cutter()
    real = stored_value("parallels written", lambda: searched("written"))
    cut_at = set()
    passages = 0
    for passage in real["text"]:
        if passage["score"] < THRESHOLDS[0]:
            continue

        mine = {j for i, j in passage["pairs"] if i is not None and j is not None and tokens[i][0] == tokens[j][0] and len(cutter.careful(tokens[i][0])) == 2}
        passages += bool(mine)
        cut_at |= mine

    changed = []
    for k, token in enumerate(tokens):
        parts = cutter.careful(token[0]) if k in cut_at else [token[0]]
        changed += [(part,) + token[1:] for part in parts]
    found = [p for p in described(changed, None) if p["score"] >= THRESHOLDS[0]]
    return {
        "planted": len(cut_at),
        "passages": passages,
        "found passages": len(found),
        "in place": sum(len(in_place(changed, p["pairs"])) for p in found),
        "anywhere": sum(len(anywhere(changed, *members(p["pairs"]))) for p in found),
    }


def returning(tokens: list[Token], pairs: list, cutter: Cutter) -> tuple[int, int]:
    """
    Pairs of a piece and a word that stand at both places of a passage: as one written word aligned with
    itself, and as two written words aligned with the same two.
    """
    partner = {i: j for i, j in pairs if i is not None and j is not None}
    glued = sum(tokens[i][0] == tokens[j][0] and len(cutter.careful(tokens[i][0])) == 2 for i, j in partner.items())
    apart = 0
    for i, j in partner.items():
        if partner.get(i + 1) != j + 1 or tokens[i][0] != tokens[j][0] or tokens[i + 1][0] != tokens[j + 1][0]:
            continue

        apart += cutter.careful(tokens[i][0] + tokens[i + 1][0]) == [tokens[i][0], tokens[i + 1][0]]
    return glued, apart


def members(pairs: list) -> tuple[list[int], list[int]]:
    """
    The two members of a passage as runs of places in the text, from the first to the last aligned word.
    """
    first = [i for i, _ in pairs if i is not None]
    second = [j for _, j in pairs if j is not None]
    return list(range(min(first), max(first) + 1)), list(range(min(second), max(second) + 1))


def anywhere(tokens: list[Token], first: list[int], second: list[int]) -> list[tuple[int, int]]:
    """
    Every (place of XY, place of X) with XY in one member and X Y as neighbours in the other.
    """
    out = []
    for glued_side, apart_side in ((first, second), (second, first)):
        halves = {tokens[k][0] + tokens[k + 1][0]: k for k in apart_side[:-1]}
        out += [(k, halves[tokens[k][0]]) for k in glued_side if tokens[k][0] in halves]
    return out


def in_place(tokens: list[Token], pairs: list) -> list[tuple[int, int]]:
    """
    The cases of anywhere() where the alignment puts XY at the place of X Y: XY is aligned with X or Y, or it
    stands unaligned and a word next to it is aligned with the word next to X Y.
    """
    first, second = members(pairs)
    partner = {i: j for i, j in pairs if i is not None and j is not None}
    partner |= {j: i for i, j in pairs if i is not None and j is not None}
    out = []
    for glued, apart in anywhere(tokens, first, second):
        beside = partner.get(glued - 1) == apart - 1 or partner.get(glued + 1) == apart + 2
        if partner.get(glued) in (apart, apart + 1) or (glued not in partner and beside):
            out.append((glued, apart))
    return out


if __name__ == "__main__":
    main()
