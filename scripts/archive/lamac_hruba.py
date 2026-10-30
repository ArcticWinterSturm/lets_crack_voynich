"""
Brute force over the procedures of wheel_programs.py (RemoteFox, 14 Oct 2026: "hrubá síla vymrdá řešení"): every
distinct table a program gives becomes a device for the wheel breaker, scored on the manuscript with a short
annealing, and the list is ranked. Runs in shards for the queue (--shard i --shards n).

Per program  the pieces of the table (all turns); the text (6 pages, hands 2 and 3) cut greedily longest-first into
             them; a piece at the line's turn -> the start item (first start item that writes it at that turn) ->
             one key item -> 0 or 1 letter; the turn per page (offset), per line (offset + line order), or
             nothing when the program never crosses the seam. Skipped when fewer than --min-cover of the text's
             pieces are pieces of the table.
Reading      the canon (remotefox/remotefox_abeceda.md; --sh bench --bench-order open, the default): the manuscript
             (ZL3b-n.txt as label_pages reads it, never the corpus's merging of sh -> ch) and every piece of the
             table are cut into units (canon_alphabet.UNIT, as wheel_part_gate: the a family ain, aiin, air, ar, al, am ... one
             unit kept as written) and read with every reading of a word as an alternative (fingerprints.readings, alphabet units): ch ->
             e e; a glyph written into a bench is e + X + e in any of the orders Xee, eXe, eeX (ckh -> k e e / e k
             e / e e k, cth -> t, cph -> p, cfh -> f the same); sh is the bench with s, r or d (nine readings); a
             bare c is e, and before a bare gallows also the begun bench with it (c t -> e t, or t e e / e t e /
             e e t; I111); t, k, p, f stay apart, k and t always, p and f unless --merge-pf (f -> p, also in the
             benches); g -> m, bare h -> e, j -> d, b -> i n, u -> an, a run of i outside the a family -> i, a
             numbered sign one character. A word of the text is cut in the reading the program's pieces compose
             (any reading of any piece): the reading with the fewest glyphs no piece covers, then the fewest
             pieces, then the canonical one; per program, not per turn. --bench-order fixed keeps Xee only. A canon
             reading needs a --tag naming it (shbench_open_s2_cap2, with mergepf for --merge-pf), so its job and checkpoint
             (hruba_<k>of<n>_<lang>_shbench_open_s2_cap2) never meet the older runs. --sh glyph (tag shglyph_s2_cap2) reads
             as the runs before 20 Oct did: the text and the pieces as written, cut by lines.GLYPHS (sh, ch, the
             bench gallows one glyph each, the a family cut into a, i..., n). Records carry sh, bench_order,
             merge_pf and foreign.
Plant        `--plant "k3 prev whole + next next proj_above"`: the control. The planted program must be a cipher one
             can read back: every letter of the key a piece of its own at every turn, and the turn mattering (that
             one: 19 of 19 letters on 19 pieces at all 17 turns, the 17 turns all differ). The sieve's plant
             k2 below proj_below is no such cipher (per turn 11 to 18 of 19 letters write, on 9 to 13 pieces) and
             no anneal reads it back (20 Oct: 0 of 19 letters at 2e4 moves, 4 of 19 at 1e6). The sample keeps its shape (its pages, the number of words
             of every line) but its words are the language enciphered by that program: a letter -> its item of the
             start ring (the key by use, as the sieve's) -> the piece the program writes from it at the line's
             turn, the turn a random offset per page plus the line's order on the page. The pieces of a word are
             written one after another as the wheel writes them (EVA) and the word is then read as a word of the
             manuscript is, every reading an alternative. The program joins the shard first; the last line says
             FOUND / close / MISSED with its rank among the annealed programs by min(gain, vs_single), as
             lamac_hruba_rank ranks them, and how many letters of the planted key the anneal gave back.
             --plant-foreign F (all three rules of turns, with --plant-errors too): a cipher the program writes
             only in part. The k2 plants write 95 to 97 % of their pieces, the best programs on the manuscript
             51 to 64 % (at the rule's turns 81 to 88 % against 14 to 19 %). A share F of the plant's pieces (a
             letter's piece, drawn per piece) is put aside for a chunk the program does not write at that turn,
             carrying no letter: a run of as many units (canon_alphabet.UNIT, as written) out of a random word of
             the sample's own manuscript lines, drawn again while any piece of it, cut as the device cuts it in
             the canon reading, is written by the program at that turn (a unit shorter when no run of the length
             will do; ForeignPieces). The manuscript, not the
             pieces of the wheel's other items: those are mostly pieces of the table at another turn, so they
             would lower the cover at the turn and leave the cover ~0.95, unlike the manuscript. The draws come
             from a generator of their own, so the plain text, the key, the turns and the errors stay those of
             F = 0 (with prevword the turn follows the last unit as written, so after a foreign last unit the
             turns and the draws go their own way), and F = 0 is the plant as before bit by bit. The tag carries
             F (for40 for 0.4). That replaces letters: at F 0.7 the plain text keeps 30 % of them and no language
             model reads it (20 Oct: the plant's letters cost 3.93 bits a piece, the price of a drop 3.92).
             --plant-foreign-mode insert (tag ins70 for 0.7): the scribe's nulls between the enciphered letters,
             the plain text whole. After every letter's piece a geometric number of chunks, the next one with
             probability F (F / (1 - F) chunks a letter on average, so F of the output's pieces are foreign; F
             under 1); a chunk as above (as many units as the piece just written, at its turn, the same source and
             redraw). With prevword the turn of the next word follows the last unit as written, which is a null
             in about F of the words; the scribe turns by the null, the reader too.
             --plant-shape manuscript (tag segment msh; 21 Oct 2026): the plant above puts a plain word into a
             manuscript word, a letter a piece, 18.7 glyphs and 16.6 readings a word against the manuscript's
             4.5 and 2.1, so every control carried some four times what a word of the manuscript can. In the
             manuscript's shape every word of the sample keeps its length in pieces as the plant's program cuts
             it, and its slots take the next letters of one plain text running across the words; an insert null
             takes a slot of its own (share F, as many units as the manuscript's piece there), a replace null
             puts a letter's piece aside as above (planted_lines_manuscript).
             --plant-foreign-draw any (tag segment fany; 26 Oct 2026, the audit of 25 Oct): a foreign chunk as it
             falls out of the manuscript, not drawn again when the program writes a piece of it at the turn, so
             the plant's foreign chunks are pieces of the table as often as the manuscript's own are.
             --plant-error-kind local (tag segment errloc, --plant-shape manuscript): the scribe's errors only a
             wrong letter or a copying slip of one unit, never a word left out nor a slipped click, which put the
             rest of the line at the wrong turns (the canon: a slip stays local).
             --plant-unfiltered (a try only): the planted program annealed even when --min-cover or the fewest
             written pieces would skip it, the rivals filtered as in the run; its record lists past_filters.
Turns        (s2) not annealed: per page the offset under which the program writes most of the page's pieces,
             a line's turn the offset plus its order on the page (coverage_turns; the null finds its own). The key
             alone is annealed on the pieces read as item signs (anneal_at_coverage_turns).
             --turns indicator --step K (RemoteFox, 20 Oct 2026; Alberti-like, a scribe without compute): the scribe
             makes up a letter, writes it at the start of the line and sets the beak between the rings to it; then
             every chunk of the plain text gives one word of the manuscript, and after every chunk the wheel turns by
             the fixed K. The simplest reading: the indicator is the first unit of the line (canonical reading),
             taken out of the text (it ciphers no letter; --indicator word takes the whole first word, its first
             unit the indicator); its place is its place on the row of ring 2 (row_places: o l d r v x k m f/p . t r
             @170 @171 y e @172, places 0 to 16, r on 3 and 11 counted at 3, the item @169;v no sign); the beak is a
             mark of the inner part (rings 3 and 4) that the scribe sets under that place, so the turn at the cut
             2/3 (wheel_programs: a turn is clicks of a row place) is OFFSET + DIRECTION * place, then + K per word:
             the j-th word of the line (0 after the indicator) at OFFSET + DIRECTION * place + K * j, mod 17. Where
             the beak stands at turn 0 (OFFSET) is not known: one offset for the whole text, where the program writes
             most of the pieces (as coverage_turns; the null finds its own). --direction -1 the other sense of the
             row. A line whose indicator is no row sign (s, q, a bench...) has no turn: its words are left out.
             --turns prevword --step K (RemoteFox, 20 Oct 2026: "šifra šev nesmazala, protože ho vytváří"): the
             first word of a line as with the indicator, every next word at OFFSET + DIRECTION * the place of the
             last unit of the word before it (canonical reading) + K; when that unit is no row sign the wheel stays
             (the turn of the word before). Under a rule a table whose pieces do not depend on the turn
             (turn_matters False) is skipped before anything else ("turn does not matter"): no rule of turns can
             tell it from the run without turns (22 Oct 2026: under s3b such tables were 10 % of the annealed
             programs of prevword k0 and 24 % of its time, and the verdicts left them out; s3c had already set
             them aside as unmeasurable, after cutting the text and five draws of its null, ~0.2 s a table).
             --turns prevring --in-ring X (RemoteFox 22 Oct 2026: s and the a family stand on the wheel; that
             prevword cannot turn after them is our model, input and output on the row, not the wheel): as
             prevword, the last unit of the word before looked up on the input ring X (input_places: the row
             with s on the hook r, ring 1, 3 or 4 alone or behind the row, its one-unit items or every unit of
             its items, the a family as one sign); a unit on several places gives every place as an
             alternative and the reader takes, per word, the one under which the program writes most of the
             word's pieces (word_turns_at; the scribe of the plant takes any of them at random); a unit not on
             X leaves the wheel where it was. The output ring is the program's start ring (k1 to k4), so the
             list of programs spans it. Tag segment prevring + in<X without + and _> (inrowring4sign). The
             tag carries the rule: ind_k<K> or prevword_k<K> (km1 for -1), rev
             for --direction -1, indword for --indicator word (shbench_open_s2_cap1_ind_k2). --min-turn-cover skips a
             program writing fewer of the pieces at the rule's turns (the best offset) before any anneal (a cheap
             prefilter; the seam table I90 itself is no filter, the program's seam depends on the key).
             The plant of a rule (planted_lines_by_rule) enciphers so: a random offset for the text, per line a
             random row letter as the indicator glued to the first word (its own word with --indicator word), a
             plain word one chunk; --plant-errors R the scribe's slips, R per chunk split evenly: a wrong letter in
             the chunk, a chunk left out (the wheel turned all the same), the wheel slipped one click (kept for the
             rest of the line with the indicator, one word with prevword).
Cells        (s2) a letter is a sign, not an item (lamac_hruba.item_cells): on ring 2 the four copies of a row place
             are one cell (f and p of place 9 one place), on rings 1, 3 and 4 the one-sign items of a sign one cell,
             a word item its own; --cells item keeps a cell per item (tag segment cellitem). The plant enciphers so:
             a letter is a cell, an occurrence starts from one of its items writing at the turn.
Score        (s2, 20 Oct 2026) a piece no item writes at the line's turn writes nothing: no cell of the key, the
             price of a drop (--foreign keep gives it a cell of its own as before, for reproduction; with it the
             anneal ran the plant to wrong turns where 324 such pieces were a free substitution); the cap of a
             letter holds over every cell of the key (lamac.allowed, kolo.frequency_key). Before s2 the plant's
             anneal beat its own key (3.091 bits against 3.182, 3 of 19 letters; hruba_plant_truth.py). Every run
             needs a --tag with the segment s2 (and keepforeign with --foreign keep), so its jobs and checkpoints
             never meet the runs of the old score; and the segment of its cap (cap1 without homophones, cap2), so
             the ranking without homophones and with them never meet either.
             Bits per piece (kolo.WheelJob), --moves annealing moves, against ONE null: the same program on the
             wheel with the texts of every ring shuffled among its arcs (the null of the theory breaker; a mere
             relabeling of items the key absorbs, a relabeling per turn is freer than the program). The null's
             pieces differ from the program's, so the null cuts the text its own way. Gain = null - program. Written as one line per program to the run
             file; lamac_hruba_rank.py sorts the shards. The winners then get the full run with the control
             through lamac_teorie-like settings.
             --score s3 (21 Oct 2026; tag segment s3b instead of s2; s3 named the runs whose null broke the cells' counts, see regrouped_cells): s2 rewards cover, not reading. A piece written
             at its turn costs its letters, and a free key reads any consistent reading of a structured text at
             ~3.65 bits a written piece against a drop at 3.92, so a program writing 84 % of the pieces at every
             turn (k2 quarter proj_above) took ~0.2 bit a piece for nothing, and a cipher writing 18 % of them
             could not beat it even with its own key (break-even near a third). s3 asks whether the program's
             TABLE reads the pieces it writes: the null is the same written pieces at the same turns read by a
             consistent random grouping into the same cells (regrouped_cells: a piece one cell at every turn,
             every cell as many written places as under the program), annealed with the program's draws. The
             written and the dropped pieces are the same in both, so the drops cancel and the cover with them:
             gain = (regrouped - program) bits per written piece (the drops at the unigram entropy taken out of
             both). A table that groups the pieces no better than chance for the language gets ~0 whatever its
             cover (21 Oct, the insert plant text at F 0.7: k2 quarter proj_above +0.017 at 84 % written, the
             plant +0.21 at 18 %). Not chosen: the turn-blind reading (the cell a piece stands for most often):
             the plant's pieces name their item at 82 % of the places without the turn, so it read the plant
             nearly as well (+0.04); the written places shuffled: that strips the text's own order too and gave
             the table +0.14. A program writing fewer pieces at its turns than max(300, 5 % of its pieces), or
             --min-written, is skipped before any anneal ("few written"), so a handful of pieces cannot win by
             overfitting (a true program writes 600 to 1000 of the 5600 to 10900 pieces of 6 pages). The shuffled
             wheel is not annealed under s3 (no null in the record); vs single stays in the record, the ranking is
             the s3 gain alone. The gain carries what a program's grouping makes of the manuscript's own structure
             (21 Oct, the manuscript against its words shuffled across the sample: k2 quarter proj_above +0.078
             and +0.077, 49 programs on the shuffled text up to +0.12, sd 0.11): --null-text shuffled (tag nsh)
             scores every program again on the run's text with its words shuffled across the lines (the pages,
             the line lengths and the indicators kept, the order of the words and their turns gone) and ranks by
             gain_diff = gain - gain on the shuffled text; five anneals a program instead of three. The ranking
             (rank in the record) is min(gain, gain_diff) = gain - max(0, gain on the shuffled text): a program
             reading the shuffled text worse than its null took a diff of +0.3 on the plant's text without
             reading it (21 Oct, prevword controls), it gains nothing by that. --max-cover X with --min-cover Y
             anneals only programs of cover Y to X (tag segment covYtoX), the complement of a run at the floor X.
             --score s3c (21 Oct 2026; tag segment s3c) mends the two faults of the s3b null. One draw was noise
             (sd 0.07 to 0.09 over draws even at 16 cells; 21 of 23 prevword candidates above +0.15 fell under it
             against the mean of 20), so the gain is the mean over --null-draws K exact regroupings (default 5,
             gain_sd in the record). And the null did not keep the cells' counts when one piece dominates (frm
             sh70 `e` 7313 of 14275 places: 6 to 10 cells filled of 13), so the s3c null deals out the
             program's fragments, never more or fewer places to a cell than the program puts there
             (exact_regroupings, why there). Where the fragments are few and large no such dealing gets away
             from the program's own grouping, and no null can test it: a program whose null_overlap (0 chance,
             1 the program) is above S3C_MAX_OVERLAP on the text or the shuffled one is skipped before any
             anneal as "unmeasurable", with no score (a table, turn_matters False, always: its fragments are its
             pieces). Records keep score s3 (the ranking as s3) with s3_null exact, null_draws, null_overlap,
             gain_sd. Cost: 2 + K anneals a program, 3 + 2K with nsh (s3b 3 and 5).

Word link    (23 Oct 2026, RemoteFox: everywhere, to verify) every annealed program's record carries wl_* fields: the
             text read with the key found (per word the letters of its pieces, a word without a turn splits the
             line) through word_link.judge: the excess of the word -> next word MI over the in-line permutation
             (whole words, inner without the edge letters, length, top 20), z, the diversity and the class
             (degenerate / garbage / language / none) against period languages of the same shape. Reported in the
             record and the line; the ranking does not use it. Records before it have no wl_* fields.

Source     the list of programs (--programs, else VOYNICH_PROGRAMS, else wheel_programs_list.jsonl in data/; 19 MB,
             on every machine), the shard's programs by the same modulo split as the tables file, each program's
             table built right before it is annealed (25 ms); --tables reads the prebuilt tables of a tagged round
             instead (v2). The list and the tables file hold the programs in the same order (checked 15 Oct 2026
             over all 111 859 lines), so a shard's programs are the same from either.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_hruba.py --programs wheel_programs_list_v1_nad_nulou.jsonl --shard 0 --shards 6000 --lang latin --tag shbench_open_s2_cap2 --checkpoint checkpoints/hruba_0of6000_latin_shbench_open_s2_cap2.json > lamac_hruba_0of6000_latin_shbench_open_s2_run.txt
PYTHONPATH=../scripts python ../scripts/lamac_hruba.py --plant "k3 prev whole + next next proj_above" --programs wheel_programs_list_v1_nad_nulou.jsonl --shard 1 --shards 6000 --lang latin --tag shbench_open_s2_cap2
PYTHONPATH=../scripts python ../scripts/lamac_hruba.py --sh glyph --shard 0 --shards 480 --lang ofr --tag shglyph_s2_cap2 --checkpoint checkpoints/hruba_0of480_ofr_shglyph_s2_cap2.json   (the reading before 20 Oct)
PYTHONPATH=../scripts python ../scripts/lamac_hruba.py --turns indicator --step 2 --plant "k3 prev whole + next next proj_above" --plant-errors 0.04 --shard 1 --shards 75 --lang latin --cap 1 --tag shbench_open_s2_cap1_ind_k2
"""

from __future__ import annotations

import re
import sys
import json
import time
import random
import argparse
import dataclasses
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import fingerprints as fp  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import wheel_programs as wp  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from lines import GLYPHS  # noqa: E402
import word_link as wl  # noqa: E402
from language_model import Language  # noqa: E402

OPTIONAL_TAG_PARTS = {"mergepf", "keepforeign", "cellitem", "ind", "prevword", "prevring", "rev", "indword", "msh", "nsh", "fany", "errloc"}
FOREIGN_SEGMENT = re.compile(r"(?:for|ins)\d+")
FOREIGN_MODE_SEGMENT = {"replace": "for", "insert": "ins"}
FOREIGN_TRIES = 200
S3_MIN_WRITTEN = 300
S3_MIN_SHARE = 0.05
RULE_SEGMENT = {"indicator": "ind", "prevword": "prevword", "prevring": "prevring"}
IN_RINGS = (1, 3, 4)
IN_RING_NAMES = ("row_hook3", "row_hook11", "row_hook3+11") + tuple(f"{base}ring{r}_{units}" for r in IN_RINGS for base in ("", "row+") for units in ("sign", "any")) + tuple(f"row+afam{r}" for r in IN_RINGS)
SCORES = ("s2", "s3", "s3c")
S3_SCORES = {"s3", "s3c"}
SCORE_SEGMENT = {"s2": "s2", "s3": "s3b", "s3c": "s3c"}
SCORE_SEGMENTS = {"s2", "s3", "s3b", "s3c"}
S3C_DRAWS = 5
S3C_SWAPS = 1000
S3C_MAX_OVERLAP = 0.25
ROW_SAME_PLACE = {"p": "f"}
INDICATOR_LETTERS = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "t", "y", "e")
WL_DRAWS = 10
WL_BAND_WINDOWS = 2
WL_BAND_DRAWS = 5


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    reading = reading_of(args)
    tagged = lamac.page_lines(args.hand, args.sample, rng)
    pages = [words[0][1:] for words in tagged]
    lines = [words[1:] for words in tagged]
    wheel = wp.Wheel(kolo.load_rings())
    mine, n_tables = shard_programs(args)
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    rule = turn_rule_of(args)
    planted_key: dict[str, tuple[int, ...]] = {}
    if args.plant:
        planted = sito.parse_program(args.plant)
        nulls = foreign_pieces_of(args, wheel, planted, lines)
        plant_rule = dataclasses.replace(rule, in_ring=args.plant_in_ring) if args.plant_in_ring else rule
        if args.plant_shape == "manuscript":
            lines, planted_key, _ = planted_lines_manuscript(wheel, planted, pages, lines, lang, random.Random(1011), args.cells, plant_rule, args.plant_errors, nulls, args.plant_error_kind)
        elif rule:
            lines, planted_key, _ = planted_lines_by_rule(wheel, planted, lines, lang, random.Random(1011), args.cells, plant_rule, args.plant_errors, nulls)
        else:
            lines, planted_key = planted_lines(wheel, planted, pages, lines, lang, random.Random(1011), args.cells, nulls)
        mine = [(planted, None)] + [(prog, key) for prog, key in mine if str(prog) != args.plant]
    text = [[word_readings(w, reading) for w in words] for words in lines]
    rel: list[list[int | None]] | None = None
    if rule:
        text, indicators = split_indicators(text, rule)
        rel = relative_turns(text, indicators, rule, row_places(wheel.rings), rule_places(wheel.rings, rule))
    null_text: tuple[list, list[list[int | None]] | None] | None = None
    if args.null_text == "shuffled":
        shuffled = shuffled_words(text, random.Random(1009))
        null_text = (shuffled, relative_turns(shuffled, indicators, rule, row_places(wheel.rings), rule_places(wheel.rings, rule)) if rule else None)
    n_words = sum(len(row) for row in text)
    n_glyphs = sum(len(w[0]) for row in text for w in row)
    n_readings = sum(len(w) for row in text for w in row)
    source = f"the language {args.lang} enciphered by {args.plant}" if args.plant else f"hand {args.hand}"
    turned = f"turn per {args.state}" if not rule else f"{describe_rule(rule)}, {sum(t for row in turned_words(rel) for t in row) / max(1, n_words):.0%} of the words with a turn"
    errors = f", scribe's errors {args.plant_errors:.0%} of the chunks ({args.plant_error_kind})" if args.plant and args.plant_errors else ""
    drawn = "manuscript chunks the program does not write at the turn" if args.plant_foreign_draw == "avoid" else "manuscript chunks as they fall, written by the program or not"
    errors += f", {args.plant_foreign:.0%} of the pieces foreign ({args.plant_foreign_mode}: {drawn})" if args.plant_foreign else ""
    errors += ", in the manuscript's shape (its words' lengths in pieces, one plain text across them)" if args.plant and args.plant_shape == "manuscript" else ""
    print(f"{source}{errors}: {len(text)} lines on {len(set(pages))} pages, {n_words} words, {n_glyphs} glyphs, {n_readings / max(1, n_words):.2f} readings per word (sh {args.sh}, bench order {args.bench_order}, p and f {'merged' if args.merge_pf else 'apart'}); tables {n_tables} in all, {len(mine)} in this shard; language {args.lang}; {args.moves} moves per program, {turned}")
    sys.stdout.flush()
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
    records = json.loads(args.checkpoint.read_text()).get("records", []) if args.checkpoint and args.checkpoint.exists() else []
    done = {r["program"] for r in records}
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    if args.checkpoint:
        lamac.yield_to_holder(args.checkpoint, started_at)
    lamac.install_stop()
    run_started, run_done = time.time(), 0
    for k, (prog, key) in enumerate(mine):
        if lamac.stop_requested():
            print("   stopped on request between programs, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
        name = str(prog)
        if name in done:
            continue
        if status_name(args):
            write_status(args, k, len(mine), name, run_started, run_done, records)
        run_done += 1
        device = ProgramDevice(wheel, prog, key if key is not None else table_key(wheel, prog), reading, args.foreign, args.cells)
        items = [[(li, device.cut(w)) for w in words] for li, words in enumerate(text)]
        n_pieces = sum(len(ps) for row in items for _, ps in row)
        covered = sum(1 for row in items for _, ps in row for p in ps if p in device.item_of)
        cover = covered / max(1, n_pieces)
        unfiltered = args.plant_unfiltered and name == args.plant
        line = {"program": name, "start": prog.start, "turn_matters": device.turn_matters, "pieces": len(device.pieces), "cover": round(cover, 3), "sh": args.sh, "bench_order": args.bench_order, "merge_pf": args.merge_pf, "foreign": args.foreign, "cells": args.cells}
        if cover < args.min_cover and unfiltered:
            line.setdefault("past_filters", []).append("cover")
        elif cover < args.min_cover:
            line["skipped"] = "málo kusů"
            record(args, records, line, started_at)
            continue
        if args.max_cover is not None and cover >= args.max_cover:
            line["skipped"] = "cover above"
            record(args, records, line, started_at)
            continue
        if rel is not None and not device.turn_matters:
            line["skipped"] = "turn does not matter"
            record(args, records, line, started_at)
            continue
        cut = [[ps for _, ps in row] for row in items]
        if rel is not None:
            offset, turn_cover = best_offset(device, cut, rel)
            line.update({"offset": offset, "turn_cover": round(turn_cover, 3)})
            if turn_cover < args.min_turn_cover:
                line["skipped"] = "turn cover"
                record(args, records, line, started_at)
                continue
        if args.score in S3_SCORES:
            word_turns = fixed_word_turns(device, cut, pages, args.state, rel)
            written = written_pieces(device, cut, word_turns)
            line["written"] = written
            if written < min_written(args, cut, rel) and unfiltered:
                line.setdefault("past_filters", []).append("written")
            elif written < min_written(args, cut, rel):
                line["skipped"] = "few written"
                record(args, records, line, started_at)
                continue
            if args.score == "s3c":
                texts = [(cut, word_turns)]
                if null_text is not None:
                    shuffled_cut = [[device.cut(w) for w in words] for words in null_text[0]]
                    texts.append((shuffled_cut, fixed_word_turns(device, shuffled_cut, pages, args.state, null_text[1])))
                overlap = s3c_unmeasurable(device, texts, args.null_draws)
                if overlap is not None:
                    line |= {"skipped": "unmeasurable", "null_overlap": round(overlap, 3)}
                    record(args, records, line, started_at)
                    print(f"   {name:<60} cover {cover:.0%} | written {written} | UNMEASURABLE: the exact null cannot leave the program's grouping (overlap {overlap:.2f} > {S3C_MAX_OVERLAP}), no score", flush=True)
                    continue
        job_args = argparse.Namespace(**vars(args))
        job_args.checkpoint = None
        job_args.status_dir = None
        job = kolo.WheelJob(job_args, lang, drop_cost, device, {0: 0})
        job.name = f"hruba_{'plant_' if args.plant else ''}{args.shard}of{args.shards}_{args.lang}" + (f"_{args.tag}" if args.tag else "")
        job.state = {"done": {}, "phase": None}
        started = time.time()
        scored, key_found, sc = score_program(job, device, cut, pages, args.state, rel, args.score)
        pieces, share = lang.segment(sc.stream(), min_len=5)
        turns = scored.pop("turns")
        if null_text is not None:
            scored |= shuffled_fields(job, device, null_text, pages, args.state, scored["gain"], args.score)
        line.update(scored | {"lexicon": round(share, 3), "seconds": round(time.time() - started), "turns": turns})
        if name == args.plant:
            line["letters_right"], line["letters_of"] = letters_back(device, planted_key, key_found)
        record(args, records, line, started_at)
        at_rule = "" if rel is None else f" | offset {line['offset']}, turn cover {line['turn_cover']:.0%}"
        if args.score in S3_SCORES:
            sd = f" sd {line['gain_sd']:.3f} over {line['null_draws']} draws, overlap {line['null_overlap']:.2f}" if args.score == "s3c" else ""
            against = f"written {line['written']} | letters {line['letters']:.3f}, regrouped {line['letters_null']:.3f} | gain {line['gain']:+.3f}{sd}"
            if null_text is not None:
                sd = f" sd {line['gain_shuffled_sd']:.3f}" if args.score == "s3c" else ""
                against += f" | shuffled: written {line['written_shuffled']}, gain {line['gain_shuffled']:+.3f}{sd} | diff {line['gain_diff']:+.3f} | rank {line['rank']:+.3f}"
        else:
            against = f"null {line['null']:.3f} | gain {line['gain']:+.3f}"
        print(f"   {name:<60} cover {cover:.0%}{at_rule} | single {line['single']:.3f} | program {line['program_bits']:.3f} | {against} | lexicon {share:.2f} | word link {line['wl_class']} inner {line['wl_inner']:+.3f} z {line['wl_inner_z']} | {time.time() - started:.0f} s")
        sys.stdout.flush()
    if args.plant:
        print(plant_verdict(records, args.plant), flush=True)
    if args.checkpoint:
        args.checkpoint.write_text(json.dumps({"records": records, "finished": True, "done": {}}, ensure_ascii=False))
        lamac.push_checkpoint(args.checkpoint)
    if status_name(args):
        write_status(args, len(mine), len(mine), "done", run_started, run_done, records, final=True)
    print("done")


def shuffled_fields(job: kolo.WheelJob, device: ProgramDevice, null_text: tuple[list, list[list[int | None]] | None], pages: list[str], state: str, gain: float, score: str = "s3") -> dict:
    """
    The s3 (or s3c) of the same program on the run's text with its words shuffled (--null-text shuffled): annealed
    at that text's own turns of the rule, regrouped as on the text; diff = the text's gain - the shuffled text's gain.
    """
    text, rel = null_text
    cut = [[device.cut(w) for w in words] for words in text]
    if rel is None:
        bits = anneal_at_coverage_turns(job, "n:states", device, cut, pages, state)[0]
    else:
        bits = anneal_at_rule_turns(job, "n:states", device, cut, rel)[0]
    word_turns = fixed_word_turns(device, cut, pages, state, rel)
    if score == "s3c":
        f = s3c_fields(job, device, cut, word_turns, bits, null_draws(job.args), "n")
        extra = {"gain_shuffled_sd": f["gain_sd"], "null_overlap_shuffled": f["null_overlap"]}
    else:
        f, extra = s3_fields(job, device, cut, word_turns, bits, "n"), {}
    return {"written_shuffled": f["written"], "gain_shuffled": f["gain"], "gain_diff": round(gain - f["gain"], 3), "rank": round(min(gain, gain - f["gain"]), 3)} | extra


def shuffled_words(text: list[list], rng: random.Random) -> list[list]:
    """The words of the text shuffled across all its lines, every line as many words as before (the pages and the indicators stay)."""
    words = [w for row in text for w in row]
    rng.shuffle(words)
    out, at = [], 0
    for row in text:
        out.append(words[at : at + len(row)])
        at += len(row)
    return out


def min_written(args: argparse.Namespace, cut: list[list[list[str]]], rel: list[list[int | None]] | None) -> int:
    """
    The fewest written pieces s3 anneals: --min-written when given, else max(300, 5 % of the program's pieces with
    a turn) (21 Oct 2026: the sample of 6 pages has 5600 to 10900 pieces a program, a true program writes 600 to
    1000 of them; a fixed 1000 dropped the plant's own program on the manuscript, 638).
    """
    if args.min_written is not None:
        return args.min_written
    turned = None if rel is None else turned_words(rel)
    n = sum(len(ps) for k, row in enumerate(cut) for j, ps in enumerate(row) if turned is None or turned[k][j])
    return max(S3_MIN_WRITTEN, round(S3_MIN_SHARE * n))


def score_program(job: kolo.WheelJob, device: ProgramDevice, cut: list[list[list[str]]], pages: list[str], state: str, rel: list[list[int | None]] | None, score: str) -> tuple[dict, dict, kolo.WheelScorer]:
    """
    One program scored (see Score in the module): the single reading, the program at the turns of its rule, and
    the null of the score (s2 the shuffled wheel, s3 the regrouped reading of the same written pieces). Returns
    the fields of its record, the key found and the program's scorer.
    """
    single = [[(0, ps) for ps in row] for row in cut]
    b1 = job.anneal("p:single", single, 1, set(), job.floor)[0]
    if rel is None:
        bw, turns, key_found, sc = anneal_at_coverage_turns(job, "p:states", device, cut, pages, state)
        word_turns = [[t] * len(row) for t, row in zip(turns, cut)]
    else:
        bw, _, word_turns, key_found, sc = anneal_at_rule_turns(job, "p:states", device, cut, rel)
        turns = [row[0] for row in word_turns if row and row[0] is not None]
    fields = {"single": round(b1, 3), "program_bits": round(bw, 3)} | word_link_fields(read_lines(cut, word_turns, sc))
    if score == "s3":
        fields |= s3_fields(job, device, cut, fixed_word_turns(device, cut, pages, state, rel), bw)
    elif score == "s3c":
        fields |= s3c_fields(job, device, cut, fixed_word_turns(device, cut, pages, state, rel), bw, null_draws(job.args))
    else:
        if rel is None:
            null = anneal_at_coverage_turns(job, "p:null0", device.shuffled(random.Random(1000)), cut, pages, state)[0]
        else:
            null = anneal_at_rule_turns(job, "p:null0", device.shuffled(random.Random(1000)), cut, rel)[0]
        fields |= {"null": round(null, 3), "gain": round(null - bw, 3)}
    fields |= {"vs_single": round(b1 - bw, 3), "turns": Counter(turns).most_common(3)}
    return fields, key_found, sc


def read_lines(cut: list[list[list[str]]], word_turns: list[list[int | None]], sc: kolo.WheelScorer) -> list[list[str | None]]:
    """The text read by the scorer's key, line by line: a word the letters of its pieces ('' none), None a word without a turn."""
    out, k = [], 0
    for row, trow in zip(cut, word_turns):
        line: list[str | None] = []
        for ps, t in zip(row, trow):
            if t is None:
                line.append(None)
                continue
            line.append("".join(sc.out[k : k + len(ps)]))
            k += len(ps)
        out.append(line)
    return out


def word_link_fields(lines: list[list[str | None]]) -> dict:
    """
    The word -> word link of the text read (word_link.py, RemoteFox 23 Oct 2026): excess over the in-line
    permutation per variant, the diversity and the class against the period languages of the same shape (a
    band of WL_BAND_WINDOWS windows a language: one window cut real prose as garbage). Reported, never ranked by.
    """
    verdict = wl.judge(lines, draws=WL_DRAWS, band_windows=WL_BAND_WINDOWS, band_draws=WL_BAND_DRAWS)
    return wl.record_fields(verdict)


def s3_fields(job: kolo.WheelJob, device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]], program_bits: float, phase: str = "p") -> dict:
    """
    The score s3 of a program annealed at `word_turns` to `program_bits` (see Score in the module): the regrouped
    reading of the same written pieces annealed with the program's draws, and the gain per written piece. The
    written and the dropped pieces are the same in both, so the drops cancel: gain = (null - program) bits over
    the written pieces.
    """
    regrouped = regrouped_cells(device, cut, word_turns, random.Random(1000))
    items = items_at_turns(device, cut, word_turns, regrouped)
    bits, _, _, sc = job.anneal_wheel(f"{phase}:regrouped", items, 1, {0: 0}, FixedTurns(device), job.floor, seed_name=f"{phase}:states")
    written = written_pieces(device, cut, word_turns)
    n, drops = sc.n, sc.n - written
    letters = (program_bits * n - drops * job.drop_cost) / max(1, written)
    letters_null = (bits * n - drops * job.drop_cost) / max(1, written)
    return {"score": "s3", "written": written, "turn_written": round(written / max(1, n), 3), "regrouped": round(bits, 3), "letters": round(letters, 3), "letters_null": round(letters_null, 3), "gain": round(letters_null - letters, 3)}


def s3c_fields(job: kolo.WheelJob, device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]], program_bits: float, draws: int, phase: str = "p") -> dict:
    """
    The score s3c of a program annealed at `word_turns` to `program_bits` (see Score in the module): as s3, but
    against the mean of `draws` exact regroupings (exact_regroupings), each annealed with the program's draws;
    the gain is the mean over the draws, gain_sd their spread. A program whose null cannot leave its own
    grouping (null_overlap above S3C_MAX_OVERLAP) is not scored here: see s3c_unmeasurable.
    """
    nulls, overlap = exact_regroupings(device, cut, word_turns, draws)
    written = written_pieces(device, cut, word_turns)
    bits = []
    for k, cells in enumerate(nulls):
        items = items_at_turns(device, cut, word_turns, fragment_cells=cells)
        b, _, _, sc = job.anneal_wheel(f"{phase}:exact{k}", items, 1, {0: 0}, FixedTurns(device), job.floor, seed_name=f"{phase}:states")
        bits.append(b)
    n, drops = sc.n, sc.n - written
    letters = (program_bits * n - drops * job.drop_cost) / max(1, written)
    gains = [(b * n - drops * job.drop_cost) / max(1, written) - letters for b in bits]
    return {"score": "s3", "s3_null": "exact", "null_draws": draws, "null_overlap": round(overlap, 3), "written": written, "turn_written": round(written / max(1, n), 3), "regrouped": round(statistics.mean(bits), 3), "letters": round(letters, 3), "letters_null": round(letters + statistics.mean(gains), 3), "gain": round(statistics.mean(gains), 3), "gain_sd": round(statistics.stdev(gains), 3) if len(gains) > 1 else 0.0}


def program_fragments(device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]]) -> Counter[tuple[str, str]]:
    """The program's fragments: (piece, cell) -> the written places of the piece the program reads as that cell (at the turns where an item of that cell writes it)."""
    frag: Counter[tuple[str, str]] = Counter()
    for row, trow in zip(cut, word_turns):
        for ps, t in zip(row, trow):
            for p in ps if t is not None else ():
                i = device.by_turn[t % kolo.TURNS].get(p)
                if i is not None:
                    frag[(p, device.sign_of[i])] += 1
    return frag


def exact_regroupings(device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]], draws: int) -> tuple[list[dict[tuple[str, str], str]], float]:
    """
    The null of s3c (21 Oct 2026): `draws` regroupings of the program's fragments (program_fragments) into its
    cells, every cell exactly as many written places as under the program, and the mean overlap with the
    program's own grouping (null_overlap). Why fragments and not pieces: s3b dealt whole pieces, the commonest
    first, and when one piece dominates (frm prevword k0 sh70, `e` 7313 of 14275 places, 15 pieces on 13
    cells) no dealing of whole pieces fills the cells as the program does (its null filled 6 to 10 of 13,
    3.5 % of the places elsewhere) and the gain (+0.31) was the null's mismatch. Dealing whole pieces and
    splitting the ones that fit nowhere by their turns hit no exact count in 50 tries on sh70 and sh92 (the
    small cells, 1 to 6 places, need units that small). A fragment is what the program does to a piece: the
    places of it that it reads alike. The null keeps them and deals out only which fragments share a cell,
    so it asks whether the program's choice of which pieces to read together beats chance, and keeps the
    program's split of a piece by its turns (a cipher's own split counts for the null too: conservative).
    Draw k (random.Random(1000 + k)) starts from the program's grouping, exact by definition, and makes
    S3C_SWAPS swaps: two random cells trade a subset of their fragments for a subset of the other's with the
    same number of places (a random sum both reach, the subsets by subset_with_sum). Where few such trades
    exist (a few large fragments) the null stays near the program and cannot test it; null_overlap says how
    near: (the share of places in their program cell - the chance of that, sum of (cell / written)^2) /
    (1 - chance), 0 a grouping independent of the program, 1 the program itself (a table, turn_matters
    False, is its pieces, one fragment each: 1).
    """
    frag = program_fragments(device, cut, word_turns)
    memo = (tuple(sorted(frag.items())), draws)
    if memo in device.exact_cache:
        return device.exact_cache[memo]
    written = sum(frag.values())
    target: Counter[str] = Counter()
    for (_, z), n in frag.items():
        target[z] += n
    chance = sum((n / written) ** 2 for n in target.values()) if written else 1.0
    cells = sorted(target)
    out, overlaps = [], []
    for k in range(draws):
        rng = random.Random(1000 + k)
        members = {z: sorted(f for f in frag if f[1] == z) for z in cells}
        for _ in range(S3C_SWAPS if len(cells) > 1 else 0):
            a, b = rng.sample(cells, 2)
            ra, rb = reachable_sums(members[a], frag, rng), reachable_sums(members[b], frag, rng)
            common = (ra[-1] & rb[-1]) >> 1
            if not common:
                continue
            s = 1 + rng.choice([i for i, bit in enumerate(bin(common)[:1:-1]) if bit == "1"])
            give, take = subset_with_sum(ra, frag, s, rng), subset_with_sum(rb, frag, s, rng)
            members[a] = sorted((set(members[a]) - set(give)) | set(take))
            members[b] = sorted((set(members[b]) - set(take)) | set(give))
        where = {f: z for z, fs in members.items() for f in fs}
        own = sum(n for f, n in frag.items() if where[f] == f[1]) / max(1, written)
        overlaps.append((own - chance) / (1 - chance) if chance < 1 else 1.0)
        out.append(where)
    device.exact_cache[memo] = (out, statistics.mean(overlaps) if overlaps else 1.0)
    return device.exact_cache[memo]


def reachable_sums(fragments: list[tuple[str, str]], frag: Counter[tuple[str, str]], rng: random.Random) -> list:
    """The fragments in a random order and, after each of them, the sums of places a subset of the ones so far reaches, as bits of an int ([order, reach after none, after the first, ...])."""
    order = list(fragments)
    rng.shuffle(order)
    reach = [order, 1]
    for f in order:
        reach.append(reach[-1] | (reach[-1] << frag[f]))
    return reach


def subset_with_sum(reach: list, frag: Counter[tuple[str, str]], s: int, rng: random.Random) -> list[tuple[str, str]]:
    """A subset of the fragments of `reach` (reachable_sums) with `s` places: from the last fragment back, taken when the rest cannot reach the sum without it, else at random when the rest can reach it with it too."""
    order, prefix = reach[0], reach[1:]
    out = []
    for i in range(len(order), 0, -1):
        n = frag[order[i - 1]]
        without = (prefix[i - 1] >> s) & 1
        with_it = s >= n and (prefix[i - 1] >> (s - n)) & 1
        if with_it and (not without or rng.random() < 0.5):
            out.append(order[i - 1])
            s -= n
    if s:
        raise AssertionError("subset_with_sum: the sum is not reachable")
    return out


def s3c_unmeasurable(device: ProgramDevice, texts: list[tuple[list[list[list[str]]], list[list[int | None]]]], draws: int) -> float | None:
    """The largest null_overlap over the texts (the run's, and the shuffled one with nsh) when it is above S3C_MAX_OVERLAP: the program cannot be measured by s3c; None when it can."""
    worst = max(exact_regroupings(device, cut, word_turns, draws)[1] for cut, word_turns in texts)
    return worst if worst > S3C_MAX_OVERLAP else None


def fixed_word_turns(device: ProgramDevice, cut: list[list[list[str]]], pages: list[str], state: str, rel: list[list[int | None]] | None) -> list[list[int | None]]:
    """The turn of every word as the program is annealed at it: the line's coverage turn, or the rule's at the best offset (None: no turn)."""
    if rel is None:
        return [[t] * len(row) for t, row in zip(coverage_turns(device, cut, pages, state), cut)]
    offset, _ = best_offset(device, cut, rel)
    return word_turns_at(device, cut, rel, offset)


def written_pieces(device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]]) -> int:
    """The pieces of the words with a turn that an item writes at that turn."""
    return sum(1 for row, trow in zip(cut, word_turns) for ps, t in zip(row, trow) if t is not None for p in ps if p in device.by_turn[t % kolo.TURNS])


def regrouped_cells(device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]], rng: random.Random) -> dict[str, str]:
    """
    The null reading of s3: every piece the program writes at its turn given one cell at every turn alike, drawn
    so that every cell stands for as many written places of the text as under the program: the commoner pieces
    first (a shuffled order among equal counts), each to a random cell it still fits in, or, fitting none, to
    the cell furthest under its count (a tie to the smaller cell). 21 Oct 2026: in a shuffled order, each to the
    cell furthest under, the rare pieces used up the large cells and the common ones overfilled them: the top
    prevword outlier had all 2225 written places in 3 cells instead of 16, its null read 3.90 bits against
    3.45 to 3.53 for a draw that kept the counts, and its gain of +0.30 came from that. A consistent reading
    of the same written pieces that knows nothing of the program's table: what a free key reads out of the
    text's own structure alone.
    """
    types: Counter[str] = Counter()
    target: Counter[str] = Counter()
    for row, trow in zip(cut, word_turns):
        for ps, t in zip(row, trow):
            for p in ps if t is not None else ():
                i = device.by_turn[t % kolo.TURNS].get(p)
                if i is not None:
                    types[p] += 1
                    target[device.sign_of[i]] += 1
    pieces = sorted(types)
    rng.shuffle(pieces)
    pieces.sort(key=lambda p: -types[p])
    cells = sorted(target)
    filled: Counter[str] = Counter()
    out = {}
    for p in pieces:
        room = [z for z in cells if target[z] - filled[z] >= types[p]]
        z = rng.choice(room) if room else min(cells, key=lambda z: (filled[z] - target[z], z))
        out[p] = z
        filled[z] += types[p]
    return out


def items_at_turns(device: ProgramDevice, cut: list[list[list[str]]], word_turns: list[list[int | None]], regrouped: dict[str, str] | None = None, fragment_cells: dict[tuple[str, str], str] | None = None) -> list[list[tuple[int, list[str]]]]:
    """
    The text as FixedTurns reads it: a piece written at its word's turn as the cell writing it (its cell in
    `regrouped`, or its fragment's cell in `fragment_cells`, s3c), any other piece as itself (a drop); words
    without a turn left out, so are empty lines.
    """
    if fragment_cells is not None:
        rows = []
        for row, trow in zip(cut, word_turns):
            items = [(0, [fragment_cells[(p, c)] if c != p else p for p, c in ((p, device.written(p, t)) for p in ps)]) for ps, t in zip(row, trow) if t is not None]
            if items:
                rows.append(items)
        return rows
    rows = []
    for row, trow in zip(cut, word_turns):
        items = []
        for ps, t in zip(row, trow):
            if t is None:
                continue
            cells = [device.written(p, t) for p in ps]
            items.append((0, cells if regrouped is None else [regrouped[p] if c != p else p for p, c in zip(ps, cells)]))
        if items:
            rows.append(items)
    return rows


def anneal_at_coverage_turns(job: kolo.WheelJob, name: str, device: ProgramDevice, cut: list[list[list[str]]], pages: list[str], state: str) -> tuple[float, list[int], dict, kolo.WheelScorer]:
    """
    The key annealed with the turn of every line fixed where the program writes most of the line's pieces
    (coverage_turns): every piece read as the item sign writing it at that turn, a piece no item writes then as
    itself (a drop; its own cell with foreign keep), one state, no turn moves. 20 Oct 2026: annealed together with
    the key, the turns fell where the program writes nothing, as a fresh key's letters cost more than a drop (the
    plant's frequency key 4.34 bits at the true turns, all dropped 3.93), and the key had no sign left to move;
    the coverage finds every page's offset of the plant (97 to 99 % there, at most 4 % elsewhere).
    Returns the bits, the turn of every line, the key and the scorer.
    """
    turns = coverage_turns(device, cut, pages, state)
    items = [[(0, [device.written(p, turns[li]) for p in ps]) for ps in row] for li, row in enumerate(cut)]
    bits, _, key, sc = job.anneal_wheel(name, items, 1, {0: 0}, FixedTurns(device), job.floor)
    return bits, turns, key, sc


def coverage_turns(device: ProgramDevice, cut: list[list[list[str]]], pages: list[str], state: str) -> list[int]:
    """
    The turn of every line: per page the offset under which the program writes most of the page's pieces, a line's
    turn the offset plus its order on the page (pageline) or the offset itself (page); all 0 when the turn does not
    matter. A tie goes to the smaller offset.
    """
    turns = [0] * len(cut)
    if not device.turn_matters:
        return turns

    for group in kolo.page_groups(pages):
        def turn_of(offset: int, k: int) -> int:
            return kolo.line_turn(offset, k) if state == "pageline" else offset

        def written(offset: int) -> int:
            return sum(p in device.by_turn[turn_of(offset, k)] for k, li in enumerate(group) for ps in cut[li] for p in ps)

        best = max(range(kolo.TURNS), key=lambda offset: (written(offset), -offset))
        for k, li in enumerate(group):
            turns[li] = turn_of(best, k)
    return turns


def turn_rule_of(args: argparse.Namespace) -> TurnRule | None:
    """The rule of the turns of a run (--turns indicator, prevword), None for the coverage turns per page."""
    if args.turns == "coverage":
        return None
    return TurnRule(args.turns, args.word_step, args.direction, args.indicator, getattr(args, "in_ring", None) or "row")


def describe_rule(rule: TurnRule) -> str:
    what = {"indicator": "the indicator + step", "prevword": "the indicator, then the last unit of the word before +", "prevring": f"the indicator, then the last unit of the word before found on {rule.in_ring} +"}[rule.mode]
    return f"turn by {what} {rule.step}, direction {rule.direction:+d}, indicator a {rule.indicator}"


def split_indicators(text: list[list[tuple[tuple[str, ...], ...]]], rule: TurnRule) -> tuple[list[list[tuple[tuple[str, ...], ...]]], list[str | None]]:
    """
    The indicator of every line taken out of the text: the first unit of its first word in the canonical reading;
    with the indicator a glyph the word keeps the readings that start with that unit, without it (none left: the
    word goes), with the indicator a word the whole first word goes. Returns the text and the indicators (None for
    an empty line).
    """
    out, indicators = [], []
    for row in text:
        if not row or not row[0] or not row[0][0]:
            out.append(row)
            indicators.append(None)
            continue

        unit = row[0][0][0]
        indicators.append(unit)
        rest = tuple(r[1:] for r in row[0] if r and r[0] == unit and len(r) > 1) if rule.indicator == "glyph" else ()
        out.append(([rest] if rest else []) + list(row[1:]))
    return out, indicators


def relative_turns(text: list[list[tuple[tuple[str, ...], ...]]], indicators: list[str | None], rule: TurnRule, places: dict[str, int], in_places: dict[str, tuple[int, ...]] | None = None) -> list[list]:
    """
    The turn of every word of the text minus the unknown offset (see Turns in the module): None for a word
    without one (an indicator off the row, and with prevword no row sign before it on the line either).
    prevring (`in_places`, input_places): a word after a last unit found on the input ring gets the tuple of its
    candidate turns (direction * click + step, one per place of the unit), a word after a unit not found there
    STAY (the wheel stays where the word before was turned; word_turns_at resolves both); the first word of a
    line the indicator's turn as an int.
    """
    if rule.mode == "prevring":
        return prevring_turns(text, indicators, rule, places, in_places or {})
    out = []
    for row, indicator in zip(text, indicators):
        place = places.get(indicator) if indicator is not None else None
        here = None if place is None else rule.direction * place
        turns: list[int | None] = []
        for j, word in enumerate(row):
            if rule.mode == "indicator":
                turns.append(None if here is None else here + rule.step * j)
                continue

            if j > 0:
                last = places.get(row[j - 1][0][-1]) if row[j - 1] and row[j - 1][0] else None
                if last is not None:
                    here = rule.direction * last + rule.step
            turns.append(here)
        out.append(turns)
    return out


def prevring_turns(text: list[list[tuple[tuple[str, ...], ...]]], indicators: list[str | None], rule: TurnRule, places: dict[str, int], in_places: dict[str, tuple[int, ...]]) -> list[list]:
    """relative_turns of prevring: per line the indicator's turn (an int or None), then per word a tuple of candidates or STAY."""
    out = []
    for row, indicator in zip(text, indicators):
        place = places.get(indicator) if indicator is not None else None
        turns: list = []
        for j, word in enumerate(row):
            if j == 0:
                turns.append(None if place is None else rule.direction * place)
                continue
            clicks = in_places.get(row[j - 1][0][-1]) if row[j - 1] and row[j - 1][0] else None
            turns.append(STAY if clicks is None else tuple(rule.direction * c + rule.step for c in clicks))
        out.append(turns)
    return out


STAY = ()


def word_turns_at(device: ProgramDevice, cut: list[list[list[str]]], rel: list[list], offset: int) -> list[list[int | None]]:
    """
    The turn of every word at the beak's offset: offset + the word's relative turn; with alternatives (prevring) the
    candidate under which the program writes most of the word's pieces (a tie to the first), and STAY the turn the
    word before was resolved to (None while the line has none). The reader chooses per word as the canon's
    alternatives per occurrence: the turn the program composes.
    """
    out = []
    for row, trow in zip(cut, rel):
        resolved: list[int | None] = []
        for ps, t in zip(row, trow):
            if t is None or isinstance(t, int):
                resolved.append(None if t is None else (offset + t) % kolo.TURNS)
            elif t == STAY:
                resolved.append(resolved[-1] if resolved else None)
            else:
                turns = [(offset + c) % kolo.TURNS for c in t]
                resolved.append(max(turns, key=lambda turn: (sum(p in device.by_turn[turn] for p in ps), -turns.index(turn))))
        out.append(resolved)
    return out


def turned_words(rel: list[list]) -> list[list[bool]]:
    """Whether every word of `rel` has a turn: a STAY as the word before it (none at the start of a line without one)."""
    out = []
    for trow in rel:
        row: list[bool] = []
        for t in trow:
            row.append((row[-1] if row else False) if isinstance(t, tuple) and t == STAY else t is not None)
        out.append(row)
    return out


def has_alternatives(rel: list[list]) -> bool:
    return any(isinstance(t, tuple) for trow in rel for t in trow)


def rule_places(rings: dict[int, list[tuple[str, float, float]]], rule: TurnRule | None) -> dict[str, tuple[int, ...]] | None:
    """The input places of a prevring rule (input_places), None for the other rules."""
    return input_places(rings, rule.in_ring) if rule is not None and rule.mode == "prevring" else None


def input_places(rings: dict[int, list[tuple[str, float, float]]], name: str, order: list[int] | None = None) -> dict[str, tuple[int, ...]]:
    """
    Where the last unit of a word is looked up under prevring (RemoteFox 22 Oct 2026: s and the a family stand on
    the wheel; the input ring need not be the row), unit -> its clicks of the row (every place an alternative):
    row_hookN the row with a bare s on place 3 (the first r), 11 (the second, read r?) or both (the hook r/s);
    ringR_sign the items of ring R of one unit; ringR_any every unit of every item of ring R (unit j of n at the
    j-th n-th of the item's arc); row+ringR_* the row for its signs, ring R for the rest; row+afamR the row, and
    every unit of the a family at every place of any a-family unit of ring R (the family as one sign). A place on
    ring 1, 3 or 4 is a click of the row: the ring 2 item nearest by centre angle as drawn, its index mod 17.
    `order` deals the items of ring R anew among its slots (the null of seam_ring_place.py).
    """
    row = {u: (c,) for u, c in row_places(rings).items()}
    hooks = {"row_hook3": (3,), "row_hook11": (11,), "row_hook3+11": (3, 11)}
    if name in hooks:
        return row | {"s": hooks[name]}
    match = re.fullmatch(r"(row\+)?(?:ring([134])_(sign|any)|afam([134]))", name)
    if not match:
        raise ValueError(f"input ring {name!r}: one of {', '.join(IN_RING_NAMES)}")
    ring = int(match.group(2) or match.group(4))
    if match.group(4):
        found = ring_unit_places(rings, ring, True, order)
        family = tuple(sorted({c for u, cs in found.items() if canon.A_FAMILY.fullmatch(u) for c in cs}))
        return row | {u: family for u in A_FAMILY_UNITS}
    found = ring_unit_places(rings, ring, match.group(3) == "any", order)
    return row | {u: c for u, c in found.items() if u not in row} if match.group(1) else found


A_FAMILY_UNITS = ("aiin", "ain", "air", "aiir", "ar", "al", "am", "aim", "aiiin", "an")


def ring_unit_places(rings: dict[int, list[tuple[str, float, float]]], ring: int, any_unit: bool, order: list[int] | None = None) -> dict[str, tuple[int, ...]]:
    """Unit -> its clicks on a ring (items of one unit, or every unit of every item); `order` puts item order[k] on slot k."""
    centres = [(a + ((b - a) % 360) / 2) % 360 for _, a, b in rings[2]]
    units = [word_readings(text, Reading())[0] for text, _, _ in rings[ring]]
    out: dict[str, set[int]] = {}
    for k, (_, a, b) in enumerate(rings[ring]):
        item = units[order[k] if order is not None else k]
        if not any_unit and len(item) != 1:
            continue
        span = (b - a) % 360
        for j, u in enumerate(item):
            angle = a + (j + 0.5) * span / len(item)
            out.setdefault(u, set()).add(min(range(len(centres)), key=lambda i: min(abs(angle - centres[i]) % 360, 360 - abs(angle - centres[i]) % 360)) % kolo.ROW_PLACES)
    return {u: tuple(sorted(c)) for u, c in out.items()}


def row_places(rings: dict[int, list[tuple[str, float, float]]]) -> dict[str, int]:
    """
    The place on the row of ring 2 (its first 17 items) of every sign in the units alphabet: a sign on two places
    (r) at the first, p at the place of f, an item of two units (@169;v) no sign.
    """
    places: dict[str, int] = {}
    for place, (text, _, _) in enumerate(rings[2][: kolo.ROW_PLACES]):
        units = word_readings(text, Reading())[0]
        if len(units) == 1:
            places.setdefault(units[0], place)
    places.setdefault("p", places["f"])
    return places


def best_offset(device: ProgramDevice, cut: list[list[list[str]]], rel: list[list[int | None]]) -> tuple[int, float]:
    """
    The offset under which the program writes most of the pieces of the words with a turn (a tie to the smaller;
    0 when the turn does not matter), and the share of those pieces it writes there.
    """
    if has_alternatives(rel):
        total = sum(len(ps) for row, trow in zip(cut, word_turns_at(device, cut, rel, 0)) for ps, t in zip(row, trow) if t is not None)
        if not device.turn_matters:
            return 0, written_pieces(device, cut, word_turns_at(device, cut, rel, 0)) / max(1, total)
        counts = [written_pieces(device, cut, word_turns_at(device, cut, rel, offset)) for offset in range(kolo.TURNS)]
        best = max(range(kolo.TURNS), key=lambda offset: (counts[offset], -offset))
        return best, counts[best] / max(1, total)
    pairs = Counter((t, p) for row, trow in zip(cut, rel) for ps, t in zip(row, trow) if t is not None for p in ps)
    total = sum(pairs.values())

    def written(offset: int) -> int:
        return sum(n for (t, p), n in pairs.items() if p in device.by_turn[(offset + t) % kolo.TURNS])

    best = max(range(kolo.TURNS), key=lambda offset: (written(offset), -offset)) if device.turn_matters else 0
    return best, written(best) / max(1, total)


def anneal_at_rule_turns(job: kolo.WheelJob, name: str, device: ProgramDevice, cut: list[list[list[str]]], rel: list[list[int | None]]) -> tuple[float, int, list[list[int | None]], dict, kolo.WheelScorer]:
    """
    The key annealed with the turn of every word fixed by the rule at the best offset (best_offset), as
    anneal_at_coverage_turns; a word without a turn is left out. Returns the bits, the offset, the turn of
    every word, the key and the scorer.
    """
    offset, _ = best_offset(device, cut, rel)
    turns = word_turns_at(device, cut, rel, offset)
    items = [[(0, [device.written(p, t) for p in ps]) for ps, t in zip(row, trow) if t is not None] for row, trow in zip(cut, turns)]
    bits, _, key, sc = job.anneal_wheel(name, [row for row in items if row], 1, {0: 0}, FixedTurns(device), job.floor)
    return bits, offset, turns, key, sc


def reading_of(args: argparse.Namespace) -> Reading | None:
    """The canon reading of the run; None for the text as written (--sh glyph)."""
    return None if args.sh == "glyph" else Reading(args.bench_order, args.merge_pf)


def word_readings(written: str, reading: Reading | None) -> tuple[tuple[str, ...], ...]:
    """
    Every reading of a word or a piece of the table as written (EVA), the canonical first: the units alphabet of
    fingerprints.readings (see Reading in the module); as written (None): its glyphs as lines.GLYPHS cuts them.
    """
    if reading is None:
        return (tuple(GLYPHS.findall(written)),)
    return fp.piece_readings(written, "bench", reading.order, "units", reading.merge_pf)


def planted_lines(wheel: wp.Wheel, prog: wp.Program, pages: list[str], lines: list[list[str]], lang: Language, rng: random.Random, cells: str = "sign", nulls: ForeignPieces | None = None) -> tuple[list[list[str]], dict[str, tuple[int, ...]]]:
    """
    The control text as written (see Plant in the module): the sample's lines, as many words each, filled with
    the language enciphered by `prog`, the turn of a line its page's random offset plus its order on the page.
    The key by use (cell_key): a letter is a cell of the start ring, a sign (cells sign) or an item (cells item,
    the sieve's key); every occurrence of the letter starts from one of the cell's items that writes at the turn,
    drawn when there are several. Letters without a cell are dropped, so are words that come out empty; a line is
    kept even then, so the order of the lines on a page stays the turn. `nulls` put manuscript chunks the program
    does not write at the turn instead of pieces or between them (ForeignPieces). Returns the lines and the key
    (letter -> the items of its cell).
    """
    plain = sito.plain_words(lang, sum(len(line) for line in lines), rng)
    key = sito.keys_for(wheel, prog, plain, 0, rng)[0] if cells == "item" else cell_key(wheel, prog, plain)
    offsets: dict[str, int] = {}
    on_page: Counter[str] = Counter()
    out, at = [], 0
    for page, line in zip(pages, lines):
        turn = (offsets.setdefault(page, rng.randrange(kolo.TURNS)) + on_page[page]) % kolo.TURNS
        on_page[page] += 1
        words = ["".join(written_piece(wheel, prog, key[letter], turn, rng, nulls) for letter in word if letter in key) for word in plain[at : at + len(line)]]
        at += len(line)
        out.append([w for w in words if w])
    return out, key


def cell_key(wheel: wp.Wheel, prog: wp.Program, plain: list[str]) -> dict[str, tuple[int, ...]]:
    """
    The plant's key by use with a cell per sign: the commonest letters of the text on the cells whose items write
    most often over the turns (ties by the first item); a letter gets all the items of its cell that ever write.
    """
    cells = item_cells(wheel, prog, "sign")
    items_of: dict[str, list[int]] = {}
    use: Counter[str] = Counter()
    for i, cell in enumerate(cells):
        writes = sum(1 for t in range(kolo.TURNS) if wheel.run(prog, i, t))
        if writes:
            items_of.setdefault(cell, []).append(i)
            use[cell] += writes
    ranked = sorted(items_of, key=lambda c: (-use[c], items_of[c][0]))
    letters = [c for c, _ in Counter(c for w in plain for c in w).most_common()]
    return {letter: tuple(items_of[cell]) for letter, cell in zip(letters, ranked)}


def written_piece(wheel: wp.Wheel, prog: wp.Program, items: tuple[int, ...], turn: int, rng: random.Random, nulls: ForeignPieces | None) -> str:
    """The piece of one letter as the scribe writes it: enciphered, then put aside for foreign chunks or followed by them (`nulls`)."""
    piece = enciphered(wheel, prog, items, turn, rng)
    return nulls.write(piece, turn) if nulls and piece else piece


def enciphered(wheel: wp.Wheel, prog: wp.Program, items: tuple[int, ...], turn: int, rng: random.Random) -> str:
    """The piece of one letter: from its only item, or from one of its cell's items that write at the turn, drawn."""
    if len(items) == 1:
        return wheel.run(prog, items[0], turn) or ""
    writing = [i for i in items if wheel.run(prog, i, turn)]
    return wheel.run(prog, rng.choice(writing), turn) if writing else ""


def planted_lines_by_rule(wheel: wp.Wheel, prog: wp.Program, lines: list[list[str]], lang: Language, rng: random.Random, cells: str, rule: TurnRule, errors: float = 0.0, nulls: ForeignPieces | None = None) -> tuple[list[list[str]], dict[str, tuple[int, ...]], list[list[str]]]:
    """
    The control text of a rule of turns (see Turns in the module), as the scribe writes it: one offset of the beak
    for the text; per line a random row letter (INDICATOR_LETTERS) as the indicator, glued to the line's first
    word (its own word with the indicator a word); a plain word of the language one chunk, its letters
    enciphered as planted_lines does at the chunk's turn into one word. The turn: offset + direction * the
    indicator's place, then + step after every chunk written (indicator), or offset + direction * the place of
    the last unit of the word just written + step, the wheel left where it is when that unit is no row sign
    (prevword). A chunk that writes nothing is no word and turns nothing. `errors` per chunk, split evenly: a
    wrong letter in the chunk, the chunk left out (the wheel turned as if written), the wheel slipped a click
    (for the rest of the line with the indicator, for that word with prevword). `nulls` put manuscript chunks
    the program does not write at the turn instead of pieces or between them (ForeignPieces); prevword then
    follows the last unit as written, foreign or not. Returns the lines, the key and the plain chunks per line (a
    chunk left out in brackets).
    """
    n_chunks = sum(max(1, len(line) - (rule.indicator == "word")) for line in lines)
    plain = sito.plain_words(lang, n_chunks, rng)
    key = sito.keys_for(wheel, prog, plain, 0, rng)[0] if cells == "item" else cell_key(wheel, prog, plain)
    letters_of_key = sorted(key)
    places = row_places(wheel.rings)
    in_places = rule_places(wheel.rings, rule)
    offset = rng.randrange(kolo.TURNS)
    out, plain_out, at = [], [], 0
    for line in lines:
        n = max(1, len(line) - (rule.indicator == "word"))
        chunks = plain[at : at + n]
        at += n
        indicator = rng.choice(INDICATOR_LETTERS)
        here = rule.direction * places[indicator]
        slip = 0
        words: list[str] = []
        said: list[str] = []
        for chunk in chunks:
            letters = [c for c in chunk if c in key]
            if not letters:
                continue

            draw = rng.random()
            if draw < errors / 3:
                said.append(f"[{''.join(letters)}]")
                here += rule.step if rule.mode == "indicator" else 0
                continue

            meant = "".join(letters)
            if draw < 2 * errors / 3:
                pos = rng.randrange(len(letters))
                letters[pos] = rng.choice([x for x in letters_of_key if x != letters[pos]])
            elif draw < errors:
                slip += rng.choice((-1, 1))
            turn = (offset + here + slip) % kolo.TURNS
            word = "".join(written_piece(wheel, prog, key[x], turn, rng, nulls) for x in letters)
            if rule.mode in ("prevword", "prevring"):
                slip = 0
            if not word:
                continue

            words.append(word)
            said.append(meant)
            if rule.mode == "indicator":
                here += rule.step
                continue

            last = word_readings(word, Reading())[0][-1]
            if rule.mode == "prevring":
                clicks = in_places.get(last)
                if clicks is not None:
                    here = rule.direction * rng.choice(clicks) + rule.step
                continue
            place = places.get(last)
            if place is not None:
                here = rule.direction * place + rule.step
        if rule.indicator == "word" or not words:
            words.insert(0, indicator)
        else:
            words[0] = indicator + words[0]
        out.append(words)
        plain_out.append(said)
    return out, key, plain_out


def planted_lines_manuscript(wheel: wp.Wheel, prog: wp.Program, pages: list[str], lines: list[list[str]], lang: Language, rng: random.Random, cells: str, rule: TurnRule | None, errors: float = 0.0, nulls: ForeignPieces | None = None, error_kind: str = "mixed") -> tuple[list[list[str]], dict[str, tuple[int, ...]], list[list[str]]]:
    """
    The control text in the manuscript's shape (--plant-shape manuscript; 21 Oct 2026: a plain word a word put
    18.7 glyphs into a word, the manuscript has 4.5): every word of the sample keeps its length in pieces as the
    plant's program cuts it in the canon reading, and its slots take the next letters of ONE plain text running
    across the words, a letter a slot. With insert nulls a slot is a manuscript chunk instead (share F, as many
    units as the manuscript's piece in that slot); with replace a letter's piece is put aside for one with F, as
    in planted_lines. Turns: without a rule a page's random offset plus the line's order (planted_lines); with
    one as planted_lines_by_rule, the indicator glued to the first word, whose slots are those of the word
    without its first unit (with the indicator a word that word has none), the scribe's errors per word, the
    turn of prevword after the last unit as written. error_kind local (RemoteFox 22 Oct 2026: a scribe's slip
    stays where it is, the stream goes on): `errors` per word split evenly between a wrong letter and a copying
    slip, one unit of the word as written swapped for another unit of the manuscript; no word left out and no
    slipped click, which put the rest of the line at the wrong turns. Returns the lines, the key and the plain
    letters per word (a word left out in brackets).
    """
    device = ProgramDevice(wheel, prog, table_key(wheel, prog), Reading())
    shape = [[slot_units(device, w, rule if k == 0 else None) for k, w in enumerate(line)] for line in lines]
    plain = sito.plain_words(lang, max(1, sum(len(w) for line in shape for w in line)), rng)
    key = sito.keys_for(wheel, prog, plain, 0, rng)[0] if cells == "item" else cell_key(wheel, prog, plain)
    stream = [c for w in plain for c in w if c in key]
    letters_of_key = sorted(key)
    units_of_text = [u for line in lines for w in line for u in canon.UNIT.findall(w)]
    places = row_places(wheel.rings)
    in_places = rule_places(wheel.rings, rule)
    offset = rng.randrange(kolo.TURNS) if rule else 0
    offsets: dict[str, int] = {}
    on_page: Counter[str] = Counter()
    out, plain_out, at = [], [], 0
    for page, line in zip(pages, shape):
        if rule:
            indicator = rng.choice(INDICATOR_LETTERS)
            here = rule.direction * places[indicator]
        else:
            here = offsets.setdefault(page, rng.randrange(kolo.TURNS)) + on_page[page]
            on_page[page] += 1
        slip = 0
        words: list[str] = []
        said: list[str] = []
        for units in line:
            slots: list[tuple[str, int | str]] = []
            for n in units:
                if nulls and nulls.mode == "insert" and nulls.rng.random() < nulls.share:
                    slots.append(("null", n))
                elif at < len(stream):
                    slots.append(("letter", stream[at]))
                    at += 1
            meant = "".join(str(x) for kind, x in slots if kind == "letter")
            draw = rng.random() if rule else 1.0
            local = error_kind == "local"
            if not local and draw < errors / 3:
                said.append(f"[{meant}]")
                here += rule.step if rule.mode == "indicator" else 0
                continue

            if draw < (errors / 2 if local else 2 * errors / 3) and meant:
                pos = rng.choice([k for k, (kind, _) in enumerate(slots) if kind == "letter"])
                slots[pos] = ("letter", rng.choice([x for x in letters_of_key if x != slots[pos][1]]))
            elif not local and draw < errors:
                slip += rng.choice((-1, 1))
            turn = (offset + here + slip) % kolo.TURNS
            parts = []
            for kind, x in slots:
                if kind == "null":
                    parts.append(nulls.chunk_units(int(x), turn))
                    continue
                piece = enciphered(wheel, prog, key[str(x)], turn, rng)
                parts.append(nulls.write(piece, turn) if nulls and nulls.mode == "replace" and piece else piece)
            word = "".join(parts)
            if local and errors / 2 <= draw < errors and word:
                word = copying_slip(word, units_of_text, rng)
            if rule and rule.mode in ("prevword", "prevring"):
                slip = 0
            if not word:
                continue

            words.append(word)
            said.append(meant)
            if not rule:
                continue
            if rule.mode == "indicator":
                here += rule.step
                continue
            last = word_readings(word, Reading())[0][-1]
            if rule.mode == "prevring":
                clicks = in_places.get(last)
                if clicks is not None:
                    here = rule.direction * rng.choice(clicks) + rule.step
                continue
            place = places.get(last)
            if place is not None:
                here = rule.direction * place + rule.step
        if rule and (rule.indicator == "word" or not words):
            words.insert(0, indicator)
        elif rule:
            words[0] = indicator + words[0]
        out.append(words)
        plain_out.append(said)
    return out, key, plain_out


def copying_slip(word: str, units: list[str], rng: random.Random) -> str:
    """The word as written with one of its units (canon_alphabet.UNIT) swapped for another unit drawn from the manuscript's units."""
    parts = canon.UNIT.findall(word)
    at = rng.randrange(len(parts))
    other = [u for u in units if u != parts[at]]
    parts[at] = rng.choice(other)
    return "".join(parts)


def slot_units(device: ProgramDevice, written: str, first_of_rule: TurnRule | None) -> list[int]:
    """
    The slots of a manuscript word in the plant's shape: the units of every piece the device cuts it into (a
    loose glyph one). The first word of a line under a rule loses its indicator: the first unit (glyph), or the
    whole word (word).
    """
    readings = word_readings(written, Reading())
    if first_of_rule is not None:
        if first_of_rule.indicator == "word":
            return []
        unit = readings[0][0] if readings and readings[0] else None
        readings = tuple(r[1:] for r in readings if r and r[0] == unit and len(r) > 1)
        if not readings:
            return []
    units = {label: len(r) for r, label in device.label_of.items()}
    return [units.get(piece, 1) for piece in device.cut(readings)]


def foreign_pieces_of(args: argparse.Namespace, wheel: wp.Wheel, prog: wp.Program, lines: list[list[str]]) -> ForeignPieces | None:
    """The plant's foreign pieces of the run (--plant-foreign, --plant-foreign-mode) drawn from the manuscript `lines`, or None."""
    avoid = getattr(args, "plant_foreign_draw", "avoid") == "avoid"
    return ForeignPieces(wheel, prog, lines, args.plant_foreign, args.plant_foreign_mode, avoid=avoid) if args.plant_foreign else None


def item_cells(wheel: wp.Wheel | None, prog: wp.Program | None, cells: str) -> list[str]:
    """
    The key cell of every item of the program's start ring. cells item: every item its own (iNN, before 20 Oct).
    cells sign (RemoteFox, 20 Oct 2026: "jedno písmeno má 4 položky na kruhu 2"; a sign stands on the wheel five
    times and more): on ring 2 the row's place, its four copies one cell, f and p of place 9 one place, so the
    sign r of places 4 and 12 one cell too (z:<sign>); on rings 1, 3 and 4 an item that is one sign of the units
    alphabet is the cell of that sign (z:o for both o of ring 3), an item that is a word its own cell (iNN).
    """
    if cells == "item" or wheel is None:
        n = len(wheel.rings[prog.start]) if wheel is not None else 0
        return [f"i{i:02d}" for i in range(n)]

    out = []
    for i, (text, _, _) in enumerate(wheel.rings[prog.start]):
        if prog.start == 2:
            out.append("z:" + ROW_SAME_PLACE.get(text, text))
        elif len(canon.UNIT.findall(text)) == 1:
            out.append("z:" + text)
        else:
            out.append(f"i{i:02d}")
    return out


def letters_back(device: ProgramDevice, key: dict[str, tuple[int, ...]], found: dict[str, str]) -> tuple[int, int]:
    """
    Letters of the planted key the anneal gave back: a letter's items are read as the device reads their pieces
    (the first item writing that piece at the turn, most often over the turns), right when the found key maps
    that item's cell to the letter. Returns (right, letters that write a piece).
    """
    right = n = 0
    for letter, items in key.items():
        seen = Counter(device.by_turn[t].get(device.label(row[i])) for i in items for t, row in enumerate(device.table) if row[i])
        if not seen:
            continue
        n += 1
        right += found.get(device.sign_of[seen.most_common(1)[0][0]]) == letter
    return right, n


def ranking_score(r: dict) -> float:
    """The score lamac_hruba_rank ranks the programs by: s2 the smaller of the two gains, s3 its gain per written piece, with the shuffled text the smaller of that gain and the gain less the shuffled text's (a program reading the shuffled text worse than its null gains nothing by it)."""
    if "gain_diff" in r:
        return min(r["gain"], r["gain_diff"])
    return r["gain"] if r.get("score") == "s3" else min(r["gain"], r["vs_single"])


def plant_verdict(records: list[dict], plant: str) -> str:
    """Where the planted program ended among the annealed ones, by ranking_score."""
    mine = next((r for r in records if r["program"] == plant), None)
    if mine is None:
        return f"PLANT {plant}: not annealed"
    if mine.get("skipped") == "unmeasurable":
        return f"PLANT {plant}: FAILED, unmeasurable (null overlap {mine['null_overlap']:.2f})"
    if "skipped" in mine:
        return f"PLANT {plant}: FAILED, skipped ({mine['skipped']}) at cover {mine['cover']:.0%}"
    annealed = sorted((r for r in records if "skipped" not in r), key=ranking_score, reverse=True)
    rank = 1 + annealed.index(mine)
    word = "FOUND" if rank == 1 else ("close" if rank <= 3 else "MISSED")
    past = f"; annealed past the filters {', '.join(mine['past_filters'])} (the run itself would skip it)" if mine.get("past_filters") else ""
    return f"PLANT {plant}: {word}, rank {rank} of {len(annealed)} annealed ({len(records)} programs); gain {mine['gain']:+.3f}, vs single {mine['vs_single']:+.3f}, key letters back {mine.get('letters_right')}/{mine.get('letters_of')}{past}"


def shard_programs(args: argparse.Namespace) -> tuple[list[tuple[wp.Program, tuple | None]], int]:
    """
    The shard's (program, table) pairs and the programs in the whole source: from the list of programs with the
    table left None (built when its turn comes, so a shard never holds them all), or from a tables file
    (--tables, a tagged round) with the prebuilt tables.
    """
    if args.tables:
        source = Path(args.tables)
        if not source.exists():
            raise FileNotFoundError(f"{source}: no tables file here")
        return list(wp.read_tables(source, args.shard, args.shards)), wp.count_lines(source)

    source = sito.programs_file(args.programs)
    return [(prog, None) for prog in sito.read_programs(source, args.shard, args.shards)], wp.count_lines(source)


def table_key(wheel: wp.Wheel, prog: wp.Program) -> tuple:
    """The program's table as the tables file stores it: per turn, the piece of every start item."""
    return tuple(tuple(p for _, p in row) for row in wheel.table(prog))


def write_status(args: argparse.Namespace, k: int, n: int, program: str, run_started: float, run_done: int, records: list[dict], final: bool = False) -> None:
    """The status of the shard in the head form the overview reads: the program being annealed as the phase,
    the percent and the minutes left of the shard (programs done against the programs of the shard, at the
    pace of this run, skipped ones counted), not of the program's own anneal; below, the best program so far."""
    now = time.time()
    speed = run_done / max(1e-9, now - run_started)
    left = f"{(n - k) / speed / 60:.0f} min" if run_done else "?"
    head = f"{status_name(args)} @{lamac.machine_name()}  hruba {min(k + 1, n)}/{n} {program}  {100 * k / max(1, n):.0f}%  {speed:,.2f} programs/s  left {left}  running {(now - run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    annealed = [r for r in records if "skipped" not in r]
    best = max(annealed, key=ranking_score, default=None)
    summary = f"programs done {len(records)}, annealed {len(annealed)}, skipped (cover, written, table, unmeasurable) {len(records) - len(annealed)}"
    verdict = f"meaning: best so far {best['program']}: gain over the null {best['gain']:+.2f}, against the reading without the wheel {best['vs_single']:+.2f}" if best else "meaning: nothing to judge yet"
    lamac.put_status(status_name(args), f"{head}\n{summary}\n{verdict}\n", args.status_dir, force=final)


def status_name(args: argparse.Namespace) -> str | None:
    """The name the shard reports its progress under: its checkpoint's, or a try's own (the runner runs a try as try_<name>.py), else none."""
    if args.checkpoint:
        return args.checkpoint.stem
    stem = Path(sys.argv[0]).stem
    return stem if stem.startswith("try_") else None


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=6, help="pages")
    p.add_argument("--moves", type=int, default=20000)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--state", choices=("page", "pageline"), default="pageline")
    p.add_argument("--min-cover", type=float, default=0.4)
    p.add_argument("--max-cover", type=float, default=None, help="anneal only programs with --min-cover <= cover < this (a complement of a run at the default floor; tag segment cov<min>to<max>, e.g. cov20to40)")
    p.add_argument("--programs", default=None, help="jsonl of programs; when missing here, VOYNICH_PROGRAMS or wheel_programs_list.jsonl in data/")
    p.add_argument("--tables", default=None, help="a prebuilt tables file to read instead of the list of programs (the second round: wheel_programs_tables_v2.jsonl)")
    p.add_argument("--tag", default=None, help="suffix of the job name, so a second round over other tables does not collide with the first (v2)")
    p.add_argument("--checkpoint", type=Path, default=None, help="JSON with the records so far; programs already in it are skipped")
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--draws", type=int, default=1)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", default="rukopis")
    p.add_argument("--sh", choices=("bench", "glyph"), default="bench", help="bench: the canon, sh a bench with s, r or d and every reading of a word an alternative (needs a --tag naming it, shbench_open); glyph: the text as written (the runs before 20 Oct)")
    p.add_argument("--bench-order", choices=("open", "fixed"), default="open", help="open: Xee, eXe, eeX alternatives for every bench with a glyph in it; fixed: Xee only")
    p.add_argument("--merge-pf", action="store_true", help="read f as p (RemoteFox: disputable, ring 2 alternates them); k and t are never merged")
    p.add_argument("--foreign", choices=("drop", "keep"), default="drop", help="a piece no item writes at the line's turn: drop (no cell, the price of a drop; score s2) or keep (a cell of its own, the free substitution before 20 Oct; tag segment keepforeign)")
    p.add_argument("--cells", choices=("sign", "item"), default="sign", help="the key cell of a start item: its sign (the four copies of a row place one cell, one-sign items of a ring by their sign, a word item its own; score s2) or the item itself (before 20 Oct; tag segment cellitem)")
    p.add_argument("--plant", default=None, metavar="PROGRAM", help="the control: the text is the language enciphered by this program (e.g. 'k2 below proj_below'); it must come out on top")
    p.add_argument("--plant-unfiltered", action="store_true", help="the planted program annealed even under --min-cover or the fewest written pieces (the rivals still filtered; past_filters in its record): would the score find it if the run annealed it? A try only, no --checkpoint")
    add_turn_arguments(p)
    add_score_arguments(p)
    args = p.parse_args()
    if args.score == "s3c" and args.null_draws is None:
        args.null_draws = S3C_DRAWS
    if args.sh == "glyph" and (args.bench_order != "open" or args.merge_pf):
        p.error("--bench-order and --merge-pf belong to the canon reading; --sh glyph reads the text as written")
    if args.plant_unfiltered and (not args.plant or args.checkpoint):
        p.error("--plant-unfiltered belongs to the plant in a try (no --checkpoint)")
    error = turn_error(args) or tag_error(args)
    if error:
        p.error(error)
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null, args.freq_cost = "hruba", "sign", 1, 0.5, 0.4, "random", 0.0
    args.mode, args.step, args.row12, args.click = "shift", 0, "r", "row"
    return args


def add_turn_arguments(p: argparse.ArgumentParser) -> None:
    """The rule of the turns (see Turns in the module), shared with lamac_hruba_read."""
    p.add_argument("--turns", choices=("coverage", "indicator", "prevword", "prevring"), default="coverage", help="coverage: per page where the program writes most (s2); indicator: the line's first unit sets the turn, + --step per word; prevword: the last unit of the word before sets it (+ --step); prevring: the same with the last unit looked up on --in-ring")
    p.add_argument("--in-ring", choices=IN_RING_NAMES, default=None, help="prevring: where the last unit of the word before is found (input_places; tag segment in<name without + and _>, e.g. inrowring4sign)")
    p.add_argument("--plant-in-ring", choices=IN_RING_NAMES, default=None, help="prevring control: the plant written with this input ring and read with --in-ring (does the run tell the planted input from another?); a try only, no --checkpoint")
    p.add_argument("--step", dest="word_step", type=int, default=0, help="clicks the wheel turns after every word (indicator), or added to the place of the last unit before (prevword)")
    p.add_argument("--direction", type=int, choices=(1, -1), default=1, help="the sense in which the row's places count as turns")
    p.add_argument("--indicator", choices=("glyph", "word"), default="glyph", help="the line's indicator: its first unit (glyph) or its whole first word, its first unit the place (word)")
    p.add_argument("--min-turn-cover", type=float, default=0.0, help="skip a program writing fewer of the pieces at the rule's turns (best offset) before any anneal")
    p.add_argument("--plant-errors", type=float, default=0.0, help="the plant of a rule with the scribe's errors: this share of the chunks a wrong letter, left out, or a slipped click")
    p.add_argument("--plant-foreign", type=float, default=0.0, help="the plant written by the program only in part: this share of its pieces a chunk of the manuscript the program does not write at the turn, carrying no letter (tag segment for<F*100>)")
    p.add_argument("--plant-shape", choices=("word", "manuscript"), default="word", help="word: a plain word a manuscript word, a letter a piece (before 21 Oct); manuscript: every word of the sample keeps its length in pieces, filled from one plain text across the words (tag segment msh)")
    p.add_argument("--plant-foreign-mode", choices=("replace", "insert"), default="replace", help="replace: a foreign chunk instead of a letter's piece (tag for<F*100>); insert: foreign chunks between the letters' pieces, F of the output, the plain text whole (tag ins<F*100>)")
    p.add_argument("--plant-foreign-draw", choices=("avoid", "any"), default="avoid", help="avoid: a foreign chunk drawn again while the program writes a piece of it at the turn (the controls before 26 Oct); any: a chunk of the manuscript as it falls, a piece of the table at the turn or not, as the manuscript's own chunks would be (tag segment fany)")
    p.add_argument("--plant-error-kind", choices=("mixed", "local"), default="mixed", help="the plant's --plant-errors: mixed: a wrong letter, a chunk left out, a slipped click (before 26 Oct); local, --plant-shape manuscript only: a wrong letter or a copying slip of one unit, the turns untouched (tag segment errloc)")


def add_score_arguments(p: argparse.ArgumentParser) -> None:
    """The score of the run (see Score in the module), shared with lamac_hruba_read."""
    p.add_argument("--score", choices=SCORES, default="s2", help="s2: bits per piece against the shuffled wheel (a drop at the unigram entropy); s3: the gain per written piece over a random consistent grouping of the same written pieces into the same cells (tag segment s3b); s3c: the same against the mean of --null-draws exact regroupings of the program's fragments, a program whose null cannot leave its grouping unmeasurable (tag segment s3c)")
    p.add_argument("--null-draws", type=int, default=None, help=f"s3c: draws of the exact null, the gain their mean (default {S3C_DRAWS}; another number needs the tag segment nd<K>)")
    p.add_argument("--min-written", type=int, default=None, help="s3: skip a program writing fewer pieces at its turns before any anneal (default max(300, 5 %% of its pieces))")
    p.add_argument("--null-text", choices=("none", "shuffled"), default="none", help="s3: also score every program on the text with its words shuffled across the lines, rank by the difference of the gains (tag segment nsh)")


def turn_error(args: argparse.Namespace) -> str | None:
    """Why the options of the turns do not fit together, or None."""
    if (args.turns == "prevring") != (getattr(args, "in_ring", None) is not None):
        return "--in-ring belongs to --turns prevring, which needs it"
    if getattr(args, "plant_in_ring", None) and (args.turns != "prevring" or not args.plant or getattr(args, "checkpoint", None)):
        return "--plant-in-ring belongs to the plant of --turns prevring in a try (no --checkpoint)"
    if args.turns == "coverage" and (args.word_step or args.direction != 1 or args.indicator != "glyph" or args.min_turn_cover):
        return "--step, --direction, --indicator and --min-turn-cover belong to --turns indicator or prevword"
    if args.turns != "coverage" and args.sh == "glyph":
        return "--turns indicator and prevword read the units alphabet, not --sh glyph"
    if args.plant_errors and (not args.plant or args.turns == "coverage"):
        return "--plant-errors belongs to the plant of --turns indicator or prevword"
    if args.plant_foreign and not args.plant:
        return "--plant-foreign belongs to --plant"
    if getattr(args, "plant_shape", "word") == "manuscript" and not args.plant:
        return "--plant-shape manuscript belongs to --plant"
    if not 0 <= args.plant_foreign <= 1 or abs(args.plant_foreign * 100 - round(args.plant_foreign * 100)) > 1e-9:
        return "--plant-foreign is a share from 0 to 1 in hundredths"
    if args.plant_foreign_mode == "insert" and not 0 < args.plant_foreign < 1:
        return "--plant-foreign-mode insert needs --plant-foreign above 0 and under 1"
    if getattr(args, "plant_foreign_draw", "avoid") != "avoid" and not args.plant_foreign:
        return "--plant-foreign-draw belongs to --plant-foreign"
    if getattr(args, "plant_error_kind", "mixed") != "mixed" and (not args.plant_errors or getattr(args, "plant_shape", "word") != "manuscript"):
        return "--plant-error-kind local belongs to --plant-errors with --plant-shape manuscript"
    if getattr(args, "score", "s2") == "s2" and getattr(args, "min_written", None) is not None:
        return "--min-written belongs to --score s3"
    if getattr(args, "max_cover", None) is not None and not getattr(args, "min_cover", 0) < args.max_cover <= 1:
        return "--max-cover is above --min-cover and at most 1"
    if getattr(args, "score", "s2") == "s2" and getattr(args, "null_text", "none") != "none":
        return "--null-text belongs to --score s3"
    if getattr(args, "null_draws", None) is not None and (getattr(args, "score", "s2") != "s3c" or args.null_draws < 2):
        return "--null-draws belongs to --score s3c and is at least 2 (the gain's sd)"
    return None


def null_draws(args: argparse.Namespace) -> int:
    """The draws of the s3c null: --null-draws, else S3C_DRAWS."""
    return getattr(args, "null_draws", None) or S3C_DRAWS


def tag_error(args: argparse.Namespace) -> str | None:
    """
    Why the --tag does not name the run, or None: it must carry every segment of required_tag_parts, the optional
    ones only when asked, no other cap and no other step, so every reading, score, cap and rule of turns has its
    own job and checkpoint.
    """
    parts = required_tag_parts(args)
    segments = set(args.tag.split("_")) if args.tag else set()
    caps = {x for x in segments if re.fullmatch(r"cap\d+", x)}
    scores = segments & SCORE_SEGMENTS
    steps = {x for x in segments if re.fullmatch(r"km?\d+", x)}
    foreign = {x for x in segments if FOREIGN_SEGMENT.fullmatch(x)}
    covers = {x for x in segments if re.fullmatch(r"cov\d+to\d+", x)}
    draws = {x for x in segments if re.fullmatch(r"nd\d+", x)}
    rings = {x for x in segments if re.fullmatch(r"in(?:row|ring)\w*", x)}
    if rings != {x for x in parts if re.fullmatch(r"in(?:row|ring)\w*", x)}:
        return f"the tag's input ring {sorted(rings)} is not the run's {sorted(x for x in parts if x.startswith('inr'))}"
    if parts <= segments and segments & OPTIONAL_TAG_PARTS == parts & OPTIONAL_TAG_PARTS and caps == {f"cap{args.cap}"} and steps == parts & steps and foreign == parts & foreign and scores == parts & scores and covers == {x for x in parts if x.startswith("cov")} and draws == {x for x in parts if re.fullmatch(r"nd\d+", x)}:
        return None
    options = f"--sh {args.sh}{'' if args.sh == 'glyph' else f' --bench-order {args.bench_order}'}{' --merge-pf' if args.merge_pf else ''} --foreign {args.foreign} --cells {args.cells} --cap {args.cap} --turns {args.turns} --score {getattr(args, 'score', 's2')}"
    options += f" --plant-foreign {args.plant_foreign} --plant-foreign-mode {args.plant_foreign_mode}" if getattr(args, "plant_foreign", 0) else ""
    return f"{options} needs a --tag with exactly these parts: {', '.join(sorted(parts))} (e.g. shbench_open_s2_cap2, shbench_open_s2_cap1, shglyph_s2_cap2, shbench_open_s2_cap1_ind_k2, shbench_open_s2_cap1_prevword_km1), so every reading, score, cap and rule of turns has its own job and checkpoint"


def required_tag_parts(args: argparse.Namespace) -> set[str]:
    """The segments the tag must carry: the reading (shbench + the bench order, or shglyph), the score (s2; s3b for s3, the segment s3 named the runs before the regrouped null kept the cells' counts), the cap (cap1, cap2), mergepf, keepforeign and cellitem when asked, the plant's foreign share (for40), msh for the plant in the manuscript's shape, and a rule of turns (ind or prevword, k<step>, rev, indword)."""
    parts = {f"sh{args.sh}", SCORE_SEGMENT[getattr(args, "score", "s2")], f"cap{args.cap}"} | (set() if args.sh == "glyph" else {args.bench_order})
    if getattr(args, "plant_foreign", 0):
        parts.add(f"{FOREIGN_MODE_SEGMENT[args.plant_foreign_mode]}{round(args.plant_foreign * 100)}")
    if getattr(args, "plant_shape", "word") == "manuscript":
        parts.add("msh")
    if getattr(args, "plant_foreign_draw", "avoid") == "any":
        parts.add("fany")
    if getattr(args, "plant_error_kind", "mixed") == "local":
        parts.add("errloc")
    if getattr(args, "max_cover", None) is not None:
        parts.add(f"cov{round(args.min_cover * 100)}to{round(args.max_cover * 100)}")
    if getattr(args, "null_text", "none") == "shuffled":
        parts.add("nsh")
    if getattr(args, "score", "s2") == "s3c" and null_draws(args) != S3C_DRAWS:
        parts.add(f"nd{null_draws(args)}")
    parts |= ({"mergepf"} if args.merge_pf else set()) | ({"keepforeign"} if args.foreign == "keep" else set()) | ({"cellitem"} if args.cells == "item" else set())
    if getattr(args, "turns", "coverage") == "coverage":
        return parts
    step = f"k{args.word_step}" if args.word_step >= 0 else f"km{-args.word_step}"
    ring = {in_ring_segment(args.in_ring)} if args.turns == "prevring" else set()
    return parts | ring | {RULE_SEGMENT[args.turns], step} | ({"rev"} if args.direction == -1 else set()) | ({"indword"} if args.indicator == "word" else set())


def in_ring_segment(name: str) -> str:
    """The tag segment of an input ring: in + the name without + and _ (row+ring4_sign -> inrowring4sign)."""
    return "in" + name.replace("+", "").replace("_", "")


def record(args: argparse.Namespace, records: list[dict], line: dict, started_at: str) -> None:
    """One program's line into the checkpoint; the lock refreshed with it (a program takes minutes)."""
    records.append(line)
    if args.checkpoint:
        force = lamac.remote_store() is None or lamac.stop_requested()
        if not lamac.push_due(args.checkpoint.stem, force):
            return
        lamac.yield_to_holder(args.checkpoint, started_at)
        data = json.dumps({"records": records, "finished": False, "done": {}}, ensure_ascii=False).encode()
        if force:
            tmp = args.checkpoint.with_suffix(".tmp")
            tmp.write_bytes(data)
            tmp.replace(args.checkpoint)
        lamac.push_checkpoint_bytes(args.checkpoint.stem, data, force=True)


class ProgramDevice:
    """A program's table as a device for kolo.WheelJob: piece -> start item at the turn -> its key cell (item_cells)."""

    def __init__(self, wheel: wp.Wheel, program: wp.Program, table: tuple, reading: Reading | None = None, foreign: str = "drop", cells: str = "sign"):
        self.wheel, self.program, self.table, self.reading, self.foreign, self.cells = wheel, program, table, reading, foreign, cells
        self.n_items = len(table[0])
        self.label_of: dict[tuple[str, ...], str] = {}
        self.by_turn: list[dict[str, int]] = []
        for row in table:
            d: dict[str, int] = {}
            for i, piece in enumerate(row):
                if piece:
                    d.setdefault(self.label(piece), i)
            self.by_turn.append(d)
        self.turn_matters = any(self.by_turn[t] != self.by_turn[0] for t in range(1, kolo.TURNS))
        self.item_of = {p: i for d in self.by_turn for p, i in d.items()}
        self.pieces = list(self.item_of)
        self.lengths = sorted({len(r) for r in self.label_of}, reverse=True)
        self.sign_of = item_cells(wheel, program, cells) if wheel is not None else [f"i{i:02d}" for i in range(self.n_items)]
        self.signs = sorted(set(self.sign_of))
        self.cache: dict = {}
        self.exact_cache: dict = {}

    def shuffled(self, rng: random.Random) -> ProgramDevice:
        """The null: the same program run on the wheel with the texts of every ring shuffled among that ring's arcs
        (the geometry and the program stay, what stands where does not), as the theory breaker's null. A mere
        relabeling of items the free key absorbs; an independent relabeling per turn gives the turn scan more
        freedom than the program has (measured 14 Oct: the null then beat every program by half a bit)."""
        rings = {}
        for r, items in self.wheel.rings.items():
            texts = [t for t, _, _ in items]
            rng.shuffle(texts)
            rings[r] = [(t, s, e) for t, (_, s, e) in zip(texts, items)]
        wheel = wp.Wheel(rings)
        return ProgramDevice(wheel, self.program, table_key(wheel, self.program), self.reading, self.foreign, self.cells)

    def label(self, piece: str) -> str:
        """
        A piece of the table as the device knows it: its canonical reading joined (every glyph of the alphabet is
        one character; as written the label is the piece itself); every reading of it is registered to the label,
        a reading two pieces share going to the first.
        """
        readings = word_readings(piece, self.reading)
        label = "".join(readings[0])
        for r in readings:
            self.label_of.setdefault(r, label)
        return label

    def cut(self, readings: tuple[tuple[str, ...], ...]) -> list[str]:
        """
        A word cut into the pieces greedily, the longest piece first, a glyph no piece starts with left alone; of
        the word's readings the one with the fewest such glyphs, then the fewest pieces, the canonical on a tie.
        """
        best: tuple[tuple[int, int], list[str]] | None = None
        for glyphs in readings:
            out, loose, i = [], 0, 0
            while i < len(glyphs):
                for n in self.lengths:
                    label = self.label_of.get(glyphs[i : i + n]) if i + n <= len(glyphs) else None
                    if label is not None:
                        out.append(label)
                        i += n
                        break
                else:
                    out.append(glyphs[i])
                    loose += 1
                    i += 1
            if best is None or (loose, len(out)) < best[0]:
                best = ((loose, len(out)), out)
        return best[1] if best else []

    def written(self, piece: str, turn: int) -> str:
        """The item sign writing the piece at the turn, or the piece itself when no item writes it then."""
        i = self.by_turn[turn % kolo.TURNS].get(piece)
        return piece if i is None else self.sign_of[i]

    def map(self, piece: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        """The item sign writing the piece at the turn; for a piece no item writes then nothing (a drop), or the piece itself with foreign keep."""
        key = (piece, turn)
        if key in self.cache:
            return self.cache[key]
        i = self.by_turn[turn % kolo.TURNS].get(piece)
        if i is not None:
            self.cache[key] = ([self.sign_of[i]], 3)
        else:
            self.cache[key] = ([piece] if self.foreign == "keep" else [], 0)
        return self.cache[key]



class ForeignPieces:
    """
    The plant's pieces the program does not write (see Plant in the module): a run of as many units as a letter's
    piece out of a random word of the sample's manuscript lines that the program does not write at the piece's turn,
    a unit shorter while no such run turns up; with mode replace a share of the pieces put aside for one, with
    insert a geometric number after every piece (the next with probability `share`). Its own generator, so the
    plant's draws stay those without it. avoid False (--plant-foreign-draw any): the first run drawn, whether the
    program writes a piece of it at the turn or not.
    """

    def __init__(self, wheel: wp.Wheel, prog: wp.Program, lines: list[list[str]], share: float, mode: str = "replace", seed: int = 1013, avoid: bool = True):
        self.share = share
        self.mode = mode
        self.avoid = avoid
        self.rng = random.Random(seed)
        self.device = ProgramDevice(wheel, prog, table_key(wheel, prog), Reading())
        self.words = [units for line in lines for w in line if (units := canon.UNIT.findall(w))]

    def write(self, piece: str, turn: int) -> str:
        """A letter's piece as written: replace puts it aside with the share for a chunk, insert follows it with chunks while a draw falls under the share."""
        if self.mode == "replace":
            return piece if self.rng.random() >= self.share else self.chunk(piece, turn)

        out = piece
        while self.rng.random() < self.share:
            out += self.chunk(piece, turn)
        return out

    def chunk(self, piece: str, turn: int) -> str:
        """A manuscript chunk of as many units as the piece (a unit fewer while no such run will do) that no piece written at the turn is in."""
        return self.chunk_units(len(canon.UNIT.findall(piece)), turn)

    def chunk_units(self, units: int, turn: int) -> str:
        """A manuscript chunk of `units` units (a unit fewer while no such run will do) that no piece written at the turn is in."""
        written = self.device.by_turn[turn % kolo.TURNS]
        for n in range(units, 0, -1):
            long_enough = [w for w in self.words if len(w) >= n]
            for _ in range(FOREIGN_TRIES if long_enough else 0):
                word = self.rng.choice(long_enough)
                at = self.rng.randrange(len(word) - n + 1)
                chunk = "".join(word[at : at + n])
                if not self.avoid or not any(p in written for p in self.device.cut(word_readings(chunk, Reading()))):
                    return chunk
        raise ValueError(f"no chunk of the manuscript that {self.device.program} does not write at turn {turn % kolo.TURNS}")


class FixedTurns:
    """A program's table read at fixed turns (anneal_at_coverage_turns): the text is already item signs, which write themselves; anything else writes nothing, or itself with foreign keep."""

    def __init__(self, device: ProgramDevice):
        self.signs = device.signs
        self.known = set(device.signs)
        self.keep = device.foreign == "keep"
        self.turn_matters = False

    def map(self, sign: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        if sign in self.known:
            return [sign], 3
        return ([sign] if self.keep else []), 0


@dataclass(frozen=True)
class Reading:
    """The canon reading of a run (fingerprints.readings, alphabet units): the orders of a bench with a glyph in it, f read as p or not."""

    order: str = "open"
    merge_pf: bool = False


@dataclass(frozen=True)
class TurnRule:
    """The rule of the turns of a word (see Turns in the module): indicator, prevword or prevring, the step, the sense of the row, the indicator a glyph or a word, the input ring of prevring (input_places)."""

    mode: str
    step: int = 0
    direction: int = 1
    indicator: str = "glyph"
    in_ring: str = "row"


if __name__ == "__main__":
    main()
