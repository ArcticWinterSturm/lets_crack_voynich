"""
Cuts by count: a beak set on the row picks an item, a number of its signs is copied. The test of one place (f66r, line
5, I290) and the line below it, his pages, and the same on the wheel dealt.

Question  Does a procedure in which a letter sets a beak on a sign of the row, the beak picks the item of ring 1, 3 or
          4 that lies there, and a NUMBER of that item's signs is copied (not what a thread cuts) write line 5 of f66r
          (qokeeody qokeody qokeody qokar ...) with one standing of the wheel, the same procedure the line below it,
          and more of his pages than on a wheel whose items are dealt among places of their own length?
Who said  RemoteFox, 24 Nov 2026 (the wheel agent's chat): "to krajeni trochu posira to ze kdyz to obkreslis, coz musis,
          ptze nebudes krajet knizku ... tak to neobkreslis presne. takze se nejspis nekraji niti, ale pocitanim
          pismen"; "myslim si ze vstup je nejak natoceni zobacku, pravdepodobne na kole 2. do toho jsou zamichany
          disky. nevim co udelas uprostred"; the same day: "hypotezy se mi libi, zkus to pak rovnou".
          The wheel agent (24 Nov 2026, her hypothesis): a copy keeps which item lies over which sign of the row and
          how many signs it has, not where a thread cuts it; a word is 2 to 4 pieces, one a letter; the first letter
          a head, the last a tail, a middle one either.
          Agent (axes, none his): the wheel 12|3|4 of round_trip_prefix's `two` (the letter turns its disc until a
          mark lies on its sign of the row, the other disc holds the state), its marks and knives, `near`; the
          letter's place one of 17 (a fixed quarter) or of 68 (the quarter by the letter); the count `<n>` constant
          per role, or counted on the row (box.wheel.dialing, Row: as many signs as signs of the row lie under the
          item from its start up to the beak, or from the beak to its end); one turn of the holding disc a line.
Member    dial | hold | P<cut> | M<cut> | Z<cut> | q<quarters>; a cut is round_trip_prefix.Cut's name
          `r<ring>.<place>.<kind>.<ring cut>`. P writes the first letter of a word, a head kind (dialing.BY_COUNT's
          first and droplast, whole, firstrow) out of ring 1 by the dial's mark or ring 3 by the mark of the disc
          ring 3 is not on; M every middle letter, any kind; Z the last letter, a tail kind (last, dropfirst, whole,
          lastrow); M and Z by the dial's mark on ring 1 or the other turning ring, or by the hold's mark on the dial's
          ring. A word is P+Z, P+M+Z or P+M+M+Z. q4: the letter's place is its sign in quarter 4; q1234 any of its
          four signs (the reader sees the place).
Anchor    a member belongs to the family when it writes qokeeody and qokeody at one turn (I290: one standing for the
          first four words of line 5); `anchor` lists them and scores lines 5 and 6, each line its best turn.
Pages     the best members by lines 5 and 6 over his four pages (box.sources.read_pages, f66r as he read it on paper):
          the share of words written, each line its best turn.
Null      `--matched SEED`: the same code on the wheel dealt (box.wheel.dealt_items, matched: every item without a
          mark lands on the place of another item with as many signs); the anchor and the pages as on the wheel.
Thread    (the controller's brief of 24 Nov 2026) a count and a thread cut the same out of an item whose signs stand as
          far apart as the row's (qokar over o l d r of quarter 4: a sign a place) and differ only on items of
          another pitch (oteeody: seven signs under not quite four places). Every member has a thread counterpart:
          the same knives, P's kind `head`, Z's `tail`, M's `head` for a head kind and `tail` for a tail kind
          (dialing.HEAD, TAIL: from the item's start to the sign under the line, from it to the end), `whole` kept;
          the words only the count writes and only the thread writes are counted, and `show` says of every piece
          whether the thread cuts it too.
Endings   (the same brief) the lines of f66r whose words end in -eody (the wheel has oteeody) and in -edy (no item
          ends so) are told apart: `show` runs lines 50 to 55 (ZL's numbers; line 54 is I290's), `anchor` counts the
          words of his pages ending in -eody and in -edy that a member writes. Nothing fills -edy.
Merges    nothing: a word is compared as written (EVA, ch and sh a sign each); a bench with a gallows is a sign off
          the wheel, so a word holding one is never written.
Not built the q prefix as a mark or a jump (round_trip_prefix's q axis), rules that move the turn inside a line, n from
          the item itself (a table), an empty piece, the battery: this is the test of one place and of the line
          below it, before a family.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py anchor --disc 3 --quarters 1234
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py --matched 1 anchor --disc 3 --quarters 1234
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py show "r3.18|r4.1|Pr3.18.first3.1|Mr3.18.last4.4|Zr3.18.last4.4|q1234"
"""

from __future__ import annotations

import sys
import time
import argparse
import functools
import itertools
import collections
from dataclasses import dataclass

from box import report
from box import sources
from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from box.wheel import dealt_items
from bruteforcers.short_programs import round_trip_prefix as rp

ANCHOR = ("qokeeody", "qokeody")
LINES = ("f66r.54", "f66r.55")
SHOWN_LINES = ("f66r.50", "f66r.51", "f66r.52", "f66r.53", "f66r.54", "f66r.55")
ENDINGS = ("eody", "edy")
THREAD_OF = {"whole": "whole", dialing.FIRST_ROW: dialing.HEAD, dialing.LAST_ROW: dialing.TAIL}
PARTS = (2, 3, 4)
TURNS = 68
QUARTER = 17
HEADS = ("whole", *(f"first{n}" for n in range(1, dialing.COUNT_MOST + 1)), *(f"droplast{n}" for n in range(1, dialing.COUNT_MOST + 1)), dialing.FIRST_ROW)
TAILS = ("whole", *(f"last{n}" for n in range(1, dialing.COUNT_MOST + 1)), *(f"dropfirst{n}" for n in range(1, dialing.COUNT_MOST + 1)), dialing.LAST_ROW)
EITHER = tuple(dict.fromkeys(HEADS + TAILS))
QUARTER_CHOICES = {"4": (4,), "1234": (1, 2, 3, 4)}
SHOWN = 15
PAGES_SCORED = 20


def main() -> None:
    args = parse_args()
    if args.matched is not None:
        dealt_items.install(args.matched, matched=True)
    {"anchor": anchor, "show": show}[args.command](args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--matched", type=int, help="the wheel dealt among places of items as long (box.wheel.dealt_items) with this seed")
    commands = parser.add_subparsers(dest="command", required=True)
    anchored = commands.add_parser("anchor", help="the members that write qokeeody and qokeody at one turn; lines 5 and 6; his pages")
    anchored.add_argument("--disc", type=int, choices=rp.LETTER_DISCS, required=True, help="the ring whose disc the letter turns")
    anchored.add_argument("--quarters", choices=tuple(QUARTER_CHOICES), required=True)
    shower = commands.add_parser("show", help="lines 5 and 6 as a member writes them, word by word")
    shower.add_argument("member")
    return parser.parse_args()


def anchor(args: argparse.Namespace) -> None:
    """Command anchor (module, Anchor and Pages)."""
    began = time.time()
    lines = text_lines()
    five, six = (lines_named(lines, locus) for locus in LINES)
    quarters = QUARTER_CHOICES[args.quarters]
    print(sources.banner(sources.pages(only=frozenset({"f66r"}))), flush=True)
    print(f"wheel: {'dealt, matched, seed ' + str(args.matched) if args.matched is not None else 'as drawn'}; letter's disc ring {args.disc}; quarters {args.quarters}", flush=True)
    pairs = list(itertools.product(rp.disc_markers(args.disc), rp.disc_markers(other_disc(args.disc))))
    progress = report.Progress(report.job_name(), total=len(pairs), part="anchor", unit="pair")
    scored = []
    for dial, hold in pairs:
        for member in anchored_members(rp.marker_id(dial), rp.marker_id(hold), quarters):
            got = member.writes(five + six)
            scored.append((best_turn(got, five)[0], best_turn(got, six)[0], member))
        progress.advance(1, rp.marker_id(dial))
    progress.finish()
    scored.sort(key=lambda row: (-(row[0] + row[1]), -row[1], row[2].name))
    print(f"{len(scored)} members write qokeeody and qokeody at one turn; {time.time() - began:.0f} s", flush=True)
    by_score = collections.Counter((five_n, six_n) for five_n, six_n, _ in scored)
    print(f"words of line 5 / of line 6 (of {len(five)} / {len(six)}), each line its best turn: members")
    print("  " + ", ".join(f"{a}/{b}: {n}" for (a, b), n in sorted(by_score.items(), reverse=True)))
    by_family = collections.Counter(member.counting() for _, _, member in scored)
    print("by how P / M / Z count: " + ", ".join(f"{key} {n}" for key, n in sorted(by_family.items())))
    threads = sum(bool(anchor_turns(member.threaded())) for _, _, member in scored)
    print(f"of them {threads} have a thread counterpart (module, Thread) that writes both at one turn too")
    page_lines = [line for line in lines if line]
    endings = {ending: sum(ending_of(word) == ending for line in page_lines for word in line) for ending in ENDINGS}
    print(
        f"the best {min(PAGES_SCORED, len(scored))} over his pages ({len(page_lines)} lines, {sum(len(line) for line in page_lines)} words, "
        f"{endings['eody']} end in -eody, {endings['edy']} in -edy), each line its best turn; the share, -eody and -edy written, "
        "the thread counterpart's share, words only the count writes / only the thread writes:"
    )
    for five_n, six_n, member in scored[:PAGES_SCORED]:
        count = written_tokens(member, page_lines)
        thread = written_tokens(member.threaded(), page_lines)
        tokens = [(word, a, b) for line, got, other in zip(page_lines, count, thread) for word, a, b in zip(line, got, other)]
        share = sum(a for _, a, _ in tokens) / len(tokens)
        ends = {ending: sum(a for word, a, _ in tokens if ending_of(word) == ending) for ending in ENDINGS}
        only = (sum(a and not b for _, a, b in tokens), sum(b and not a for _, a, b in tokens))
        print(
            f"  {five_n}/{len(five)} {six_n}/{len(six)} pages {share:.3f} (-eody {ends['eody']}, -edy {ends['edy']}); "
            f"thread {sum(b for _, _, b in tokens) / len(tokens):.3f}; only count {only[0]}, only thread {only[1]}  {member.name}",
            flush=True,
        )


def ending_of(word: str) -> str | None:
    """-eody, -edy (not -eody) or neither."""
    if word.endswith("eody"):
        return "eody"
    return "edy" if word.endswith("edy") else None


def anchor_turns(member: Member) -> int:
    got = member.writes(list(ANCHOR))
    return got[ANCHOR[0]] & got[ANCHOR[1]]


def written_tokens(member: Member, lines: list[list[str]]) -> list[list[bool]]:
    """Per line the words the member writes at the line's best turn (the first best)."""
    got = member.writes(list({word for line in lines for word in line}))
    out = []
    for line in lines:
        turn = max(range(TURNS), key=lambda t: sum(bool(got[word] >> t & 1) for word in line))
        out.append([bool(got[word] >> turn & 1) for word in line])
    return out


def text_lines() -> list[list[str]]:
    """His pages as lines of written words, f66r as he read it on paper (box.sources.f66r, `paper`)."""
    out = []
    for page in sources.read_pages():
        found = sources.f66r.lines("paper") if page == "f66r" else sources.pages(only=frozenset({page})).lines()
        out += [[word.written for word in line if word.written] for line in found]
    return out


def lines_named(lines: list[list[str]], locus: str) -> list[str]:
    (found,) = [[word.written for word in line] for line in sources.f66r.lines("paper") if line and line[0].locus == locus]
    return found


def other_disc(disc: int) -> int:
    return rp.REST_RINGS[0] if disc == rp.REST_RINGS[1] else rp.REST_RINGS[1]


def anchored_members(dial: str, hold: str, quarters: tuple[int, ...]) -> list[Member]:
    """The members of a dial and a hold that write both words of ANCHOR at one turn (module, Anchor)."""
    disc = rp.marker_of(dial).ring
    third = hold if disc == 3 else dial
    firsts = [f"{dial}.{kind}.1" for kind in HEADS] + [f"{third}.{kind}.3" for kind in HEADS]
    knives = ((dial, other_disc(disc)), (hold, disc), (dial, rp.PREFIX_RING))
    middles = [f"{blade}.{kind}.{ring}" for blade, ring in knives for kind in EITHER]
    lasts = [f"{blade}.{kind}.{ring}" for blade, ring in knives for kind in TAILS]
    ways: list[dict[tuple[str, str | None, str], int]] = []
    for word in ANCHOR:
        found: dict[tuple[str, str | None, str], int] = collections.defaultdict(int)
        for split in splits(word):
            for first, last in itertools.product(firsts, lasts):
                both = masks(first, dial, hold, quarters).get(split[0], 0) & masks(last, dial, hold, quarters).get(split[-1], 0)
                if not both:
                    continue
                if len(split) == 2:
                    found[(first, None, last)] |= both
                    continue
                for middle in middles:
                    m = both
                    for piece in split[1:-1]:
                        m &= masks(middle, dial, hold, quarters).get(piece, 0)
                    if m:
                        found[(first, middle, last)] |= m
        ways.append(found)

    def turns_of(found: dict, first: str, middle: str, last: str) -> int:
        return found.get((first, middle, last), 0) | found.get((first, None, last), 0)

    keys = {(first, last) for found in ways for first, _, last in found}
    out = []
    for first, last in sorted(keys):
        named = {middle for found in ways for f, middle, z in found if (f, z) == (first, last) and middle is not None}
        loose = all((first, None, last) in found for found in ways)
        for middle in sorted(set(middles) if loose else named):
            if turns_of(ways[0], first, middle, last) & turns_of(ways[1], first, middle, last):
                out.append(Member(dial, hold, first, middle, last, quarters))
    return out


def splits(word: str) -> list[tuple[str, ...]]:
    return [one for parts in PARTS for one in split_in(word, parts)]


def split_in(word: str, parts: int) -> list[tuple[str, ...]]:
    if parts == 1:
        return [(word,)]
    return [(word[:k],) + rest for k in range(1, len(word)) for rest in split_in(word[k:], parts - 1)]


@functools.cache
def masks(name: str, dial: str, hold: str, quarters: tuple[int, ...]) -> dict[str, int]:
    """Per piece a cut writes, the turns (bits of 68) at which some letter's place writes it."""
    out: dict[str, int] = collections.defaultdict(int)
    for turn, row in enumerate(strings(name, dial, hold, quarters)):
        for piece in row:
            if piece:
                out[piece] |= 1 << turn
    return dict(out)


@functools.cache
def strings(name: str, dial: str, hold: str, quarters: tuple[int, ...]) -> tuple[tuple[str, ...], ...]:
    """[68 turns][17 places of each quarter] the piece a cut writes as EVA, '' where it cuts nothing."""
    pieces = rp.world().universe.pieces
    rows = [[] for _ in range(TURNS)]
    for quarter in quarters:
        cells = rp.role_cells(rp.Cut.named(name), quarter, rp.marker_of(dial), rp.marker_of(hold), True)
        for turn, row in enumerate(cells.tolist()):
            rows[turn] += ["".join(pieces[x]) if x >= 0 else "" for x in row]
    return tuple(tuple(row) for row in rows)


def best_turn(got: dict[str, int], line: list[str]) -> tuple[int, int]:
    """The most words of a line one turn writes, and the first such turn."""
    words, turn = max((sum(bool(got[word] >> turn & 1) for word in line), -turn) for turn in range(TURNS))
    return words, -turn


def show(args: argparse.Namespace) -> None:
    """Command show: lines 5 and 6 as the member writes them at each line's best turn, word by word, in signs of the row."""
    member = Member.named(args.member)
    print(sources.banner(sources.pages(only=frozenset({"f66r"}))), flush=True)
    print(f"member {member.name}", flush=True)
    print(member.describe(), flush=True)
    print(f"thread counterpart {member.threaded().name}", flush=True)
    lines = text_lines()
    for locus in SHOWN_LINES:
        line = lines_named(lines, locus)
        got = member.writes(line)
        threaded = member.threaded().writes(line)
        written, best = best_turn(got, line)
        thread_written, thread_turn = best_turn(threaded, line)
        print(f"\n{locus}: {' '.join(line)}  (-eody {sum(ending_of(w) == 'eody' for w in line)}, -edy {sum(ending_of(w) == 'edy' for w in line)})")
        print(f"  the hold {rp.marker_of(member.hold).describe()} on {place_name(best)}: {written} of {len(line)} words; the thread counterpart at its best turn {thread_written}")
        for word in line:
            ways = member.ways(word, best)
            thread_too = "the thread writes it too" if threaded[word] >> thread_turn & 1 else "the thread does not write it"
            if not ways:
                print(f"  {word}: not written ({thread_too}); {member.breaks(word, best)}")
                continue
            print(f"  {word}: {len(ways)} way(s); {thread_too}")
            for way in ways[:3]:
                print("    " + " + ".join(member.tell(role, piece, place, best) for role, piece, place in way))


def place_name(place: int) -> str:
    """A place of the row in signs: `d of quarter 4`."""
    return f"{row_signs()[place]} of quarter {place // QUARTER + 1}"


@functools.cache
def row_signs() -> tuple[str, ...]:
    return tuple(atom.text.replace("@", "").replace(";", "") for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms)


@dataclass(frozen=True)
class Member:
    """A member (module, Member): the dial and the hold, the cuts of the three roles, the quarters of the letter's place."""

    dial: str
    hold: str
    first: str
    middle: str
    last: str
    quarters: tuple[int, ...]

    @property
    def name(self) -> str:
        return f"{self.dial}|{self.hold}|P{self.first}|M{self.middle}|Z{self.last}|q{''.join(map(str, self.quarters))}"

    @classmethod
    def named(cls, name: str) -> Member:
        """
        The member of a name.

        Raises:
            ValueError: Another shape, or a cut round_trip_prefix.Cut does not take.
        """
        parts = name.split("|")
        if len(parts) != 6 or [part[0] for part in parts[2:]] != ["P", "M", "Z", "q"]:
            raise ValueError(f"a member is dial|hold|P<cut>|M<cut>|Z<cut>|q<quarters>, not {name!r}")
        for one in parts[2:5]:
            rp.Cut.named(one[1:])
        return cls(parts[0], parts[1], parts[2][1:], parts[3][1:], parts[4][1:], tuple(int(q) for q in parts[5][1:]))

    def counting(self) -> str:
        return "/".join("row" if "row" in one else "count" for one in (self.first, self.middle, self.last))

    def threaded(self) -> Member:
        """The thread counterpart (module, Thread): the same knives, each kind as the thread cuts on its side."""

        def thread_of(name: str, side: str) -> str:
            marker, place, kind, ring = name.split(".")
            if kind in THREAD_OF:
                kind = THREAD_OF[kind]
            elif side == "either":
                kind = dialing.HEAD if kind in HEADS else dialing.TAIL
            else:
                kind = side
            return f"{marker}.{place}.{kind}.{ring}"

        return Member(self.dial, self.hold, thread_of(self.first, dialing.HEAD), thread_of(self.middle, "either"), thread_of(self.last, dialing.TAIL), self.quarters)

    def writes(self, words: list[str]) -> dict[str, int]:
        """Per word the turns (bits of 68) at which some letters write it."""
        first, middle, last = (masks(one, self.dial, self.hold, self.quarters) for one in (self.first, self.middle, self.last))
        out = {}
        for word in words:
            got = 0
            for split in splits(word):
                m = first.get(split[0], 0) & last.get(split[-1], 0)
                for piece in split[1:-1]:
                    m &= middle.get(piece, 0)
                got |= m
            out[word] = got
        return out

    def ways(self, word: str, turn: int) -> list[tuple[tuple[str, str, int], ...]]:
        """Every way the member writes a word at a turn: per letter its role, its piece and its place of the row."""
        tables = {role: strings(one, self.dial, self.hold, self.quarters)[turn] for role, one in (("P", self.first), ("M", self.middle), ("Z", self.last))}
        out = []
        for split in splits(word):
            roles = ("P",) + ("M",) * (len(split) - 2) + ("Z",)
            options = [[k for k, piece in enumerate(tables[role]) if piece == want] for role, want in zip(roles, split)]
            for places in itertools.product(*options):
                out.append(tuple((role, piece, self.place(k)) for role, piece, k in zip(roles, split, places)))
        return out

    def place(self, k: int) -> int:
        """A column of strings() as the place of the row the letter's dial lies on."""
        return (self.quarters[k // QUARTER] - 1) * QUARTER + k % QUARTER

    def breaks(self, word: str, turn: int) -> str:
        """Where a word not written breaks at a turn: the longest start the first letter and middle ones write."""
        tables = {role: set(strings(one, self.dial, self.hold, self.quarters)[turn]) - {""} for role, one in (("P", self.first), ("M", self.middle))}
        starts = [piece for piece in tables["P"] if word.startswith(piece)]
        if not starts:
            return f"no first letter starts it (P writes {', '.join(sorted(tables['P'])[:12])} ...)"
        longest = max(starts, key=len)
        grown = True
        while grown:
            grown = False
            for piece in tables["M"]:
                if word.startswith(longest + piece) and len(longest + piece) < len(word):
                    longest, grown = longest + piece, True
                    break
        return f"{longest} is written, nothing of Z then writes {word[len(longest):]}"

    def tell(self, role: str, piece: str, place: int, turn: int) -> str:
        """A letter in words: its role, the beak's place, the item the line meets, the count, the piece."""
        name = {"P": self.first, "M": self.middle, "Z": self.last}[role]
        one = rp.Cut.named(name)
        crossing = self.crossing(one, place, turn)
        item = "".join(atom.text for atom in crossing.atoms) if crossing.item is not None else "a gap"
        rule = cut.Rule(cut.SIGN, cut.SKIP)
        sides = {"P": (dialing.HEAD,), "Z": (dialing.TAIL,), "M": (dialing.HEAD, dialing.TAIL)}[role]
        threads = {"".join(dialing.piece_of(crossing, side, rule) or ()) for side in sides}
        thread = "thread too" if piece in threads else f"thread {'/'.join(sorted(threads))}"
        return f"{piece} ({role}: letter on {place_name(place)}; {one.kind} of {item} r{one.ring}:{crossing.place}; {thread})"

    def crossing(self, one: rp.Cut, place: int, turn: int) -> cut.Crossing:
        """What the cut's line meets with the dial on a place and the hold on a turn (round_trip_prefix.role_cells' geometry)."""
        dial, hold = rp.marker_of(self.dial), rp.marker_of(self.hold)

        def set_by(ring: int) -> tuple[knife.Marker | None, int]:
            if ring == dial.ring:
                return dial, place
            if ring == hold.ring:
                return hold, turn
            return None, 0

        marker_dial, row = set_by(one.marker.ring)
        ring_dial, column = set_by(one.ring)
        return dialing.crossed(knife.Knife(one.marker, one.ring), marker_dial, ring_dial, cut.SIGN, True)[row][column]

    def describe(self) -> str:
        dial, hold = rp.marker_of(self.dial), rp.marker_of(self.hold)
        quarters = "its sign in quarter 4" if self.quarters == (4,) else "any of its four signs"
        return (
            f"a letter turns ring {dial.ring} until {dial.describe()} lies on {quarters} of the row; {hold.describe()} holds ring {hold.ring} on one place a line; "
            f"first letter {rp.Cut.named(self.first).describe()}, middle {rp.Cut.named(self.middle).describe()}, last {rp.Cut.named(self.last).describe()}"
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
