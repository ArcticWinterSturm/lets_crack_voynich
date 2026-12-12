# Short programs over f58r: `short_programs`

RemoteFox 2 Nov 2026: "just try programs of length 1-3 that aren't completely retarded", "i want one page and to run it on that". Assignment: [wheel_vm2_zadani_2026-10-29.md](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), from "Requirements 2 Nov 2026". Results: [data/results/2026-11-02_short_programs](../../../data/results/2026-11-02_short_programs/README.md).

**This is how I understood it.** A program is 1 to 3 steps of the scribe over the field of the wheel (`steps.py`); the codebook [setting, 17 signs of the row, choice] → piece is just a composition of lookups. VM2 reads it backwards without any language (`reading.py`); the output is a stream of signs of the row. Only above it the straightener (`straighten.py`) looks for one swap sign → Latin letter for the page.

| file | what |
|---|---|
| `steps.py` | steps, settings (273), composing, gap rules `setting` (his) and `letter` (an extension, ≥ 12 letters) |
| `reading.py` | flat model, the codebook as a VM2 world, nulls `dealt_words` (atoms), `dealt_pieces` (pieces), `dealt_read_words` (whole words), `ties` |
| `pieces.py` | the goal of the straightener over pieces: ties add up (`pairs`, `triples`, `exact` = the forward algorithm), annealing |
| `straighten.py` | the straightener: setting, key over pieces, reading only at the end |
| `scoring.py` | record of a program: cheap stage (filter), reading, straightener, battery, three nulls, `gain_order`, `gain_words` |
| `plant.py`, `gate.py` | plant in the shape of f58r and the gate (round trip) |
| `unit_test.py` | unittest of the cracker: a program backwards, unknown swap and setting, up to duplicates, over draws and starts |
| `short_programs.py` | `list` (list → `scripts/short_programs_w1.json`), `run` (a job; `--walks para|step|driven` selects the paths, `--rule` a fixed cut from `scripts/short_programs_w1cut.json`), `jobs` (names by family: `w1`, `w1any`, `w1para`, `w1step`, `w1drive`, `w1cut_<rule>`, `w1cutany_<rule>`, `w1cutpara_<rule>`; a job takes every N-th program interleaved, `--part k --parts N`, because programs differ tenfold in cost and the list is sorted) |
| `short_programs_floor.py` | output for viewing: programs by V (bits of the best path), `any` in its own table, the old order `gain_order` next to it, the assignment sign → letter, paragraph 1 in Latin letters, words on `q-`; families by input, path and fixed cut, the best program of each family; dropped programs by family and reason (`--dropped-names` by name) |
| `cascade.py` | what the cracker shows in the test on a plant: coverage of words, sieve of paths, flat reading, quick and full straightener, order by V |
| `practical.py` | the practical test (the gate before the pool): is the planted text legible in what the cracker shows? |
| `reserve.py` | the reserve of the truth against a false key by reading (whole items, fixed cut, cuts through the thread, free cuts); false programs of the whole space on a sample |
| `wave_cost.py` | cost of a wave by family (sample, one x86 core) |
| `cut_families.py` | fixed cuts as families: check numbers of f58r, cuts driven by the state, the list `short_programs_w1cut.json`, cost, practical test; neighbouring words differing only in e/i |
| `ei_step.py` | the e/i step: variants `e±1`, `i±1`, `opposite` of the copied piece by the state (clock paragraph, letter, word, line, quadrant); `ParaProgram` = the state per paragraph as a setting twice (copied, varied), name `<program>~<variant>@para` |
| `ei_wave.py` | programs of wave 2: every program of a fixed quadrant, of fixed cuts by thread and every base of paths of wave 1 under every variant that really changes something in the book (`ei_step.varies`) |
| `short_programs_ei.py` | entry point of wave 2 with its own registration (`short_programs.py` and the registration of wave 1 unchanged): `list` (→ `scripts/short_programs_w2.json`, all 5 variants), `run --kind fixed\|cuts\|walks\|driven --variation …`, `jobs` (names `w2fix_`, `w2cut_`, `w2step_`, `w2drive_` + `opp`/`ip1`/`im1`, interleaved `--part k --parts N`; default variants `opposite`, `i+1`, `i-1`) |
| `state_cuts.py` | cuts driven by the state: `StateCutProgram` (`<input>+<steps>+first:A:B` = the first piece of the word by A, the rest by B; `turns:A:B` = alternating by letter), A, B from 12 rules (`item`, `sign`, 7 by thread, windows of 2 and 3 signs); the book `[setting, 17, 4]` with slots A and B, the phase as a path of two phases (`steps.TAIL`, `p12.letter`); the enumeration `scripts/short_programs_w3cut.json`, `StateCoverage` (words with a state) |
| `short_programs_statecut.py` | entry point of wave 3 with its own registration: `list`, `run --family kind:A:B`, `jobs --kind first\|turns` (names `w3cutfirst_A-B`, `w3cutturns_A-B`, interleaved `--part/--parts`), `cost` (→ `scripts/short_programs_w3cut_seconds.json`) |
| `short_programs_statecut_floor.py` | output of wave 3 for viewing, like the floor of wave 1, family = kind and pair of rules, at each piece the cut A / B |
| `statecut_practical.py` | the practical test (the threshold of `practical.py`) over all families of wave 3, the reserve of the truth (the measure of `reserve.py`), check numbers by family |
| `short_programs_ei_floor.py` | output of wave 2 for viewing, like `short_programs_floor.py` (it takes from it the tables, z, Latin letters, dropped, `q-`): family = a family of wave 1 + variant, for paragraphs the state (copied / varied), a checkpoint of another registration is rejected |
| `tolerance.py` | the second stage: key and setting from the exact reading, then `reading.SCRIBE_TOLERANCE` only for words that the exact reading did not read, and only a word at most 1 edit from the written one (`MAX_EDITS`; free `loose` next to it); rescued words with edits `x>y`, `-x`, `+y`; every floor shows it with `--tolerant` |
| `spans.py` | the piece between two threads (6 Nov, without filler): the book `steps.Composer.span_book` [setting, 17, 18] (column = next letter, last = tail; `span_*` only clockwise, `arc_*` by the shorter way; tail `next` / `one` / `item`), writing the plant with the same book, a draw with a loss ≤ 0.2, family q1–q4; the strict reading `SpanWalk` (register of the promise N, FAIL, `reading.read_walking` takes the column from the state after the letter) |
| `spans_check.py` | check of the piece between threads: the true and false programs of the family on a plant through `score_program`, dV and dW against `atoms` (I281), babble of the plant |
| `sieves.py` | the third sieve of item 10 (the shape of the plant against the manuscript and the null `kllmt`), from Fable's `plant_shape.py` |
| `thread_point.py` | the point of the thread in a sign of the row as the scribe's choice: step 0 on f66r and f58r, three sieves with the middle and with three points, the null of a dealt wheel, `known` = the known answer |
| `thread_point_gate.py` | the gate of the point of the thread: fingerprints of the books, of the tables of layer 1, of the VM2 worlds and of Program 0 against the code before the point |
| `retolerant.py` | the second stage as a step over finished checkpoints of any wave, with its own registration (the entry points and `score_program` do not change, the registrations of the waves hold): `run` (the best by exact V, candidates, `--families`), `practical` (plants of `practical.py` pure and with scribe errors); results [2026-11-04_short_programs_tolerance](../../../data/results/2026-11-04_short_programs_tolerance/README.md) |

## What the measurement changed against the design

The flat model stays only in stage 0; settings and collisions are decided by a language learned from the output of the program (`--ties order` is a switch). It is not an alphabet in the search: no order of the alphabet is laid on the row, the swap is free and arises from the output.

- **The flat model does not determine the setting.** Another setting is largely just another swap piece → sign that the straightener absorbs: a plant written under 117, 130, 217 was read entirely under 55, 66, 13. Only the swap common to the paragraphs decides.
- **Choosing by order breaks the goal of the solver.** A synthetic book, 3 collisions per setting: the true key −4.05, the found one −3.82 bits per letter. On the plant of the gate order 0.574 letters back and C −4.25, language 0.735 and C −3.70.
- **A null from atoms or from pieces is not enough.** The gain per letter gives a positive number even to bad programs. The words of the manuscript have a rigid inner order, which dealing pieces breaks and the free swap likes: `q1+below+sign` +548 bits against pieces, +2 against whole words. So a candidate needs a gain also above `words`.
- **A plant must have different turns.** Three beaks at the same turn are one swap; the gate would then pass even with the step switched off (`q1+thread4` 0.905 as the gate program).

## Unittest

RemoteFox 2 Nov: "if this simple swap doesn't work as a unittest, then it's a piece of shit". Printout `data/results/2026-11-02_short_programs/unit_test_run.txt`. It says nothing about the manuscript.

**Measure.** Up to duplicates (`plant.up_to_duplicates`): the returned letter is one of the letters that under the TRUE setting of the paragraph write the same piece; by the words of the plant, in order (the longest common subsequence), denominator = the written letters, an unread word = wrong. Next to it stand chance (the same measure under a random swap) and the ceiling (the true key after the output on the same target).

**A letter in the gap.** The plant omits it and counts it (`left_out`); a text without it is simply shorter and without that letter. A valid draw (`valid_draw`): random settings, random swap, duplicates anywhere even on frequent letters, but no paragraph loses more than `LEFT_OUT_MAX` = 0.2 of its letters. The limit is only on the plant and is from exact signs: above ~0.2 a false key takes more than the truth even with known signs (a difference up to +317 bits, 0.09 letters at a loss of 0.31), that is a destroyed text, not a solver. The strict rule ("we can throw the whole thing away") does not need the limit, the loss is 0; this program, however, has no setting under it, so the test also contains another program under the strict rule (`--gap setting`).

**Why the straightener looks like this.** One after another, every step is measured:

1. Hard reading locks collisions: the solver adapts the key to the first choice. So the key is searched over pieces.
2. Without a term for the gaps the true setting loses to a neighbour (2 of 6 plants), because the truth holds for letters that cannot be written.
3. Conditioning step by step (renumbering over the writable ones) on the contrary frees the false key from paying for frequent letters in the gap: the reserve of the truth fell from hundreds of bits to ~35. So an unconditional sum plus a term with the cap `GAP_SHARE`.
4. `pairs` false keys outbid the true one, `triples` by tens of bits, Viterbi too (it relearns ties): `exact` decides, the sum over all paths.

5. A single run sometimes gets stuck on wrong settings (0.48 against 0.99 on the same plant). `exact` recognizes it: two independent attempts run, the higher wins.

**Result** (`unit_test_run.txt`, before the repair `unit_test_run_before_repair.txt`, 3 starts per plant, stable = the worst start ≥ 0.9): stable 15 of 22 plants, before the repair 2 of 22. Favourable 5 of 5, strict 2 of 2, other programs 3 of 3, valid ones of the gate program 5 of 10.

**Limit.** The wheel itself: for 48 of the 132 live settings of the gate program there are 4 or 5 different pieces. What did not pass: `near` < 0.9 (`ceiling`: even a key next to the truth reads 0.78; with scribe errors the true key 0.76 to 0.78, because words with foreign pieces are not read), `limit` (the found key has a higher `exact` than a key next to the truth and reads less: draws with 4 to 7 pieces, 0.74 to 0.89 against 0.91 to 0.93) and `search` (the found key is below it: two draws with pieces [5, 5, 8] and [5, 6, 9]: 0.27 to 0.91, the start still decides there). One draw of the program `q2+find4+item` has no valid triple of settings.

## Filter

A cheap stage before the language (`scoring.why_dropped`, RemoteFox: "aiaiaiaiiiiiaiaaiai ... there's no point even comparing that") over the flat reading, 0.7 s per program. `reads_too_little`: fewer than 50 letters read. `degenerate`: entropy per letter `h1` < 1.2, after the previous one `h2` < 1.0 or the two most frequent places `top2` > 0.9. The record of the program stays with `dropped` and `shape`, `run` adds them up; nobody disappears without a record. Over the flat reading, not over Latin letters: a swap does not change entropy.

The cut-off under the minimum of plants (531 plants over 150 + 132 programs, draws `valid`, `favourable`, with scribe errors and without, 0 thrown out): h1 ≥ 1.276, h2 ≥ 1.239, top2 ≤ 0.852, letters ≥ 168. On f58r it drops 914 of 1,519 (860 read too little, 54 degenerate; `quarter` 637 of 922, `any` 277 of 597).

## Quadrants

They start where the row repeats: places 1, 18, 35, 52 (`box.sources.wheel`; angles 308.55°, 46.25°, 135.2°, 219.85°). The row repeats exactly except for place 9 (`f` in quadrants 1, 2, `p` in 3, 4). `next2`, `prev2`, `opposite2` jump by +17, −17, +34 places, cost 1. The quadrants are not of equal length, place +34 lies 186.65° or 173.6° away: `opposite2` is not `opposite`. In VM2 the jump in Program 0 is one line; `program0.Options(jump=...)` switches it (`next`, `prev`, `opposite`), the default is unchanged.

## Choices and whose they are

| what | choice | whose |
|---|---|---|
| gap | wave `letter`, for every program `strict_settings` and `strict_chosen` | strict his, `letter` an extension (controller) |
| "copy from 4" | step `thread4` across the gap onto 3; two `below` stay and merge | controller |
| thread below / above / opposite | holds the straight line; `find`, `next`, `prev` shift it to the middle of a sign | agent |
| "find a sign" | the nearest to the thread; the choice among occurrences is for the next wave, it is not in the code now | agent |
| places per beak | 68 | agent |
| "in a bench → from 2" | `bench2`: an exception of the gap | agent |
| collisions of pieces | key over the sum of all paths (`exact`), reading at the end `--ties language` | agent, see Unittest |
| a letter in the gap in a plant | drops out and is counted; a valid draw ≤ 0.2 of a paragraph | agent over the controller's choice, see Unittest |
| cut-off of the filter | h1 < 1.2, h2 < 1.0, top2 > 0.9 | agent |
| wildcard `_` | only the second wave; `--unsure` for now only `defined` | RemoteFox |
| ranking | `z` over the family from `gain_order` (bits of the path, not C per letter), the language in 17 classes next to it; table by `gain_words` | controller, specified by the agent |

## Costs (one x86 core, f58r, 373 words)

| stage | time |
|---|---|
| composing the codebook | 1.6 ms |
| stage 0, flat model, free setting | ~0.6 s; `any` ~1.2 s |
| filter (flat reading) | ~0.7 s |
| straightener on one page (2 attempts) | ~68 s per plant, at most 90 s; `any` ~6 s per attempt (without `exact`) |
| a program that passes the filter (text + 3 nulls, an estimate 2× the measured one attempt, 2 programs) | ~110 and ~200 s; `any` ~40 s |
| memory peak | 127 MB (building the list 530 MB) |

## Limits

- The gate after the repair (`gate_run_after_repair.txt`) failed the same as before it on the same wheel (`gate_run_wheel_s*.txt`), but in other checks: the blind reading 0.927 passed, the order in the space did not. The gate program is the 4th by `gain_order` (610), above it the twins `q2+thread4+sign` (660), `q2+thread4+bench2+sign` (652) and `any+next2+thread4+item` (648). The order among the twins was spread already before the repair (1st at 5802, 2nd at 5803).
- `any` has an inflated `gain_order` after the repair (648 against 94, with scribe errors 1,274 at 0.20 letters back): a key only over `pairs` reads the text and the null differently. `any` does not give a candidate (floor), but its gain cannot be read.
- `any` has no gain on its own plant (−30 bits, 0.15 letters): it does not give a candidate, hence its own job file.
- The strict rule: of 218 programs 135 are `any`, i.e. without proven power, and 83 with one quadrant; the gate program has no setting under the strict rule.
- A program that writes every word separately and carries nothing across words has no `gain_words`; it cannot be a candidate here. It is read from the table by `gain_order`.

## State by quadrants (3 Nov)

RemoteFox 3 Nov: "state = you move along quadrants. i.e. e.g. you take the first letter from quadrant 1. then you continue at quadrant 2." The input of the program is then a path along quadrants (`steps.Walk`), the rest of the program (steps, output) the same. The key is one: a sign of the row is a letter in all quadrants, because place k in a quadrant = letter k.

**What is in the enumeration** (`steps.walks`, everything as separate programs, nothing is selected):

| family | what | paths (period ≤ 4) |
|---|---|---|
| `para` | one quadrant per paragraph, free | 1 |
| `next`, `prev`, `opp` × `letter`, `word`, `line` | +1, −1, +2 per letter, word, line, start free | 9 |
| `p…` × clock | every fixed cycle of quadrants up to period 4, start free | 246 |
| `p….letter.word`, `p….letter.line`, `p….word.line` | every sequence from the start of a word or line (+1, −1, +2 with the start counted belong here) | 936 |
| `*.driven` | a shift by the place of the row, a setting by the place, a gallows on the row, by the length of a piece, a gallows in a piece | 5 |

Programs = 327 bases (steps and output; the books `any` differ even after a turn by a quadrant, `next2` only renames the quadrants) × 1,197 paths = 391,419. Period 5: 1,592,163, 6: 6,193,053, 8: 96,602,013. **Not enumerated:** a shift by an arbitrary function of a sign or a piece (4^17, 4^25 functions); a step per paragraph with a tied start (absorbed by `para`); a letter in the gap that moves the state or skips it into the next quadrant (the reading does not see it, it would need `CHOOSE` over the hidden letter; ×2, another wave).

**Reading.** VM2 holds the phase in a register next to the setting (`reading.compiled_walk`); after a word that is not read, the phase of the clock per letter is chosen anew (the word hid how many letters it had). The round trip (the plant forward, VM2 backwards) fits for all 17 shapes of the families (`tests/bruteforcers/test_short_programs_walks.py`). Another path under the same setting reads 70 % of the words of a paragraph, the true one 100 %.

**The key over pieces** (`pieces.py`): a token is a piece in the quadrant in which it stood (for a shift by place also with the quadrant after it), so one swap over several tokens. The quadrant of a token gives the reading (Viterbi), not a sum: the quadrant is almost determined by the words. The denominators of trigrams are added only over the quadrant of the third token and only over what the text has; for fixed programs the score comes out as before to 1e-12. `straighten.Tables` reads every different setting under a path: the coverage of words united over quadrants has on a plant 8 to 20 bases in agreement and the true setting of the first state plant was not among the 24 selected.

## Cuts (3 Nov)

RemoteFox: "you get different variants from the envelope and compute it for all of them". Reading through cuts: the book of the program carries at a letter every section of the hit item that leads through the thread (`thread`), every section of the item (`free`), or one fixed cut (`before` = up to the thread inclusive, `after` = from the thread), the whole item first (`steps.cuts_at`). The lattice is the same `lattices.build(..., pieces="world")` over the universe with all sections: 390 pieces instead of 94, 11.2 sections per word type instead of 6.4. The decomposition of a word into pieces gives the reading, not a sum; the sum over all decompositions and places is `straighten.path_sum` (the mode `sum` of the machine).

**Check number:** words of f58r writable only from whole items 61.4 %, with cuts 100 % (envelope: 373 tokens, all decomposable, 4,736 decompositions, median 8, at most 168). Words on `q-` on f58r are 29 of 373 (7.8 %); `q` stands only in `qokar`.

## Practical test (3 Nov, replaces "the program must be first")

`practical.py`: the cracker is given a plant, it does not know the program, the key or the setting; legible = up to duplicates ≥ 0.85 and exactly ≥ 0.70 of letters (the threshold in the header of the printout before the run, with examples in Latin letters). The order on the screen by V. The test runs as a cascade (`cascade.py`: the full reading only on the 2 best by the quick one) to fit into a machine; the real wave (`short_programs run`) gives the full reading to every program that passes the filter of nonsense. The summary therefore shows next to the screen also "the full reading of the true program". Printout `data/results/2026-11-03_short_programs_walks/`.

## The point of the thread in a sign of the row (7 Nov)

RemoteFox 7 Nov via Fable: "i agree it's not any inaccuracy", "yes, the VM should be extended". `steps.Wheel(points=POINTS)` makes the point of the thread a choice of the scribe at every letter: the first cell of the arc of a sign of the row, its middle, the last cell (signs of the row 1.5–6.9°, median 2.6°). The choices of the book are quadrants × points, the quadrant the slowest, so the book of a walk holds four blocks; a jump to another quadrant keeps the point. Without points (`None`) there is one aiming point as before; `points=("middle",)` writes the same books bit for bit (`thread_point_gate.py`, 7 Nov: 24 of 24 fingerprints; the tables of layer 1 with `row_points=(0.5,)` have the same fields, the meta additionally the key `row_points`). Code that reads the choices of the book as quadrants (`wheel_rules`, `ei_step`) rejects it with points (`Wheel.require_one_point`).

The piece between threads: `span_book` also takes `any` and points, the book [setting, 17 × C, 17 × C + 1] (C = copies of the thread of a letter: quadrants × points; row = letter × C + copy, column = next letter × C + its copy, last the tail); for one quadrant without points it is the book [setting, 17, 18] as before. The state of the reader is a copy (`spans.SpanWalk(output, copies)`, the promised row), the scribe chooses the copy (`spans.write(..., copies=)`, with a look ahead of a letter). `ring_span_book` = a ring chosen per piece, the rules of selection `spans.RING_RULES` (`free` per piece, `word` one per word, `section` one per paragraph). The paths of the scribe and the readings of the reader: `spans.chain_paths` / `chain_readings`, for the codebook `reading.Coverage.paths` / `readings`.

**Difference from Fable's `any_spans_rings.py`:** two different threads between which on the output ring lies the centre of no sign, `span_book` writes nothing (one sign is copied only by a doubled letter on the same thread, 6 Nov); Fable in that case copies one sign after the thread. One ring gives the same (r1 0.077 / 0.131, r3 0.108 / 0.174, r4 0.049 / 0.131 on f66r / f58r), a ring per piece 0.502 / 0.517 against 0.509 / 0.528; with Fable's rule exactly 0.509 / 0.528 comes out (verified 7 Nov). Not as an axis of `span_book` for now (the wheel agent, 7 Nov); the reason: a doubled letter is a rule agreed on 6 Nov, two different threads without a sign between them are another case and the default books hold the gate.

## Aiming of the thread and P-A (3 Nov)

The thread starts from the centre of a sign of the row; a hit into a gap loses the letter. The axis `--aim`: `middle` (so far), `start`, `end`, `nearest` (in a gap it takes the nearest item). Over 40,800 programs (without `any`): live 12,079 / 12,205 / 12,223 / 14,342, different books 913 / 908 / 909 / 3,077, letters in the gap 0.217 / 0.219 / 0.225 / 0.147. The rule P-A (`docs/smer.md`; RemoteFox 3 Nov): a program must go at least once from the row onto another ring; outward 6,840 shapes, in the list 1,480 programs instead of 1,519, bases 327 instead of 336. P-B (`find` on a ring) only the column `same_sign`.

## Cost of the first wave (3 Nov, `wave_cost_run.txt`, sample: filter on 20, full reading on 2 programs per family)

| family | programs | core-hours, whole items | core-hours, cuts through the thread |
|---|---|---|---|
| fixed quadrant | 907 | 3.9 | 35.7 |
| `any` (own table) | 573 | 1.4 | 24.9 |
| `para` | 327 | 2.4 | 7.9 |
| +1, −1, +2 (letter, word, line) | 2,943 | 28.0 | 85.6 |
| cycles up to period 4 | 80,442 | 949.6 | 3,242.8 |
| sequences from the start of a word or line | 306,072 | 4,358.6 | 11,305.7 |
| driven | 1,635 | 25.7 | 40.3 |
| total | | 5,369.6 | 14,742.9 |

A job = a core-hour; memory under 230 MB. The full reading of one program 28 to 270 s. Under cuts through the thread 65 to 100 % of programs pass the filter (whole items 15 to 55 %).

## Fixed cuts as families (3 Nov)

RemoteFox: "i agree we should use a fixed cut, i just don't know which one", "in the text there will then be okains around it ... where it again uses almost whole words". A fixed cut is an output of the program (`steps.FIXED_CUTS`, `fixed_cut`): the item under the thread is cut in the whole program by one rule, every rule a separate family. First the rules where the length is given by the place of the thread (`before`, `after`, `beforex`, `afterx`, `unit` = the unit under the thread with the `a` family whole, `unitbefore`, `unitafter`), then windows around the thread (`wnext2`, `wprev2`, `waround3`), then a fixed length from the edge (`first1..6`, `last1..6`, `dropfirst1..6`, `droplast1..6`). The wheel needs their table before the universe of pieces (`Wheel(fixed_cuts=True)`); the book of a fixed cut is an ordinary book with one piece in a cell. Free cuts (`thread`, `free`) stay only as a comparison.

The check numbers of f58r, the list (12,029 programs, 2,629 bases of paths), the cost (fixed quadrant and `any` 86 core-hours, paths 30,000+) and the practical test (10 of 12 plants legibly) are in [data/results/2026-11-03_short_programs_cuts](../../../data/results/2026-11-03_short_programs_cuts/README.md). One fixed rule does not write `oil` next to `okain` except for the sign under the thread; a cut driven by the state "the first piece of the word from the start of the item up to the thread, the rest the sign under the thread" does. Reading of cuts driven by the state is not built in the VM.
