"""
H1 of the reader (S16): one piece of a word carries the letter, the rest (the frame) comes by a rule. The reader of
reader_table.py on his four pages; a word whose fewest decompositions all hold the same one piece of one place on
the wheel (and no other such piece) is split into that content piece and its frame (what stands before and after).

Frame     (a) how much of the frame is given by the content piece, by the end of the word before (its last letter,
          ^ at the start of a line) and by the place in the line (first, inside, last): H(frame), H(frame | X) and
          H(frame | X dealt among the words) over DEALS draws (plug-in entropies on a few hundred words are biased
          low; the dealt X carries the same bias). Little left when X is known = the frame is spelling and the word
          one letter; much left = the frame carries more.
Stream    (b) per line the signs of the row of the content pieces in order (one letter a word where there is one):
          kinds, entropy, neighbours alike, against the wheel dealt matched; and the battery (box.battery.decrypt,
          a section a page, a line a word, null `dealt`) on the stream.
Control   a planted text of the same shape: Latin folded to 17 letters, every letter the sign of the row by index,
          written as a content piece (a piece of one place whose place reads that sign, drawn at random among them)
          inside a frame of the manuscript drawn at random; read back by the same code, then the battery. A letter
          whose sign no piece of one place reads is lost (counted).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_frame.py frame
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_frame.py stream --reader mid
"""

from __future__ import annotations

import math
import random
import argparse
import itertools
import statistics
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

import reader_table as rt

from box.wheel import envelope
from box.battery import decrypt

DEALS = 200
SHOWN = ("f66r.54", "f66r.55", "f66r.56")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("frame", "stream"))
    parser.add_argument("--reader", choices=rt.READERS, default="mid")
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--battery", action="store_true", help="run the battery on the plant and on the manuscript")
    args = parser.parse_args()

    print(f"# reader_frame {args.what}; pieces of rings {rt.READER_RINGS}, fewest pieces; pages {rt.PAGES}")
    if args.what == "frame":
        show_frames()
    else:
        show_stream(args.reader, args.seeds, args.battery)


def show_frames() -> None:
    """(a) the frame against the content piece, the end of the word before and the place in the line."""
    for reader in rt.READERS:
        words = split_pages(rt.Wheel(), reader)
        content = [w for w in words if w.piece is not None]
        kinds = Counter(w.kind for w in words)
        print(
            f"\n## reader {reader}: {len(words)} words read; one content piece {kinds['one']}, none {kinds['none']}, more than one {kinds['more']}, decompositions disagree {kinds['disagree']}"
        )
        frames = [w.frame for w in content]
        print(f"  H(frame) {entropy(Counter(frames)):.2f} bits over {len(set(frames))} frames")
        for name in ("piece", "before", "place"):
            given = [getattr(w, name) for w in content]
            real = conditional(frames, given)
            rng = random.Random(1124)
            dealt = []
            for _ in range(DEALS):
                shuffled = given[:]
                rng.shuffle(shuffled)
                dealt.append(conditional(frames, shuffled))
            print(
                f"  H(frame | {name}) {real:.2f}, with {name} dealt {statistics.mean(dealt):.2f} (range {min(dealt):.2f} to {max(dealt):.2f}); {len(set(given))} values"
            )
        by_piece: dict[str, Counter] = defaultdict(Counter)
        for w in content:
            by_piece[w.piece][w.frame] += 1
        print("  the commonest content pieces and their frames:")
        for piece, frames_of in sorted(by_piece.items(), key=lambda kv: -sum(kv[1].values()))[:12]:
            print(
                f"    {piece:8s} {sum(frames_of.values()):3d}  "
                + " ".join(f"{f}:{c}" for f, c in frames_of.most_common(6))
            )
        print("  f66r.54 to .56:")
        for w in words:
            if w.locus in SHOWN:
                print(
                    f"    {w.locus} {w.written:10s} {w.kind:8s} "
                    + (f"{w.frame.replace('_', '[' + w.piece + ']')} -> {w.sign_name}" if w.piece else "")
                )


def show_stream(reader: str, seeds: int, battery: bool) -> None:
    """(b) the stream of signs of the content pieces, against the matched null; the plant and the battery."""
    words = split_pages(rt.Wheel(), reader)
    stream = page_streams(words)
    stats = stream_stats(stream)
    print(
        f"\n## reader {reader}: {stats.letters} letters in {stats.lines} lines; kinds {stats.kinds}; entropy {stats.entropy:.2f} bits; neighbours alike {stats.alike:.3f}"
    )
    print("  counts: " + " ".join(f"{rt.ROW[s]}:{c}" for s, c in sorted(stats.counts.items())))
    nulls = [stream_stats(page_streams(split_pages(rt.Wheel(seed), reader))) for seed in range(seeds)]
    for name in ("kinds", "entropy", "alike"):
        values = [getattr(n, name) for n in nulls]
        print(
            f"  {name}: drawn {getattr(stats, name):.3f}, matched ({seeds}) {statistics.mean(values):.3f} (range {min(values):.3f} to {max(values):.3f})"
        )
    print(
        "  f66r.54 to .56: " + " | ".join(" ".join(rt.ROW[s] for s in stream_of_line(words, locus)) for locus in SHOWN)
    )

    sources = piece_sources(rt.Wheel(), reader)
    print(
        f"  signs a piece of one place reads ({len(sources)} of 17): "
        + " ".join(f"{rt.ROW[s]}:{len(p)}" for s, p in sorted(sources.items()))
    )
    plant, lost = planted(words, sources, random.Random(2411))
    pairs = read_plant(plant, reader)
    right = sum(got == true for _, _, true, got in pairs)
    read = sum(got is not None for _, _, _, got in pairs)
    print(
        f"  plant: {len(pairs)} letters written (lost {lost}), a content piece read {read} ({read / len(pairs):.2f}), right {right} ({right / len(pairs):.2f})"
    )
    got = streams_of(pairs, 3)
    truth = streams_of(pairs, 2)
    if battery:
        for name, reading in (
            ("plant", decrypt.Reading([[tuple(x) for x in page] for page in got])),
            ("plant as written", decrypt.Reading([[tuple(x) for x in page] for page in truth])),
            ("manuscript", decrypt.Reading([[tuple(x) for x in page] for page in stream])),
        ):
            show_battery(name, reading)


def split_pages(wheel: rt.Wheel, reader: str) -> list[SplitWord]:
    out = []
    for page in rt.PAGES:
        lines = rt.f66r.lines() if page == "f66r" else rt.manuscript.page(page).lines()
        text = rt.page_text(page)
        for line, line_text in zip(lines, text, strict=True):
            readings = rt.read_text([line_text], wheel, reader, None, True)[0]
            out += split_line(page, [w.locus for w in line], readings)
    return out


def split_line(page: str, loci: list[str], readings: list[rt.Reading]) -> list[SplitWord]:
    """Every word of a line read by the reader, split into its content piece and frame where it has one."""
    out = []
    before = "^"
    for k, (locus, reading) in enumerate(zip(loci, readings, strict=True)):
        place = "first" if k == 0 else "last" if k == len(readings) - 1 else "inside"
        if not reading.decomposable:
            before = "?"
            continue
        kind, piece, frame, sign = content_of(reading)
        out.append(SplitWord(page, locus, reading.word, kind, piece, frame, sign, before, place))
        last = reading.decompositions[0][-1][0]
        before = envelope.render(last[-1:])
    return out


def content_of(reading: rt.Reading) -> tuple[str, str | None, str, int | None]:
    """The content piece of a word (the one piece of one place, the same in every fewest decomposition) and its frame."""
    found = set()
    for decomposition in reading.decompositions:
        singles = [(k, letters, spots) for k, (letters, spots) in enumerate(decomposition) if len(spots) == 1]
        if len(singles) > 1:
            return "more", None, "", None
        if not singles:
            return "none", None, "", None
        k, letters, spots = singles[0]
        before = "".join(envelope.render(x) for x, _ in decomposition[:k])
        after = "".join(envelope.render(x) for x, _ in decomposition[k + 1 :])
        found.add((envelope.render(letters), f"{before}_{after}", spots[0].sign))
    if len(found) > 1:
        return "disagree", None, "", None
    piece, frame, sign = next(iter(found))
    return "one", piece, frame, sign


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def conditional(frames: list[str], given: list[str]) -> float:
    """H(frame | given), plug-in."""
    groups: dict[str, Counter] = defaultdict(Counter)
    for frame, value in zip(frames, given, strict=True):
        groups[value][frame] += 1
    total = len(frames)
    return sum(sum(c.values()) / total * entropy(c) for c in groups.values())


def page_streams(words: list[SplitWord]) -> list[list[list[int]]]:
    """Per page, per line, the signs of the content pieces in order."""
    pages: dict[str, dict[str, list[int]]] = {}
    for w in words:
        line = pages.setdefault(w.page, {}).setdefault(w.locus, [])
        if w.sign is not None:
            line.append(w.sign)
    return [[signs for signs in lines.values() if signs] for lines in pages.values()]


def stream_of_line(words: list[SplitWord], locus: str) -> list[int]:
    return [w.sign for w in words if w.locus == locus and w.sign is not None]


def stream_stats(stream: list[list[list[int]]]) -> StreamStats:
    counts: Counter = Counter()
    alike = pairs = lines = 0
    for page in stream:
        for line in page:
            lines += 1
            counts.update(line)
            for a, b in itertools.pairwise(line):
                pairs += 1
                alike += a == b
    return StreamStats(sum(counts.values()), lines, len(counts), entropy(counts), alike / max(pairs, 1), counts)


def piece_sources(wheel: rt.Wheel, reader: str) -> dict[int, list[tuple[str, ...]]]:
    """Per sign of the row the pieces of one place that read it (a numbered sign left out: the plant is written as EVA)."""
    out: dict[int, list[tuple[str, ...]]] = defaultdict(list)
    for piece in envelope.index(rt.MODE, rt.READER_RINGS):
        spots = wheel.spots(piece, reader)
        numbered = envelope.render(piece) != "".join(piece)
        if len(spots) == 1 and not numbered:
            out[spots[0].sign].append(piece)
    return dict(out)


def planted(
    words: list[SplitWord], sources: dict[int, list[tuple[str, ...]]], rng: random.Random
) -> tuple[list[tuple[str, str, str, int]], int]:
    """The plant in the shape of the content words of his pages (module, Control): (page, locus, word, letter) in order, the letters lost."""
    frames = [w.frame for w in words if w.piece is not None]
    shape = [(w.page, w.locus) for w in words if w.piece is not None]
    letters = iter(rt.latin17.LatinModel.letters_of(rt.latin17.PLANT_TEXT, len(shape) + 10))
    out, lost = [], 0
    for page, locus in shape:
        letter = next(letters)
        if letter not in sources:
            lost += 1
            continue
        piece = rng.choice(sources[letter])
        before, after = rng.choice(frames).split("_")
        out.append((page, locus, before + envelope.render(piece) + after, letter))
    return out, lost


def read_plant(plant: list[tuple[str, str, str, int]], reader: str) -> list[tuple[str, str, int, int | None]]:
    """Every planted word read by the same code as the manuscript: (page, locus, the true letter, the sign read or None)."""
    wheel = rt.Wheel()
    out = []
    for page, locus, word, letter in plant:
        variants = envelope.decompose_spellings((word,), rt.MODE, rt.READER_RINGS)
        reading = rt.read_word(word, variants, wheel, reader, None, True)
        sign = content_of(reading)[3] if reading.decomposable else None
        out.append((page, locus, letter, sign))
    return out


def streams_of(pairs: list[tuple], column: int) -> list[list[list[int]]]:
    """Per page, per line, the values of one column of the pairs (None left out), as page_streams."""
    pages: dict[str, dict[str, list[int]]] = {}
    for row in pairs:
        line = pages.setdefault(row[0], {}).setdefault(row[1], [])
        if row[column] is not None:
            line.append(row[column])
    return [[signs for signs in lines.values() if signs] for lines in pages.values()]


def show_battery(name: str, reading: decrypt.Reading) -> None:
    b = decrypt.measure(reading, null="dealt")
    parts = [f"{key} {m.value:.3f} (null {statistics.mean(m.nulls):.3f}, z {m.z:.1f})" for key, m in b.measured.items()]
    print(f"  battery {name} ({b.best_language}): " + "; ".join(parts))


@dataclass(frozen=True, slots=True)
class SplitWord:
    """A word read by the reader: page, locus of its line, as written, kind (one, none, more, disagree), the content piece, its frame (prefix_suffix), the sign it reads, the end of the word before, the place in the line."""

    page: str
    locus: str
    written: str
    kind: str
    piece: str | None
    frame: str
    sign: int | None
    before: str
    place: str

    @property
    def sign_name(self) -> str:
        return "" if self.sign is None else rt.ROW[self.sign]


@dataclass(frozen=True, slots=True)
class StreamStats:
    letters: int
    lines: int
    kinds: int
    entropy: float
    alike: float
    counts: Counter


if __name__ == "__main__":
    main()
