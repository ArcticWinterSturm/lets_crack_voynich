# Is the seam a turn of the rings of the wheel against each other?

Notes on the night branch of 8 Oct 2026. A search, not a refutation: RemoteFox's task was to find how the wheel on f57v would make a link between the end of a word and the start of the next. The numbers are copied from the printouts `data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt` and `data/results/2026-10-08_wheel_rotation_search_within/wheel_rotation_search_within_run.txt`; where two numbers stand with a slash, the first is from the first printout and the second from the second (two nulls, see below). No review.

> ?? **RemoteFox:** "look what happens when you find those letters in that wheel somewhere, whichever of them, and observe what happens when you rotate it so that various things line up, I dunno the current sign and the last one of the previous word, because we know from the statistics that it's somehow connected."

## Result

**The seam itself (last sign of a word → first sign of the next) does not come out better on the real wheel than on a wheel with signs redealt, neither as a step along a ring nor as two rings against each other; a step along the row would be seen by the search if it drove at least 7 to 13 % of words. The whole search (35 table rows, 1,050 cells) gave no more rare cells than chance gives. Two cracks and one trifle remain, none of them firm after counting the search.**

1. **The start of a word read from the row through the difference of the places of the last signs of the two previous words.** The only table row that stands out: the average over 30 texts is matched or beaten by 2 / 3 shuffled wheels of 2,000 (0.10 / 0.15 %), after multiplying by 35 rows 3.5 / 5.3 %. Against the reading "one aid" speaks that the fixed shift comes out different in every hand, and that without the short text of hand 5 there remains 1.55 / 1.85 % (times 35 rows over 50 %).
2. **The fourth ring read every other place says the seam of hand 1**, i.e. of the hand that wrote the wheel: after `y` → `k` or `t`, after `l` → `d`, after `r` → `a`, after `o` → `l`, after `s` → `o`. 908 hits against 583 expected on 7,396 seams; the same rule wins in all six forms of the text of hand 1. Shuffled wheels are equally good in 1.65 / 2.40 % (average of six forms). Chosen after looking from five groups of hands and 35 rows, so by itself it carries nothing; for hands 2 and 3 it does not stand out (69 %).
3. **"Set the wheel so that two signs next to a word stand against each other" on f66r:** when the row is turned so that one of two signs next to a word of the column stands against the other in the fourth ring, then against the item of the word stands the sign with which the word begins or ends, for 7 words of 14 (at a new dealing of groups of signs 4.2; equal or more in 3.6 / 2.5 %). One of three tries of that section and about sixty on both folios.

## What was tried

The wheel is taken as RemoteFox reads it (`scripts/f57v_reading.py`), with the real angles from the scan (`data/f57v_prstence.tsv`). Every sign and word of a ring has a centre and a cell (half the gap to the neighbours); "what stands against what" is the cell of the other ring into which the centre of the sign falls, at any turn.

- **row** (17 places): `o` `l` `d` `r` `v` `x` `k` `m` `p` `169` `t` `r` `170` `171` `y` `c` `172`
- **4th ring** (35 places): `o` `v` `l` `r` `m` `aiin` `d` `170` `c` `p` `s` `y` `l` `k` `x` `l` `r` `171` `ar` `o` `r` `a` `t` `l` `s` `d` `y` `dar` `teodar` `otodal` `sheky` `oteeody` `x` `s` `l`
- 1st ring 55 places, 3rd ring 33 places (words and marks; a group of marks is spelled out by signs).

`f` and `p` are one sign (the ninth place of the row); `169` with its `v` is one place. Nothing else is merged (`t` and `k` stand at different places). The input is looked up on a ring only among single signs; the output read from a word of a ring is its first sign, last sign, start or ending according to `word_parts`. A sign that repeats on a ring gives more possible outputs and the rule hits when the real output is one of them.

| family | part | rules per relation | relations |
|---|---|---|---|
| one input | step along a ring (output a fixed number of places after the input: row 0 to 16, 4th ring 0 to 34, 1st and 3rd ring ±1 to ±3) | 64 | 9 |
| one input | two rings, one turned (12 pairs of rings, turns in steps of 2°) | 2,160 | 9 |
| one input | two rings, as drawn (turn 0°; a subset of the previous) | 12 | 9 |
| state and input | by places (place of the output = place of the read sign ± place of the state + k, on the row and in the 4th ring) | 104 | 3 |
| state and input | by angles (row and 4th ring as two discs, state against the pointer) | 720 | 3 |
| alignment that holds | by places | 104 | 1 |
| alignment that holds | by angles | 2 | 1 |

Rules times relations: **22,594**, on each of 30 texts.

Relations with one input: last sign of the previous word → first sign of the word (seam), → last sign of the word, → start, → ending; first sign of the line → the same four; first sign of the word → its last sign (without words of one glyph). With a state: state first sign of the line and the seam read through it; state first sign of the line and first sign of the word → last; state last sign of the word two back and the seam read through it. "Alignment that holds" is the literal wording of RemoteFox: the last sign of the previous word is set against the first sign of the word and the first sign of the next word is what then stands against the last sign of the word.

Texts: hands 1, 2 and 3 together and each separately, hand 5 (folio f66r), six forms of the corpus (`metrics.STACKS`), without the first lines of paragraphs, only words inside a line.

## At how many places a rule can be applied

The share of seams where the row of seventeen has the last sign of a word, the first sign of the next word, and both (in parentheses the row and the fourth ring together). Text as written:

| hands | seams | last sign | first sign | both |
|---|---|---|---|---|
| 1, 2 and 3 | 23,335 | 78 % (82 %) | 46 % (54 %) | 36 % (45 %) |
| 1 | 7,396 | 79 % (84 %) | 46 % (52 %) | 37 % (45 %) |
| 5 | 646 | 88 % (92 %) | 52 % (58 %) | 45 % (53 %) |

Over six forms the numbers move by a few points (both signs in the row 34 to 39 % for hands 1 to 3). A rule over the row thus speaks of at most a third of seams; missing are mainly `q`, `ch`, `sh` and `a` at the start and `n`, `s` at the end.

## How it is measured

- **Measure:** for a rule and a text the hits minus the expected hits if the outputs were redealt inside the page (for rules with a state inside the page and the read sign, so the seam itself stays held), divided by the spread. For a relation, part of the family and text the best rule is taken.
- **Null:** the wheel with signs redealt among its places (row: seventeen places, the same in all quadrants; other rings: items), 200 times, on each the whole search. The share of shuffled wheels with the best rule at least as good is the answer and the number of rules is already in it. The text does not change, so the null holds everything known (the seam, gallows after `-y`, the page) and asks only whether the real order of signs matters.
- **Stricter null** (second printout, added after the first full run): signs are dealt only among places of the same kind (letters that the text writes among places of such letters; words among places of words; numbered signs and `v` stand). The first null namely also scatters the letters of the text, and those are clustered at the start on the real row.
- **The table row as a whole:** the average of shares over 30 texts, against the same average for every shuffled wheel measured against the others. Two rows re-measured with 2,000 wheels.
- **The strongest findings** are recomputed also with outputs redealt in the text (2,000 times).

## Check with a known answer

The text of hand 3 (as written), into which a rule is written: at a given share of places where the rule can be applied, a word is replaced by a word of the same page that begins as the rule says; the rest of the text with its real seam stays. The parameters of the planted rules were stated before the run (step +5, turn 40°, state +4).

| planted rule | at a share of usable places | replaced words | rule and parameter found | shuffled wheels equal or better (both nulls) |
|---|---|---|---|---|
| row, step +5 | 5 % | 3.3 % | yes | 24.0 / 23.0 % |
| | 10 % | 6.6 % | yes | 5.0 / 5.5 % |
| | 20 % | 12.8 % | yes | 1.0 / 2.5 % |
| | 35 % | 22.2 % | yes | under 0.5 % |
| | 50 % | 31.2 % | yes | under 0.5 % |
| input row, output 4th ring turned by 40° | 5 % | 3.5 % | no | 49.0 / 44.0 % |
| | 10 % | 7.4 % | no | 62.5 / 48.5 % |
| | 20 % | 15.6 % | no | 56.0 / 43.5 % |
| | 35 % | 25.9 % | yes | 27.0 / 23.5 % |
| | 50 % | 36.9 % | yes | under 0.5 % |
| state first sign of the line, row: place of the read sign + place of the state + 4 | 5 % | 1.4 % | yes | under 0.5 % |
| | 10 to 50 % | 2.8 to 13.8 % | yes | under 0.5 % |
| alignment that holds, row | 5 % | 0.7 % | yes | 11.5 / 10.0 % |
| | 10 to 50 % | 1.6 to 9.6 % | yes | under 0.5 % |
| none, shuffled text: step along a ring | | | | 16.5 / 17.0 % |
| none, shuffled text: two rings, one turned | | | | 12.0 / 10.0 % |
| none, shuffled text: state and input by places | | | | 4.5 / 0.5 % |
| none, shuffled text: alignment by places | | | | 89.0 / 85.5 % |

- **A step along a ring the search sees reliably from 13 % of replaced words, at the edge from 7 %.** The parameter it hits already at 3 %.
- **Two rings against each other it sees only from 37 % of words.** The family has 2,160 rules and the seam is strong, so some turn of some pair of rings partly catches it even on a shuffled wheel. Here the negative result is weak.
- **Rules with a state it sees from 1.4 % of words** (alignment that holds from 1.6 %), because the null holds the seam there.
- **Shuffled text:** one of four cells came out rare (4.5 / 0.5 %), in the part where the rarest row of the manuscript lies too. The re-measure therefore counts the same part on 12 more shuffled texts: shares 6 to 92 %, average 35 %, under 5 % none of the 12 (in both printouts). A quick count outside the printout on 24 shuffled texts and 400 wheels gave for both relations with a state an average of 46 to 50 % and under 5 % 0 to 2 of 24. The family thus does not favour the real row by itself.

## Manuscript

Cells (relation × part of family × text): 1,050. Under 5 % the real wheel has 61 / 59 of them; shuffled wheels on average 51.4 / 50.8 (at most 108 / 97); equal or more than the real wheel have 25.5 % of shuffled wheels. The table has 35 rows and under 5 % are 1 / 2 of them, by chance there would be about 1.8.

Rows of the seam and the three rarest (six numbers in a cell are six forms of the text: as written / cleaned / careful cut / free cut / separate words / bucket; first printout):

| relation | part of family | hands 1, 2 and 3 | hand 1 | hand 2 | hand 3 | hand 5 | average of the row | shuffled wheels with an average equal or smaller |
|---|---|---|---|---|---|---|---|---|
| seam | step along a ring | 20 / 20 / 48 / 89 / 52 / 22 | 2 / 3 / 18 / 32 / 2 / 1 | 55 / 56 / 73 / 83 / 67 / 56 | 52 / 50 / 74 / 84 / 68 / 54 | 16 / 24 / 80 / 46 / 87 / 73 | 47 % | 44.0 % |
| seam | two rings, one turned | 95 / 96 / 96 / 72 / 100 / 100 | 74 / 37 / 55 / 41 / 96 / 88 | 62 / 64 / 99 / 94 / 99 / 94 | 66 / 51 / 78 / 62 / 62 / 100 | 100 / 100 / 18 / 5 / 100 / 100 | 77 % | 96.5 % |
| seam | two rings, as drawn | 36 / 38 / 27 / 31 / 23 / 36 | 68 / 70 / 72 / 76 / 66 / 73 | 35 / 36 / 24 / 24 / 22 / 32 | 42 / 43 / 36 / 42 / 31 / 50 | 42 / 33 / 21 / 27 / 32 / 44 | 41 % | 36.5 % |
| state last sign of the word two back; seam read through it | by places | 56 / 72 / 12 / 6 / 0 / 4 | 22 / 33 / 9 / 22 / 2 / 0 | 56 / 20 / 95 / 52 / 88 / 8 | 33 / 40 / 0 / 2 / 1 / 25 | 7 / 8 / 2 / 18 / 2 / 5 | 23 % | less than 0.5 % |
| first sign of the line → last sign of the word | two rings, one turned | 28 / 40 / 44 / 54 / 24 / 32 | 77 / 64 / 27 / 74 / 72 / 48 | 70 / 2 / 10 / 16 / 10 / 1 | 66 / 51 / 10 / 41 / 46 / 100 | 4 / 36 / 32 / 4 / 6 / 3 | 36 % | 9.0 % |
| alignment that holds | by angles | 18 / 26 / 4 / 8 / 16 / 66 | 42 / 54 / 47 / 44 / 24 / 72 | 17 / 27 / 9 / 15 / 43 / 75 | 32 / 30 / 5 / 14 / 16 / 33 | 46 / 60 / 15 / 28 / 7 / 64 | 32 % | 11.5 % |

The remaining 29 rows are in the printouts; in the first printout none has the last column under 12 %. In the second (stricter null) the row "first sign of the line → start of the word; two rings, as drawn" has 3.0 % (in the first 12.0 %); times 35 rows that is nothing.

- **The seam as a turn of two rings: nothing** (average 77 %, thus rather worse than a shuffled wheel; but here the check sees only a rule at 37 % of words).
- **The seam as a step along a ring: over all hands nothing** (44 %), for hand 1 a crack, see below.
- **The literal wording of RemoteFox ("alignment that holds"): nothing** (15.5 and 11.5 % for both parts; the check would see a rule at 1.6 % of words).
- **The first sign of the line as state: nothing** (12 to 65 % for four rows).

### Crack 1: state two words back, reading by places of the row

Re-measure with 2,000 wheels. The share of shuffled wheels with the best rule at least as good (first printout):

| hands | as written | cleaned | careful cut | free cut | separate words | bucket | average of six forms | shuffled wheels with an average equal or smaller (both nulls) |
|---|---|---|---|---|---|---|---|---|
| 1, 2 and 3 | 55.20 % | 70.45 % | 11.65 % | 5.25 % | 0.50 % | 5.35 % | 24.7 % | 14.60 / 13.50 % |
| 1 | 26.90 % | 34.45 % | 8.85 % | 19.85 % | 3.25 % | 1.10 % | 15.7 % | 3.70 / 5.00 % |
| 2 | 52.15 % | 17.15 % | 92.35 % | 49.90 % | 84.75 % | 5.25 % | 50.3 % | 49.30 / 49.80 % |
| 3 | 31.05 % | 36.80 % | 0.15 % | 0.55 % | 0.45 % | 28.00 % | 16.2 % | 4.10 / 4.10 % |
| 5 | 7.15 % | 8.05 % | 0.90 % | 16.75 % | 2.10 % | 3.90 % | 6.5 % | 0.55 / 1.20 % |

| which texts | average | shuffled wheels with an average equal or smaller | times 35 rows |
|---|---|---|---|
| all 30 | 22.7 / 22.8 % | 0.10 % (2 of 2,000) / 0.15 % (3 of 2,000) | 3.5 / 5.3 % |
| hands 1, 2, 3 and 5 separately (without the union) | 22.2 / 22.4 % | 0 of 2,000 / 0.10 % (2 of 2,000) | under 1.8 / 3.5 % |
| hands 1, 2 and 3 separately | 27.4 / 27.7 % | 1.55 % (31 of 2,000) / 1.85 % (37 of 2,000) | 54 / 65 % |

- **What the rule says.** The form is nearly everywhere the same: place of the output in the row = place of the last sign of the previous word − place of the last sign of the word two back + a fixed shift. That is, "by how many places of the row the ends of the last two words differ, by that much from a fixed place lies the start of the next".
- **The shift is different in every hand.** Hands together +2 in all six forms; hand 3 +2 in three forms after the cut (in the text as written and in the cleaned one the form with a sum wins, +5); hand 1 +13, +13, +15, (sum +4), +15, +7; hand 2 +11, +11, +10, +10, +10; hand 5 +8 in four forms. One aid with one rule would give the same shift. It can also be read as a setting that differs between hands (sections); but that is an interpretation invented over the result.
- **Example, hand 3, careful cut, shift +2:** hits 396, expected 315.6 (5.0 deviations; the same rule with outputs redealt in the text: less than 0.05 %). It catches `y l` → `k` (205 against 166.5), `r l` → `o` (62 against 51.5), `y y` → `d` (58 against 48.0), `l l` → `d` (28 against 20.9). These are small surpluses, together 80 hits on 9,497 seams.
- **It is mainly in the forms after the cut** (hand 3: 0.15 / 0.55 / 0.45 % after cuts against 31 and 37 % in the text as written and the cleaned one). That fits I36: after a cut of fused words the end of a word one word back says something about the next word, and that in both directions, because a piece cut off from a word stays bound to its neighbours. The linkage in the text is thus probably made by the cut; what stays open is only why the order of the row fits it better than a shuffled one.
- **It stands much on hand 5** (646 seams): without it there remains 1.55 / 1.85 %, which 35 rows cannot bear.

### Crack 2: the fourth ring every other place and the seam of hand 1

| hands | as written | cleaned | careful cut | free cut | separate words | bucket | average of six forms | shuffled wheels with an average equal or smaller (both nulls) |
|---|---|---|---|---|---|---|---|---|
| 1, 2 and 3 | 20.60 % | 20.80 % | 50.65 % | 87.95 % | 50.30 % | 21.20 % | 41.9 % | 37.05 / 35.85 % |
| 1 | 1.20 % | 2.25 % | 11.50 % | 27.95 % | 0.95 % | 0.50 % | 7.4 % | 1.65 / 2.40 % |
| 2 | 56.65 % | 57.45 % | 74.95 % | 79.40 % | 68.00 % | 56.60 % | 65.5 % | 69.05 / 71.10 % |
| 3 | 54.10 % | 52.50 % | 73.50 % | 81.30 % | 67.15 % | 55.25 % | 64.0 % | 68.65 / 68.30 % |
| 5 | 13.55 % | 22.90 % | 81.55 % | 47.55 % | 89.00 % | 70.90 % | 54.2 % | 54.50 / 53.55 % |

The best rule for hand 1 in all six forms is "4th ring, step +2" (the output is the item two places further clockwise). The same rule wins for the hands together (four forms of six), for hand 3 (three) and for hand 5 (two); for hand 2 step +1 wins.

| hand, as written | hits | expected | deviations | what the rule catches (seen, expected) |
|---|---|---|---|---|
| 1, step +2 | 908 | 582.8 | 14.4 | `l` → `d` 335, 225.2; `y` → `k` 215, 120.1; `y` → `t` 105, 54.2; `o` → `l` 39, 5.3; `r` → `a` 57, 27.1; `s` → `o` 87, 60.6 |
| 2, step +1 | 1,361 | 994.5 | 12.9 | `r` → `a` 244, 82.5; `y` → `l` 298, 194.9; `y` → `d` 369, 295.5; `l` → `k` 94, 31.1 |
| 3, step +2 | 756 | 443.0 | 15.9 | `r` → `a` 355, 121.0; `o` → `l` 86, 21.0; `y` → `t` 66, 45.5; `l` → `d` 57, 41.3 |

- **On the ring it stands like this:** `y l k` and `y dar teodar` (after `y` two further `k` and a word with `t`), `l s d`, `r 171 ar` and `r a t`, `o v l`, `s l o` over the start of the ring. Both `y` of the fourth ring have a gallows two places further; "gallows after `-y`" is a known rule of the seam (D18) and for hand 1 it is written without `qo-`.
- **The deviations are large for all hands** (12.9 to 15.9), because the seam is strong and some step always partly catches it; only the comparison with a shuffled wheel decides, and that stands out only for hand 1.
- **Strength:** 1.65 / 2.40 % for one hand of five groups and one row of 35, chosen after looking. If the question "seam × step × the hand that wrote the wheel" had been stated in advance, that number would stand on its own; it was not (my prediction was "nothing").

### The wheel itself: does a sign stand against the same sign of another ring?

Without text. Single signs of the fourth ring that have above their centre the same sign of the row as drawn: 4 of 28 (`l`, `r`, `y`, `d`); with items redealt 1.5, equal or more in 5.4 %. At the best turn (174°) 5, which a shuffled ring gives in 91.8 %. The other pairs of rings nothing (0 to 1 match, as drawn). The rings are thus not drawn or turned so that equal signs stand against each other.

## Folios with a column of signs: f66r and f49v

The sign before a line as input (→ first word of the line or the words of the line) or as state. Two nulls: shuffled wheels, and signs of the column redealt among lines (300 times, on each dealing the whole search). The table has 56 rows; under 5 % are against shuffled wheels 3 / 3 and against redealt signs 1 / 2, by chance there would be about 2.8.

| folio and what is read | relation | part of family | places | best rule | shuffled wheels equal or better | redealt signs equal or better |
|---|---|---|---|---|---|---|
| f66r, words of the line | sign of the column → last sign of the word | two rings, one turned | 234 | input 4th ring, output 3rd ring turned by 298° | 4.5 / 4.0 % | 9.7 / 8.0 % |
| f49v, words of the line | state sign of the column; first sign of the word → its last sign | by places | 110 | row: place of the read sign − place of the state + 2 | 1.5 / 3.5 % | 1.3 / 0.3 % |
| f49v, first word of the line | sign of the column → start of the word | step along a ring | 26 | 4th ring, step +20 | 3.5 / 4.5 % | 7.7 / 4.7 % |

- **Nothing above chance on the folios.** The sign before a line does not say through the wheel how the line begins, nor how its words begin (first word of the line: 32 and 26 places, all rows with both nulls above 5 % except one).
- On f49v the best came out the same rule as in crack 1 ("place of the read sign − place of the state + 2"), for another relation. The family has 104 rules; I note it as a coincidence on which nothing rests.

**The column of words of f66r on the fourth ring** (the word lies at the item at which it came out in I70; the signs of the column belong to the word next to which they stand):

| try | came out | at a new dealing | equal or more |
|---|---|---|---|
| one turn of the row at which the signs of the column stand against the items of their words (360 turns) | 5 of 34 signs at 208° | 5.7 | 96.3 / 96.0 % |
| row turned so that a sign stands against the item of its word; output under a fixed pointer (180 positions, three outputs, 32 lines) | 9 hits | 9.9 | 93.8 % |
| "set the wheel so that two signs next to a word stand against each other"; then a sign of the row against the item of the word | 7 words of 14 | 4.21 / 4.17 | 3.6 / 2.5 % |

The seven words of the last try: `rary` (signs `y o`), `dary` (`f 169`), `fary` (`y o`), `qotesy` (`d s f`), `ykaly` (`c 172`), `doly` (`x t`), `qokal` (`r t`). It is the only place where RemoteFox's reading came out directly; three tries in the section, fourteen words, and the first two signs of a group give, through repeated signs of the row, several possible turns at once.

## How this differs from I43 and I36

- **I43** (the seam as one distribution of starts shifted round a circle) asked without knowing the order: are the starts after each end equally uneven? They are not, and a pure shift of the whole table thereby failed reliably. The limit of that test was "a wheel where only a part of the starts is shifted does not see". Here the order is taken from the wheel and the rule need not drive the whole distribution, a part of the words is enough. The result of I43 is not contradicted and that limit is partly closed: a step along the real row or fourth ring is not in the text even at 7 to 13 % of words (with a caveat for hand 1 and the fourth ring). For two rings turned against each other the limit is still open below 37 % of words.
- **I36** (a table turned by the last sign of the previous word) measured an abstract table: what the end of the word two back says about the whole next word, when the word between them is known. For hands 2 and 3 nothing, for hand 1 undecided, after cuts it grows in both directions. Here it is the same state (the third relation with a state), but the output is only the first sign, the condition is only the last sign of the word between (not the whole word) and it is read through the order of the row. Crack 1 lies exactly where I36 saw growth after the cut, and for hand 2 there is nothing; they do not contradict each other. Crack 1 may be the same linkage after the cut that I36 subtracted by the condition on the whole word; that will be decided only by a recount with the whole word in the condition.

## Prediction

Before the first run (the docstring of the script): nothing; the real order of the rings does not catch the seam better than shuffled ones, in no relation and no form of the text; planted rules are found from a fifth of places up and named correctly.

Came out: as a whole yes (61 rare cells against 51.4; 1 row of 35). Did not come out in two things: one row stands out at the level 0.10 to 0.15 % (crack 1), and the check turned out differently from what I expected, on both sides: rules with a state and a step along the row the search finds earlier (from 1.4 and 7 % of words), two rings against each other only from 37 % of words.

## Limits

- **The wheel is one.** The null is its shufflings; halving the text does not help here, because a chance match of the order with the seam repeats on the other half of the text.
- **A lot was searched:** 22,594 rules times relations, 35 rows, 1,050 cells, 56 rows on folios, 3 tries of the column of words, 6 pairs of rings without text. Cracks 1 and 2 are chosen after looking. The cuts "without the union of hands" and "without hand 5" for crack 1 I added only after the first result.
- **Six forms of the text are not six independent measurements** and the texts "hands 1, 2 and 3" are a union of three other columns.
- **Two rings against each other:** the negative result is weak (see the check). Turns in steps of 2°; "against" is the cell into which the centre of the sign falls.
- **The reading of the wheel** is one (RemoteFox); other readings of the transcription for the fourth ring, which changed the result of I70, I did not try. Crack 2 stands entirely on the fourth ring.
- **Input only single signs.** A word of a ring as input (by its last sign) was not tried.
- **State only one sign** (first sign of the line, last sign of the word two back, sign of the column). The condition for rules with a state is the last sign of the previous word, not the whole word.
- **The measure** is simplified (the spread counted by inputs, without pages); against real dealing it fits to a few tenths of a deviation and on both sides of the comparison it is the same.
- Hand 5 has 646 seams. f49v 26 lines, f66r 32.
- No review.

## What I would try next

1. **Crack 1 with the whole word in the condition** (as I36): whether after subtracting what the whole previous word says about the start, anything is left for the order of the row. And whether the shift inside a hand is fixed by pages and sheets, or changes (then it would be a setting, and could be searched as in I50 to I52).
2. **Crack 2 stated in advance on another text:** labels and circles of hand 1 and hand 4, which were not in the search, and other readings of the fourth ring. The rule is now fixed ("two places further"), so the try has no search.
3. **Two rings against each other with a smaller family:** only the row and the fourth ring (360 rules instead of 2,160), so that the test sees a rule below 37 % of words.
4. **The column of words of f66r:** the try "two signs against each other" with other readings of the signs of the column (169 as 170, 195 as 172) and with the order of signs in a group fixed, not in both directions.

## Files

`scripts/archive/wheel_rotation_search.py`, `data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt` (signs dealt among all places of the ring), `data/results/2026-10-08_wheel_rotation_search_within/wheel_rotation_search_within_run.txt` (switch `--within`: only among places of the same kind). Each run takes about six minutes, without `Pool`.
