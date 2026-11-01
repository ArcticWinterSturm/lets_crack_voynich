"""
VM2's plants (voynich-dev, "Kontrola"): a known Latin text written by a program on the wheel with the scribe's local
errors, read back through the same machine, and the null of the same code on the shuffled text.

Plant     Latin of box.plaintext.latin17 (the plant text, held out of the language model) in the 17 letters of the
          row, word after word; a program writes every letter as the piece its letter table gives (core.forward),
          the scribe's choices (CHOOSE) the first that can be written, the scribe's own errors left out there.
Errors    voynich, "Písař je člověk bez compute": only local, never a slipped state. In a share of the words
          (4 % by default) one of: a wrong piece (one letter's piece taken one sign of the row further or back, the
          same view and side: the pointer slipped for that letter only) or a copy error inside a piece (one unit
          replaced by another unit of the wheel). The state of the machine goes on as written.
Reading   the cipher words as written in the world's units (lattices.build, pieces "world": every span that is a
          piece of the world), the section's best path (core.sections), the letters given back (latin17.letters_
          back: per word its length minus the edit distance).
Null      the same code on the cipher words shuffled inside every section (the plain words shuffled alike, so a
          reading that only looks at a word would score the same; the state across words and the bigram across
          words are what the shuffle breaks).
"""

from __future__ import annotations

import random
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from vm2 import core
from vm2 import lattices
from box.plaintext import latin17

ERROR_SHARE = 0.04
PER_LINE = 8
LINES_PER_SECTION = 4
MAX_LETTERS = 9
PLACE_STEP = 2


@dataclass
class Plant:
    """A plant: the plain words, the cipher words as written and with the scribe's errors, the text, the errors."""

    plain: list[tuple[int, ...]]
    clean: list[tuple[str, ...]]
    cipher: list[tuple[str, ...]]
    text: core.Text
    errors: list[tuple[int, str]]

    def shuffled(self, rng: random.Random) -> Plant:
        """The same words shuffled inside every section (cipher and plain alike)."""
        order = []
        starts = np.flatnonzero(self.text.seg_start).tolist() + [len(self.cipher)]
        for a, b in zip(starts[:-1], starts[1:]):
            block = list(range(a, b))
            rng.shuffle(block)
            order += block
        return Plant(
            [self.plain[k] for k in order],
            [self.clean[k] for k in order],
            [self.cipher[k] for k in order],
            self.text,
            [],
        )


def latin_words(n: int, skip: int = 300) -> list[tuple[int, ...]]:
    """n words of the plant text in the 17 letters, the longer than MAX_LETTERS left out."""
    found = latin17.LatinModel.words_of(latin17.PLANT_TEXT, 3 * n, skip)
    return [w for w in found if len(w) <= MAX_LETTERS][:n]


def layout(n_words: int, holes: list[int], per_line: int = PER_LINE, lines: int = LINES_PER_SECTION) -> core.Text:
    """Lines of per_line words, a section every `lines` lines, the same holes on every line."""
    line = np.arange(n_words) // per_line
    seg = (np.arange(n_words) % (per_line * lines)) == 0
    return core.Text(line.astype(np.int32), seg, np.array([holes] * (int(line.max()) + 1), dtype=np.int32))


def choices(m: core.Machine, text: core.Text, plain: list[tuple[int, ...]], prefer=None) -> list[int]:
    """
    Per plain letter the scribe's choice: the first (in prefer's order, else 0, 1, ...; prefer may be a function of
    the letter's index) that the letter table can write from the state the text has reached. Only letter blocks
    (Program 0 has no others).

    Raises:
        ValueError: A program with event or word blocks, or a letter no choice can write.
    """
    c = m.compiled
    if any(not c.empty(b) for b in ("page", "segment", "line", "word0", "word")):
        raise ValueError("choices() emulates the letter block only")

    nch = c.nch("letter")
    out, s, k = [], 0, 0
    for t, word in enumerate(plain):
        if text.seg_start[t]:
            s = 0
        table = m.tables[m.table("letter", text.holes[text.line_of_word[t]])]
        for letter in word:
            order = prefer(k) if callable(prefer) else list(prefer) if prefer is not None else list(range(nch))
            k += 1
            for ch in order:
                e = table[(s * c.nl + letter) * nch + ch]
                if e["next"] != core.DEAD:
                    out.append(ch)
                    s = int(e["next"])
                    break
            else:
                raise core.Unwritable(-6, t, letter)
    return out


def write(m: core.Machine, text: core.Text, plain: list[tuple[int, ...]], rng: random.Random, share: float = ERROR_SHARE, prefer=None) -> Plant:
    """The plain words written by the machine, then the scribe's local errors in a share of the words."""
    flat = [letter for word in plain for letter in word]
    ends = np.cumsum([len(w) for w in plain]).tolist()
    picked = choices(m, text, plain, prefer)
    written = core.forward(m, text, flat, word_end=ends, letter_choice=picked)
    w = m.world
    clean = [tuple(w.units[u] for u in word) for word in written.words]
    cipher = [list(word) for word in clean]
    letters_of_word = np.repeat(np.arange(len(plain)), [len(p) for p in plain])
    first = np.concatenate([[0], np.cumsum([len(word) for word in written.words])[:-1]])
    plain_units = sorted({u for word in clean for u in word if not u.startswith("[")})
    errors = []
    for t in range(len(plain)):
        if rng.random() >= share or not plain[t]:
            continue
        mine = np.flatnonzero(letters_of_word == t).tolist()
        k = rng.choice(mine)
        s0, s1, view, cell, lo, hi = (int(x) for x in written.lpath[k])
        lo, hi = lo - int(first[t]), hi - int(first[t])
        if rng.random() < 0.5:
            piece = neighbour_piece(w, view, cell, rng)
            if piece is not None and piece != tuple(cipher[t][lo:hi]):
                cipher[t][lo:hi] = list(piece)
                errors.append((t, "piece"))
                continue
        at = rng.randrange(lo, hi)
        cipher[t][at] = rng.choice([u for u in plain_units if u != cipher[t][at]])
        errors.append((t, "copy"))
    return Plant(plain, clean, [tuple(word) for word in cipher], text, errors)


def neighbour_piece(w: core.World, view: int, cell: int, rng: random.Random) -> tuple[str, ...] | None:
    """
    The piece the same view gives one place of the row further or back (same rotation and side), where it is
    another piece than here: the pointer slipped one sign for one letter (what the program's error CHOOSE reads).
    None when both neighbours give the same piece or nothing.
    """
    b = int(w.view_b[view])
    rho, q = divmod(cell, b)
    here = w.piece(int(w.pick_core[int(w.view_cell_off[view]) + cell]))
    sense = rng.choice((1, -1))
    for direction in (sense, -sense):
        off = int(w.view_cell_off[view]) + rho * b + (q + direction * PLACE_STEP) % b
        if int(w.cell_col[off]) >= 0 and w.piece(int(w.pick_core[off])) != here:
            return w.piece(int(w.pick_core[off]))
    return None


def read(
    m: core.Machine,
    plant: Plant,
    cost: lattices.HumanCost | None = None,
    errors: lattices.Errors | None = None,
    slip_cost: float | None = lattices.DEFAULT_SLIP_COST,
    text: core.Text | None = None,
) -> tuple[core.Decoded, lattices.Built]:
    """The cipher words read back by the machine (the section's best path)."""
    forms = [[(word, frozenset())] for word in plant.cipher]
    built = lattices.build(forms, m.world, pieces="world", cost=cost, errors=errors, slip_cost=slip_cost)
    return core.sections(m, built.lattice, text or plant.text, "best"), built


def back(decoded: core.Decoded, plain: list[tuple[int, ...]]) -> float:
    """The share of plain letters given back."""
    return latin17.letters_back(decoded.letters, plain)


def score(decoded: core.Decoded, text: core.Text) -> float:
    """The sum of the sections' best values (log2), per word."""
    starts = np.flatnonzero(text.seg_start[: len(decoded.top)])
    values = decoded.section_value[starts]
    return float(np.where(np.isfinite(values), values, -1e9).sum() / len(decoded.top))


def machine(program: asm.Program, world: core.World) -> core.Machine:
    return core.Machine(asm.compile_program(program), world)


def with_first_signs(
    m: core.Machine, text: core.Text, plain: list[tuple[int, ...]], aims: dict[str, list[int]], rotation_hole: str, rng: random.Random, share: float = ERROR_SHARE
) -> tuple[Plant, list[str]]:
    """
    Layer 4, the first sign of a section as the wheel's setting: per section a sign X whose aim (aims) makes the
    section writable, the section written at that rotation, X written in front of its first word. Returns the
    plant (its text with the rotation per line) and the signs.

    Raises:
        ValueError: A section no sign makes writable.
    """
    c = m.compiled
    holes = text.holes.copy()
    at = c.holes.index(rotation_hole)
    starts = np.flatnonzero(text.seg_start).tolist() + [len(plain)]
    signs = []
    for a, b in zip(starts[:-1], starts[1:]):
        lines = sorted(set(text.line_of_word[a:b].tolist()))
        candidates = list(aims)
        rng.shuffle(candidates)
        for x in candidates:
            holes[lines, at] = aims[x][0]
            part = core.Text(text.line_of_word[a:b] - lines[0], text.seg_start[a:b], holes[lines[0] : lines[-1] + 1])
            try:
                choices(m, part, plain[a:b])
            except core.Unwritable:
                continue
            signs.append(x)
            break
        else:
            raise ValueError(f"no first sign makes the section at word {a} writable")
    set_text = core.Text(text.line_of_word, text.seg_start, holes, text.w0_inputs)
    plant = write(m, set_text, plain, rng, share)
    for (a, _), x in zip(zip(starts[:-1], starts[1:]), signs):
        plant.cipher[a] = (x,) + plant.cipher[a]
        plant.clean[a] = (x,) + plant.clean[a]
    return plant, signs


def word_step_write(m: core.Machine, holes: list[int], letters: list[int], rng: random.Random, per_line: int = PER_LINE, lines: int = LINES_PER_SECTION) -> tuple[Plant, list[int], list[int]]:
    """
    Layer 4, the word as one step: every plain letter one cipher word, prefix (the quarter, a writable one at
    random) + the piece + an ending at random (how far the pointer moves). Returns the plant (plain words of one
    letter), the prefix classes and the endings chosen.
    """
    from vm2 import program0

    c = m.compiled
    text = layout(len(letters), holes, per_line, lines)
    nl = c.nl
    letter_t = m.tables[m.table("letter", holes)]
    word_nch = c.nch("word")
    s, prefixes, endings = 0, [], []
    for t, letter in enumerate(letters):
        if text.seg_start[t]:
            s = 0
        options = list(range(len(program0.PREFIXES)))
        rng.shuffle(options)
        for k in options:
            e0 = m.tables[m.table("word0", holes, (k,))][s * nl]
            s1 = int(e0["next"])
            step = letter_t[s1 * nl + letter]
            if step["next"] != core.DEAD:
                break
        else:
            raise core.Unwritable(-6, t, letter)
        e = rng.randrange(word_nch)
        word = m.tables[m.table("word", holes, ())]
        s = int(word[(int(step["next"]) * nl + letter) * word_nch + e]["next"])
        prefixes.append(k)
        endings.append(e)
    w0_inputs = np.array(prefixes, dtype=np.int32)[:, None]
    text = core.Text(text.line_of_word, text.seg_start, text.holes, w0_inputs)
    written = core.forward(m, text, letters, word_end=list(range(1, len(letters) + 1)), word_choice=endings)
    cipher = [tuple(program0.PREFIXES[k]) + tuple(m.world.units[u] for u in w) for k, w in zip(prefixes, written.words)]
    plain = [(x,) for x in letters]
    return Plant(plain, list(cipher), list(cipher), text, []), prefixes, endings
