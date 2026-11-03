"""
The programs of wave 2 of short_programs: the e / i step by paragraph (ei_step.ParaProgram; the controller 3 Nov 2026: a
small part of the step, `opposite` and i+1 / i-1, perhaps e+1 / e-1, with the state per paragraph) over the cheap families
of wave 1 and its fixed cuts by the thread. Built from the bundled lists of wave 1, nothing stored.

Families  fixed quarter            short_programs_w1.json, choices 1
          walks +1 / -1 / +2       the bases of short_programs_w1.json x next, prev, opp by letter, word, line
          driven walks             the same bases x the five driven walks
          fixed cuts by the thread short_programs_w1cut.json, the rules steps.BY_THREAD, fixed quarter
          Each program under each variation that changes its book (ei_step.varies); a variation that changes nothing
          is the program itself, in wave 1.
"""

from __future__ import annotations

from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import cut_families as cf
from bruteforcers.short_programs import short_programs as lamac

VARIATIONS = ("opposite", "i+1", "i-1", "e+1", "e-1")
WALK_FAMILIES = ("walk by letter", "walk by word", "walk by line", "driven")


def walks() -> list[st.Walk]:
    """The cheap walks: +1, -1, +2 by letter, word or line, and the driven ones."""
    return [w for w in st.walks() if w.family in WALK_FAMILIES]


def walk_of_base(walk: str, base: str) -> st.Program | ei.ParaProgram:
    return ei.program_named(f"{walk}+{base}")


def fixed_programs() -> list[st.Program]:
    return [lamac.program_named(p["name"]) for p in lamac.wave_programs("quarter")]


def cut_programs() -> list[st.Program]:
    """The fixed cuts by the thread on a fixed quarter."""
    return [
        lamac.program_named(p["name"])
        for rule in st.BY_THREAD
        for p in cf.cut_wave(rule)["programs"]
        if p["choices"] == 1
    ]


def with_variations(ctx: sc.Context, programs: list[st.Program], variations: tuple[str, ...]) -> list:
    """Every program, and after it the program under each variation that changes its book."""
    out: list = []
    for program in programs:
        out.append(program)
        out += [ei.ParaProgram(program, v) for v in variations if ei.varies(ctx.book(ei.ParaProgram(program, v)))]
    return out


def bases_with_variations(ctx: sc.Context, bases: list[str], variations: tuple[str, ...]) -> list[str]:
    """Every base of the walks, and after it the base under each variation that changes its book (the same for all walks)."""
    out = []
    for base in bases:
        out.append(base)
        program = lamac.walk_program("next.letter", base)
        out += [f"{base}{ei.PARA_MARK}{v}@para" for v in variations if ei.varies(ctx.book(ei.ParaProgram(program, v)))]
    return out


def lists(ctx: sc.Context, variations: tuple[str, ...]) -> dict[str, list]:
    """The fixed quarter and the fixed cuts as programs, the walks as bases; ctx with the variants (Context.of(ei=True))."""
    return {
        "fixed": with_variations(ctx, fixed_programs(), variations),
        "bases": bases_with_variations(ctx, lamac.wave_bases(), variations),
        "cuts": with_variations(ctx, cut_programs(), variations),
    }


def variation_of(name: str) -> str | None:
    head, mark, rest = name.partition(ei.PARA_MARK)
    return rest.split("@")[0] if mark else None
