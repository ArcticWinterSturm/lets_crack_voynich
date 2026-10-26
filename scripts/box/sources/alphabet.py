"""
The alphabet of the wheel (canon: remotefox/remotefox_abeceda.md, skill voynich, Kanon): one word of EVA cut into
units, every unit with all its readings, the canonical first. A wrapper of canon_alphabet.unit_readings; the
switches are the same and a fixed reading for the whole book exists only as an Alphabet chosen explicitly.

    orders     the orders of a bench with a letter in it (tee, ete, eet: all three by default)
    sh_bench   sh is the bench with s, r or d (nine readings); False keeps sh one glyph (the runs before 19 Oct)
    merge_pf   f read as p (RemoteFox: disputable, ring 2 alternates them); off by default
    rs_hook    a bare r or s read as either (canon point 6: report results with it beside the default)
    bench_e    a bare ch read as e e or as one e (23 Oct 2026); off by default
"""

from __future__ import annotations

from dataclasses import dataclass

from canon_alphabet import ORDERS
from canon_alphabet import unit_readings

Units = tuple[tuple[tuple[str, ...], ...], ...]


@dataclass(frozen=True, slots=True)
class Alphabet:
    orders: tuple[str, ...] = ORDERS
    sh_bench: bool = True
    merge_pf: bool = False
    rs_hook: bool = False
    bench_e: bool = False

    def units(self, eva: str) -> Units:
        return tuple(unit_readings(eva, self.orders, self.sh_bench, self.merge_pf, self.rs_hook, self.bench_e))

    def describe(self) -> str:
        switches = [name for name in ("merge_pf", "rs_hook", "bench_e") if getattr(self, name)]
        sh = "sh bench s|r|d" if self.sh_bench else "sh one glyph"
        return f"units, bench orders {'/'.join(self.orders)}, {sh}" + (", " + ", ".join(switches) if switches else "")


CANON = Alphabet()
RS_HOOK = Alphabet(rs_hook=True)


def units(eva: str, alphabet: Alphabet = CANON) -> Units:
    return alphabet.units(eva)
