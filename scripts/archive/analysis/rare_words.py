"""
Are the words written once slips of the pen, glued words, exceptions, or words of their own? (RemoteFox, 4 Oct 2026)

No machine writes as many words once as the manuscript does (63 % of the different words after the glued words
are cut apart, FAKTA A19). A scribe with a quill leaves slips, and the text has almost no corrections, so the
slips would stand as words of their own. On the transliteration as written and on the unglued forms
(data/unglued/, scripts/unglued.py):

classes   What the words written once are: a rare glyph, a word of the pattern front piece + count of e + back
          piece (and whether its pieces are usual ones), two or three words of the pattern, other.
near      How many of them stand one glyph from a word written COMMON times and more, and which glyph differs.
place     Where they stand: place in the line, line of the paragraph, hand, kind of page, kind of text, next
          to an uncertain space, next to a break by a drawing.
company   Whether they come in runs, whether pages differ in them more than chance, and whether a word one
          glyph away stands in the same line or in the lines next to it.
examples  A sample with the words around it and the nearest common word.

The measures of near and company are taken on four kinds of text: the manuscript; the manuscript with its words
of the pattern redrawn from independent pieces (rare words as rare settings of the same wheels); the manuscript
without its words written once and with slips planted at the same rate (a text where every rare word is a
slip); and TEXTS texts in languages. The slips are one glyph changed, left out or added, with no model of the
hand behind them.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/rare_words.py > rare_words_run.txt
"""

from __future__ import annotations

import re
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from slot_rings import cut
from q_marker import LOCUS
from slot_rings import three
from q_marker import PAGE_VAR
from lm_gain import read_text
from collections import Counter
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from multiprocessing import Pool
from collections import defaultdict

FORMS = {"written": Path("ZL3b-n.txt"), "careful": Path("unglued/careful.txt"), "loose": Path("unglued/loose.txt")}
MAIN = "careful"
COMMON = 5
USUAL = 0.005
RARE = set("gxvbjzuch?'")
SHUFFLES = 5
SHOWN = 16
TOP = 10
SAMPLE = 40
TEXTS = 30
SIZE = 36000
TEXT_BYTES = 260_000
PAGE = 300
LINE = 10
FULL_PAGE = 50
LONG_LINE = 5
WORKERS = 3

Word = tuple[str, ...]
Book = list[list[list[Word]]]


def main() -> None:
    forms = {name: read(path) for name, path in FORMS.items()}
    for name, tokens in forms.items():
        classes(name, tokens)

    tokens = forms[MAIN]
    book = book_of(tokens)
    rng = random.Random(4)
    print(f"\nnear and company, on the {MAIN} form and on what could have written it")
    print(HEAD)
    rows = {
        "manuscript": measured(book, rng),
        "independent pieces": measured(independent(book, rng), rng),
        "planted slips": measured(slips(book, rng), rng),
    }
    for label, row in rows.items():
        print(told(label, row))

    with Pool(WORKERS) as pool:
        texts = [row for row in pool.map(text_row, chosen_texts()) if row]
    for row in sorted(texts, key=lambda r: r["near"]):
        print(told(row["name"][:34], row))
    print(told(f"median of {len(texts)} texts", {key: statistics.median(row[key] for row in texts) for key in KEYS}))

    kinds(book)
    for name in ("written", MAIN):
        place(name, forms[name])
    examples(tokens, rng)


def read(path: Path) -> list[Token]:
    out, page, name = [], {}, ""
    for raw in path.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            name, page = header.group(1), dict(PAGE_VAR.findall(header.group(2)))
            continue

        locus = LOCUS.match(raw)
        if locus:
            out += line_tokens(locus, name, page)
    return out


def line_tokens(locus: re.Match, name: str, page: dict[str, str]) -> list[Token]:
    body = locus.group(6)
    opens, closes = "<%>" in body, "<$>" in body
    body = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", body.replace("<->", "~"))
    body = re.sub(r"<[^>]*>|\{[^}]*\}|[!%@*=-]", "", body)
    parts = re.split(r"([.,~])", body)
    words = [tuple(GLYPHS.findall(w)) for w in parts[0::2]]
    spaces = ["|"] + parts[1::2] + ["|"]
    kept = [(word, spaces[k], spaces[k + 1]) for k, word in enumerate(words) if word]
    return [
        Token(word, name, locus.group(2), page.get("H", "?"), page.get("I", "?"), locus.group(4), k, len(kept), opens, closes, before, after)
        for k, (word, before, after) in enumerate(kept)
    ]


def classes(name: str, tokens: list[Token]) -> None:
    counts = Counter(t.word for t in tokens)
    once = [w for w, n in counts.items() if n == 1]
    common = [w for w, n in counts.items() if n >= COMMON]
    print(f"\nclasses, {name}: {len(tokens)} words, {len(counts)} different, {len(once)} once ({len(once) / len(counts):.0%} of the different words, {len(once) / len(tokens):.1%} of the words)")
    usual = usual_pieces(counts)
    for label, group in (("written once", once), (f"written {COMMON} times and more", common)):
        seen = Counter(kind_of(w, usual) for w in group)
        print(f"    {label:<28} " + ", ".join(f"{kind} {seen[kind] / len(group):.0%}" for kind in KINDS))


def usual_pieces(counts: Counter) -> tuple[set[str], set[str], set[str]]:
    seen = (Counter(), Counter(), Counter())
    for word, n in counts.items():
        parts = cut(word)
        if parts:
            for k, piece in enumerate(three(parts)):
                seen[k][piece] += n
    whole = sum(seen[0].values())
    return tuple({piece for piece, n in pieces.items() if n >= USUAL * whole} for pieces in seen)


def kind_of(word: Word, usual: tuple[set[str], set[str], set[str]]) -> str:
    if RARE & set(word):
        return KINDS[4]

    parts = cut(word)
    if parts:
        return KINDS[0] if all(piece in pieces for piece, pieces in zip(three(parts), usual)) else KINDS[1]

    if any(cut(word[:k]) and cut(word[k:]) for k in range(1, len(word))):
        return KINDS[2]

    if any(cut(word[:j]) and cut(word[j:k]) and cut(word[k:]) for j in range(1, len(word)) for k in range(j + 1, len(word))):
        return KINDS[3]
    return KINDS[5]


def book_of(tokens: list[Token]) -> Book:
    pages: dict[str, dict[str, list[Word]]] = defaultdict(lambda: defaultdict(list))
    for token in tokens:
        pages[token.page][token.line].append(token.word)
    return [list(lines.values()) for lines in pages.values()]


def measured(book: Book, rng: random.Random) -> dict[str, float]:
    words = [w for page in book for line in page for w in line]
    counts = Counter(words)
    once = {w for w, n in counts.items() if n == 1}
    few = [w for w, n in counts.items() if 1 < n < COMMON]
    index = Index({w for w, n in counts.items() if n >= COMMON}, counts)
    found = [index.nearest(w) for w in once]
    seen = Counter(kind for _, kind in filter(None, found))
    return {
        "different": len(counts),
        "once": len(once) / len(counts),
        "near": sum(1 for hit in found if hit) / len(once),
        "near few": sum(1 for w in few if index.nearest(w)) / max(len(few), 1),
        "top": sum(n for _, n in seen.most_common(TOP)) / max(sum(seen.values()), 1),
        "runs": runs(book, once) / statistics.fmean(runs(shuffled(book, rng), once) for _ in range(SHUFFLES)),
        "pages": spread(book, once, len(once) / len(words)),
        "beside": beside(book, once),
        "beside shuffled": statistics.fmean(beside(shuffled(book, rng), once) for _ in range(SHUFFLES)),
    }


def runs(book: Book, once: set[Word]) -> float:
    pairs = both = first = 0
    for page in book:
        for line in page:
            for a, b in zip(line, line[1:]):
                pairs += 1
                first += a in once
                both += a in once and b in once
    return (both / max(first, 1)) / (first / pairs)


def shuffled(book: Book, rng: random.Random) -> Book:
    out = []
    for page in book:
        words = [w for line in page for w in line]
        rng.shuffle(words)
        taken = iter(words)
        out.append([[next(taken) for _ in line] for line in page])
    return out


def spread(book: Book, once: set[Word], rate: float) -> float:
    terms = []
    for page in book:
        words = [w for line in page for w in line]
        if len(words) >= FULL_PAGE:
            expected = len(words) * rate
            terms.append((sum(w in once for w in words) - expected) ** 2 / (expected * (1 - rate)))
    return statistics.fmean(terms)


def beside(book: Book, once: set[Word]) -> float:
    hits = whole = 0
    for page in book:
        for k, line in enumerate(page):
            around = [w for other in page[max(k - 1, 0) : k + 2] for w in other]
            for word in line:
                if word in once:
                    whole += 1
                    hits += any(one_apart(word, other) for other in around)
    return hits / max(whole, 1)


def one_apart(a: Word, b: Word) -> bool:
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1

    if abs(len(a) - len(b)) != 1:
        return False

    longer, shorter = (a, b) if len(a) > len(b) else (b, a)
    return any(longer[:k] + longer[k + 1 :] == shorter for k in range(len(longer)))


def independent(book: Book, rng: random.Random) -> Book:
    parts = [three(cut(w)) for page in book for line in page for w in line if cut(w)]
    pieces = [Counter(p[k] for p in parts) for k in range(3)]
    drawn = zip(*(rng.choices(list(seen), list(seen.values()), k=len(parts)) for seen in pieces))
    return [[[tuple(GLYPHS.findall("".join(next(drawn)))) if cut(w) else w for w in line] for line in page] for page in book]


def slips(book: Book, rng: random.Random) -> Book:
    words = [w for page in book for line in page for w in line]
    counts = Counter(words)
    kept = {w: n for w, n in counts.items() if n > 1}
    rate = sum(1 for w in words if counts[w] == 1) / len(words)
    glyphs = Counter(g for w in words for g in w)
    pool, weights = list(glyphs), list(glyphs.values())
    names, shares = list(kept), list(kept.values())

    def written(word: Word) -> Word:
        if word not in kept:
            word = rng.choices(names, shares)[0]
        return slip(word, rng.choices(pool, weights)[0], rng) if rng.random() < rate else word

    return [[[written(w) for w in line] for line in page] for page in book]


def slip(word: Word, glyph: str, rng: random.Random) -> Word:
    k = rng.randrange(len(word))
    way = rng.choice(("changed", "added") if len(word) == 1 else ("changed", "added", "left out"))
    if way == "changed":
        return word[:k] + (glyph,) + word[k + 1 :]

    if way == "added":
        return word[:k] + (glyph,) + word[k:]
    return word[:k] + word[k + 1 :]


def told(label: str, row: dict[str, float]) -> str:
    return (
        f"  {label:<34} {row['different']:>6.0f} {row['once']:>5.0%} {row['near']:>6.0%} {row['near few']:>6.0%} {row['top']:>5.0%}"
        f" {row['runs']:>6.2f} {row['pages']:>6.2f} {row['beside']:>6.0%} {row['beside shuffled']:>6.0%}"
    )


def chosen_texts() -> list[str]:
    large = sorted(p.stem for p in Path("period").glob("*.txt") if p.stat().st_size >= TEXT_BYTES)
    return large[:: max(len(large) // TEXTS, 1)][:TEXTS]


def text_row(name: str) -> dict | None:
    words = [tuple(w) for w in read_text(name)[:SIZE]]
    if len(words) < SIZE:
        return None

    lines = [words[k : k + LINE] for k in range(0, len(words), LINE)]
    book = [lines[k : k + PAGE // LINE] for k in range(0, len(lines), PAGE // LINE)]
    return {"name": name, **measured(book, random.Random(4))}


def kinds(book: Book) -> None:
    counts = Counter(w for page in book for line in page for w in line)
    index = Index({w for w, n in counts.items() if n >= COMMON}, counts)
    found = [(w, index.nearest(w)) for w, n in counts.items() if n == 1]
    seen = Counter(hit[1] for _, hit in found if hit)
    whole = sum(seen.values())
    print(f"\nkinds: what differs between a word written once and the commonest word one glyph away ({whole} words; x>y the common word has x, +x the rare word has x more, -x it has x less)")
    for kind, n in seen.most_common(SHOWN):
        shown = [f"{''.join(w)} ({''.join(hit[0])} {counts[hit[0]]})" for w, hit in found if hit and hit[1] == kind][:4]
        print(f"    {kind:<8} {n:>4} {n / whole:>4.0%}   " + ", ".join(shown))

    partners = Counter(hit[0] for _, hit in found if hit)
    print("  common words with the most words written once around them (rare neighbours / written):")
    print("    " + ", ".join(f"{''.join(w)} {n}/{counts[w]}" for w, n in partners.most_common(SHOWN)))


def place(name: str, tokens: list[Token]) -> None:
    counts = Counter(t.word for t in tokens)
    text = [t for t in tokens if t.kind == "P"]
    long = [t for t in text if t.length >= LONG_LINE]
    print(f"\nplace, {name}: share of the words that are written once (words in the group)")
    groups = {
        "all words": tokens,
        "text of paragraphs": text,
        "labels": [t for t in tokens if t.kind == "L"],
        "circles and rays": [t for t in tokens if t.kind in "CR"],
        "first word of the line": [t for t in long if t.place == 0],
        "second word of the line": [t for t in long if t.place == 1],
        "inside the line": [t for t in long if 1 < t.place < t.length - 2],
        "word before the last": [t for t in long if t.place == t.length - 2],
        "last word of the line": [t for t in long if t.place == t.length - 1],
        "first line of a paragraph": [t for t in text if t.opens],
        "first word of a paragraph": [t for t in text if t.opens and t.place == 0],
        "last line of a paragraph": [t for t in text if t.closes],
        "other lines": [t for t in text if not t.opens and not t.closes],
        "beside an uncertain space": [t for t in text if "," in (t.before, t.after)],
        "beside a break by a drawing": [t for t in text if "~" in (t.before, t.after)],
    }
    groups.update({f"hand {hand}": [t for t in text if t.hand == hand] for hand in sorted({t.hand for t in text})})
    groups.update({f"page kind {kind}": [t for t in text if t.picture == kind] for kind in sorted({t.picture for t in text})})
    for label, group in groups.items():
        if group:
            print(f"    {label:<30} {sum(counts[t.word] == 1 for t in group) / len(group):>5.1%}  ({len(group)})")


def examples(tokens: list[Token], rng: random.Random) -> None:
    counts = Counter(t.word for t in tokens)
    usual = usual_pieces(counts)
    index = Index({w for w, n in counts.items() if n >= COMMON}, counts)
    lines: dict[tuple[str, str], list[Token]] = defaultdict(list)
    for token in tokens:
        lines[token.page, token.line].append(token)

    rare = [t for t in tokens if counts[t.word] == 1 and t.kind == "P"]
    print(f"\nexamples: {SAMPLE} of the {len(rare)} words written once in the text of paragraphs, with the line around them")
    for token in rng.sample(rare, SAMPLE):
        line = lines[token.page, token.line]
        around = " ".join(f"[{''.join(t.word)}]" if t is token else "".join(t.word) for t in line[max(token.place - 3, 0) : token.place + 4])
        hit = index.nearest(token.word)
        nearest = f"{''.join(hit[0])} {counts[hit[0]]}x, {hit[1]}" if hit else "nothing common one glyph away"
        print(f"    {token.page + '.' + token.line:<10} hand {token.hand}  word {token.place + 1}/{token.length}  {around:<58} {kind_of(token.word, usual):<26} {nearest}")


class Index:
    """
    The common words, to be asked for the commonest one a single glyph away from a word.
    """

    def __init__(self, common: set[Word], counts: Counter) -> None:
        self.common = common
        self.counts = counts
        self.changed: dict[Word, list[Word]] = defaultdict(list)
        self.shorter: dict[Word, list[tuple[Word, str]]] = defaultdict(list)
        for word in common:
            for k, glyph in enumerate(word):
                self.changed[word[:k] + ("*",) + word[k + 1 :]].append(word)
                self.shorter[word[:k] + word[k + 1 :]].append((word, glyph))

    def nearest(self, word: Word) -> tuple[Word, str] | None:
        found = []
        for k, glyph in enumerate(word):
            found += [(other, f"{other[k]}>{glyph}") for other in self.changed.get(word[:k] + ("*",) + word[k + 1 :], ()) if other != word]
            if word[:k] + word[k + 1 :] in self.common:
                found.append((word[:k] + word[k + 1 :], f"+{glyph}"))
        found += [(other, f"-{glyph}") for other, glyph in self.shorter.get(word, ())]
        return max(found, key=lambda hit: self.counts[hit[0]]) if found else None


@dataclass(frozen=True)
class Token:
    word: Word
    page: str
    line: str
    hand: str
    picture: str
    kind: str
    place: int
    length: int
    opens: bool
    closes: bool
    before: str
    after: str


KINDS = ("pattern, usual pieces", "pattern, an unusual piece", "two words of the pattern", "three words of the pattern", "rare glyph", "other")
KEYS = ("different", "once", "near", "near few", "top", "runs", "pages", "beside", "beside shuffled")
HEAD = (
    "  different words; written once (share of them); once and one glyph from a common word; the same for words written 2 to 4 times;\n"
    f"  share of the {TOP} commonest kinds of difference; runs (once after once, against the page shuffled); pages (spread of the count over pages, 1 = chance);\n"
    "  a word one glyph away in the same or the next line; the same with the page shuffled\n"
    f"  {'':<34} {'words':>6} {'once':>5} {'near':>6} {'2-4':>6} {'top':>5} {'runs':>6} {'pages':>6} {'beside':>6} {'shuf.':>6}"
)


if __name__ == "__main__":
    main()
