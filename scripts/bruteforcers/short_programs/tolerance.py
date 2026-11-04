"""
The second stage of the cracker (RemoteFox 4 Nov 2026, the third of "udělal bych to pozpátku, ale všechno"): the key and
the settings come from the exact reading, then the page is read again under them with the scribe's slips tolerated
(reading.SCRIBE_TOLERANCE: a piece one unit off, a unit in or out, at 8 bits; e and i never, their count is the cipher's).
In the search the tolerance does harm (data/results/2026-11-03_ei_wheel: false settings read 36 to 62 % of the words
instead of ~10 % and the search fails); after it, the true key reads a plant with slips (FAKTA I261).

Rescue only  a word the exact reading read keeps its exact reading; the tolerance reads only the words the exact reading
             could not (canon, "Čistě zapsaný vzácný tvar není chyba písaře": an error explains only a place the program
             cannot write). The unrestricted tolerant reading is kept beside it: `changed` counts the words it would
             have read otherwise although they read exactly.
One edit     the lattice tolerates one edit per PIECE, so a word of three pieces may be read three edits off; on f58r that
             reads 0.41 -> 0.93 of the words under a false program (mostly units written in). The plant's scribe makes one
             local error in a word (box.control: a wrong unit, a unit left out, a wrong start). So the second stage takes
             a rescued word only MAX_EDITS = 1 edit (on its nearest spelling) from what the program wrote (an axis of the
             agent, 4 Nov 2026: the plant's model, not a measurement); `loose` takes every rescued word, kept beside it.
             The cut is after the reading: a word whose best tolerant path is two edits off is not read again for a
             path one edit off, so the cut can only lose words.
Errors       per rescued word the edit between what the program wrote (its pieces) and the word on the page (its
             spelling nearest to it): `x>y` the scribe wrote y for x, `-x` left x out, `+y` wrote y in.
Value        V exact is the record's path; V tolerant is the unrestricted tolerant path (the rescue-only reading has no
             path of its own); C is the Latin bits per letter of the reading under the key (decrypt.Solution).
"""

from __future__ import annotations

import itertools
from collections import Counter
from dataclasses import dataclass

import numpy as np

from box.battery import models
from box.battery import decrypt
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg

TOLERANCE = rd.SCRIBE_TOLERANCE
SPELLINGS = 4096
SHOWN_RESCUES = 12
MAX_EDITS = 1


@dataclass(frozen=True)
class Rescued:
    """A word only the tolerance read: where, as on the page, as the program wrote it, the edits between."""

    paragraph: int
    word: int
    page: str
    written: str
    edits: tuple[str, ...]
    places: tuple[int, ...]


@dataclass
class SecondStage:
    """A program's page read exactly, with the tolerance, and merged (exact where it read, tolerant where it did not)."""

    exact: rd.Read
    tolerant: rd.Read
    merged: rd.Read
    loose: rd.Read
    rescued: list[Rescued]
    changed: int

    @property
    def taken(self) -> list[Rescued]:
        return [r for r in self.rescued if len(r.edits) <= MAX_EDITS]

    def numbers(self, mapping: np.ndarray, latin: models.Latin) -> dict:
        kinds = Counter(kind_of(edit) for r in self.taken for edit in r.edits)
        per_word = Counter(min(len(r.edits), 3) for r in self.rescued)
        return {
            "words": sum(len(s) for s in self.exact.reading.sections),
            "words_exact": round(self.exact.words_read, 4),
            "words_tolerant": round(self.tolerant.words_read, 4),
            "words_second": round(self.merged.words_read, 4),
            "words_loose": round(self.loose.words_read, 4),
            "rescued": len(self.taken),
            "rescued_loose": len(self.rescued),
            "changed": self.changed,
            "V_exact": round(self.exact.value, 2),
            "V_tolerant": round(self.tolerant.value, 2),
            "C_exact": round(per_letter(self.exact, mapping, latin), 4),
            "C_second": round(per_letter(self.merged, mapping, latin), 4),
            "letters_exact": self.exact.letters,
            "letters_second": self.merged.letters,
            "edits": dict(sorted(Counter(e for r in self.taken for e in r.edits).items(), key=lambda kv: -kv[1])),
            "kinds": {k: kinds[k] for k in ("sub", "out", "in")},
            "edits_per_word": {("3+" if k == 3 else str(k)): per_word[k] for k in sorted(per_word)},
        }


def second_stage(
    universe: rd.Universe,
    book: np.ndarray,
    page: rd.Page,
    mapping: np.ndarray,
    settings: list[int],
    latin: models.Latin,
    ties: str,
    reader: rd.Reader | None = None,
    exact: rd.Read | None = None,
) -> SecondStage:
    """
    The second stage under a key and settings found by the exact reading. exact: that reading when the caller has it
    (a straightened plant), else it is read here (sg.read_under).
    """
    exact = exact or sg.read_under(universe, book, page, mapping, settings, latin, ties, reader)
    tolerant = sg.read_under(universe, book, page, mapping, settings, latin, ties, reader, TOLERANCE)
    rescued, changed = [], 0
    for p, (row_exact, row_tolerant) in enumerate(zip(exact.reading.sections, tolerant.reading.sections)):
        for w, (e, t) in enumerate(zip(row_exact, row_tolerant)):
            if e is not None:
                changed += t is not None and (t != e or tolerant.pieces[p][w] != exact.pieces[p][w])
                continue
            if t is None:
                continue
            pieces = tolerant.pieces[p][w]
            written = tuple(x for piece in pieces for x in piece)
            spelling, edits = nearest(page.words[p][w], written)
            rescued.append(
                Rescued(p, w, "".join(spelling), ".".join("".join(piece) for piece in pieces), edits, tuple(t))
            )
    taken = {(r.paragraph, r.word) for r in rescued if len(r.edits) <= MAX_EDITS}
    merged = merged_read(exact, tolerant, taken)
    loose = merged_read(exact, tolerant, {(r.paragraph, r.word) for r in rescued})
    return SecondStage(exact, tolerant, merged, loose, rescued, changed)


def merged_read(exact: rd.Read, tolerant: rd.Read, rescued: set[tuple[int, int]]) -> rd.Read:
    """Every word as the exact reading read it; the rescued words (paragraph, word) as the tolerant one did."""
    sections, pieces, turns = [], [], []
    for p, row in enumerate(exact.reading.sections):
        pick = [(p, w) in rescued for w in range(len(row))]
        sections.append([t if use else e for e, t, use in zip(row, tolerant.reading.sections[p], pick)])
        pieces.append([t if use else e for e, t, use in zip(exact.pieces[p], tolerant.pieces[p], pick)])
        if exact.turns is None:
            continue
        before, after = exact.turns[p] or [None] * len(row), tolerant.turns[p] or [None] * len(row)
        turns.append([t if use else e for e, t, use in zip(before, after, pick)])
    return rd.Read(
        decrypt.Reading(sections), list(exact.settings), list(tolerant.values), pieces, turns if exact.turns else None
    )


def per_letter(read: rd.Read, mapping: np.ndarray, latin: models.Latin) -> float:
    if not read.letters:
        return float("nan")
    return float(sg.solution_of(read.reading, mapping, latin).per_letter)


def spellings(chains: list) -> list[tuple[str, ...]]:
    """A word's spellings as letters: every reading of every unit, at most SPELLINGS per chain."""
    out: dict[tuple[str, ...], None] = {}
    for chain in chains:
        for picks in itertools.islice(itertools.product(*chain), SPELLINGS):
            out[tuple(x for option in picks for x in option[0])] = None
    return list(out)


def nearest(chains: list, written: tuple[str, ...]) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """The spelling of the word nearest to what was written (fewest edits, the first on a tie) and those edits."""
    best: tuple[int, tuple[str, ...], tuple[str, ...]] | None = None
    for spelling in spellings(chains):
        edits = edits_between(written, spelling)
        if best is None or len(edits) < best[0]:
            best = (len(edits), spelling, edits)
    return (best[1], best[2]) if best else ((), ())


def edits_between(written: tuple[str, ...], page: tuple[str, ...]) -> tuple[str, ...]:
    """Levenshtein over letters with its edits in order: `x>y` written x, on the page y; `-x` left out; `+y` written in."""
    n, m = len(written), len(page)
    cost = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        cost[i][0] = i
    for j in range(m + 1):
        cost[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost[i][j] = min(
                cost[i - 1][j - 1] + (written[i - 1] != page[j - 1]), cost[i - 1][j] + 1, cost[i][j - 1] + 1
            )
    edits: list[str] = []
    i, j = n, m
    while i or j:
        if i and j and cost[i][j] == cost[i - 1][j - 1] + (written[i - 1] != page[j - 1]):
            if written[i - 1] != page[j - 1]:
                edits.append(f"{written[i - 1]}>{page[j - 1]}")
            i, j = i - 1, j - 1
        elif i and cost[i][j] == cost[i - 1][j] + 1:
            edits.append(f"-{written[i - 1]}")
            i -= 1
        else:
            edits.append(f"+{page[j - 1]}")
            j -= 1
    return tuple(reversed(edits))


def kind_of(edit: str) -> str:
    return "out" if edit.startswith("-") else "in" if edit.startswith("+") else "sub"


def latin_word(places, mapping: np.ndarray) -> str:
    return "-" if places is None else "".join(models.LATIN[mapping[x]] for x in places)


def print_paragraph(section: list, stage: SecondStage, mapping: np.ndarray, words_a_row: int = 10) -> None:
    """
    Paragraph 1 three rows a block: the exact reading in Latin, the second stage in Latin (a rescued word in capitals),
    the word as the program wrote it in the wheel's alphabet (pieces split by `.`; a word read by neither, as on the page).
    """
    rescued = {r.word: r for r in stage.taken if r.paragraph == 0}
    exact_row, second_row, wheel_row = [], [], []
    for w, (chains, e, m) in enumerate(zip(section, stage.exact.reading.sections[0], stage.merged.reading.sections[0])):
        exact_row.append(latin_word(e, mapping))
        second_row.append(latin_word(m, mapping).upper() if w in rescued else latin_word(m, mapping))
        pieces = stage.merged.pieces[0][w]
        wheel_row.append(".".join("".join(p) for p in pieces) if pieces else "".join(spellings(chains)[0]))
    for at in range(0, len(wheel_row), words_a_row):
        rows = [r[at : at + words_a_row] for r in (exact_row, second_row, wheel_row)]
        wide = [max(len(x) for x in column) for column in zip(*rows)]
        for label, row in zip(("exact ", "second", "wheel "), rows):
            print(f"    {label} " + " ".join(x.ljust(n) for x, n in zip(row, wide)))


def print_second(section: list, stage: SecondStage, mapping: np.ndarray, latin: models.Latin) -> None:
    """The floor's read-out of the second stage: its numbers, paragraph 1 both ways, the first rescued words."""
    n = stage.numbers(mapping, latin)
    print(
        f"  second stage (tolerance {TOLERANCE.substitution:g} bits, e i protected, at most {MAX_EDITS} edit a word): words read "
        f"{n['words_exact']:.3f} -> {n['words_second']:.3f} (any edits {n['words_loose']:.3f}), rescued {n['rescued']} "
        f"({n['kinds']}; any edits {n['rescued_loose']}), the unrestricted tolerance would change {n['changed']} words read "
        f"exactly; V {n['V_exact']:.1f} exact, {n['V_tolerant']:.1f} tolerant; C {n['C_exact']:.3f} -> {n['C_second']:.3f}"
    )
    print_paragraph(section, stage, mapping)
    for r in stage.taken[:SHOWN_RESCUES]:
        print(
            f"    rescued p{r.paragraph + 1} w{r.word + 1}: page {r.page}, written {r.written}, "
            f"edits {' '.join(r.edits) or 'none'}, Latin {latin_word(r.places, mapping)}"
        )
