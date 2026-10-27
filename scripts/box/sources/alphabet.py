"""
The alphabet of the wheel (canon: remotefox/remotefox_abeceda.md, skill voynich, Kanon): one word of EVA cut into
units, every unit with all its readings, the canonical first. A wrapper of canon_alphabet.unit_readings; the
switches are the same and a fixed reading for the whole book exists only as an Alphabet chosen explicitly.

    orders      the orders of a bench with a letter in it (tee, ete, eet: all three by default)
    sh_bench    sh is a bench with a sign in it; False keeps sh one glyph (the runs before 19 Oct)
    sh_letters  the signs of that bench: SH_CANON s, r, d, y (the canon, RemoteFox 26 Oct 2026: twelve readings) by
                default; SH_BEFORE_26OCT s, r, d (nine) only to reproduce the runs before it, chosen by name
    merge_pf    f read as p (RemoteFox: disputable, ring 2 alternates them); off by default
    rs_hook     a bare r or s read as either (canon point 6: report results with it beside the default)
    bench_e     a bare ch read as e e or as one e (23 Oct 2026); off by default

most_readings caps the readings of one word (box.sources.Word.readings): two sh in all their readings kept whole,
144 in the canon, 81 before 26 Oct (the cap of those runs); in the book only words with two sh reach it.
"""

from __future__ import annotations

from dataclasses import dataclass

from canon_alphabet import ORDERS
from canon_alphabet import SH_CANON
from canon_alphabet import SH_LETTERS
from canon_alphabet import unit_readings

Units = tuple[tuple[tuple[str, ...], ...], ...]

SH_BEFORE_26OCT = SH_LETTERS
SH_STATES = (SH_CANON, SH_BEFORE_26OCT)


@dataclass(frozen=True, slots=True)
class Alphabet:
    orders: tuple[str, ...] = ORDERS
    sh_bench: bool = True
    merge_pf: bool = False
    rs_hook: bool = False
    bench_e: bool = False
    sh_letters: tuple[str, ...] = SH_CANON

    def __post_init__(self) -> None:
        if self.sh_letters not in SH_STATES:
            raise ValueError(f"sh_letters is SH_CANON {SH_CANON} or SH_BEFORE_26OCT {SH_BEFORE_26OCT}, not {self.sh_letters!r}")

    def units(self, eva: str) -> Units:
        return tuple(unit_readings(eva, self.orders, self.sh_bench, self.merge_pf, self.rs_hook, self.bench_e, self.sh_letters))

    @property
    def most_readings(self) -> int:
        return (len(ORDERS) * len(self.sh_letters)) ** 2

    def describe(self) -> str:
        switches = [name for name in ("merge_pf", "rs_hook", "bench_e") if getattr(self, name)]
        sh = f"sh bench {'|'.join(self.sh_letters)}" if self.sh_bench else "sh one glyph"
        return f"units, bench orders {'/'.join(self.orders)}, {sh}" + (", " + ", ".join(switches) if switches else "")


CANON = Alphabet()
RS_HOOK = Alphabet(rs_hook=True)


def units(eva: str, alphabet: Alphabet = CANON) -> Units:
    return alphabet.units(eva)
