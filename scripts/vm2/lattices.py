"""
VM2, layer 3: the envelope as a mode of input, the alphabet profile `wheel`, and the language's weights (README.md
beside this file, "Obálka jako vstup").

Envelope  RemoteFox 1 Nov 2026: "tohle by měl být další mód vstupu" (the envelope, remotefox/remotefox_analyza_
          obalka.md): every word of the manuscript decomposed in advance into pieces that stand on the wheel
          (box.wheel.envelope: every spelling of the word, every reading of its units), instead of the old way of
          generating the program's piece forward and comparing it with the word. Here it is the inverse table of
          READ: a word is a small graph of its readings (a chain of its units per spelling, every unit with its
          readings side by side, so twelve readings of sh cost twelve short branches, not twelve copies of the
          word), a span of the graph is a row of W, and W of a view is finite only where the cell's piece is the
          span's letters (or one letter off, with the scribe's error on). The spans are the pieces of the envelope
          on the program's output rings and the runs of neighbouring marks of layer 1 (`r{k}.*.joined`; the
          envelope keeps pieces inside one item, RemoteFox 1 Nov: "chce to umět obě možnosti 'dol' i tři
          samostatné znaky"); no boundary falls inside a ligature (an option of the envelope that is joined).
Profile   `wheel` (T139, RemoteFox 1 Nov 2026: "na kole jsou tak je řešit nebudeme a nebudou to ee a tak"; 9 Nov:
          "nechci cth nadále rozkládat na ete a tak podobně"): sh and ch are signs of the wheel, one letter each, as
          layer 1 cuts the wheel; a bench gallows (cth ...) is one letter as written, which no piece of the wheel
          holds, so its word is read only by a slip (bench_units adds what a bench view writes, see
          chains_of_spellings); the a family is spelled by its glyphs (a piece may end inside it); r / s, k / t, p / f
          apart. `wheel_before_9nov` (a bench gallows the canon e X e, the opener or a ligature) and `bench` (the
          canon before 1 Nov: ch = e e, sh the bench with s r d y) are the envelope's other modes, kept to reproduce
          their runs and `bench` as the negative control; the legacy profile stays legacy.py's.
Weights   W is log2: 0 for an exact piece, minus the human cost of the view (HumanCost, layer 4, off by default),
          minus the error's cost for a piece one letter off or read in an error twin view (Errors, layer 4); the
          letters' start and bigram from box.plaintext.latin17 (Latin, the plant text held out); a slip (the word
          read as k unseen letters, k = its fewest pieces) costs slip_cost bits, or is off.
"""

from __future__ import annotations

import json
import hashlib
import functools
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from vm2 import core
from box.wheel import envelope
from box.plaintext import latin17
from box.sources.manuscript import Word

Letters = tuple[str, ...]
Option = tuple[Letters, bool]
Unit = tuple[Option, ...]
Chain = tuple[Unit, ...]
Form = tuple[Letters, frozenset]
RINGS = (1, 3, 4)
PROFILES = envelope.MODES
PROFILE_SWITCHES = {
    "sh ch": "signs of the wheel, one letter each (T139)",
    "bench gallows": "one letter as written, off the wheel (box.wheel.envelope wheel mode, 9 Nov)",
    "a family": "spelled by its glyphs, a cut inside it allowed",
    "apart": "r s, k t, p f",
    "runs": "layer 1's runs of neighbouring marks read joined and separate",
    "envelope": envelope.MODE,
}
PROFILE = ("wheel", hashlib.sha256(json.dumps(PROFILE_SWITCHES, sort_keys=True).encode()).hexdigest())
DEFAULT_SLIP_COST = -30.0
MAX_PUT = 3


@dataclass(frozen=True)
class HumanCost:
    """
    Layer 4: what a piece costs a human, in bits off W (RemoteFox 1 Nov 2026: "pro nás lidi je relativně drahé
    matchovat random části slov ... kde je sh vidím hned"; "cena pro člověka je váha, ne filtr"). A cut (the view's
    piece before or after the line) is dear, a run read joined a little, a single sign cheapest, a whole item cheap.
    """

    cut: float = 3.0
    joined: float = 1.0
    sign: float = 0.0
    whole: float = 0.5

    def of(self, view: str, piece: Letters) -> float:
        if len(piece) == 1:
            return self.sign
        if ".before" in view or ".after" in view:
            return self.cut
        if ".joined" in view:
            return self.joined
        return self.whole


@dataclass(frozen=True)
class Errors:
    """
    Layer 4: the scribe's local errors at a cost in bits: a piece written one letter off (substitution, W's
    tolerance; off when Errors is not given), and a piece read in an error twin view `.err` (the program's CHOOSE:
    the pointer slipped one sign; a twin view always costs `slip`, Errors given or not). indels: also a piece with
    one letter more or one letter less (a unit written in or left out) at the cost of a substitution. protected: letters
    whose count the tolerance never takes for an error (no substitution from or to them, no unit of them in or out;
    RemoteFox 3 Nov 2026: the count of e and i is the cipher's, not the scribe's slip).
    """

    substitution: float = 8.0
    slip: float = 6.0
    indels: bool = False
    protected: tuple[str, ...] = ()


@dataclass
class Built:
    """A lattice and what people need to read it: the rows' letters, per word its chains, the profile."""

    lattice: core.Lattice
    rows: list[Letters]
    chains: list[list[Chain]]
    profile: tuple[str, str] = PROFILE

    def span_letters(self, word: int, a: int, b: int, view: int, col: int) -> Letters:
        """The letters a span [a, b) of a word stands for: the row whose weight in the view's column is best."""
        lat = self.lattice
        ty = int(lat.word_type[word])
        best, out = -np.inf, ()
        for sp in range(int(lat.span_off[ty]), int(lat.span_off[ty + 1])):
            if int(lat.span_a[sp]) != a or int(lat.span_b[sp]) != b:
                continue
            row = int(lat.span_row[sp])
            w = lat.logW[int(lat.view_w_off[view]) + row * int(lat.view_ncols[view]) + col]
            if w > best:
                best, out = w, self.rows[row]
        return out

    def describe(self) -> str:
        lat = self.lattice
        return f"{len(lat.word_type)} words, {len(lat.type_len)} types, {len(self.rows)} rows, at most {int(lat.type_len.max())} nodes a word; W {lat.logW.nbytes:,} B"


def normal(letters: Letters) -> Letters:
    """Envelope letters in the world's names: a numbered sign (private use) as `@172;`."""
    return tuple(
        f"@{ord(x) - envelope.PRIVATE_USE};" if len(x) == 1 and ord(x) >= envelope.PRIVATE_USE else x for x in letters
    )


def chains_of(word: Word, profile: str = "wheel", bench_units: bool = False) -> list[Chain]:
    """A manuscript word as its chains (one per spelling)."""
    return chains_of_spellings(word.variants, profile, bench_units)


def chains_of_spellings(spellings: tuple[str, ...], profile: str = "wheel", bench_units: bool = False) -> list[Chain]:
    """
    Every spelling (EVA) as a chain of its units, every unit with its readings in the profile (the envelope's
    unit_options); bench_units adds to a bench gallows (cth, or ct) its reading `[X]` (what the bench views of
    vm2.views write: the hypothesis that a bench is written by a view of its own, off by default).

    Raises:
        ValueError: An unknown profile.
    """
    if profile not in PROFILES:
        raise ValueError(f"profile is one of {PROFILES}, not {profile!r}")

    out: list[Chain] = []
    for spelling in spellings:
        chain = []
        for options in envelope.unit_options(spelling, profile):
            unit: dict[Option, None] = {}
            for o in options:
                unit[(normal(tuple(envelope.spell(o.signs)[0])), o.joined)] = None
            if bench_units:
                for o in options:
                    if o.reading.startswith(envelope.CANON_READING):
                        gallows = next(x for x in o.signs if x != "e")
                        unit[((f"[{gallows}]",), False)] = None
                    elif len(o.signs) == 1 and envelope.BENCH_UNIT.fullmatch(o.signs[0]):
                        unit[((f"[{o.signs[0][1]}]",), False)] = None
            chain.append(tuple(unit))
        out.append(tuple(chain))
    return list(dict.fromkeys(out))


def chain_of_units(units: Letters) -> Chain:
    """Units as written (a plant's word in the world's units): one reading each."""
    return tuple((((u,), False),) for u in units)


def chain_of_form(form: Form) -> Chain:
    """A flat variant (letters, joined spans) as a chain: a joined span one unit that keeps its letters together."""
    letters, joined = form
    starts = {a: b for a, b in joined}
    chain, at = [], 0
    while at < len(letters):
        end = starts.get(at)
        if end is not None:
            chain.append(((letters[at:end], True),))
            at = end
        else:
            chain.append((((letters[at],), False),))
            at += 1
    return tuple(chain)


@functools.cache
def envelope_pieces(rings: tuple[int, ...] = RINGS) -> frozenset[Letters]:
    return frozenset(normal(piece) for piece in envelope.index(envelope.MODE, rings))


@functools.cache
def language(held_out: str = latin17.PLANT_TEXT) -> latin17.LatinModel:
    """The Latin model over the 17 letters of the row, the plant text held out (cached)."""
    return latin17.LatinModel.trained(held_out)


def build(
    words: list,
    world: core.World,
    pieces: str = "envelope",
    rings: tuple[int, ...] = RINGS,
    cost: HumanCost | None = None,
    errors: Errors | None = None,
    slip_cost: float | None = DEFAULT_SLIP_COST,
    model: latin17.LatinModel | None = None,
    word_inputs: list[tuple[int, ...]] | None = None,
    endings: list[list[Letters]] | None = None,
    one_piece: bool = False,
) -> Built:
    """
    The lattice of the words for the world's views. A word is a list of chains (chains_of), or a list of flat
    forms (letters, joined spans). pieces "envelope": a span is a piece the envelope finds on the output rings or a
    run of layer 1 (see the module); "world": any span that is a piece of the world (the plants, written in the
    world's units). word_inputs: per word the inputs of its WORD block. endings: per word the tails its WORD block
    may put (a way each: the letters end before the tail, WORD must PUT the tail's units, at most 3). one_piece: the
    letters of a word are one piece (layer 4, the word as one step): only spans from the start to an end.

    Raises:
        ValueError: A word with more than core.MAXNODE nodes, more than 64 views, an unknown kind of pieces.
    """
    if pieces not in ("envelope", "world"):
        raise ValueError(f"pieces is envelope or world, not {pieces!r}")
    if len(world.names) > 64:
        raise ValueError(f"{len(world.names)} views, a row's views are a 64-bit mask")

    model = model or language()
    n_cores = len(world.core_off) - 1
    piece_of = [world.piece(c) for c in range(n_cores)]
    allowed = set(piece_of)
    if pieces == "envelope":
        runs = {piece_of[c] for v, name in enumerate(world.names) if ".joined" in name for c in cores_of(world, v)}
        allowed = (envelope_pieces(rings) | runs) & allowed
    near = (
        {p: q for p, q in substitutions(piece_of, errors.indels, frozenset(errors.protected)).items() if p in allowed}
        if errors
        else {}
    )
    spans_allowed = frozenset(allowed | {q for found in near.values() for q in found})
    prefixes = frozenset(p[:k] for p in spans_allowed for k in range(1, len(p) + 1))
    unit_id = {u: k for k, u in enumerate(world.units)}

    rows: dict[Letters, int] = {}
    types: dict[tuple, int] = {}
    span_off, span_a, span_b, span_row, type_len, slip_k = [0], [], [], [], [], []
    word_type, kept = [], []
    way_inputs: list[list[tuple[int, ...]]] = []
    way_end, way_tail, way_ntail = [], [], []
    for t, word in enumerate(words):
        chains = tuple(c if is_chain(c) else chain_of_form(c) for c in word)
        inputs = tuple(word_inputs[t]) if word_inputs is not None else ()
        tails = tuple(tail for tail in (endings[t] if endings is not None else ()) if 0 < len(tail) <= MAX_PUT)
        key = (chains, inputs, tails)
        if key in types:
            word_type.append(types[key])
            continue

        g = Graph.of(chains)
        if g.end > core.MAXNODE:
            raise ValueError(f"word {t}: {g.end} nodes, at most {core.MAXNODE}")
        ways = [(g.end, ())] + [
            (start, tuple(unit_id[u] for u in tail)) for tail in tails for start in g.tail_starts(tail)[:1]
        ]
        spans = g.spans(spans_allowed, prefixes)
        if one_piece:
            ends = {end for end, _ in ways}
            spans = [(a, b, piece) for a, b, piece in spans if a == 0 and b in ends]
        types[key] = len(type_len)
        word_type.append(types[key])
        kept.append(list(chains))
        type_len.append(g.end)
        slip_k.append(max(1, g.fewest(spans)) if slip_cost is not None else 0)
        way_inputs.append([inputs] * len(ways))
        for end, tail in ways:
            way_end.append(end)
            way_ntail.append(len(tail))
            way_tail.append(list(tail) + [0] * (MAX_PUT - len(tail)))
        for a, b, letters in sorted(spans):
            span_a.append(a)
            span_b.append(b)
            span_row.append(rows.setdefault(letters, len(rows)))
        span_off.append(len(span_a))

    n_views = len(world.names)
    n_rows = max(1, len(rows))
    logW = np.full((n_views, n_rows, n_cores), -np.inf, dtype=np.float32)
    for v, name in enumerate(world.names):
        for c in cores_of(world, v):
            p = piece_of[c]
            base = -(cost.of(name, p) if cost else 0.0) - ((errors or Errors()).slip if name.endswith(".err") else 0.0)
            if p in rows:
                logW[v, rows[p], c] = base
            for q in near.get(p, ()):
                if q in rows:
                    logW[v, rows[q], c] = max(logW[v, rows[q], c], base - errors.substitution)
    row_views = np.zeros(n_rows, dtype=np.uint64)
    for v in range(n_views):
        row_views[np.isfinite(logW[v]).any(axis=1)] |= np.uint64(1 << v)
    lattice = core.Lattice(
        log_start=model.unigram,
        log_bigram=model.bigram.reshape(-1),
        slip_cost=slip_cost if slip_cost is not None else -np.inf,
        word_type=np.array(word_type),
        type_len=np.array(type_len),
        span_off=np.array(span_off),
        span_a=np.array(span_a),
        span_b=np.array(span_b),
        span_row=np.array(span_row),
        row_views=row_views,
        view_ncols=np.full(n_views, n_cores),
        view_w_off=np.arange(n_views) * (n_rows * n_cores),
        logW=logW.reshape(-1),
        slip_k=np.array(slip_k),
        way_off=np.concatenate([[0], np.cumsum([len(w) for w in way_inputs])]),
        way_end=np.array(way_end),
        way_ntail=np.array(way_ntail),
        way_tail=np.array(way_tail or [[0] * MAX_PUT]),
        way_inputs=way_inputs,
    )
    return Built(lattice, list(rows), kept, PROFILE)


def is_chain(word) -> bool:
    return not (len(word) == 2 and isinstance(word[1], frozenset))


def cores_of(world: core.World, view: int) -> list[int]:
    """The pieces a view can write (its cells that meet an item)."""
    lo, hi = int(world.view_cell_off[view]), int(world.view_cell_off[view + 1])
    cols = world.cell_col[lo:hi]
    return np.unique(world.pick_core[lo:hi][cols >= 0]).tolist()


@dataclass
class Graph:
    """
    A word's readings as a graph of letters: node 0 the start, `end` the end (the highest node, so every edge goes
    forward); per chain its unit boundaries and every reading's inner nodes; `inner` the nodes inside a ligature
    (no piece starts or ends there).
    """

    edges: dict[int, list[tuple[int, str]]]
    back: dict[int, list[tuple[int, str]]]
    end: int
    inner: set[int] = field(default_factory=set)

    @classmethod
    def of(cls, chains: tuple[Chain, ...]) -> Graph:
        edges: dict[int, list[tuple[int, str]]] = {}
        back: dict[int, list[tuple[int, str]]] = {}
        inner: set[int] = set()
        pending: list[tuple[int, str, int | None]] = []
        count = 1
        for chain in chains:
            at = 0
            for k, unit in enumerate(chain):
                into_stop = []
                for letters, joined in unit:
                    here = at
                    for letter in letters[:-1]:
                        nxt, count = count, count + 1
                        if joined:
                            inner.add(nxt)
                        pending.append((here, letter, nxt))
                        here = nxt
                    into_stop.append((here, letters[-1]))
                stop = None
                if k < len(chain) - 1:
                    stop, count = count, count + 1
                pending += [(here, letter, stop) for here, letter in into_stop]
                at = stop
        end = count
        for a, letter, b in pending:
            b = end if b is None else b
            edges.setdefault(a, []).append((b, letter))
            back.setdefault(b, []).append((a, letter))
        return cls(edges, back, end, inner)

    def spans(self, allowed: frozenset[Letters], prefixes: frozenset[Letters]) -> list[tuple[int, int, Letters]]:
        """Every (a, b, letters) path whose letters are an allowed piece, a and b no inner nodes."""
        found: set[tuple[int, int, Letters]] = set()
        for a in range(self.end):
            if a in self.inner or a not in self.edges:
                continue
            stack = [(a, ())]
            while stack:
                at, letters = stack.pop()
                for b, letter in self.edges.get(at, ()):
                    piece = letters + (letter,)
                    if piece not in prefixes:
                        continue
                    if piece in allowed and b not in self.inner:
                        found.add((a, b, piece))
                    if b != self.end:
                        stack.append((b, piece))
        return sorted(found)

    def tail_starts(self, tail: Letters) -> list[int]:
        """The nodes from which the tail's letters lead to the end (a word may end in that tail)."""
        at = {self.end}
        for letter in reversed(tail):
            at = {a for b in at for a, x in self.back.get(b, ()) if x == letter}
        return sorted(a for a in at if a not in self.inner and a != 0)

    def fewest(self, spans: list[tuple[int, int, Letters]]) -> int:
        """The fewest pieces from the start to the end, or half the shortest reading when there is no way."""
        least = {0: 0}
        for a, b, _ in sorted(spans):
            if a in least:
                least[b] = min(least.get(b, 1 << 30), least[a] + 1)
        if self.end in least:
            return least[self.end]
        return max(1, self.shortest() // 2)

    def shortest(self) -> int:
        dist = {0: 0}
        for a in range(self.end):
            if a in dist:
                for b, _ in self.edges.get(a, ()):
                    dist[b] = min(dist.get(b, 1 << 30), dist[a] + 1)
        return dist.get(self.end, 2)


def substitutions(
    pieces: list[Letters], indels: bool = False, protected: frozenset[str] = frozenset()
) -> dict[Letters, set[Letters]]:
    """
    Per piece of the world the pieces one letter off (same length, one letter replaced by a letter of the world); indels:
    also one letter of the world put in anywhere or one letter left out (never all of them). No letter of `protected`
    is replaced, put in or left out.
    """
    alphabet = sorted({u for p in pieces for u in p} - protected)
    out: dict[Letters, set[Letters]] = {}
    for p in set(pieces):
        found = set()
        for i, x in enumerate(p):
            if x in protected:
                continue
            for y in alphabet:
                if y != x:
                    found.add(p[:i] + (y,) + p[i + 1 :])
            if indels and len(p) > 1:
                found.add(p[:i] + p[i + 1 :])
        if indels:
            for i in range(len(p) + 1):
                for y in alphabet:
                    found.add(p[:i] + (y,) + p[i:])
        found.discard(p)
        out[p] = found
    return out
