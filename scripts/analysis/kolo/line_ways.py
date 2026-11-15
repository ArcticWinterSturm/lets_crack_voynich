"""
The lines of a page as rows of ways: every way the wheel of three discs writes each word, and what is left of them
once neighbouring words must be written with at most one disc turned between them. Built on box.wheel.ways.

RemoteFox 10 Nov 2026: "idealne bych chtel nejaky constrain solver nebo napady jak eliminovat moznosti az ti zbydou jen
ty co je videt ze se v textu pouzivaji"; "r 5 nebude nahoda, je to specificke chovani ... naopak to chce najit nastaveni
rotaci takove, kdy ti to bude vychazet i u dalsich radku".

Question  No program is chosen. A word is one to --most pieces of the rings, all cut at one standing of the wheel;
          between two words at most one of the --turning discs turns. Which ways are left, which words have a single
          way (they say where the wheel stood), where does a row break?
Measure   wirings: per wiring (the disc whose mark cuts each of rings 1 to 4) the ways before and after, the words no
          way writes, the words with one way, the breaks. read: one wiring line by line: every word with its ways
          before and after, `//` where the row breaks in front of it, `~word` no way writes; the ways left of a word
          with at most --show of them, each with what lies under its cuts at one standing left.
          benches: every bench with a gallows of the pages, with the ways left in front of it and behind it.
          misses: every member no way writes, with what would make it written: one piece more, one sign of it left
          out (the first, the last, one inside), two neighbouring signs changed over. Counted by what helps.
Bench     a bench with a gallows (ckh, cth, cph, cfh) is not on the wheel. RemoteFox 10 Nov 2026: "mozna je to
          oznaceni skoku na jiny kvadrant v prstenci 2, mozna je to skok na jiny prstence, mozna je to nastaveni
          prstencu nekam jinam". It is taken as an order, not as a piece: the word is written by what stands in front
          of the bench and what stands behind it, each at its own standing, and the wheel is set anew at the bench
          (`[cth]` in the reading). --no-benches reads the old way: a word with a bench has no way.
Heads     --heads q,ch: a member no way writes that begins with one of these signs is two members of the row, the
          head and what stands behind it, each at its own standing, with at most one disc turned between them as
          between two words (`word:q word:otchdy`). Nothing else is loosened. RemoteFox 28 Oct 2026: `q` is a jump
          to `qokar`. heads: every such word with the discs that can have turned between its head and the rest.
          A head alone holds one lead of the wheel only, so by itself the joint binds little: what counts is what
          the row around it leaves.
Orders    orders --order q: the sign at the start of a word taken as an order, not as a piece (RemoteFox 28 Oct
          2026: `q` is a jump to `qokar`; 10 Nov 2026: "urcite se nenastavuji na uhel, ale na znak"): it sets the
          mark of one ring on one sign of the wheel (a dial, box.wheel.ways), and what stands behind it, up to the
          first bench, is written with the wheel so set. Every sign of every ring is tried as the dial: how many
          of the words are written at it. Null by the same code: for every rest another word of as many signs
          that begins as the rest does (of as many signs alone when there is none; a short word is written at
          most dials), drawn --draws times, each draw with its own best dial. An order to one place gives the rests one dial
          that other words do not have; a best dial no better than theirs says the rests share no place.
Autokey   autokey --order q --key last: the dial changes from word to word (RemoteFox 10 Nov 2026: "autokey ala
          nastavim disk na posledni pismeno predchoziho slova"): the mark of one ring lies on a sign of the text
          the word before ends with (--key first: begins with), on any such sign of the ring, and the rest of
          the word behind the order sign, up to the first bench, is written with the wheel so set (--order "":
          every word, the whole of it). Per ring: how many words are so written. Null by the same code: the
          same keys dealt anew among the same words (--draws), so the words and the count of every key stay
          and only who stands before whom is lost. Beside it the best single sign set for all the words: a
          key that does no better than one sign held says nothing. The first word of a line has no key.
Layouts   layouts: the same row of ways under every layout of three discs (--layouts), every rule for the sign
          under the mark (--unders) and every wiring: which of them write the lines given at all. The
          layout 12|3|4 and the wiring are assumptions of the solver, not RemoteFox's word.
Never     never: the members no way writes under any layout, rule and wiring (--layouts, --unders), each with
          what would write it and under how many of the combinations: one piece more, one sign left out, two
          neighbouring signs changed over. RemoteFox 11 Nov 2026: "pokud slova nejdou napsat nikdy, neco
          nechapeme na zpusobu jak se to kolo pouziva". A list of places to look at, not a verdict.
Stepped   stepped --signs ch,sh: a word with one of these signs inside is two stretches, what stands in front
          of the sign and what stands behind it (the sign itself not written from the wheel, as a bench; with
          --keep-sign the sign begins the second stretch), each written at its own standing, and between the
          two one disc turns by a step that is the same for all the words. Per disc: how many words are
          written at each turn (a grid of half a degree), the turns that write most. Null by the same code:
          the second stretches dealt anew among the words, each deal with its own best turn. A fixed step
          shows as one turn that writes more words than the best turn of the deals.
Left out  left_out --signs ch,sh,k,e,o,d,l --read-as e,o,k,y: for every sign by itself the words that have it
          inside: how many a way writes whole, how many with the sign left out and the rest read as one
          word, how many as two stretches at one standing, how many with the sign read as each of --read-as
          (`e+e` is two signs). A sign the wheel copies like the others loses little when left out; a sign
          that is not copied from the wheel leaves an ordinary word behind. The same code for every sign,
          so the other signs are the measure for the one asked about; a shorter word is easier to write.
Taken     taken --signs ch,sh,k,t,e,o,d: the sign is copied from the wheel like any other (RemoteFox 11 Nov 2026:
          "jsou na kole, tak proste imho se z kola berou ne?"). For every sign by itself the words that have
          it inside: written whole at one standing; else as two stretches, each at its own standing, the
          wheel turned right in front of the sign or right behind it. For each of the three the items of the
          wheel the piece with the sign is copied from, and the discs that alone make the turn. The same code
          for every sign, so the other signs are the measure. A reading: two stretches of --most pieces each
          write most words, what counts is the side the sign goes with and the items that give it.
Between   --between: a ring also gives what stands between the marks of its two other discs, a piece out of the
          middle of an item (box.wheel.ways, Between). For wirings, read, dealt, misses, taken, left_out and
          the other commands of one wiring; layouts and never read without it.
Chain     chain --key last --stretches 3 --most 1: an autokey inside the word. A word is two to --stretches
          stretches, each of at most --most pieces at one standing; the first stands anywhere, every next is
          written with the mark of one ring on a sign with the text of the sign written last (--key first: of
          the sign the stretch begins with, RemoteFox 10 Nov 2026: "zobacek ... nastavis na pismeno co chces
          zasifrovat"). Per ring the words so written, apart for the words no way writes at one standing and
          for the others. --key under: of the sign that lay under the mark when the piece before was cut
          and was left out (one piece a stretch). Nulls by the same code: the key changed word by word to a
          sign drawn as often as the keys themselves come (this one keeps how many places a key has), and the key sign changed by a permutation of the signs drawn
          anew (--draws), so the key is still a function of the sign but not the sign itself; beside it the
          best single sign held for every stretch.
Turns     turns: the words no way writes at one standing as two stretches with one disc turned between them, cut
          anywhere: per disc how many words each turn of a grid of half a degree writes, and where the turns a
          man would make stand among all turns (one to four signs of the row either way, a quarter, a half;
          RemoteFox: "po ctvrtkach a pulkach, nebo po znacich"). The other turns are the null for those; for the best turn the null is its like over --draws deals, the second
          stretch of every word taken from another word of as many signs. Turns nearer to none than four
          degrees are left out of the best: the words were chosen as not written at one standing, the deals not.
On        --on: the sign the mark of a ring lies on is a piece by itself (box.wheel.ways, On); for the same commands
          as --between.
Marks     marks: what the marks lie on while a word is written. For every member of a line with ways left, the mark
          of every disc on every ring of another disc: the sign it lies on, when every standing left agrees
          on one sign (`d1>r2:d` is the mark of disc 1 on d of ring 2). Then per mark and ring how many
          members are so read, the signs read by how often, and how often two neighbours in a line read the
          same sign. What is left of the ways already asks that neighbours differ by one disc at most,
          so the share of neighbours reading the same sign stands beside the same share over --draws texts
          dealt anew (dealt): which disc turns between two words is a thing of the text only above those.
Gain      gain --on [--on-signs ch,sh] | --between --signs ch,sh,k,t,e: what the further kinds of piece add. The
          lines read without them and with them; then for every sign by itself the words that have it inside:
          written whole at one standing without and with, and in how many of the newly written the new kind of
          piece is that sign itself; some of the newly written, each with one way. The same code for every
          sign, so the other signs are the measure.
Beaks     beaks --mark-discs 1,2: every special sign of these discs is a mark at once (knife.SPECIAL), standing
          apart as drawn, so a ring is cut at several places together. How many words are written at one
          standing with one mark a disc and with all of them, apart for the words one mark does not write.
          Null by the same code: as many marks on signs of the same disc drawn among its other signs
          (--draws). Marks that are drawn where they are for the cutting write more than marks anywhere.
Moved     moved --table: a table of pairs of neighbouring words (tab-separated, columns first, second, kind, where,
          with a column deal when the words were dealt anew; lines with # skipped), as analysis.kolo.small_steps
          writes it. For every pair: is there a way of the first word and a way of the second of the same parts
          that differ in one piece only, the wheel coming from the one to the other with one disc turned at most?
          Counted by kind of change and by the ring of the piece that changed; `one sign` when the two pieces
          differ by a single sign at the cut. Per deal the same, as mean and range.
Null      dealt: the words of every page dealt anew over the places of that page, the lines keeping their lengths
          (box.control.streams, --draws), read by the same code; the same counts beside those of the text. It says
          whether the breaks and the pinned words come from the order of the words or from the words alone. The
          other commands are readings, not verdicts. The count of ways depends on --most and on the rule.
Through   through --bench-as bare,e+sign: the bench read through instead of as an order. RemoteFox 14 Nov 2026:
          "tohle jsem myslel jestli nedelaj teda ty lavice, ze najednou vezmes okal"; "doslova z toho muzes zpetne
          precist natoceni prstencu". The word with a bench is one member of the row, written whole from the
          wheel: the bench as its gallows alone (bare: ckh is k) or as e and the gallows (e+sign: ckh is e k),
          so the wheel is not set anew there and the row says what it did. Every pair of neighbours both
          written, by kind (one of them has a bench; else one has a bare gallows; else other): does the row
          hold between them or break. Null by the same code: the words of every page dealt anew (--draws),
          which keeps the words and loses who stands beside whom. Then every word with a bench with its
          neighbours, `==` where the row holds, `//` where it breaks, `~word` no way writes, and the ways
          left of it. A listing to read the turns back from, not a verdict.
Steps     steps --bench-as bare --pinned 3: how far the wheel turns between two neighbours. RemoteFox 10 Nov 2026:
          "kolo nebo neco se mezitim pohlo, ale jen malinko"; 14 Nov 2026: "v textu by melo byt videt zvatlani po
          jinych slovech ... ale mel by to byt stejny mechanismus". The benches read through as for `through`.
          For every pair of neighbours both written the smallest turn of one of the --turning discs, the others
          standing, that takes the wheel from a standing that writes the first to one that writes the second
          (ways.steps; 0 when one standing writes both, `none` when no single disc does it). Per kind of pair
          the share of pairs within 0, 1, 2 and 4 signs of the row (360 / 68 degrees), the text beside the
          pages dealt anew (--draws). The same for the pairs whose two words have at most --pinned ways each,
          where the standing is known and not chosen, and those pairs of the text one by one with the disc
          and the turn. A word of many ways is written at most standings, so over all pairs the measure is
          full; what can tell is the pinned pairs, and they are few.
Settings  settings --bench-as bare --pinned 3: the setting of the wheel read back from a word by itself. RemoteFox
          14 Nov 2026: "doslova z toho muzes zpetne precist natoceni prstencu". Every word of at most --pinned
          ways, no neighbour binding it: the signs the marks lie on where all its ways agree, and every way
          with the item each piece is cut from. Sorted by the ends of the words, so words that end alike and
          begin otherwise stand together: is the shared end cut from one item at one setting? A listing.
Limits    the fewest pieces are not preferred: a word of two pieces is also tried as three. A word the wheel does not
          write breaks the row and unbinds its neighbours. The ways are by ring and kind of piece; a piece that
          stands at several places of a ring is one way with several standings.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py wirings --pages f66r > results/2026-11-10_line_ways/wirings_f66r_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py read --pages f66r --wiring 1,2,2,0 --lines f66r.53,f66r.54,f66r.55
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py benches --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 > results/2026-11-10_line_ways/benches_four_pages_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py through --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 > results/2026-11-14_bench_through/through_four_pages_run.txt
"""

from __future__ import annotations

import sys
import random
from pathlib import Path
import argparse
import functools
import itertools
import collections
import dataclasses
from dataclasses import dataclass
from collections.abc import Iterator
from collections.abc import Callable

from box import sources
from box.wheel import cut
from box.wheel import arcs
from box.wheel import ways
from box.wheel import knife
from box.control import streams
from analysis.kolo.knife_sieve import Text
from analysis.kolo.knife_sieve import SEED
from analysis.kolo.knife_sieve import BENCHES

LAYOUT = "12|3|4"
SHOW = 3
FIRST = "the first"
LAST = "the last"
INSIDE = "an inner"
ANYWHERE = -1
KEYS = {"last": -1, "first": 0}
LAYOUTS = "1|2|34,1|23|4,12|3|4"
GRID = 0.5
APART = 4.0
WHOLE_MOST = 3
UNDER = "under"
CHAIN_KEYS = {"last": "written last", "first": "it begins with", UNDER: "left under the mark of the piece before"}
ROW = 68
HUMAN = {**{f"{count:+d} signs of the row": count * 360 / ROW for count in (1, 2, 3, 4, -1, -2, -3, -4)}, "a quarter": 90.0, "a quarter back": -90.0, "a half": 180.0}
TAKEN = ("at one standing", "turned in front of the sign", "turned behind the sign")
GALLOWS = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
BENCH_AS = {"bare": ("{}",), "e+sign": ("e", "{}"), "e+sign+e": ("e", "{}", "e")}
BENCH = "bench"
BARE = "bare gallows"
OTHER = "other"
OFF = "off the wheel"
ROW_SIGN = 360 / ROW
WITHIN = (0, 1, 2, 4)
NO_TURN = 999.0


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=not args.no_benches)
    names = [name.strip() for name in args.lines.split(",") if name.strip()] or text.names
    heads = frozenset(sign.strip() for sign in args.heads.split(",") if sign.strip())
    turning = tuple(int(one) for one in args.turning.split(","))
    rule = cut.Rule(cut.SIGN, args.under)
    on_signs = frozenset(sign.strip() for sign in args.on_signs.split(",")) if args.on_signs else None
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(
        f"discs {args.layouts if args.command in ('layouts', 'never') else args.layout}, the sign under the mark: {args.unders if args.command in ('layouts', 'never') else args.under}; a word of at most {args.most} pieces of at least {args.min_piece} sign(s); discs that turn: {', '.join(map(str, turning))}; heads: {', '.join(sorted(heads)) or 'none'}; pieces between two marks: {'yes' if args.between else 'no'}; the sign under the mark as a piece: {(args.on_signs or 'yes') if args.on else 'no'}; {len(names)} lines"
    )

    if args.command == "wirings":
        for wiring in ways.wirings(args.layout):
            print(describe_wiring(wiring, [read(ways.Wired(args.layout, wiring, rule, args.min_piece, args.between, args.on, on_signs), text, name, args.most, turning, heads) for name in names]))
    if args.command == "layouts":
        for shown in layouts_of(text, names, args.layouts.split(","), args.unders.split(","), args.most, turning, heads, args.min_piece):
            print(shown, flush=True)
    if args.command == "stepped":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        rngs = [streams.rng(SEED, "line_ways", "stepped", args.pages, args.signs, args.keep_sign, draw) for draw in range(args.draws)]
        print(describe_stepped(wired, text, tuple(sign.strip() for sign in args.signs.split(",")), args.keep_sign, args.most, rngs, args.show))
    if args.command == "chain":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        rngs = [streams.rng(SEED, "line_ways", "chain", args.pages, args.key, draw) for draw in range(args.draws)]
        print(describe_chain(wired, text, args.key, args.most, args.stretches, rngs))
    if args.command == "turns":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        print(describe_turns(wired, text, args.most, args.show, [streams.rng(SEED, "line_ways", "turns", args.pages, draw) for draw in range(args.draws)]))
    if args.command == "taken":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        print(describe_taken(wired, text, [sign.strip() for sign in args.signs.split(",")], args.most, args.show))
    if args.command == "left_out":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        print(describe_left_out(wired, text, [sign.strip() for sign in args.signs.split(",")], [tuple(one.strip().split("+")) for one in args.read_as.split(",") if one.strip()], args.most, args.show))
    if args.command == "never":
        print(describe_never(text, names, args.layouts.split(","), args.unders.split(","), args.most, args.min_piece))
    if args.command == "autokey":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        rngs = [streams.rng(SEED, "line_ways", "autokey", args.pages, args.order, args.key, draw) for draw in range(args.draws)]
        print(describe_autokey(wired, text, args.order, args.key, args.most, rngs))
    if args.command == "orders":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        print(describe_orders(wired, text, args.order, args.most, [streams.rng(SEED, "line_ways", "orders", args.pages, args.order, draw) for draw in range(args.draws)], args.show))
    if args.command == "moved":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        print(describe_moved(wired, text, [row for name in args.table.split(",") for row in pairs_of(Path(name).read_text().splitlines())], args.most, turning))
    if args.command == "dealt":
        wiring = tuple(int(one) for one in args.wiring.split(","))
        wired = ways.Wired(args.layout, wiring, rule, args.min_piece, args.between, args.on, on_signs)
        print("text      " + describe_wiring(wiring, [read(wired, text, name, args.most, turning, heads) for name in names]))
        for draw in range(args.draws):
            mixed = dealt(text, streams.rng(SEED, "line_ways", "dealt", args.pages, draw))
            print(f"dealt {draw:3d} " + describe_wiring(wiring, [read(wired, mixed, name, args.most, turning, heads) for name in names]))
    if args.command == "misses":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        print(describe_misses(wired, [read(wired, text, name, args.most, turning, heads) for name in names], args.most))
    if args.command == "beaks":
        rngs = [streams.rng(SEED, "line_ways", "beaks", args.pages, args.mark_discs, draw) for draw in range(args.draws)]
        print(describe_beaks(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, text, tuple(int(one) for one in args.mark_discs.split(",")), args.most, rngs))
    if args.command == "gain":
        wiring = tuple(int(one) for one in args.wiring.split(","))
        plain = ways.Wired(args.layout, wiring, rule, args.min_piece)
        wired = ways.Wired(args.layout, wiring, rule, args.min_piece, args.between, args.on, on_signs)
        for name, one in (("without", plain), ("with   ", wired)):
            print(f"{name} " + describe_wiring(wiring, [read(one, text, line, args.most, turning, heads) for line in names]), flush=True)
        print(describe_gain(plain, wired, text, [sign.strip() for sign in args.signs.split(",")], args.most, args.show))
    if args.command == "marks":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        mixed = [dealt(text, streams.rng(SEED, "line_ways", "marks", args.pages, draw)) for draw in range(args.draws)]
        print(describe_marks(wired, [read(wired, text, name, args.most, turning, heads) for name in names], args.show, [[read(wired, one, name, args.most, turning, heads) for name in names] for one in mixed]))
    if args.command == "through":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        for how in (one.strip() for one in args.bench_as.split(",")):
            rngs = [streams.rng(SEED, "line_ways", "through", args.pages, how, draw) for draw in range(args.draws)]
            print()
            print(describe_through(wired, Text.of(pages, benches=True), names, how, args.most, turning, rngs, args.show), flush=True)
    if args.command == "steps":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        for how in (one.strip() for one in args.bench_as.split(",")):
            rngs = [streams.rng(SEED, "line_ways", "steps", args.pages, how, draw) for draw in range(args.draws)]
            print()
            print(describe_steps(wired, Text.of(pages, benches=True), names, how, args.most, turning, args.pinned, rngs), flush=True)
    if args.command == "settings":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece, args.between, args.on, on_signs)
        for how in (one.strip() for one in args.bench_as.split(",")):
            print()
            print(describe_settings(wired, Text.of(pages, benches=True), names, how, args.most, args.pinned), flush=True)
    if args.command in ("read", "benches", "heads"):
        wiring = tuple(int(one) for one in args.wiring.split(","))
        wired = ways.Wired(args.layout, wiring, rule, args.min_piece, args.between, args.on, on_signs)
        found = [read(wired, text, name, args.most, turning, heads) for name in names]
        print(describe_wiring(wiring, found))
        describe = {"read": describe_line, "benches": describe_benches, "heads": describe_heads}[args.command]
        for line in found:
            shown = describe(wired, line, args.show)
            if shown:
                print()
                print(shown)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("command", choices=("wirings", "read", "benches", "misses", "heads", "dealt", "moved", "orders", "autokey", "layouts", "never", "stepped", "left_out", "taken", "chain", "turns", "marks", "gain", "beaks", "through", "steps", "settings"))
    parser.add_argument("--pages", default="f66r", help="pages in his reading (box.sources), comma-separated")
    parser.add_argument("--lines", default="", help="lines to read (f66r.54,f66r.55); all of the pages when empty")
    parser.add_argument("--layout", default=LAYOUT, help="a wheel of three discs")
    parser.add_argument("--wiring", default="1,2,2,0", help="read: the disc whose mark cuts rings 1, 2, 3, 4")
    parser.add_argument("--under", default=cut.SKIP, help="where the sign under the mark goes (box.wheel.cut)")
    parser.add_argument("--most", type=int, default=3, help="the most pieces a word may have")
    parser.add_argument("--min-piece", type=int, default=1, help="the fewest signs a piece may have")
    parser.add_argument("--turning", default=",".join(map(str, knife.TURNING)), help="the discs that may turn between two words")
    parser.add_argument("--show", type=int, default=SHOW, help="read: the ways left of a word are shown when there are at most so many")
    parser.add_argument("--heads", default="", help="signs that may stand at the start of a word at a standing of their own (q,ch)")
    parser.add_argument("--order", default="q", help="orders: the sign at the start of a word taken as an order")
    parser.add_argument("--key", default="last", choices=(*sorted(KEYS), UNDER), help="autokey: which sign of the word before is the key; chain: also under, the sign left under the mark")
    parser.add_argument("--layouts", default=LAYOUTS, help="layouts: the layouts of three discs, comma-separated")
    parser.add_argument("--unders", default=",".join(cut.UNDERS), help="layouts: the rules for the sign under the mark, comma-separated")
    parser.add_argument("--signs", default="ch,sh", help="stepped: the signs inside a word at which the wheel steps")
    parser.add_argument("--read-as", default="", help="left_out: what the sign is read as instead, comma-separated; e+e is two signs")
    parser.add_argument("--keep-sign", action="store_true", help="stepped: the sign begins the second stretch instead of standing off the wheel")
    parser.add_argument("--table", default="", help="moved: the tables of pairs of neighbouring words, comma-separated")
    parser.add_argument("--draws", type=int, default=20, help="dealt: how many times the words are dealt anew")
    parser.add_argument("--stretches", type=int, default=3, help="chain: the most stretches a word may have")
    parser.add_argument("--on", action="store_true", help="the sign the mark of a ring lies on is a piece too, by itself")
    parser.add_argument("--on-signs", default="", help="with --on: only these signs are a piece when a mark lies on them (ch,sh); every sign when empty")
    parser.add_argument("--mark-discs", default="1,2", help="beaks: the discs whose special signs are all marks at once")
    parser.add_argument("--between", action="store_true", help="a ring also gives the pieces between the marks of its two other discs (out of the middle of an item)")
    parser.add_argument("--no-benches", action="store_true", help="a word with a bench has no way (the reading before benches were orders)")
    parser.add_argument("--pinned", type=int, default=3, help="steps: a word is pinned when it has at most so many ways")
    parser.add_argument("--bench-as", default="bare,e+sign", help=f"through: what a bench is read as, comma-separated ({', '.join(BENCH_AS)})")
    return parser.parse_args()


def read(wired: ways.Wired, text: Text, name: str, most: int, turning: tuple[int, ...], heads: frozenset[str] = frozenset()) -> Line:
    """
    One line of the text as a row of ways with what is left of them. A word with benches is as many members of the
    row as it has stretches between them, the wheel set anew at every bench. A member no way writes that begins
    with one of `heads` is two members, the head and the rest, bound like two words.

    Raises:
        ValueError: A line the text does not have, or spellings of a word that disagree on its benches.
    """
    if name not in text.names:
        raise ValueError(f"no line {name}: the text has {text.names[0]} to {text.names[-1]}")

    shown, rows, benches, spelled, parted = [], [], [], [], []

    def add(label: str, found: list[ways.Way], bench: str, spellings: tuple[knife.Letters, ...], behind_head: bool = False) -> None:
        shown.append(label)
        rows.append(found)
        benches.append(bench)
        spelled.append(spellings)
        parted.append(behind_head)

    for token in text.lines[text.names.index(name)]:
        spellings = text.types[text.type_of[token]]
        if not spellings:
            add(text.words[token], [], "", ())
            continue

        cut_up = {tuple(sign for sign in spelling if sign in BENCHES) for spelling in spellings}
        if len(cut_up) != 1:
            raise ValueError(f"{name} {text.words[token]}: its spellings disagree on the benches")
        stretches = [stretched(spelling) for spelling in spellings]
        waiting = ""
        for at in range(len(stretches[0])):
            if at:
                waiting = next(iter(cut_up))[at - 1]
            if not stretches[0][at]:
                continue
            here = tuple(found[at] for found in stretches)
            found = [way for letters in here for way in wired.ways(letters, most)]
            head = "" if found else headed(here, heads)
            if head:
                rest = tuple(letters[1:] for letters in here)
                add(f"{text.words[token]}:{head}", wired.ways((head,), most), waiting, ((head,),))
                add(f"{text.words[token]}:{''.join(rest[0])}", [way for letters in rest for way in wired.ways(letters, most)], "", rest, True)
            else:
                add(text.words[token] if len(stretches[0]) == 1 else f"{text.words[token]}:{''.join(here[0])}", found, waiting, here)
            waiting = ""
        if waiting:
            add(f"{text.words[token]}:", [], waiting, ())
    kept, breaks = ways.left(rows, turning, frozenset(index for index, bench in enumerate(benches) if bench))
    return Line(name, shown, rows, kept, breaks, benches, spelled, parted)


def describe_orders(wired: ways.Wired, text: Text, order: str, most: int, rngs: list[random.Random], show: int) -> str:
    """
    The words that begin with the order sign, their rests written with the mark set on one dial: the count per dial,
    beside the best dial of as many other words that begin as the rests do (one draw for every rng).
    """
    dials = wired.dials()
    rests, others = behind(text, order)
    alike: dict[tuple[str, int], list[tuple[knife.Letters, ...]]] = collections.defaultdict(list)
    as_long: dict[int, list[tuple[knife.Letters, ...]]] = collections.defaultdict(list)
    for stretch in others:
        alike[(stretch[0][0], len(stretch[0]))].append(stretch)
        as_long[len(stretch[0])].append(stretch)
    known: dict[tuple[knife.Letters, ...], frozenset[int]] = {}

    def set_on(spellings: tuple[knife.Letters, ...]) -> frozenset[int]:
        if spellings not in known:
            found = [way for letters in spellings for way in wired.ways(letters, most)]
            known[spellings] = frozenset([ANYWHERE] if found else []) | frozenset(at for at, dial in enumerate(dials) if ways.set_at(found, dial.stand))
        return known[spellings]

    def counted(group: list[tuple[knife.Letters, ...]]) -> collections.Counter:
        return collections.Counter(at for spellings in group for at in set_on(spellings))

    def beside(at: int) -> str:
        found = [one[at] for one in drawn]
        return f"{counts[at]:5d}" + (f" | {sum(found) / len(found):5.1f} {min(found):3d}-{max(found):<3d}" if found else "") + f"  {dials[at].describe()}"

    counts = counted([rest for _, rest in rests])
    ranked = sorted((at for at in counts if at != ANYWHERE), key=lambda at: (-counts[at], at))
    drawn = [counted([rng.choice(alike.get((rest[0][0], len(rest[0]))) or as_long.get(len(rest[0])) or others) for _, rest in rests]) for rng in rngs]
    matched = sum((rest[0][0], len(rest[0])) in alike for _, rest in rests)
    out = [f"order {order}: {len(rests)} words begin with it and go on; the rest is written at some standing {counts[ANYWHERE]}; {len(dials)} dials"]
    if ranked:
        middle = sorted(counts[at] for at in range(len(dials)))[len(dials) // 2]
        out.append(f"   the rests written with the mark set on one dial: the best {counts[ranked[0]]} ({dials[ranked[0]].describe()}), the middle dial {middle}")
    if drawn:
        free = [one[ANYWHERE] for one in drawn]
        best = [max((count for at, count in one.items() if at != ANYWHERE), default=0) for one in drawn]
        out.append(
            f"   as many other words, each of as many signs as its rest and beginning as it does ({matched} of {len(rests)}; else of as many signs), {len(drawn)} draws: written at some standing {sum(free) / len(free):.1f} ({min(free)}-{max(free)}); "
            f"their best dial {sum(best) / len(best):.1f} ({min(best)}-{max(best)})"
        )
    out += ["", "   the dials that write most rests (the rests | the same dial over the draws, mean and range):"]
    out += [f"   {beside(at)}" for at in ranked[: max(show, 1) * 5]]
    home = [at for at, dial in enumerate(dials) if order in dial.item]
    if home:
        out += ["", f"   the dials on the items that have {order}:"]
        out += [f"   {beside(at)}" for at in home]
    if ranked:
        written = collections.Counter(text.words[token] for token, rest in rests if ranked[0] in set_on(rest))
        missed = collections.Counter(text.words[token] for token, rest in rests if ranked[0] not in set_on(rest))
        said = lambda found: ", ".join(f"{word} {count}x" if count > 1 else word for word, count in found.most_common()) or "-"
        out += ["", f"   at the best dial written: {said(written)}", f"   at the best dial not written: {said(missed)}"]
    return "\n".join(out)


def behind(text: Text, order: str) -> tuple[list[tuple[int, tuple[knife.Letters, ...]]], list[tuple[knife.Letters, ...]]]:
    """
    The words that begin with the order sign, each as its token and the spellings of what stands behind the sign up
    to the first bench; and the other words, each as its spellings up to its first bench.
    """
    rests = []
    others = []
    for token in (token for line in text.lines for token in line):
        stretch = tuple(dict.fromkeys(stretched(spelling)[0] for spelling in text.types[text.type_of[token]]))
        if not stretch or not all(stretch):
            continue

        begins = {letters[0] for letters in stretch}
        rest = tuple(dict.fromkeys(letters[1:] for letters in stretch if len(letters) > 1))
        if begins == {order} and rest:
            rests.append((token, rest))
        if order not in begins:
            others.append(stretch)
    return rests, others


def describe_autokey(wired: ways.Wired, text: Text, order: str, key: str, most: int, rngs: list[random.Random]) -> str:
    """
    The words written with the mark of a ring on the key sign of the word before, per ring, beside the same keys
    dealt anew among the words (one deal for every rng) and beside the best single sign held for all the words.
    """
    pairs = keyed(text, order, key)
    signs = sorted({sign for pair in pairs for sign in pair.keys})
    dials = {(ring, sign): wired.dial_of(ring, sign) for ring in cut.ROUND_RINGS for sign in signs}
    known: dict[tuple[tuple[knife.Letters, ...], int], frozenset[str]] = {}

    def written_on(rest: tuple[knife.Letters, ...], ring: int) -> frozenset[str]:
        if (rest, ring) not in known:
            found = [way for letters in rest for way in wired.ways(letters, most)]
            known[(rest, ring)] = frozenset(sign for sign in signs if dials[(ring, sign)] and ways.set_at(found, dials[(ring, sign)]))
        return known[(rest, ring)]

    def hits(ring: int, keys: list[frozenset[str]]) -> int:
        return sum(bool(one & written_on(pair.rest, ring)) for pair, one in zip(pairs, keys))

    own = [pair.keys for pair in pairs]
    deals = [rng.sample(own, len(own)) for rng in rngs]
    free = sum(any(wired.ways(letters, most) for letters in pair.rest) for pair in pairs)
    out = [f"autokey: order {order or 'none (the whole word)'}, key the {key} sign of the word before: {len(pairs)} words with a word before them in the line; written at some standing {free}"]
    for ring, marked in zip(cut.ROUND_RINGS, wired.wiring):
        found = [hits(ring, keys) for keys in deals]
        held = {sign: sum(sign in written_on(pair.rest, ring) for pair in pairs) for sign in signs}
        best = max(signs, key=lambda sign: (held[sign], sign), default="")
        off = sum(not any(dials[(ring, sign)] for sign in pair.keys) for pair in pairs)
        out += [
            "",
            f"   the mark of disc {marked} on ring {ring}: written {hits(ring, own)}"
            + (f" | the keys dealt anew {sum(found) / len(found):.1f} ({min(found)}-{max(found)})" if found else "")
            + (f"; one sign held for all: {held[best]} ({best})" if best else "")
            + f"; the key is not on the ring {off}",
            "      key: words with it, of them written; of all the words the mark on it writes",
        ]
        for sign in signs:
            with_key = [pair for pair in pairs if sign in pair.keys]
            out.append(f"      {sign:8s} {len(with_key):4d} {sum(sign in written_on(pair.rest, ring) for pair in with_key):4d}   {held[sign]:4d}" + ("" if dials[(ring, sign)] else "   not on the ring"))
        shown = collections.Counter(f"{pair.before}>{pair.word}" for pair in pairs if pair.keys & written_on(pair.rest, ring))
        out.append("      written: " + (", ".join(f"{one} {count}x" if count > 1 else one for one, count in shown.most_common(24)) or "-"))
    return "\n".join(out)


def keyed(text: Text, order: str, key: str) -> list[Keyed]:
    """
    Every word with a word before it in its line: the key signs of the word before (one for every spelling) and the
    spellings of what is to be written, up to the first bench: behind the order sign for the words that begin with
    it, the whole stretch of every word when `order` is empty.
    """
    out = []
    for name, line in zip(text.names, text.lines):
        for before, token in itertools.pairwise(line):
            keys = frozenset(spelling[KEYS[key]] for spelling in text.types[text.type_of[before]] if spelling)
            rest = tuple(dict.fromkeys(stretched(spelling)[0] for spelling in text.types[text.type_of[token]]))
            if not keys or not rest or not all(rest):
                continue

            if order:
                if {letters[0] for letters in rest} != {order}:
                    continue
                rest = tuple(dict.fromkeys(letters[1:] for letters in rest if len(letters) > 1))
            if rest:
                out.append(Keyed(name, text.words[before], text.words[token], keys, rest))
    return out


def layouts_of(text: Text, names: list[str], layouts: list[str], unders: list[str], most: int, turning: tuple[int, ...], heads: frozenset[str], least: int) -> Iterator[str]:
    """The lines read under every layout, every rule for the sign under the mark and every wiring, one line of counts for each."""
    for layout in layouts:
        for under in unders:
            for wiring in ways.wirings(layout):
                wired = ways.Wired(layout, wiring, cut.Rule(cut.SIGN, under), least)
                yield f"{layout} {under:7s} " + describe_wiring(wiring, [read(wired, text, name, most, turning, heads) for name in names])


def moved(wired: ways.Wired, first: tuple[knife.Letters, ...], second: tuple[knife.Letters, ...], most: int, turning: tuple[int, ...]) -> set[tuple[int, bool]]:
    """
    Every (ring, by one sign) such that a way of the first word and a way of the second have the same parts and
    differ in the one piece of that ring only, and the wheel comes from the one to the other with one disc turned
    at most. By one sign: the two pieces differ by a single sign at the end where the mark cuts.
    """
    out = set()
    after = [way for letters in second for way in wired.ways(letters, most)]
    for before in (way for letters in first for way in wired.ways(letters, most)):
        for way in after:
            differ = [at for at, (one, other) in enumerate(zip(before.pieces, way.pieces)) if one != other]
            if before.parts != way.parts or len(differ) != 1 or not any(knife.turned(knife.held((before.stand,), turning), (way.stand,)).values()):
                continue

            part = wired.parts[before.parts[differ[0]]]
            short, long = sorted((before.pieces[differ[0]], way.pieces[differ[0]]), key=len)
            by_sign = len(long) == len(short) + 1 and (long[:-1] == short if part.kind == cut.BEFORE else long[1:] == short if part.kind == cut.AFTER else False)
            out.add((part.knife.ring, by_sign))
    return out


def pairs_of(table: list[str]) -> list[dict[str, str]]:
    """The rows of a table of pairs by the names of its columns (lines with # skipped)."""
    rows = [line.split("\t") for line in table if line and not line.startswith("#")]
    return [dict(zip(rows[0], row)) for row in rows[1:]]


def describe_moved(wired: ways.Wired, text: Text, rows: list[dict[str, str]], most: int, turning: tuple[int, ...]) -> str:
    """The pairs of a table counted by kind of change and by what of the wheel makes them, the text beside the deals."""
    spelled = {text.words[token]: text.types[text.type_of[token]] for line in text.lines for token in line}
    known: dict[tuple[str, str], set[tuple[int, bool]]] = {}
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    shown = []
    for named in rows:
        pair = (named["first"], named["second"])
        if pair not in known:
            known[pair] = moved(wired, spelled.get(pair[0], ()), spelled.get(pair[1], ()), most, turning)
        change = f"{named['kind']} {named['where']}"
        deal = named.get("deal", "text")
        rings = sorted({ring for ring, _ in known[pair]})
        signs = sorted({ring for ring, by_sign in known[pair] if by_sign})
        for key in (change, "all"):
            counts[deal][(key, "pairs")] += 1
            counts[deal][(key, "one piece")] += bool(rings)
            counts[deal][(key, "one sign")] += bool(signs)
            for ring in rings:
                counts[deal][(key, f"r{ring}")] += 1
        if deal == "text":
            shown.append(
                f"   {named.get('line', ''):9s} {pair[0]:12s} {pair[1]:12s} {change:13s} "
                + (f"one piece of r{', r'.join(map(str, rings))}" + (f"; by one sign on r{', r'.join(map(str, signs))}" if signs else "") if rings else "-")
            )
    deals = [deal for deal in counts if deal != "text"]
    keys = sorted({key for found in counts.values() for key, _ in found}, key=lambda key: (key != "all", key))
    columns = ("pairs", "one piece", "one sign", "r1", "r2", "r3", "r4")
    out = [f"{len(rows)} rows, {len(deals)} deals; per kind of change: " + ", ".join(columns) + (" (text | mean of the deals, least to most)" if deals else "")]
    for key in keys:
        said = []
        for column in columns:
            one = str(counts["text"][(key, column)]) if "text" in counts else ""
            if deals:
                found = [counts[deal][(key, column)] for deal in deals]
                one += f"|{sum(found) / len(found):.1f} {min(found)}-{max(found)}"
            said.append(one)
        out.append(f"   {key:14s} " + "   ".join(said))
    return "\n".join([*out, "", *shown])


def dealt(text: Text, rng: random.Random) -> Text:
    """The same text with the words of every page dealt anew over the places of that page; the lines keep their lengths."""
    pages: dict[str, list[int]] = collections.defaultdict(list)
    for name, line in zip(text.names, text.lines):
        pages[name.split(".")[0]] += line
    for tokens in pages.values():
        rng.shuffle(tokens)
    lines = []
    for name, line in zip(text.names, text.lines):
        tokens = pages[name.split(".")[0]]
        lines.append(tokens[: len(line)])
        del tokens[: len(line)]
    return dataclasses.replace(text, lines=lines)


def headed(spellings: tuple[knife.Letters, ...], heads: frozenset[str]) -> str:
    """The head every spelling begins with and goes on behind ("" when there is none such)."""
    first = {letters[0] for letters in spellings if len(letters) > 1}
    return next(iter(first)) if len(first) == 1 and first <= heads and all(len(letters) > 1 for letters in spellings) else ""


def stretched(spelling: knife.Letters) -> list[knife.Letters]:
    """A spelling as its stretches between benches (an empty one where a bench stands at an end or beside another)."""
    out: list[list[str]] = [[]]
    for sign in spelling:
        if sign in BENCHES:
            out.append([])
            continue
        out[-1].append(sign)
    return [tuple(one) for one in out]


def describe_wiring(wiring: ways.Wiring, lines: list[Line]) -> str:
    words = sum(len(line.words) for line in lines)
    before = sum(len(row) for line in lines for row in line.rows)
    after = sum(one is not None for line in lines for kept in line.kept for one in kept)
    none = sum(not row for line in lines for row in line.rows)
    single = sum(len(row) == 1 for line in lines for row in line.rows)
    pinned = sum(sum(one is not None for one in kept) == 1 for line in lines for kept in line.kept)
    broken = sum(broke and not bench for line in lines for broke, bench in list(zip(line.breaks, line.benches))[1:])
    benches = sum(bool(bench) for line in lines for bench in line.benches)
    said = f"wiring {','.join(map(str, wiring))}: {words} members of the rows, {none} no way writes; ways {before} -> {after}; with one way {single} -> {pinned}; breaks inside lines {broken}; benches {benches}"
    heads = [(line, at) for line in lines for at, behind in enumerate(line.parted) if behind]
    if heads:
        both = sum(bool(line.rows[at - 1]) and bool(line.rows[at]) for line, at in heads)
        joined = sum(bool(line.rows[at - 1]) and bool(line.rows[at]) and not line.breaks[at] for line, at in heads)
        said += f"; words with a head {len(heads)}: head and rest both written {both}, and the wheel comes from the one to the other {joined}"
    return said


def describe_line(wired: ways.Wired, line: Line, show: int) -> str:
    out = []
    head = []
    for at, (word, row, kept, broken, bench) in enumerate(zip(line.words, line.rows, line.kept, line.breaks, line.benches)):
        alive = [(way, stand) for way, stand in zip(row, kept) if stand is not None]
        mark = f"[{bench}] " if bench else "// " if broken and at else ""
        if not row:
            head.append(f"{mark}~{word}")
            continue

        head.append(f"{mark}{word} {len(row)}>{len(alive)}")
        if len(alive) <= show:
            out += [f"      {word:10s} {wired.describe(way, stand)}" for way, stand in alive]
    return "\n".join([f"{line.name}  " + "  ".join(head), *out])


def describe_benches(wired: ways.Wired, line: Line, show: int) -> str:
    """Every bench of the line with the members of the row in front of it and behind it and the ways left of each."""
    out = []
    for at, bench in enumerate(line.benches):
        if not bench:
            continue

        out.append(f"{line.name}  [{bench}]  " + "   |   ".join(member(line, index) for index in (at - 1, at) if 0 <= index))
        for index in (at - 1, at):
            alive = [(way, stand) for way, stand in zip(line.rows[index], line.kept[index]) if stand is not None] if index >= 0 else []
            if 0 < len(alive) <= show:
                out += [f"      {'before' if index < at else 'behind'} {line.words[index]:14s} {wired.describe(way, stand)}" for way, stand in alive]
    return "\n".join(out)


def describe_through(wired: ways.Wired, text: Text, names: list[str], how: str, most: int, turning: tuple[int, ...], rngs: list[random.Random], show: int) -> str:
    """
    The rows with every bench read through as `how`: per kind of pair of neighbours how often the row breaks, the
    text beside the pages dealt anew, and every word with a bench with its neighbours and the ways left of it.

    Args:
        text: The text with the benches kept in its spellings (Text.of with benches=True).
        how: A key of BENCH_AS.
    """
    plain = read_through(text, how)
    kinds = [kind_of(text.types[index]) for index in text.type_of]
    found = [read(wired, plain, name, most, turning) for name in names]
    counted = pairs_by_kind(plain, names, found, kinds)
    deals = []
    for rng in rngs:
        mixed = dealt(plain, rng)
        deals.append(pairs_by_kind(mixed, names, [read(wired, mixed, name, most, turning) for name in names], kinds))

    out = [
        f"bench read as {how} ({' '.join(BENCH_AS[how]).format('X')}); {len(rngs)} deals",
        "   kind of word: words, written | kind of pair, both written: pairs, the row breaks, share | dealt: share mean (least to most)",
    ]
    for kind in (BENCH, BARE, OTHER):
        pairs = counted[(kind, "pairs")]
        shares = [deal[(kind, "broken")] / deal[(kind, "pairs")] for deal in deals if deal[(kind, "pairs")]]
        said = f"{sum(shares) / len(shares):.3f} ({min(shares):.3f} to {max(shares):.3f})" if shares else "-"
        out.append(f"   {kind:13s} {counted[(kind, 'words')]:4d} {counted[(kind, 'written')]:4d} | {pairs:4d} {counted[(kind, 'broken')]:4d} " f"{counted[(kind, 'broken')] / pairs if pairs else 0:.3f} | {said}")
    out.append(f"   {OFF:13s} {counted[(OFF, 'words')]:4d}")
    out.append("   the piece with the high sign, over the ways left (a word counts once, shared among its ways): words | r1 r2 r3 r4 | the high sign alone, a whole sign of the row")
    for kind in (BENCH, BARE):
        given = high_sign_from(wired, plain, names, found, kinds, kind)
        total = given["words"] or 1
        out.append(f"   {kind:13s} {given['words']:4.0f} | " + " ".join(f"{given[ring] / total:.3f}" for ring in cut.ROUND_RINGS) + f" | {given['row alone'] / total:.3f}")
    out.append("")
    for name, line in zip(names, found):
        out += through_line(wired, line, [kinds[token] for token in plain.lines[plain.names.index(name)]], show)
    return "\n".join(out)


def read_through(text: Text, how: str) -> Text:
    """The same text with every bench in its spellings read as signs of the wheel: BENCH_AS[how] around its gallows."""

    def through(spelling: knife.Letters) -> knife.Letters:
        out: list[str] = []
        for sign in spelling:
            out += [one.format(GALLOWS[sign]) for one in BENCH_AS[how]] if sign in GALLOWS else [sign]
        return tuple(out)

    return dataclasses.replace(text, types=[tuple(through(spelling) for spelling in spellings) for spellings in text.types])


def kind_of(spellings: tuple[knife.Letters, ...]) -> str:
    """A word by its high signs: it has a bench, else a bare gallows, else neither; or a sign off the wheel."""
    if not spellings:
        return OFF
    if any(sign in GALLOWS for spelling in spellings for sign in spelling):
        return BENCH
    if any(sign in GALLOWS.values() for spelling in spellings for sign in spelling):
        return BARE
    return OTHER


def pairs_by_kind(text: Text, names: list[str], lines: list[Line], kinds: list[str]) -> collections.Counter:
    """
    Per kind of word the words and those some way writes; per kind of pair of neighbours both written (a bench in
    either, else a bare gallows in either, else other) the pairs and those the row breaks between.
    """
    counted: collections.Counter = collections.Counter()
    for name, line in zip(names, lines):
        tokens = text.lines[text.names.index(name)]
        if len(tokens) != len(line.rows):
            raise ValueError(f"{name}: {len(line.rows)} members of the row for {len(tokens)} words")

        for at, token in enumerate(tokens):
            counted[(kinds[token], "words")] += 1
            counted[(kinds[token], "written")] += bool(line.rows[at])
            if not at or not line.rows[at] or not line.rows[at - 1]:
                continue

            pair = {kinds[token], kinds[tokens[at - 1]]}
            kind = BENCH if BENCH in pair else BARE if BARE in pair else OTHER
            counted[(kind, "pairs")] += 1
            counted[(kind, "broken")] += line.breaks[at]
    return counted


def high_sign_from(wired: ways.Wired, text: Text, names: list[str], lines: list[Line], kinds: list[str], kind: str) -> collections.Counter:
    """
    For the words of one kind with a way left: the ring that gives the piece with a high sign, and how often that
    piece is the high sign alone taken as a whole sign of the row. Every word weighs one, shared evenly among its
    ways left and, inside a way, among its pieces with a high sign.
    """
    high = set(GALLOWS.values())
    given: collections.Counter = collections.Counter()
    for name, line in zip(names, lines):
        for at, token in enumerate(text.lines[text.names.index(name)]):
            alive = [way for way, stand in zip(line.rows[at], line.kept[at]) if stand is not None]
            if kinds[token] != kind or not alive:
                continue

            given["words"] += 1
            for way in alive:
                pieces = [(wired.parts[index].knife.ring, letters) for index, letters in zip(way.parts, way.pieces) if high & set(letters)]
                for ring, letters in pieces:
                    weight = 1 / len(alive) / len(pieces)
                    given[ring] += weight
                    given["row alone"] += weight * (ring == 2 and len(letters) == 1)
    return given


def describe_steps(wired: ways.Wired, text: Text, names: list[str], how: str, most: int, turning: tuple[int, ...], pinned: int, rngs: list[random.Random]) -> str:
    """
    The smallest turn of one disc between every two neighbours both written, the benches read through as `how`:
    per kind of pair the shares within some signs of the row, the text beside the pages dealt anew, over all pairs
    and over the pairs of two pinned words; then the pinned pairs of the text one by one.
    """
    plain = read_through(text, how)
    kinds = [kind_of(text.types[index]) for index in text.type_of]
    known: dict[tuple[int, int], tuple[float, int] | None] = {}
    own = steps_of(wired, plain, names, kinds, most, turning, known)
    deals = [steps_of(wired, dealt(plain, rng), names, kinds, most, turning, known) for rng in rngs]

    def shares(found: list[Step], kind: str, only_pinned: bool) -> list[float] | None:
        turns = [abs(step.turn) for step in found if step.kind == kind and (not only_pinned or max(step.ways) <= pinned)]
        if not turns:
            return None
        return [len(turns), *(sum(turn <= within * ROW_SIGN + arcs.EPSILON for turn in turns) / len(turns) for within in WITHIN), sum(turn == NO_TURN for turn in turns) / len(turns)]

    out = [f"bench read as {how}; the smallest turn of one disc between two neighbours both written; {len(rngs)} deals"]
    for only_pinned in (False, True):
        out.append("")
        out.append(f"   {'pairs of two words of at most ' + str(pinned) + ' ways each' if only_pinned else 'all pairs'}: pairs | within " + ", ".join(map(str, WITHIN)) + " signs of the row | no single disc; under each the deals, mean (least to most)")
        for kind in (BENCH, BARE, OTHER):
            mine = shares(own, kind, only_pinned)
            theirs = [found for found in (shares(deal, kind, only_pinned) for deal in deals) if found]
            if not mine:
                out.append(f"   {kind:13s} none")
                continue

            out.append(f"   {kind:13s} {mine[0]:4d} | " + "  ".join(f"{share:.3f}" for share in mine[1:-1]) + f" | {mine[-1]:.3f}")
            if theirs:
                columns = list(zip(*theirs))
                out.append(f"   {'':13s} {sum(columns[0]) / len(theirs):4.0f} | " + "  ".join(f"{sum(column) / len(column):.3f} ({min(column):.2f}-{max(column):.2f})" for column in columns[1:]))
    out += ["", f"   the pairs of the text whose two words have at most {pinned} ways each: the words with their ways, the disc and the turn (clockwise, in signs of the row)"]
    for step in own:
        if max(step.ways) <= pinned:
            turn = "no single disc" if step.turn == NO_TURN else "no turn to speak of (the standings meet)" if not step.turn else f"disc {step.turner} by {step.turn / ROW_SIGN:+.1f} signs ({step.turn:+.1f} deg)"
            out.append(f"   {step.line:9s} {step.first} ({step.ways[0]})  {step.second} ({step.ways[1]})  {step.kind:13s} {turn}")
    return "\n".join(out)


def steps_of(wired: ways.Wired, text: Text, names: list[str], kinds: list[str], most: int, turning: tuple[int, ...], known: dict[tuple[int, int], tuple[float, int] | None]) -> list[Step]:
    """Every pair of neighbours of the lines both written, with the smallest turn between them; `known` is filled by type."""
    out = []
    for name in names:
        tokens = text.lines[text.names.index(name)]
        for first, second in zip(tokens, tokens[1:]):
            pair = (text.type_of[first], text.type_of[second])
            if pair not in known:
                known[pair] = smallest_turn(wired, text.types[pair[0]], text.types[pair[1]], most, turning)
            if known[pair] is None:
                continue

            both = {kinds[first], kinds[second]}
            counts = tuple(sum(len(wired.ways(letters, most)) for letters in text.types[index]) for index in pair)
            out.append(Step(name, text.words[first], text.words[second], BENCH if BENCH in both else BARE if BARE in both else OTHER, *known[pair], counts))
    return out


def smallest_turn(wired: ways.Wired, first: tuple[knife.Letters, ...], second: tuple[knife.Letters, ...], most: int, turning: tuple[int, ...]) -> tuple[float, int] | None:
    """
    The turn nearest to none (degrees clockwise, signed) of one of the `turning` discs that takes the wheel from
    some standing of a way of the first word to some standing of a way of the second, with that disc; (NO_TURN, -1)
    when no single disc does it, None when a word has no way.
    """
    before = [way for letters in first for way in wired.ways(letters, most)]
    after = [way for letters in second for way in wired.ways(letters, most)]
    if not before or not after:
        return None

    best = (NO_TURN, -1)
    for turner in turning:
        for low, high in ways.steps(before, after, turner):
            near = 0.0 if arcs.holds((low, high), 0.0) else low if low <= 360 - high else high - 360
            if abs(near) < abs(best[0]):
                best = (near, turner)
    return best


def describe_settings(wired: ways.Wired, text: Text, names: list[str], how: str, most: int, pinned: int) -> str:
    """
    Every word of the lines with one to `pinned` ways, by itself (no neighbour binds it), the benches read through
    as `how`: the signs the marks lie on where all its ways agree, and every way with what lies under its cuts.
    Words that end alike stand together.
    """
    found = settings_of(wired, read_through(text, how), names, most, pinned)
    out = [f"bench read as {how}; the words of at most {pinned} ways, each by itself, sorted by their ends: word, times in the lines, ways | the marks all its ways agree on (d1>r2:d is the mark of disc 1 on d of ring 2)"]
    for one in sorted(found, key=lambda one: one.word[::-1]):
        marks = " ".join(f"d{marked}>r{ring}:{sign}" for (marked, ring), sign in sorted(one.marks.items())) or "?"
        out.append(f"   {one.word:14s} x{one.times} ({len(one.ways)})  | {marks}")
        out += [f"         {wired.describe(way)}" for way in one.ways]
    return "\n".join(out)


def settings_of(wired: ways.Wired, text: Text, names: list[str], most: int, pinned: int) -> list[Setting]:
    """Per word type of the lines with one to `pinned` ways: the word, how often it stands there, its ways, the marks they agree on."""
    tokens = [token for name in names for token in text.lines[text.names.index(name)]]
    times = collections.Counter(text.type_of[token] for token in tokens)
    written = {text.type_of[token]: text.words[token] for token in reversed(tokens)}
    out = []
    for index, count in times.items():
        found = [way for letters in text.types[index] for way in wired.ways(letters, most)]
        if not 1 <= len(found) <= pinned:
            continue

        agreed = {aimed: next(iter(signs)) for aimed, signs in wired.pointing([way.stand for way in found]).items() if len(signs) == 1}
        out.append(Setting(written[index], count, tuple(found), agreed))
    return out


def through_line(wired: ways.Wired, line: Line, kinds: list[str], show: int) -> list[str]:
    """Every word with a bench of the line between its neighbours: == the row holds, // it breaks, ~ no way writes."""

    def member(index: int) -> str:
        if not line.rows[index]:
            return f"~{line.words[index]}"
        return f"{line.words[index]} {len(line.rows[index])}>{sum(stand is not None for stand in line.kept[index])}"

    def joint(index: int) -> str:
        return "//" if line.breaks[index] else "=="

    out = []
    for at, kind in enumerate(kinds):
        if kind != BENCH:
            continue

        front = f"{member(at - 1)} {joint(at)} " if at else "| "
        back = f" {joint(at + 1)} {member(at + 1)}" if at + 1 < len(kinds) else " |"
        out.append(f"{line.name}  {front}[{member(at)}]{back}")
        alive = [(way, stand) for way, stand in zip(line.rows[at], line.kept[at]) if stand is not None]
        if len(alive) <= show:
            out += [f"      {wired.describe(way, stand)}" for way, stand in alive]
    return out


def describe_heads(wired: ways.Wired, line: Line, show: int) -> str:
    """Every word of the line read as a head and a rest: the ways left of both, and the discs that can have turned between them."""
    out = []
    for at, behind in enumerate(line.parted):
        if not behind:
            continue

        alive = [[(way, stand) for way, stand in zip(line.rows[index], line.kept[index]) if stand is not None] for index in (at - 1, at)]
        if not all(alive):
            out.append(f"{line.name}  {member(line, at - 1)}   |   {member(line, at)}   not written")
            continue

        held = [knife.held(tuple(stand for _, stand in one)) for one in alive]
        turners = [str(turner) for turner in held[0] if arcs.common(held[0][turner], held[1][turner])]
        out.append(
            f"{line.name}  {member(line, at - 1)}   |   {member(line, at)}   " + (f"disc that turned: {' or '.join(turners)}" if turners and not line.breaks[at] else "the wheel does not come from the head to the rest")
        )
        for one, index in zip(alive, (at - 1, at)):
            if len(one) <= show:
                out += [f"      {line.words[index]:16s} {wired.describe(way, stand)}" for way, stand in one]
    return "\n".join(out)


def describe_misses(wired: ways.Wired, lines: list[Line], most: int) -> str:
    """Every member of the rows that no way writes with what would make it written, and the count of each help."""
    known: dict[tuple[knife.Letters, int], bool] = {}

    def written(letters: knife.Letters, pieces: int = most) -> bool:
        if (letters, pieces) not in known:
            known[(letters, pieces)] = bool(letters) and bool(wired.ways(letters, pieces))
        return known[(letters, pieces)]

    out = []
    helps: collections.Counter = collections.Counter()
    left_out: collections.Counter = collections.Counter()
    missed = 0
    for line in lines:
        for word, row, spellings in zip(line.words, line.rows, line.spelled):
            if row or not spellings:
                continue

            missed += 1
            found = helps_of(spellings, written, most)
            for one in found:
                if one.startswith("without "):
                    where, sign = one.removeprefix("without ").rsplit(" ", 1)
                    left_out[(where, sign)] += 1
            found = list(dict.fromkeys(found))
            kinds = {"one piece more" if one == "one piece more" else "changed over" if one.endswith("changed over") else " ".join(one.split(" ")[:3]) for one in found}
            helps.update(kinds or {"nothing"})
            out.append(f"   {line.name:9s} {word:16s} {'; '.join(found) or 'nothing of these'}")
    head = [f"{missed} members no way of at most {most} pieces writes; what would write them (a member counts once for each kind of help):"]
    head += [f"   {count:4d}  {kind}" for kind, count in helps.most_common()]
    head.append("   the sign left out: " + ", ".join(f"{where} {sign} {count}x" for (where, sign), count in left_out.most_common(24)))
    return "\n".join([*head, "", *out])


def helps_of(spellings: tuple[knife.Letters, ...], written: Callable[[knife.Letters, int], bool], most: int) -> list[str]:
    """
    What would make a member written, once for every spelling it holds for: one piece more, one sign of it left
    out (the first, the last, an inner one), two neighbouring signs changed over.
    """
    found = []
    if any(written(spelling, most + 1) for spelling in spellings):
        found.append("one piece more")
    for spelling in spellings:
        for at, sign in enumerate(spelling):
            if written(spelling[:at] + spelling[at + 1 :], most):
                where = FIRST if at == 0 else LAST if at + 1 == len(spelling) else INSIDE
                found.append(f"without {where} {sign}")
        for at in range(len(spelling) - 1):
            if spelling[at] != spelling[at + 1] and written(spelling[:at] + (spelling[at + 1], spelling[at]) + spelling[at + 2 :], most):
                found.append(f"{spelling[at]} and {spelling[at + 1]} changed over")
    return found


def describe_stepped(wired: ways.Wired, text: Text, signs: tuple[str, ...], keep: bool, most: int, rngs: list[random.Random], show: int) -> str:
    """
    The words with one of the signs inside as two stretches with one disc turned between them: per disc the count of
    words written at each turn of a grid, beside the second stretches dealt anew among the words.
    """
    words = parted(text, signs, keep)
    grid = [(index + 0.5) * GRID for index in range(round(360 / GRID))]
    known: dict[tuple[tuple[knife.Letters, ...], tuple[knife.Letters, ...], int], frozenset[int]] = {}

    def found(spellings: tuple[knife.Letters, ...]) -> list[ways.Way]:
        return [way for letters in spellings for way in wired.ways(letters, most)]

    def turns(front: tuple[knife.Letters, ...], back: tuple[knife.Letters, ...], turner: int) -> frozenset[int]:
        if (front, back, turner) not in known:
            arcs_of = ways.steps(found(front), found(back), turner)
            known[(front, back, turner)] = frozenset(at for at, angle in enumerate(grid) if any(arcs.holds(one, angle) for one in arcs_of))
        return known[(front, back, turner)]

    def counted(backs: list[tuple[knife.Letters, ...]], turner: int) -> collections.Counter:
        return collections.Counter(at for one, back in zip(words, backs) for at in turns(one.front, back, turner))

    own = [one.back for one in words]
    deals = [rng.sample(own, len(own)) for rng in rngs]
    both = sum(bool(found(one.front)) and bool(found(one.back)) for one in words)

    def at_one(backs: list[tuple[knife.Letters, ...]]) -> int:
        return sum(any(ways.set_at(found(back), way.stand) for way in found(one.front)) for one, back in zip(words, backs))

    still = [at_one(backs) for backs in deals]
    out = [
        f"stepped at {', '.join(signs)} inside a word ({'the sign begins the second stretch' if keep else 'the sign is not written from the wheel'}): {len(words)} words; both stretches written, each at some standing: {both}; "
        f"both at one standing (no turn): {at_one(own)}" + (f" | dealt {sum(still) / len(still):.1f} ({min(still)}-{max(still)})" if still else "")
    ]
    for turner in range(knife.DISCS):
        counts = counted(own, turner)
        some = sum(bool(turns(one.front, one.back, turner)) for one in words)
        drawn = [counted(backs, turner) for backs in deals]
        peaks: list[int] = []
        for at in sorted(counts, key=lambda at: (-counts[at], at)):
            if all(min((at - other) % len(grid), (other - at) % len(grid)) * GRID >= APART for other in peaks):
                peaks.append(at)
            if len(peaks) == max(show, 1) * 2:
                break
        best = [max(one.values(), default=0) for one in drawn]
        out += [
            "",
            f"   disc {turner} turns: written at some turn {some}; at the best turn {counts[peaks[0]] if peaks else 0}"
            + (f" | the best turn of each deal {sum(best) / len(best):.1f} ({min(best)}-{max(best)})" if drawn else ""),
            "      turn: words written | the same turn over the deals",
        ]
        for at in peaks:
            same = [one[at] for one in drawn]
            written = collections.Counter(one.word for one in words if at in turns(one.front, one.back, turner))
            out.append(
                f"      {(grid[at] + 180) % 360 - 180:+7.1f}  {counts[at]:4d}"
                + (f" | {sum(same) / len(same):5.1f} {min(same):3d}-{max(same):<3d}" if same else "")
                + "  "
                + ", ".join(word for word, _ in written.most_common(10))
            )
    return "\n".join(out)


def describe_left_out(wired: ways.Wired, text: Text, signs: list[str], read_as: list[knife.Letters], most: int, show: int) -> str:
    """
    For every sign the words that have it inside: written whole, with the sign left out, as two stretches at one
    standing, with the sign read as something else; and the words written only once the sign is left out.
    """
    spelled = {text.words[token]: text.types[text.type_of[token]] for line in text.lines for token in line}

    def written(spellings: list[knife.Letters]) -> bool:
        return any(wired.ways(letters, most) for letters in spellings)

    def share(count: int, of: int) -> str:
        return f"{count:4d} ({100 * count / of:3.0f} %)" if of else "   0"

    out = ["the words with a sign inside (not first, not last, no bench): written whole | the sign left out, the rest one word | two stretches at one standing" + "".join(f" | read as {'+'.join(one)}" for one in read_as)]
    for sign in signs:
        words = parted(text, (sign,), False)
        whole = [written(list(spelled[one.word])) for one in words]
        joined = [written([front + back for front in one.front for back in one.back]) for one in words]
        at_one = sum(any(ways.set_at([way for letters in one.back for way in wired.ways(letters, most)], way.stand) for letters in one.front for way in wired.ways(letters, most)) for one in words)
        said = f"   {sign:4s} {len(words):4d} words: {share(sum(whole), len(words))} | {share(sum(joined), len(words))} | {share(at_one, len(words))}"
        for other in read_as:
            said += f" | {share(sum(written([front + other + back for front in one.front for back in one.back]) for one in words), len(words))}"
        out.append(said)
        only = collections.Counter(f"{''.join(one.front[0])}[{sign}]{''.join(one.back[0])}" for one, was, now in zip(words, whole, joined) if now and not was)
        out.append("        written only without it: " + (", ".join(f"{word} {count}x" if count > 1 else word for word, count in only.most_common(max(show, 1) * 8)) or "-"))
    return "\n".join(out)


def describe_beaks(layout: str, wiring: ways.Wiring, rule: cut.Rule, text: Text, discs: tuple[int, ...], most: int, rngs: list[random.Random]) -> str:
    """The words written with one mark a disc, with every special sign of the given discs as a mark, and with as many marks drawn among the other signs of those discs."""
    of = knife.disc_of(layout)
    special = {marked: tuple(mark for mark in knife.markers() if of[mark.ring] == marked) for marked in discs}
    others = {marked: [mark for mark in knife.markers(None) if of[mark.ring] == marked and mark.text not in knife.SPECIAL] for marked in discs}
    plain = ways.Wired(layout, wiring, rule)
    words = collections.Counter(spellings for _, spellings in unbenched(text))
    missed = {spellings for spellings in words if not any(plain.writes(letters, most) for letters in spellings)}

    def written(wired: ways.Wired) -> int:
        return sum(count for spellings, count in words.items() if spellings in missed and any(wired.writes(letters, most) for letters in spellings))

    own = written(ways.Wired(layout, wiring, rule, more=special))
    drawn = [written(ways.Wired(layout, wiring, rule, more={marked: (plain.marks[marked], *rng.sample(others[marked], len(special[marked]) - 1)) for marked in discs})) for rng in rngs]
    total = sum(words[spellings] for spellings in missed)
    out = [
        f"beaks: every special sign of discs {', '.join(map(str, discs))} a mark at once ({', '.join(f'disc {marked}: {len(marks)}' for marked, marks in special.items())}); {sum(words.values())} words without a bench",
        f"   one mark a disc writes {sum(words.values()) - total}; of the {total} it does not write, all the special signs as marks write {own}"
        + (f" | as many marks on other signs of the same discs {sum(drawn) / len(drawn):.1f} ({min(drawn)}-{max(drawn)})" if drawn else ""),
    ]
    return "\n".join(out)


def describe_gain(plain: ways.Wired, wired: ways.Wired, text: Text, signs: list[str], most: int, show: int) -> str:
    """Per sign the words with it inside written whole without and with the further kinds of piece, the newly written whose new piece is the sign itself, and some of them."""
    out = ["the words with a sign inside (not first, not last, no bench): written whole at one standing without | with | of those newly written, the new kind of piece is the sign itself"]
    for sign in signs:
        words = parted(text, (sign,), False)
        was = now = 0
        itself = 0
        shown: collections.Counter = collections.Counter()
        for one in words:
            whole = [front + (sign,) + back for front in one.front for back in one.back]
            found = [way for letters in whole for way in wired.ways(letters, most)]
            written = any(plain.ways(letters, most) for letters in whole)
            was += written
            now += bool(found)
            if found and not written:
                place = len(one.front[0])
                own = [way for way in found if any(index >= plain.wired and sum(map(len, way.pieces[:at])) == place and way.pieces[at] == (sign,) for at, index in enumerate(way.parts))]
                itself += bool(own)
                shown[f"{one.word}: {wired.describe((own or found)[0])}"] += 1
        out.append(f"   {sign:4s} {len(words):4d} words: {was:4d} ({100 * was / len(words) if words else 0:3.0f} %) | {now:4d} ({100 * now / len(words) if words else 0:3.0f} %) | {itself} of {now - was}")
        out += [f"        {count}x {said}" for said, count in shown.most_common(max(show, 1))]
    return "\n".join(out)


def describe_marks(wired: ways.Wired, lines: list[Line], show: int, dealt_lines: list[list[Line]]) -> str:
    """
    Every member with ways left as the signs the marks lie on where the standings left agree; per mark and ring the
    members read, the neighbours that read the same sign (beside the same over the texts dealt anew) and the signs read.
    """
    rows, members, read_as, pairs, signs = marks_of(wired, lines)
    deals = [marks_of(wired, dealt)[3] for dealt in dealt_lines]
    out = rows + [
        "",
        f"{members} members with ways left; per mark of a disc on a ring: members read to one sign | neighbours in a line both read, the same sign"
        + (" | the same share over the deals (mean, range)" if deals else "")
        + " | the signs read",
    ]
    for aimed in sorted(wired.lies):
        both = sum(pairs[aimed].values())
        shares = [100 * deal[aimed]["same"] / sum(deal[aimed].values()) for deal in deals if sum(deal[aimed].values())]
        said = f"   d{aimed[0]}>r{aimed[1]}: {read_as[aimed]:4d} | {pairs[aimed]['same']:3d} of {both:3d} ({100 * pairs[aimed]['same'] / both if both else 0:3.0f} %)"
        said += f" | {sum(shares) / len(shares):3.0f} % ({min(shares):.0f}-{max(shares):.0f})" if shares else ""
        out.append(said + " | " + ", ".join(f"{text} {count}" for text, count in signs[aimed].most_common(max(show, 1) * 6)))
    return "\n".join(out)


def marks_of(wired: ways.Wired, lines: list[Line]) -> tuple[list[str], int, collections.Counter, dict[tuple[int, int], collections.Counter], dict[tuple[int, int], collections.Counter]]:
    """The lines as what the marks lie on, the count of members with ways left, and per mark and ring: the members read, the neighbours reading the same or another sign, the signs read."""
    read_as: collections.Counter = collections.Counter()
    signs: dict[tuple[int, int], collections.Counter] = collections.defaultdict(collections.Counter)
    pairs: dict[tuple[int, int], collections.Counter] = collections.defaultdict(collections.Counter)
    out = []
    members = 0
    for line in lines:
        said = []
        before: dict[tuple[int, int], str] = {}
        for index, word in enumerate(line.words):
            left = [stand for stand in line.kept[index] if stand is not None]
            here = {aimed: next(iter(texts)) for aimed, texts in wired.pointing(left).items() if len(texts) == 1} if left else {}
            members += bool(left)
            for aimed, text in here.items():
                read_as[aimed] += 1
                signs[aimed][text] += 1
                if aimed in before and not line.breaks[index]:
                    pairs[aimed]["same" if before[aimed] == text else "other"] += 1
            before = here
            said.append(f"{'// ' if line.breaks[index] and index else ''}{word}: " + (" ".join(f"d{marked}>r{ring}:{text}" for (marked, ring), text in sorted(here.items())) or ("?" if left else "-")))
        out.append(f"{line.name}  " + "  |  ".join(said))
    return out, members, read_as, pairs, signs


def unbenched(text: Text) -> list[tuple[str, tuple[knife.Letters, ...]]]:
    """The words of the text that have spellings and no bench, each with its spellings."""
    out = []
    for line in text.lines:
        for token in line:
            spellings = text.types[text.type_of[token]]
            if spellings and not any(sign in BENCHES for spelling in spellings for sign in spelling):
                out.append((text.words[token], spellings))
    return out


def chained(wired: ways.Wired, letters: knife.Letters, ring: int, turn: dict[str, str], key: str, most: int, stretches: int) -> bool:
    """Whether the letters are two to `stretches` stretches, the first anywhere, every next with the mark of the ring on the sign `turn` gives for its key sign."""

    if key == UNDER:
        return chained_under(wired, letters, ring, turn, stretches)

    @functools.cache
    def rest(start: int, left: int) -> bool:
        if start == len(letters):
            return True
        if not left:
            return False

        dial = wired.dial_of(ring, turn[letters[start + KEYS[key]]])
        return dial is not None and any(ways.set_at(wired.ways(letters[start:end], most), dial) and rest(end, left - 1) for end in range(start + 1, len(letters) + 1))

    return any(wired.ways(letters[:end], most) and rest(end, stretches - 1) for end in range(1, len(letters)))


def chained_under(wired: ways.Wired, letters: knife.Letters, ring: int, turn: dict[str, str], stretches: int) -> bool:
    """
    Whether the letters are two to `stretches` pieces, the first cut anywhere, every next cut with the mark of the
    ring on the sign `turn` gives for the sign that lay under the mark when the piece before was cut.
    """

    @functools.cache
    def rest(start: int, left: int, key: str) -> bool:
        if start == len(letters):
            return True
        dial = wired.dial_of(ring, turn[key]) if left else None
        if dial is None:
            return False

        for end in range(start + 1, len(letters) + 1):
            for way in ways.set_at(wired.ways(letters[start:end], 1), dial):
                here = dataclasses.replace(way, stand=knife.met(way.stand, dial))
                if end == len(letters) or any(rest(end, left - 1, sign) for sign in skipped(wired, here)):
                    return True
        return False

    return any(rest(end, stretches - 1, sign) for end in range(1, len(letters)) for way in wired.ways(letters[:end], 1) for sign in skipped(wired, way))


def skipped(wired: ways.Wired, way: ways.Way) -> frozenset[str]:
    """
    The signs that lie under the mark when it cuts the one piece of a way and are left out: the sign of the item
    right behind a start, right in front of an end; none for a whole item or a piece between two marks.

    Raises:
        ValueError: A way of more pieces than one, or a rule that does not leave the sign under the mark out.
    """
    if len(way.parts) != 1 or wired.rule.under != cut.SKIP:
        raise ValueError("the sign left under the mark is of one piece under the rule skip")

    part = wired.parts[way.parts[0]]
    atoms = cut.ring_atoms(part.knife.ring, wired.rule.atom)
    at = {cut.BEFORE: len(way.pieces[0]), cut.AFTER: -len(way.pieces[0]) - 1}.get(part.kind)
    return frozenset(atoms[place][at].text for place in wired.sources(way)[0]) if at is not None else frozenset()


def describe_chain(wired: ways.Wired, text: Text, key: str, most: int, stretches: int, rngs: list[random.Random]) -> str:
    """
    Per ring the words written as a chain of stretches keyed by a sign (written last, begun with, left under the
    mark), beside two nulls by the same code and the best sign held: the key changed by a drawn permutation of the
    signs, and the key changed word by word to a sign drawn as often as the keys themselves come.
    """
    words = unbenched(text)
    whole = [any(wired.ways(letters, WHOLE_MOST) for letters in spellings) for _, spellings in words]
    on_wheel = [atom.text for ring in cut.ROUND_RINGS for atoms in cut.ring_atoms(ring, wired.rule.atom) for atom in atoms]
    pool = on_wheel if key == UNDER else [sign for _, spellings in words for sign in (spellings[0][:-1] if key == "last" else spellings[0][1:])]
    signs = sorted({sign for _, spellings in words for letters in spellings for sign in letters} | set(on_wheel if key == UNDER else ()))
    same = [{sign: sign for sign in signs}] * len(words)
    mixed = [[dict(zip(signs, rng.sample(signs, len(signs))))] * len(words) for rng in rngs]
    dealt_keys = [[{sign: rng.choice(pool) for sign in signs} for _ in words] for rng in rngs]
    held = [[{sign: one for sign in signs}] * len(words) for one in signs]

    @functools.cache
    def written(index: int, ring: int, turn: tuple[tuple[str, str], ...]) -> bool:
        return any(chained(wired, letters, ring, dict(turn), key, most, stretches) for letters in words[index][1])

    def count(ring: int, members: list[int], turns: list[dict[str, str]]) -> int:
        return sum(written(index, ring, tuple(sorted(turns[index].items()))) for index in members)

    def spread(counts: list[int]) -> str:
        return f"{sum(counts) / len(counts):6.1f} ({min(counts)}-{max(counts)})" if counts else "-"

    out = [
        f"chain: a word of two to {stretches} stretches of at most {most} piece(s), every stretch behind the first with the mark of one ring on the sign {CHAIN_KEYS[key]}",
        f"{len(words)} words without a bench; {whole.count(False)} no way of {WHOLE_MOST} pieces writes at one standing, {whole.count(True)} some way writes",
        "ring: written of those no way writes | the key changed by a drawn permutation (mean, range) | the key drawn as often as the keys come | the best sign held || the same of the others",
    ]
    for ring in cut.ROUND_RINGS:
        said = f"   ring {ring}:"
        for group in (False, True):
            members = [index for index, one in enumerate(whole) if one == group]
            best = max(((count(ring, members, turns), turns[0][signs[0]]) for turns in held), default=(0, "-"))
            said += (
                f" {count(ring, members, same):4d} of {len(members)} | {spread([count(ring, members, turns) for turns in mixed])} | {spread([count(ring, members, turns) for turns in dealt_keys])} | {best[0]:4d} ({best[1]})"
                + (" ||" if not group else "")
            )
        out.append(said)
        shown = collections.Counter(word for index, (word, _) in enumerate(words) if not whole[index] and count(ring, [index], same))
        out.append("        " + (", ".join(f"{word} {times}x" if times > 1 else word for word, times in shown.most_common(14)) or "-"))
    return "\n".join(out)


def describe_turns(wired: ways.Wired, text: Text, most: int, show: int, rngs: list[random.Random]) -> str:
    """
    Per disc the words no way writes at one standing that two stretches with that disc turned write, by the turn;
    the turns a man would make among all turns; beside the best turn, the best turn of every deal, in which the
    second stretch of a word is that of another word of as many signs, cut at the same place.
    """
    words = [(word, spellings) for word, spellings in unbenched(text) if not any(wired.ways(letters, most) for letters in spellings)]
    grid = [(index + 0.5) * GRID for index in range(round(360 / GRID))]
    known: dict[tuple[knife.Letters, knife.Letters, int], frozenset[int]] = {}
    far = frozenset(index for index, angle in enumerate(grid) if APART <= angle <= 360 - APART)
    by_length: dict[int, list[int]] = collections.defaultdict(list)
    for index, (_, spellings) in enumerate(words):
        by_length[len(spellings[0])].append(index)
    deals = []
    for rng in rngs:
        partner = list(range(len(words)))
        for group in by_length.values():
            for index, other in zip(group, rng.sample(group, len(group))):
                partner[index] = other
        deals.append(partner)

    def turns(front: knife.Letters, back: knife.Letters, turner: int) -> frozenset[int]:
        if (front, back, turner) not in known:
            found = ways.steps(wired.ways(front, most), wired.ways(back, most), turner)
            known[(front, back, turner)] = frozenset(index for index, angle in enumerate(grid) if any(arcs.holds(one, angle) for one in found))
        return known[(front, back, turner)]

    def written(partner: list[int], turner: int) -> list[frozenset[int]]:
        out = []
        for index, (_, spellings) in enumerate(words):
            pairs = [(letters, other) for letters in spellings for other in words[partner[index]][1] if len(other) == len(letters)]
            out.append(frozenset().union(*(turns(letters[:end], other[end:], turner) for letters, other in pairs for end in range(1, len(letters)))))
        return out

    out = [f"turns: {len(words)} words no way of {most} pieces writes at one standing, as two stretches cut anywhere with one disc turned between them"]
    for turner in range(knife.DISCS):
        own = written(list(range(len(words))), turner)
        counts = collections.Counter(at for one in own for at in one)
        ranked = sorted((counts[index] for index in far), reverse=True)
        best = [max((count for at, count in collections.Counter(at for one in written(partner, turner) for at in one).items() if at in far), default=0) for partner in deals]
        out += [
            "",
            f"   disc {turner} turns: the best turn writes {ranked[0]}, the median turn {ranked[len(ranked) // 2]}, the worst {ranked[-1]}"
            + (f" | the best turn of each deal {sum(best) / len(best):.1f} ({min(best)}-{max(best)})" if best else ""),
            "      the turn: words written | the share of all turns that write as many or more",
        ]
        for name, angle in HUMAN.items():
            here = counts[int((angle % 360) / GRID) % len(grid)]
            out.append(f"      {name:22s} {angle:+7.1f}  {here:4d} | {100 * sum(one >= here for one in ranked) / len(ranked):5.1f} %")
        tops = sorted(far, key=lambda index: (-counts[index], index))[: max(show, 1) * 2]
        out.append("      the best turns: " + ", ".join(f"{(grid[index] + 180) % 360 - 180:+.2f} ({counts[index]})" for index in tops))
        shown = collections.Counter(word for (word, _), one in zip(words, own) if tops and tops[0] in one)
        out.append("      at the best turn: " + (", ".join(f"{word} {count}x" if count > 1 else word for word, count in shown.most_common(max(show, 1) * 8)) or "-"))
    return "\n".join(out)


def describe_taken(wired: ways.Wired, text: Text, signs: list[str], most: int, show: int) -> str:
    """
    For every sign the words that have it inside: written at one standing, or as two stretches with the wheel turned
    in front of the sign or behind it; the items the piece with the sign is copied from and the discs that turn.
    """

    def found(spellings: list[knife.Letters]) -> list[ways.Way]:
        return [way for letters in spellings for way in wired.ways(letters, most)]

    def givers(held: list[ways.Way], at: int) -> set[str]:
        out = set()
        for way in held:
            ends = list(itertools.accumulate(len(piece) for piece in way.pieces))
            piece = next(index for index, end in enumerate(ends) if end > at % ends[-1])
            out |= {f"{''.join(way.pieces[piece])} = {wired.parts[way.parts[piece]].kind} {wired.item(way.parts[piece], place)}" for place in wired.sources(way)[piece]}
        return out

    def share(count: int, of: int) -> str:
        return f"{count:4d} ({100 * count / of:3.0f} %)" if of else "   0"

    out = ["the words with a sign inside (not first, not last, no bench): written at one standing | else in two stretches, the wheel turned: in front of the sign only | behind it only | either | neither"]
    for sign in signs:
        words = parted(text, (sign,), False)
        kinds: collections.Counter = collections.Counter()
        gave: dict[str, collections.Counter] = {kind: collections.Counter() for kind in TAKEN}
        discs: dict[str, collections.Counter] = {kind: collections.Counter() for kind in TAKEN[1:]}
        shown: dict[str, collections.Counter] = {kind: collections.Counter() for kind in TAKEN[1:]}
        held_by: list[tuple[str, set[str]]] = []
        for one in words:
            place = len(one.front[0])
            whole = found([front + (sign,) + back for front in one.front for back in one.back])
            if whole:
                kinds[TAKEN[0]] += 1
                held_by.append((TAKEN[0], givers(whole, place)))
                continue

            stretches = {
                TAKEN[1]: (found(list(one.front)), found([(sign,) + back for back in one.back]), 0),
                TAKEN[2]: (found([front + (sign,) for front in one.front]), found(list(one.back)), -1),
            }
            turned = [kind for kind, (first, second, _) in stretches.items() if first and second]
            kinds[" and ".join(turned) or "neither"] += 1
            for kind in turned:
                first, second, at = stretches[kind]
                held_by.append((kind, givers(first if at else second, at)))
                discs[kind].update(turner for turner in range(knife.DISCS) if ways.steps(first, second, turner))
                shown[kind][f"{''.join(one.front[0])}{sign if at else ''}|{'' if at else sign}{''.join(one.back[0])}"] += 1
        for kind, names in held_by:
            gave[kind].update(names)
        took = collections.Counter(kind for kind, _ in held_by)
        alone = collections.Counter(kind for kind, names in held_by if all(name.startswith(f"{sign} = ") for name in names))
        either = " and ".join(TAKEN[1:])
        out.append(
            f"   {sign:4s} {len(words):4d} words: {share(kinds[TAKEN[0]], len(words))} | {share(kinds[TAKEN[1]], len(words))} | {share(kinds[TAKEN[2]], len(words))} | {share(kinds[either], len(words))} | {share(kinds['neither'], len(words))}"
        )
        for kind in TAKEN:
            said = ", ".join(f"{giver} {count}" for giver, count in gave[kind].most_common(max(show, 1) * 4)) or "-"
            out.append(f"        {kind}: in {alone[kind]} of {took[kind]} words the sign comes only by itself; it is copied as (words; a word counts once for each): {said}")
            if kind in discs:
                out.append(f"           discs that alone make the turn (words): {', '.join(f'disc {turner} {discs[kind][turner]}' for turner in range(knife.DISCS))}")
                out.append(f"           {', '.join(f'{word} {count}x' if count > 1 else word for word, count in shown[kind].most_common(max(show, 1) * 6)) or '-'}")
    return "\n".join(out)


def parted(text: Text, signs: tuple[str, ...], keep: bool) -> list[Parted]:
    """
    The words without a bench that have one of the signs behind their first sign, every spelling at the same place,
    with something on both sides: the stretch in front of the first such sign and the stretch behind it (from the
    sign on when `keep`).
    """
    out = []
    for name, line in zip(text.names, text.lines):
        for token in line:
            spellings = text.types[text.type_of[token]]
            if not spellings or any(sign in BENCHES for spelling in spellings for sign in spelling):
                continue

            places = {next((at for at, sign in enumerate(spelling) if at and sign in signs), 0) for spelling in spellings}
            (place,) = places if len(places) == 1 else (0,)
            if place and all(len(spelling) > place + (0 if keep else 1) for spelling in spellings):
                front = tuple(dict.fromkeys(spelling[:place] for spelling in spellings))
                back = tuple(dict.fromkeys(spelling[place if keep else place + 1 :] for spelling in spellings))
                out.append(Parted(name, text.words[token], spellings[0][place], front, back))
    return out


def written_by(wired: ways.Wired, letters: knife.Letters, pieces: int) -> bool:
    """Whether some way of at most so many pieces writes the letters (nothing is not written)."""
    return bool(letters) and bool(wired.ways(letters, pieces))


def describe_never(text: Text, names: list[str], layouts: list[str], unders: list[str], most: int, least: int) -> str:
    """
    The members of the rows by the count of combinations (layout, rule, wiring) under which no way writes them;
    those no combination writes, each with what would write it and under how many of the combinations.
    """
    probe = ways.Wired(layouts[0], ways.wirings(layouts[0])[0], cut.Rule(cut.SIGN, unders[0]), least)
    members: collections.Counter = collections.Counter()
    lines_of: dict[tuple[str, tuple[knife.Letters, ...]], list[str]] = collections.defaultdict(list)
    for name in names:
        line = read(probe, text, name, 1, knife.TURNING)
        for word, spellings in zip(line.words, line.spelled):
            if spellings:
                members[(word, spellings)] += 1
                lines_of[(word, spellings)].append(name)

    missed: collections.Counter = collections.Counter()
    helps: dict[tuple[str, tuple[knife.Letters, ...]], collections.Counter] = collections.defaultdict(collections.Counter)
    combinations = 0
    for layout in layouts:
        for under in unders:
            for wiring in ways.wirings(layout):
                wired = ways.Wired(layout, wiring, cut.Rule(cut.SIGN, under), least)
                combinations += 1

                written = functools.partial(written_by, wired)
                for one in members:
                    if not any(written(spelling, most) for spelling in one[1]):
                        missed[one] += 1
                        helps[one].update(set(helps_of(one[1], written, most)))

    never = sorted((one for one in members if missed[one] == combinations), key=lambda one: (-members[one], one[0]))
    half = combinations / 2
    shares = [
        ("under none", lambda count: count == 0),
        ("under less than half", lambda count: 0 < count < half),
        ("under half or more", lambda count: half <= count < combinations),
        ("under all", lambda count: count == combinations),
    ]
    out = [f"{combinations} combinations of layout, rule and wiring; {sum(members.values())} members of the rows, {len(members)} different; no way of at most {most} pieces writes them:"]
    out += [f"   {name:22s} {sum(members[one] for one in members if holds(missed[one])):5d} members, {sum(holds(missed[one]) for one in members):4d} different" for name, holds in shares]
    kinds: collections.Counter = collections.Counter()
    tokens: collections.Counter = collections.Counter()
    for one in never:
        strong = {kind for kind, count in helps[one].items() if count >= half} or {"nothing in half of the combinations"}
        for kind in {"changed over" if kind.endswith("changed over") else kind for kind in strong}:
            kinds[kind] += 1
            tokens[kind] += members[one]
    out += ["", "what would write those no combination writes, in at least half of the combinations (different members, members; a member counts once for each kind):"]
    out += [f"   {count:4d} {tokens[kind]:4d}  {kind}" for kind, count in kinds.most_common()]
    out += ["", "the members no combination writes (how often, where first; what would write them, in how many combinations):"]
    for one in never:
        said = ", ".join(f"{kind} {count}" for kind, count in helps[one].most_common(4)) or "nothing of these"
        out.append(f"   {one[0]:18s} {members[one]:2d}x {lines_of[one][0]:9s} {said}")
    return "\n".join(out)


def member(line: Line, index: int) -> str:
    alive = sum(stand is not None for stand in line.kept[index])
    return f"~{line.words[index]}" if not line.rows[index] else f"{line.words[index]} {len(line.rows[index])}>{alive}"


@dataclass
class Line:
    """
    A line as a row of ways: its members (a word, or a stretch of a word between benches as word:stretch), the ways
    of each, what is left of each way (None when struck), the breaks, the bench in front of each ("" when none), the
    spellings of each in the signs of the wheel (none for a word with a sign off the wheel, or nothing beside a bench),
    and whether the member is the rest of a word behind its head.
    """

    name: str
    words: list[str]
    rows: list[list[ways.Way]]
    kept: list[list[knife.Stand | None]]
    breaks: list[bool]
    benches: list[str]
    spelled: list[tuple[knife.Letters, ...]]
    parted: list[bool]


@dataclass(frozen=True)
class Step:
    """Two neighbours both written: the line, the words, the kind of pair, the smallest turn between them (degrees, signed; NO_TURN when no single disc), the disc that makes it, the ways of each word."""

    line: str
    first: str
    second: str
    kind: str
    turn: float
    turner: int
    ways: tuple[int, int]


@dataclass(frozen=True)
class Setting:
    """A word with few ways, by itself: as written, how often it stands in the lines, its ways, and per mark of a disc on a ring of another disc the sign all the ways put it on."""

    word: str
    times: int
    ways: tuple[ways.Way, ...]
    marks: dict[tuple[int, int], str]


@dataclass(frozen=True)
class Parted:
    """A word parted at a sign inside it: the line, the word, the sign, the spellings of the stretch in front of the sign and of the stretch behind it."""

    line: str
    word: str
    sign: str
    front: tuple[knife.Letters, ...]
    back: tuple[knife.Letters, ...]


@dataclass(frozen=True)
class Keyed:
    """A word with the word before it: the line, the two words, the key signs of the word before, the spellings of what is to be written."""

    line: str
    before: str
    word: str
    keys: frozenset[str]
    rest: tuple[knife.Letters, ...]


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
