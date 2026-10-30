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
    bench       what a bench is (RemoteFox 28 Oct 2026, TODO T128: „toggle na interpretaci znaku v lavici“; 29 Oct:
                what the scribe takes from the wheel for it „je zatim otevrena otazka … option na to ze az to zjistime,
                neco tam zapadne. pripadne option na to testovat ruzny hypotezy“), one of BENCHES:
                  canon  e + the sign + e in the orders (ch = e e): the canon, the default
                  unit   the bench a unit of its own as written (cth, ch, sh; a bare c before a gallows with it: ct)
                  mark   the bench a mark on its sign: BENCH_MARK then the sign (cth = ^ t, sh = ^ s | ^ r ..., ch = ^)
                Under unit and mark the text holds symbols the wheel has no item for: which item (if any) writes
                them is the hypothesis a lamač or the VM tests (his question of 29 Oct: is the wheel's e a letter
                or the c of ch that sends the sign into the bench); the canon's letters stay as they are.

most_readings caps the readings of one word (box.sources.Word.readings): two sh in all their readings kept whole,
144 in the canon, 81 before 26 Oct (the cap of those runs); in the book only words with two sh reach it.

A profile is an Alphabet with a name and a sha (profile()): the sha256 of its switches in a canonical form, the name
"canon" for the canon's switches, else its switches that differ from the canon (rs_hook, bench=mark ...). The
registration of a run (box.control, through box.sources.fingerprint) carries it.
"""

from __future__ import annotations

import json
import hashlib
import dataclasses
from dataclasses import dataclass

from canon_alphabet import UNIT
from canon_alphabet import ORDERS
from canon_alphabet import GALLOWS
from canon_alphabet import SH_CANON
from canon_alphabet import SH_LETTERS
from canon_alphabet import BENCH_GALLOWS
from canon_alphabet import unit_readings

Units = tuple[tuple[tuple[str, ...], ...], ...]

SH_BEFORE_26OCT = SH_LETTERS
SH_STATES = (SH_CANON, SH_BEFORE_26OCT)
BENCHES = ("canon", "unit", "mark")
BENCH_MARK = "^"


@dataclass(frozen=True, slots=True)
class Alphabet:
    orders: tuple[str, ...] = ORDERS
    sh_bench: bool = True
    merge_pf: bool = False
    rs_hook: bool = False
    bench_e: bool = False
    sh_letters: tuple[str, ...] = SH_CANON
    bench: str = "canon"

    def __post_init__(self) -> None:
        if self.sh_letters not in SH_STATES:
            raise ValueError(f"sh_letters is SH_CANON {SH_CANON} or SH_BEFORE_26OCT {SH_BEFORE_26OCT}, not {self.sh_letters!r}")
        if self.bench not in BENCHES:
            raise ValueError(f"bench is one of {BENCHES}, not {self.bench!r}")

    def units(self, eva: str) -> Units:
        canon = tuple(unit_readings(eva, self.orders, self.sh_bench, self.merge_pf, self.rs_hook, self.bench_e, self.sh_letters))
        if self.bench == "canon":
            return canon
        return tuple(canon[k] if bench is None else self.bench_readings(*bench) for k, bench in enumerate(bench_slots(eva, self.sh_bench, self.bench_e, self.sh_letters)))

    def bench_readings(self, written: str, signs: tuple[str, ...]) -> tuple[tuple[str, ...], ...]:
        """A bench's readings under `bench`: unit as written, mark as BENCH_MARK and each sign it may hold."""
        if self.bench == "unit":
            return ((written,),)
        signs = tuple("p" if self.merge_pf and sign == "f" else sign for sign in signs)
        return tuple((BENCH_MARK, sign) for sign in signs) if signs else ((BENCH_MARK,),)

    @property
    def most_readings(self) -> int:
        return (len(ORDERS) * len(self.sh_letters)) ** 2

    def describe(self) -> str:
        switches = [name for name in ("merge_pf", "rs_hook", "bench_e") if getattr(self, name)]
        sh = f"sh bench {'|'.join(self.sh_letters)}" if self.sh_bench else "sh one glyph"
        bench = [] if self.bench == "canon" else [f"bench {self.bench}"]
        return f"units, bench orders {'/'.join(self.orders)}, {sh}" + (", " + ", ".join(switches + bench) if switches or bench else "")

    def switches(self) -> dict[str, object]:
        """The switches in a canonical form: every field, tuples as lists."""
        return {f.name: list(value) if isinstance(value := getattr(self, f.name), tuple) else value for f in dataclasses.fields(self)}

    def profile(self) -> dict[str, str]:
        """The profile: its name (canon, or the switches that differ from the canon) and the sha256 of its switches."""
        canonical = json.dumps(self.switches(), sort_keys=True, separators=(",", ":"))
        return {"name": profile_name(self), "sha": hashlib.sha256(canonical.encode("utf-8")).hexdigest()}


def named(name: str) -> Alphabet:
    """
    The Alphabet of a profile name (profile()["name"]): "canon", or the switches that differ from the canon joined
    by "+" ("rs_hook", "bench=mark", "rs_hook+merge_pf", "sh_letters=s|r|d").

    Raises:
        ValueError: An unknown switch or a value the switch does not take.
    """
    if name == "canon":
        return CANON

    fields = {f.name: f for f in dataclasses.fields(Alphabet)}
    switches: dict[str, object] = {}
    for part in name.split("+"):
        key, _, value = part.partition("=")
        if key not in fields:
            raise ValueError(f"unknown switch {key!r} in the profile {name!r}: one of {', '.join(fields)}")
        if not value:
            switches[key] = True
        elif isinstance(getattr(CANON, key), tuple):
            switches[key] = tuple(value.split("|"))
        else:
            switches[key] = value
    return Alphabet(**switches)


def profile_name(alphabet: Alphabet) -> str:
    canon = CANON.switches()
    differ = []
    for name, value in alphabet.switches().items():
        if value == canon[name]:
            continue
        differ.append(name if value is True else f"{name}={'|'.join(value) if isinstance(value, list) else value}")
    return "+".join(differ) or "canon"


def bench_slots(eva: str, sh_bench: bool, bench_e: bool, sh_letters: tuple[str, ...] = SH_CANON) -> list[tuple[str, tuple[str, ...]] | None]:
    """
    Per slot of canon_alphabet.unit_readings(eva) the bench in it, (written, signs it may hold), or None: the walk
    of unit_readings over the same UNIT cut (a bare c before a gallows takes both; a gallows bench; sh when it is a
    bench, with every sign of sh_letters; a bare ch unless bench_e reads it as letters).
    """
    units = UNIT.findall(eva)
    slots: list[tuple[str, tuple[str, ...]] | None] = []
    i = 0
    while i < len(units):
        unit = units[i]
        if unit == "c" and i + 1 < len(units) and units[i + 1] in GALLOWS:
            slots.append((unit + units[i + 1], (units[i + 1],)))
            i += 2
            continue
        if unit in BENCH_GALLOWS:
            slots.append((unit, (unit[1],)))
        elif unit == "sh" and sh_bench:
            slots.append((unit, sh_letters))
        elif unit == "ch" and not bench_e:
            slots.append((unit, ()))
        else:
            slots.append(None)
        i += 1
    return slots


CANON = Alphabet()
RS_HOOK = Alphabet(rs_hook=True)


def units(eva: str, alphabet: Alphabet = CANON) -> Units:
    return alphabet.units(eva)
