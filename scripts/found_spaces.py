"""
The spaces thrown away and found again from the text alone: are the scribe's spaces word boundaries? (RemoteFox, 5 Oct 2026)

Question. The spaces are the least reliable thing in the transliteration (docs/pozorovani/slova_jednou.md). If
the words of a line are written as one stream of glyphs, does a method that knows nothing about the script put
the boundaries back where the scribe put his spaces? In a real language it mostly does; if the scribe's spaces
were a chopping of the stream into pieces of similar length (RemoteFox), it should not.

Method, one and fixed before the manuscript was looked at. A unigram model of words in the manner of Goldwater,
Griffiths and Johnson (2009): a line is a chain of words drawn independently, the chance of a word is
(times seen + ALPHA * chance of spelling it anew) / (words + ALPHA), and a new word is spelled glyph by glyph
with the shares of the glyphs of the text and stops after each glyph with the chance STOP, which is the prior
on the length. ALPHA 20 and STOP 0.5 are the values of that paper, not fitted here. The cuts of one line at a
time are drawn anew given the words of all other lines (forward sums, backward draw), SWEEPS times over the
text, and then the likeliest cut of every line is taken. The ends of the lines are given, as they are on the
page; a word has at most LONGEST glyphs. The model is known to glue words that go together often (it has no
other way to say that two words belong together), so it finds fewer boundaries than there are and the ones it
finds are mostly right.

What is counted. Only the places inside lines: a boundary found where a space stands is right. Precision is the
share of found boundaries that are spaces, recall the share of spaces that are found; "at random" is the
precision of as many boundaries put anywhere (the share of places that are spaces).

control     Known answer: one text of every group of data/period with SIZE words and more, its first SIZE words in
            lines as long as the lines of the manuscript (in words), spaces thrown away. Next to it the same text
            with its words shuffled (what the order of words does to the method), and for texts in Latin letters
            the same text chopped: a space about every 4.7 letters at an allowed place (words_once.chop), which is
            what the spaces would be if they were a chopping.
manuscript  The same on the manuscript: the text of paragraphs of A and of B, clean, free variants merged, a glyph
            as lines.GLYPHS reads it; B with its words shuffled; and how the found boundaries stand to the cuts
            of the other corpora (loose, cut into standing words, cut to the end). Controls without words
            (review of 6 Oct 2026): B with the glyphs shuffled inside every word, and words drawn glyph by glyph
            from the chain of order 1 and 2 fitted on the words of B (extreme_corpora.Chain), in the lines of
            B; if their "spaces" are found as well as the scribe's, finding them says nothing about words.
            The same shuffling of letters inside words is done on the texts of the control. Where the two disagree: which
            written words the method cuts (by length, by how often they are written, by place in the line), and
            which spaces it does not find (by place in the line, by the words around).
report      Both stores printed.

Whether the found words become a corpus of the measuring system was set before the run: only if on the texts of
languages the median precision and the median recall are both at least THRESHOLD, the level at which the
careful cut was let in (85 to 90 % of boundaries right, docs/system/korpusy.md). Prediction written before the
run: precision 0.8 to 0.95 and recall 0.5 to 0.7 on languages, so it will not be a corpus; the manuscript will
score higher than the languages because its words have a stiff shape; the chopped text far lower.

Nothing is merged in the texts of languages beyond lowering the case and taking off the accents. The rows are
kept in found_spaces/ and a run goes on where it stopped.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/found_spaces.py control manuscript report > found_spaces_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import corpus
import random
import statistics
import unicodedata
import words_once
from pathlib import Path
from unglued import fits
from collections import Counter
from extreme_corpora import Chain

STORE = Path("found_spaces")
ROWS = STORE / "control.jsonl"
BOOK = STORE / "manuscript.json"
PERIOD = Path("period")
ALPHA = 20.0
STOP = 0.5
LONGEST = 12
SWEEPS = 30
SIZE = 10_000
TEXT_BYTES = 600_000
THRESHOLD = 0.85
LATIN = 0.25
FLUSH = 600
LONG = 7
SEED = 5
CLEAN = ("noise", "letters", "merged")
OTHER_CUTS = ("loose", "standing", "pieces")

Line = list[str]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    modes = {"control": control, "manuscript": manuscript, "report": report}
    for mode in sys.argv[1:] or list(modes):
        modes[mode]()


def control() -> None:
    done = {row["name"] for row in stored_rows()}
    sizes = line_sizes()
    waiting, last = [], time.time()
    paths = first_of_groups()
    print(f"{len(paths)} groups, {len(done)} rows kept", file=sys.stderr, flush=True)
    try:
        for path in paths:
            if path.stem in done:
                continue

            words = read_words(path)
            if len(words) < SIZE:
                waiting.append({"name": path.stem, "words": len(words)})
                continue

            started = time.time()
            rng = random.Random(SEED)
            row = {"name": path.stem, "words": SIZE, "latin": share(c in words_once.VOWELS for w in words for c in w) >= LATIN}
            row["natural"] = scored(in_lines(words, sizes))
            row["shuffled"] = scored(in_lines(rng.sample(words, len(words)), sizes))
            row["letters shuffled"] = scored(in_lines(["".join(rng.sample(w, len(w))) for w in words], sizes))
            if row["latin"]:
                row["chopped"] = scored(in_lines(chopped(words, rng), sizes))
            waiting.append(row)
            print(f"  {path.stem[:44]:<46}{told_score(row['natural'])}   {time.time() - started:.0f} s", file=sys.stderr, flush=True)
            if time.time() - last >= FLUSH:
                append_rows(waiting)
                last = time.time()
    finally:
        append_rows(waiting)


def first_of_groups() -> list[Path]:
    """
    The largest text of every group (the name before the first _).
    """
    groups: dict[str, list[Path]] = {}
    for path in sorted(PERIOD.glob("*.txt")):
        groups.setdefault(path.stem.split("_")[0], []).append(path)
    return [max(paths, key=lambda path: path.stat().st_size) for paths in groups.values()]


def read_words(path: Path) -> list[str]:
    with path.open("rb") as file:
        text = file.read(TEXT_BYTES).decode("utf-8", errors="ignore").lower()
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", text)[:SIZE]


def line_sizes() -> list[int]:
    return [len(line) for line in corpus.lines(CLEAN, language="B") if line]


def in_lines(words: list[str], sizes: list[int]) -> list[Line]:
    """
    The words in lines with the numbers of words the lines of language B have, taken in turn.
    """
    lines, at, k = [], 0, 0
    while at < len(words):
        lines.append(words[at : at + sizes[k % len(sizes)]])
        at += sizes[k % len(sizes)]
        k += 1
    return lines


def chopped(words: list[str], rng: random.Random) -> list[str]:
    text, out, at = "".join(words), [], 0
    for length in words_once.chop(words, rng):
        out.append(text[at : at + length])
        at += length
    return out


def scored(lines: list[Line]) -> dict[str, float]:
    found = Unigram(["".join(line) for line in lines], random.Random(SEED)).cuts()
    return score(lines, found)


def score(lines: list[Line], found: list[set[int]]) -> dict[str, float]:
    spaces = [boundaries(line) for line in lines]
    right = sum(len(a & b) for a, b in zip(spaces, found))
    given, cut = sum(map(len, spaces)), sum(map(len, found))
    places = sum(len("".join(line)) - 1 for line in lines if line)
    whole = sum(1 for line, a, b in zip(lines, spaces, found) for start, end in zip([0, *sorted(a)], [*sorted(a), len("".join(line))]) if ({start, end} - {0, len("".join(line))}) <= b and not any(start < k < end for k in b))
    return {
        "precision": right / max(cut, 1),
        "recall": right / max(given, 1),
        "at random": given / places,
        "found per space": cut / max(given, 1),
        "words whole": whole / sum(map(len, lines)),
        "length": statistics.fmean(len(w) for line in lines for w in line),
    }


def boundaries(line: Line) -> set[int]:
    out, at = set(), 0
    for word in line[:-1]:
        at += len(word)
        out.add(at)
    return out


def told_score(row: dict[str, float]) -> str:
    f = 2 * row["precision"] * row["recall"] / max(row["precision"] + row["recall"], 1e-9)
    return f"precision {row['precision']:.3f}  recall {row['recall']:.3f}  F {f:.3f}  at random {row['at random']:.3f}  found per space {row['found per space']:.2f}  words whole {row['words whole']:.3f}  length {row['length']:.2f}"


def append_rows(waiting: list[dict]) -> None:
    if not waiting:
        return

    with ROWS.open("a") as store:
        store.write("".join(json.dumps(row) + "\n" for row in waiting))
    waiting.clear()


def stored_rows() -> list[dict]:
    return [json.loads(line) for line in ROWS.read_text().splitlines()] if ROWS.exists() else []


def manuscript() -> None:
    """
    The glyphs of the manuscript are written as single characters, so that a word is a string as in the texts.
    """
    out = {}
    rng = random.Random(SEED)
    letters: dict[str, str] = {}
    for language in "BA":
        tokens = [token for token in corpus.tokens() if token.kind == "P" and token.language == language and corpus.words_of(token, CLEAN)]
        rows: dict[tuple[str, str], list[corpus.Token]] = {}
        for token in tokens:
            rows.setdefault((token.page, token.locus), []).append(token)
        lines = [[as_text(corpus.words_of(token, CLEAN)[0], letters) for token in row] for row in rows.values()]
        started = time.time()
        found = Unigram(["".join(line) for line in lines], random.Random(SEED)).cuts()
        print(f"  manuscript {language}: {sum(map(len, lines))} words, {time.time() - started:.0f} s", file=sys.stderr, flush=True)
        out[language] = {"whole": score(lines, found)}
        cut_at = lines_holding(lines)
        out[language][f"first {SIZE} words"] = scored(lines[:cut_at])
        for stack in OTHER_CUTS:
            layers = ("noise", "letters", stack, "merged")
            cut = [[as_text(part, letters) for token in row for part in corpus.words_of(token, layers)] for row in rows.values()]
            out[language][f"against {stack}"] = score(cut, found)
            out[language][f"{stack} as the text"] = scored(cut[: lines_holding(cut)])
        if language == "B":
            words = [w for line in lines for w in line]
            mixed = in_lines(rng.sample(words, len(words)), [len(line) for line in lines])
            out[language]["shuffled"] = scored(mixed[: lines_holding(mixed)])
            some = lines[:cut_at]
            out[language]["glyphs shuffled inside words"] = scored([["".join(rng.sample(w, len(w))) for w in line] for line in some])
            for order in (1, 2):
                chain = Chain([tuple(w) for w in words], order)
                out[language][f"chain of order {order}"] = scored([["".join(chain.word(rng)) for _ in line] for line in some])
            out["disagreements"] = disagreements(list(rows.values()), lines, found, letters)
        out[language]["vocabulary"] = vocabulary(lines, found)
    BOOK.write_text(json.dumps(out, indent=1))


def lines_holding(lines: list[Line]) -> int:
    """
    How many lines from the start hold SIZE words.
    """
    total = 0
    for k, line in enumerate(lines):
        total += len(line)
        if total >= SIZE:
            return k + 1
    return len(lines)


def as_text(word: tuple[str, ...], letters: dict[str, str]) -> str:
    return "".join(letters.setdefault(glyph, chr(0x4E00 + len(letters))) for glyph in word)


def vocabulary(lines: list[Line], found: list[set[int]]) -> dict[str, list[float]]:
    """
    Words, different words and the share written once in the first 20 000 words, as spaced and as found.
    """
    spaced = [w for line in lines for w in line]
    cut = [part for line, at in zip(lines, found) for part in parts_of("".join(line), at)]
    return {"as spaced": spectrum(spaced), "as found": spectrum(cut)}


def spectrum(words: list[str]) -> list[float]:
    seen = Counter(words[: words_once.SIZE])
    once = sum(n == 1 for n in seen.values())
    return [len(words), len(seen), once, once / len(seen), statistics.fmean(map(len, words))]


def parts_of(text: str, at: set[int]) -> list[str]:
    ends = [0, *sorted(at), len(text)]
    return [text[a:b] for a, b in zip(ends, ends[1:])]


def disagreements(rows: list[list[corpus.Token]], lines: list[Line], found: list[set[int]], letters: dict[str, str]) -> dict:
    """
    Language B. Which written words the found boundaries cut, and which spaces are not found.
    """
    counts = Counter(w for line in lines for w in line)
    back = {letter: glyph for glyph, letter in letters.items()}
    cut_words, spaces = Counter(), Counter()
    inside_cut, shown = Counter(), {"cut": Counter(), "glued": Counter()}
    for row, line, at in zip(rows, lines, found):
        start = 0
        for k, (token, word) in enumerate(zip(row, line)):
            end = start + len(word)
            inner = sorted(b - start for b in at if start < b < end)
            n = counts[word]
            classes = ["all", f"length {min(len(word), 9)}{'+' if len(word) >= 9 else ''}", "written once" if n == 1 else "written 2 to 9 times" if n < 10 else "written 10 times and more"]
            classes.append("outside the pattern" if not fits(tuple(back[c] for c in word)) else "word of the pattern")
            if n == 1 and len(word) >= LONG:
                classes.append(f"written once, {LONG} glyphs and more")
            classes.append("first of the line" if k == 0 else "last of the line" if k == len(line) - 1 else "inside the line")
            if token.part_place == 1 and k:
                classes.append("first behind a drawing")
            for name in classes:
                cut_words[name, bool(inner)] += 1
            if inner:
                glyphs = tuple(back[c] for c in word)
                pattern = set(spans(corpus.words_of(token, ("noise", "letters", "pieces", "merged"))))
                inside_cut["found boundaries inside written words"] += len(inner)
                inside_cut["of them where the cut to the end cuts"] += len(set(inner) & pattern)
                shown["cut"][" ".join("".join(glyphs[a:b]) for a, b in zip([0, *inner], [*inner, len(glyphs)]))] += 1
            if k < len(line) - 1:
                after = line[k + 1]
                names = ["all", "after the first word" if k == 0 else "before the last word" if k == len(line) - 2 else "inside the line"]
                names.append("drawing" if token.after == corpus.BREAK else "uncertain space" if token.after == "," else "certain space")
                names.append("both words written 10 times and more" if n >= 10 and counts[after] >= 10 else "one of the words written once" if 1 in (n, counts[after]) else "other words")
                names.append("a word of one or two glyphs beside" if min(len(word), len(after)) <= 2 else "both words longer")
                for name in names:
                    spaces[name, end in at] += 1
                if end not in at:
                    shown["glued"]["".join(back[c] for c in word) + "+" + "".join(back[c] for c in after)] += 1
            start = end
    return {
        "written words cut": {name: [cut_words[name, True], cut_words[name, True] + cut_words[name, False]] for name in dict.fromkeys(name for name, _ in cut_words)},
        "spaces found": {name: [spaces[name, True], spaces[name, True] + spaces[name, False]] for name in dict.fromkeys(name for name, _ in spaces)},
        "inside": dict(inside_cut),
        "commonest cuts": shown["cut"].most_common(40),
        "commonest glued": shown["glued"].most_common(40),
    }


def spans(parts: list[tuple[str, ...]]) -> list[int]:
    out, at = [], 0
    for part in parts[:-1]:
        at += len(part)
        out.append(at)
    return out


def report() -> None:
    rows = [row for row in stored_rows() if "natural" in row]
    short = [row["name"] for row in stored_rows() if "natural" not in row]
    print(f"CONTROL: {len(rows)} texts, one of each group of data/period with {SIZE} words; spaces thrown away and found again")
    print(f"  model: unigram of words, ALPHA {ALPHA:g}, STOP {STOP:g}, words of at most {LONGEST} glyphs, {SWEEPS} sweeps; groups without a text of {SIZE} words ({len(short)}): {' '.join(short)}")
    for label, mine in (("all texts", rows), ("texts in Latin letters", [row for row in rows if row["latin"]]), ("other scripts", [row for row in rows if not row["latin"]])):
        print(f"\n  {label} ({len(mine)})")
        print(f"    {'':<22}{'precision':^26}{'recall':^26}{'at random':>10}{'found per space':>17}{'words whole':>13}{'length':>8}")
        for form in ("natural", "shuffled", "letters shuffled", "chopped"):
            have = [row[form] for row in mine if form in row]
            if have:
                print(f"    {form:<17}{len(have):>4} texts  " + "".join(f"{quantiles([r[key] for r in have]):^26}" for key in ("precision", "recall")) + "".join(f"{statistics.median(r[key] for r in have):>{width}.2f}" for key, width in (("at random", 10), ("found per space", 17), ("words whole", 13), ("length", 8))))
    print("    precision and recall: median (5 % to 95 % of the texts)")
    natural = [row["natural"] for row in rows]
    passed = statistics.median(r["precision"] for r in natural) >= THRESHOLD and statistics.median(r["recall"] for r in natural) >= THRESHOLD
    print(f"\n  threshold for a corpus: median precision and median recall on languages at least {THRESHOLD}: {'reached' if passed else 'not reached'}")
    print("\n  every text: natural | words shuffled | letters shuffled inside words | chopped (precision recall)")
    for row in sorted(rows, key=lambda row: -row["natural"]["recall"]):
        print(f"    {row['name'][:46]:<48}" + " | ".join(f"{row[form]['precision']:.2f} {row[form]['recall']:.2f}" if form in row else "    -    " for form in ("natural", "shuffled", "letters shuffled", "chopped")))

    if not BOOK.exists():
        return

    book = json.loads(BOOK.read_text())
    print("\nMANUSCRIPT: text of paragraphs, clean, free variants merged")
    for language in "BA":
        print(f"\n  language {language}")
        for label, row in book[language].items():
            if label != "vocabulary":
                print(f"    {label:<26}{told_score(row)}")
        for label, (words, kinds, once, part, length) in book[language]["vocabulary"].items():
            print(f"    vocabulary {label:<12} {words:>6.0f} words of {length:.2f} glyphs; in the first {words_once.SIZE}: {kinds:.0f} different, {once:.0f} once ({part:.1%})")
    found = book["disagreements"]
    print("\n  language B, the whole text: written words that the found boundaries cut")
    for name, (cut, n) in found["written words cut"].items():
        print(f"    {name:<34}{cut:>6} of {n:>6}  {cut / n:>6.1%}")
    inner = found["inside"]
    print(f"    found boundaries inside written words {inner['found boundaries inside written words']}, of them where the cut to the end cuts {inner['of them where the cut to the end cuts']} ({inner['of them where the cut to the end cuts'] / inner['found boundaries inside written words']:.1%})")
    print("    commonest: " + ", ".join(f"{word} {n}" for word, n in found["commonest cuts"]))
    print("\n  language B, the whole text: spaces that are found")
    for name, (hit, n) in found["spaces found"].items():
        print(f"    {name:<40}{hit:>6} of {n:>6}  {hit / n:>6.1%}")
    print("    commonest pairs glued by the method: " + ", ".join(f"{pair} {n}" for pair, n in found["commonest glued"]))


def quantiles(values: list[float]) -> str:
    values = sorted(values)
    return f"{statistics.median(values):.3f} ({values[len(values) // 20]:.2f} to {values[min(len(values) - 1, len(values) * 19 // 20)]:.2f})"


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


class Unigram:
    """
    The unigram model of words over lines without spaces: the cuts of the lines, drawn and then the likeliest.
    """

    def __init__(self, lines: list[str], rng: random.Random) -> None:
        self.lines = lines
        self.rng = rng
        glyphs = Counter(c for line in lines for c in line)
        total = sum(glyphs.values())
        self.glyph = {c: n / total for c, n in glyphs.items()}
        self.base: dict[str, float] = {}
        self.counts: Counter = Counter()
        self.words = 0
        self.at: list[list[int]] = []
        for line in self.lines:
            ends = sorted({k for k in range(1, len(line)) if rng.random() < 0.2} | {len(line)}) if line else []
            ends = self.within_longest(ends)
            self.at.append(ends)
            self.count(line, ends, 1)

    def within_longest(self, ends: list[int]) -> list[int]:
        out, last = [], 0
        for end in ends:
            while end - last > LONGEST:
                last += LONGEST
                out.append(last)
            out.append(end)
            last = end
        return out

    def count(self, line: str, ends: list[int], by: int) -> None:
        last = 0
        for end in ends:
            word = line[last:end]
            self.counts[word] += by
            if not self.counts[word]:
                del self.counts[word]
            last = end
        self.words += by * len(ends)

    def chance(self, word: str) -> float:
        base = self.base.get(word)
        if base is None:
            base = STOP * (1 - STOP) ** (len(word) - 1) * math.prod(self.glyph[c] for c in word)
            self.base[word] = base
        return (self.counts.get(word, 0) + ALPHA * base) / (self.words + ALPHA)

    def forward(self, line: str) -> list[list[tuple[int, float]]]:
        """
        For every end of a word the starts it may have, each with the chance of the line up to there ending so;
        the sums are scaled so that a long line does not run out of the numbers.
        """
        total = [1.0]
        steps: list[list[tuple[int, float]]] = [[]]
        for end in range(1, len(line) + 1):
            step = [(start, total[start] * self.chance(line[start:end])) for start in range(max(0, end - LONGEST), end)]
            summed = sum(p for _, p in step)
            if end % 16 == 0:
                total = [p / summed for p in total]
                step = [(start, p / summed) for start, p in step]
                summed = 1.0
            total.append(summed)
            steps.append(step)
        return steps

    def sweep(self, likeliest: bool = False) -> None:
        for k, line in enumerate(self.lines):
            if not line:
                continue

            self.count(line, self.at[k], -1)
            steps = self.forward(line) if not likeliest else self.best(line)
            ends, end = [], len(line)
            while end > 0:
                ends.append(end)
                step = steps[end]
                if likeliest:
                    end = step[0][0]
                else:
                    drawn = self.rng.random() * sum(p for _, p in step)
                    for start, p in step:
                        drawn -= p
                        if drawn <= 0:
                            break
                    end = start
            self.at[k] = ends[::-1]
            self.count(line, self.at[k], 1)

    def best(self, line: str) -> list[list[tuple[int, float]]]:
        score = [0.0]
        steps: list[list[tuple[int, float]]] = [[]]
        for end in range(1, len(line) + 1):
            start, value = max(((start, score[start] + math.log(self.chance(line[start:end]))) for start in range(max(0, end - LONGEST), end)), key=lambda item: item[1])
            score.append(value)
            steps.append([(start, value)])
        return steps

    def cuts(self) -> list[set[int]]:
        for _ in range(SWEEPS):
            self.sweep()
        self.sweep(likeliest=True)
        return [set(ends[:-1]) for ends in self.at]


if __name__ == "__main__":
    main()
