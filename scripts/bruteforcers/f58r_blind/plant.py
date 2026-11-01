"""
Plants for the blind reading: a period text written by a program of the wave, in the shape of f58r.1-15.

The program is drawn from the wave's human programs (they write the text's units; program 0 writes wheel signs), its
setting from the paragraph's (start of the alphabet, beak), the variant `reset`. The plain letters (17 classes) run
across the words; every cipher word is cut where it reaches round(0.9 x) the length in units of f58r.1-15's word in
its place, so after the scribe's foreign units (F 0.1) the lengths are about the paragraph's; then box.control.scribe:
4 % local slips (a wrong unit, a unit left out, a start drawn), F 0.1 foreign units of the book. The words go on the
paragraph's lines, one reading each.

Kinds: plant_latin (latin17.PLANT_TEXT, held out of the Latin model), plant_enhg (languages.SECOND_PLANT, held out of
its model), plant_negative (plant_latin's text by a program with step +1 letter turned into +3 letters: a step the
space has not). The search runs on `chunk` programs of the wave with the plant program's views, around it.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

import numpy as np

import wheel_vm as vm
from vm2 import core
from vm2 import legacy
from box import control
from box import sources
from box.wheel import readback
from box.plaintext import latin17
from bruteforcers.f58r_blind import space
from bruteforcers.f58r_blind import search
from bruteforcers.f58r_blind import languages
from bruteforcers.f58r_blind import paragraph
from box.control import plant as control_plant

SPEC = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=readback.FOREIGN)
SKIP = 2000
TRIES = 50


@dataclass
class Made:
    programs: list[space.Program]
    page: readback.Page
    truth: dict


def make(
    kind: str, lines: list, world: readback.World, wave: list[space.Program], chunk: int, rng: random.Random
) -> Made:
    """
    The plant of `kind` and the programs to search it with.

    Raises:
        ValueError: No writable draw in TRIES.
    """
    negative = kind == "plant_negative"
    language, name = ("latin", latin17.PLANT_TEXT) if kind != "plant_enhg" else languages.SECOND_PLANT
    candidates = [
        p for p in wave if p.family == "human" and (not negative or space.human_axes(p)["step"] == "+1 letter")
    ]
    lengths = [
        max(1, round(len(readback.Page.canonical(frozenset(w.readings()))) * (1 - SPEC.foreign)))
        for line in lines
        for w in line
    ]
    plain = letters(language, name, 12 * len(lengths))
    text_page = paragraph.text_page(lines)
    for _ in range(TRIES):
        program = rng.choice(candidates)
        setting = rng.randrange(program.settings)
        written = write(world, text_page, program, setting, plain, lengths, negative, rng)
        if written is not None:
            break
    else:
        raise ValueError(f"{kind}: no program of the wave wrote the text in {TRIES} draws")
    words, taken = written
    scribed = [control_plant.scribe((), w, world.book, SPEC, rng) for w in words]
    at, out = 0, []
    for line in lines:
        out.append([frozenset([scribed[at + k]]) for k in range(len(line))])
        at += len(line)
    plains, at = [], 0
    for n in taken:
        plains.append(plain[at : at + n])
        at += n
    page = paragraph.page_of(out)
    truth = {
        "kind": kind,
        "language": language,
        "text": name,
        "program": program.name,
        "label": program.label + (" | step +1 letter written as +3" if negative else ""),
        "variant": "reset",
        "setting": setting,
        "setting_text": search.describe_setting(program, setting),
        "plain": plains,
        "lengths_paragraph": sum(len(readback.Page.canonical(frozenset(w.readings()))) for line in lines for w in line),
        "lengths_plant": sum(len(w) for w in scribed),
    }
    return Made(around(wave, program, chunk), page, truth)


def write(
    world: readback.World,
    page: readback.Page,
    program: space.Program,
    setting: int,
    plain: list[int],
    lengths: list[int],
    negative: bool,
    rng: random.Random,
) -> tuple[list[tuple[str, ...]], list[int]] | None:
    """The cipher words (unit names) and the letters each took, or None where the program cannot write the text."""
    axes = space.human_axes(program)
    text = vm.human_program(axes)
    if negative:
        if "  step +1\n" not in text:
            raise ValueError(f"{program.name}: no `step +1` to turn into +3")
        text = text.replace("  step +1\n", "  step +3\n")
    machine = vm.Machine(world, page, world.real, axes["unit"], vm.human_views(axes["piece"], axes["shape"]))
    run = legacy.Run(machine, text)
    side = search.Side(page, machine, None, None)
    bound = search.Bound(run.vm, side, "reset", run.image, list(run.compiled.holes), None)
    vtext = bound.text(program, setting)
    choice = [rng.randrange(3) for _ in lengths] if run.compiled.nch("word") > 1 else None
    try:
        got = core.forward(run.vm, vtext, plain, lengths=lengths, word_choice=choice)
    except core.Unwritable:
        return None
    return [tuple(run.world.units[u] for u in w) for w in got.words], got.taken


def letters(language: str, name: str, n: int) -> list[int]:
    """n plain letters (17 classes) of one period text, after the first SKIP."""
    out: list[int] = []
    for line in sources.corpora.words(language, tokenizer="model", only=name):
        out += latin17.fold("".join(line))
        if len(out) >= SKIP + n:
            break
    if len(out) < SKIP + n:
        raise ValueError(f"{name}: {len(out)} letters, {SKIP + n} needed")
    return out[SKIP : SKIP + n]


def around(wave: list[space.Program], program: space.Program, chunk: int) -> list[space.Program]:
    """`chunk` programs of the wave with the program's views, the program among them (as near the middle as goes)."""
    same = [p for p in wave if p.views_key == program.views_key]
    at = same.index(program)
    start = max(0, min(at - chunk // 2, len(same) - chunk))
    return same[start : start + chunk]


def null_page(page: readback.Page, rng: random.Random) -> readback.Page:
    """A plant's units dealt among its words, the lengths kept (one reading a word, so its atoms are its units)."""
    words = [readback.Page.canonical(w) for w in page.words]
    dealt = vm.random_words(words, rng)
    out, at = [], 0
    for line in page.lines:
        out.append([frozenset([dealt[at + k]]) for k in range(len(line))])
        at += len(line)
    return paragraph.page_of(out)


def letters_back(ctx: search.Context, reader: search.Reader, program: space.Program, got: dict, truth: dict) -> dict:
    """Per variant: the share of the plant's letters read back by the candidate of the program's best language (pooled model)."""
    out = {}
    for variant, e in got["variants"].items():
        k = int(np.argmax(search.lift(e)))
        setting = e["text"]["top"][e["text"]["arg"][k]]
        bound = search.bind(program, reader.side(program, "text"), variant)
        lattice = bound.shape.under(*ctx.pooled)
        decoded = core.decode(bound.vm, lattice, bound.text(program, setting))
        plain = [tuple(w) for w in truth["plain"]]
        out[variant] = round(latin17.letters_back(decoded.letters, plain), 4)
    return out
