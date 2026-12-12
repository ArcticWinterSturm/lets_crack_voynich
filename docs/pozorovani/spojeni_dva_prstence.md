# Is the seam turned against itself by two rings of the wheel? A narrowed test

Notes on the branch from the morning of 8 Oct 2026. It follows the broad search (`docs/pozorovani/spojeni_otaceni.md`, FAKTA I75), which saw the family "two rings against each other" only from 37 % of words. The numbers are copied from `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt`, where I say so, from `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt`. No review.

> ?? **RemoteFox:** "look what happens when you find those letters in that wheel … and observe what happens when you rotate it so that various things line up, I dunno the current sign and the last one of the previous word."

## Result

**The row of seventeen marks and the fourth ring turned against each other do not explain the seam of hands 1, 2 and 3 any better than the same wheel with its signs redealt, in none of the five forms of the rule and in none of the six forms of the text: of 90 cells two are under 5 % (4.5 by chance), the smallest 3.0 %, times 90 cells nothing. Weight: for one fixed turn it holds from a fifth of the words (the check sees 7 planted rules out of 7) and with a caveat from a tenth (6 of 7; the broad search saw it only from 37 %); for a turn carried as state it holds from 5 % of the words (state from the first sign of the line) and from 10 % (a step after every word); below a tenth of the words, and for a turn free for every line when the wheel writes only scattered words, it stays open.**

- **The hole of the broad search is closed down to 10 to 20 % of words, not to 5 %.** At 5 % of words the test sees none of the seven planted fixed turns (shuffled wheels equal or better in 0.8 to 26.3 %, and where the number is small it does not name the right rule).
- **One trace, chosen after looking:** a step after every word in hand 2 in two forms of the text (3.0 and 4.0 % of 300 wheels). The rule is different in every form and hand 2 over six forms gives 10.3 %. See below.
- **A side finding about the text, not the wheel:** the first sign of a word depends on the place of the word in the line more than its dealing at a held seam gives (7 cells of 54 under 5 %, by chance 2.7). Shuffled wheels see it the same as the real one, so it says nothing about the wheel.

## What was tried

Only two rings: the **row** (the second ring, seventeen places four times round, 68 places) and the **4th ring** (35 places). The reading of the wheel is RemoteFox's (`scripts/f57v_reading.py`), the angles from the scan; I compared the table "what stands against what, as drawn" with the printout of the broad search, it matches to the item.

- row: `o` `l` `d` `r` `v` `x` `k` `m` `p` `169` `t` `r` `170` `171` `y` `c` `172`
- 4th ring: `o` `v` `l` `r` `m` `aiin` `d` `170` `c` `p` `s` `y` `l` `k` `x` `l` `r` `171` `ar` `o` `r` `a` `t` `l` `s` `d` `y` `dar` `teodar` `otodal` `sheky` `oteeody` `x` `s` `l`

The rule: the last glyph of the previous word is found on one ring, the first glyph of the word is what stands at the same angle on the other ring after a turn by φ. Two directions (row → 4th ring, 4th ring → row), two sources of the angle (the real geometry; the order, i.e. every place of the ring equally wide), turns in steps of 2°. A sign that stands on a ring more than once gives more outputs and the rule hits when the real output is one of them; a word of the fourth ring gives its first glyph and is not an input. `f` and `p` are one sign, nothing else is merged.

| part of the family | what φ is | rules | null |
|---|---|---|---|
| fixed φ for the whole text | one for the text | 720 (different tables on the real wheel 450) | shuffled wheel |
| φ free for every page | one for the page, arbitrary | 4 × 180 turns per page | shuffled wheel |
| φ free for every line | one for the line, arbitrary | 4 × 90 turns per line | shuffled wheel; outputs redealt |
| φ as state: a step after every word | after every word the ring turns by ±1 to ±3 of its places, counted from the start of the line or page | 8,640 | shuffled wheel; outputs redealt |
| φ set by the first sign of the line | the sign of the line is found on one of the rings and set against the pointer | 1,440 | shuffled wheel; outputs redealt |

Text: paragraph text without f57v and f66r, hands 1, 2 and 3 separately, six forms of the corpus, without the first lines of paragraphs, only words inside a line (7,213 to 10,133 seams per text). The rule has both signs on its rings at 42 to 50 % of seams (row → 4th ring) and 35 to 41 % (4th ring → row).

## How it is measured

- **A fixed φ is a table last sign → first signs, so "above the seam" cannot exist for it.** One can only ask whether the real order of signs fits the seam better than another one. The measure: for every cell of the seam table the deviation from the dealing inside the page, clipped to ±3; the score of the rule is the sum over the cells it gives. The clipping is what gave the power: a plain sum of deviations (the measure of the broad search, "z") carries a few heavy cells of the seam, which every wheel partly catches.
- **Page:** the same by pages against the seam table of the whole text, the best turn of each page, the sum over pages.
- **Line:** the hits of the best turn of the line above what the seam table of its page gives, the sum over lines, minus the same sum at a dealing of the outputs (four dealings on each wheel), so that wheels can be compared.
- **Step and state:** hits above the hits expected at a dealing of the first signs inside the page and of the last sign before them (the seam of every page is thus held exactly), divided by the square root of the expected; the best rule.
- **Main null:** the same wheel with its signs redealt among the places of the ring (row: seventeen places, the same in all quadrants; 4th ring: its items); the text does not change. The share of wheels with a statistic equal or greater already includes the number of rules. 2,000 wheels for the whole text, 500 for page and state, 300 for step, 80 for line.
- **Second null:** first signs redealt inside the page and the last sign before them, on the real wheel, 100 times.
- **`seam_shuffle` and `null_readings.permuted` cannot be used here.** Both hold the first and the last glyph of a word at every place, i.e. exactly what the rule of this family reads; every statistic would come out the same to the unit. So the second null redeals only the first signs. For fixed φ and for the page not even that changes anything (it holds the seam table of every page).

## Check with a known answer

The text of hand 1 as written (7,396 seams), into which the rule is written on the real wheel: a word is replaced by a word of the same page that begins as the rule says; of the replaced ones 80 % are by the rule and 20 % overwrites (a sign of the neighbouring place of the ring). "Sees" = shuffled wheels equal or better at most 5 % and the best rule found is the planted one. Numbers in the cells: share of shuffled wheels with a statistic equal or greater.

| planted rule | 5 % of words | 10 % | 20 % | 40 % | sees from |
|---|---|---|---|---|---|
| fixed φ: row → 4th ring, geometry, 40° | 4.9 % (other rule) | 0.7 % | under 0.1 % | under 0.1 % | 10 % |
| fixed φ: 4th ring → row, geometry, 130° | 23.6 % | 3.1 % | 0.4 % | 1.3 % (only 23.9 % replaced) | 10 % |
| fixed φ: row → 4th ring, order, 200° | 3.7 % (other rule) | 0.1 % | under 0.1 % | under 0.1 % | 10 % |
| deferred: row → 4th ring, geometry, 100° | 23.2 % | **42.6 %** | 0.1 % | under 0.1 % | 20 % |
| deferred: 4th ring → row, geometry, 310° | 7.2 % | under 0.1 % | under 0.1 % | under 0.1 % | 10 % |
| deferred: 4th ring → row, order, 250° | 0.8 % (other rule) | under 0.1 % | under 0.1 % | under 0.1 % | 10 % |
| deferred: row → 4th ring, order, 70° | 26.3 % | 3.6 % | under 0.1 % | under 0.1 % | 10 % |
| φ free for the page, places scattered over the text | 23.4 % | 29.8 % | under 0.2 % | under 0.2 % | 20 % |
| φ free for the page, whole pages written (replaced 1.5 / 13.7 / 11.7 / 40.7 % of words) | 12.6 % | under 0.2 % | under 0.2 % | under 0.2 % | 12 % |
| φ free for the line, places scattered over the text | 38.8 % | 21.2 % | 7.5 % | under 1.2 % | 40 % |
| φ free for the line, whole lines written (replaced 4.2 / 8.7 / 19.2 / 36.1 % of words) | 17.5 % | under 1.2 % | under 1.2 % | under 1.2 % | 9 % |
| step +1 place of the 4th ring after a word, from the start of the line, 40° | 45.0 % | under 0.3 % | under 0.3 % | under 0.3 % | 10 % |
| first sign of the line on the row against the pointer at 40° | 0.6 % | under 0.2 % | under 0.2 % | under 0.2 % | 5 % |

Shuffled text (the words of a page in random order), where there is nothing to find: 14.4 % (whole text), 35.4 % (page), 85.0 % (line), 27.0 % (step), 8.8 % (state); second null 84 / 22 / 25 %.

- **Fixed φ at 10 % of words: 6 rules of 7, of the deferred 3 of 4; at 20 % all 7.** From 10 % of words up the best rule found in all 21 cells is the planted one, also with the direction and the source of the angle (for the angle from the order the turn comes out by a multiple of 90° elsewhere, the table is the same).
- **What the test does not see at 10 %:** row → 4th ring by 100° (42.6 %). The rule is found and named, but its score (19.10) does not stand out above the best rules of the shuffled wheels. Why precisely this one I did not measure; probably its outputs lie on cells where the seam itself pulls the other way (conjecture).
- **Against the broad search:** there the rule row → 4th ring by 40° was not seen at 7 or 16 % of words and only at 37 % (in the text of hand 3; here the check is in the text of hand 1, so the comparison is only of the order of magnitude). Here the test sees it at 10.2 %. Part of that is done by the smaller family (720 rules instead of 2,160; the old measure "z" then sees it at 19.9 % of words), part by the clipping.
- **The same check with the old measure "z"** (from the same printout): at 10 % of words it sees 3 rules of 7 (both directions 4th ring → row), for the direction row → 4th ring 16.8 to 87.2 %; at 20 % all 7.
- **A free φ for the line is visible only when the wheel writes whole lines.** Scattered words do not cluster in lines (at 10 % of words a line has on average under one such word) and the test sees them only from 40 %.
- **The second null does not discriminate in the check:** for line, step and state it is under 1 % already at 5 % of words, but for line and step the text without planting is low too (see below). I therefore read the power only from the main null.

## Manuscript

The share of wheels with signs redealt that have a statistic equal or greater than the real wheel (in percent). Six numbers are six forms of the text: as written / cleaned / careful cut / free cut / separate words / bucket. In the parentheses at the average: how many shuffled wheels have the same average equal or smaller.

| part of the family | wheels | hand 1 | hand 2 | hand 3 | average of six forms: hand 1 | hand 2 | hand 3 |
|---|---|---|---|---|---|---|---|
| fixed φ for the whole text | 2,000 | 38.4 / 38.6 / 8.5 / 20.5 / 19.6 / 15.4 | 37.6 / 42.2 / 94.5 / 81.3 / 55.8 / 40.1 | 92.1 / 85.7 / 35.9 / 60.7 / 9.4 / 6.4 | 24 % (16.9 %) | 59 % (59.9 %) | 48 % (47.1 %) |
| φ free for every page | 500 | 23 / 33 / 58 / 67 / 42 / 51 | 83 / 85 / 50 / 57 / 75 / 82 | 55 / 48 / 39 / 38 / 29 / 36 | 46 % (45.0 %) | 72 % (73.6 %) | 41 % (40.0 %) |
| φ free for every line | 80 | 98 / 90 / 19 / 85 / 82 / 81 | 51 / 28 / 26 / 51 / 66 / 16 | 14 / 100 / 65 / 92 / 100 / 39 | 76 % (91.2 %) | 40 % (35.0 %) | 68 % (86.2 %) |
| φ as state: a step after every word | 300 | 85 / 93 / 45 / 93 / 89 / 19 | 23 / 36 / 3 / 48 / 4 / 54 | 65 / 46 / 27 / 24 / 30 / 13 | 71 % (83.7 %) | 28 % (10.3 %) | 34 % (17.3 %) |
| φ set by the first sign of the line | 500 | 59 / 81 / 95 / 63 / 91 / 57 | 19 / 30 / 17 / 17 / 20 / 7 | 70 / 97 / 79 / 88 / 96 / 97 | 74 % (88.0 %) | 18 % (6.2 %) | 88 % (96.6 %) |

- **Fixed turn: nothing.** The smallest cell 6.4 % (hand 3, bucket), hand 1 over six forms 16.9 %. The best rule of the real wheel is for hand 1 in four forms "row → 4th ring, geometry, 116°" (score 11.64 to 17.51); the same rule wins also for hand 2 (two forms) and hand 3 (one). So it catches what the seams of the hands have in common, and shuffled wheels reach that equally.
- **Hand 1, which wrote the wheel, does not stand out** in any part (16.9 to 91.2 % over six forms).
- **Page, line, state from the first sign of the line: nothing.** The smallest cells 23 %, 14 % and 7 %.

### Trace: a step after a word in hand 2

Chosen after looking from 90 cells. Hand 2, careful cut 3.0 % and separate words 4.0 % (of 300 wheels); the second null in both under 1 %. Against its being a rule of the wheel: the best rule is different in every form (as written and cleaned: −2 places, 140°; careful cut: +2 places, 190°; free cut: −1 place, 56°; separate words: +1 place, 32°; bucket: −1 place, 52°; all 4th ring → row, geometry, from the start of the line), the statistic is small (4.04 and 4.35; the planted rule at 10 % of words gives 6.66) and hand 2 over six forms has 10.3 %. Times 90 cells nothing is left of it.

### Second null: first signs redealt

The real wheel, 100 dealings; the percentage of dealings with a statistic equal or greater.

| part of the family | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| φ free for every line | 0 / 0 / 24 / 38 / 37 / 10 | 51 / 51 / 44 / 18 / 83 / 33 | 18 / 17 / 44 / 42 / 21 / 7 |
| φ as state: a step after every word | 8 / 24 / 3 / 7 / 5 / 0 | 6 / 5 / 0 / 10 / 0 / 3 | 36 / 18 / 8 / 5 / 9 / 10 |
| φ set by the first sign of the line | 21 / 49 / 37 / 24 / 46 / 34 | 26 / 19 / 8 / 7 / 35 / 10 | 55 / 90 / 73 / 79 / 88 / 72 |

Under 5 % are 7 cells of 54 (by chance 2.7): the step in hand 1 (careful cut, bucket) and hand 2 (careful cut, separate words, bucket), the line in hand 1 (as written, cleaned). The same cells against the shuffled wheel: 45, 19, 3, 4, 54, 98 and 90 %. I read it as: **the first sign of a word depends on the place of the word in the line and lines differ in that more than the seam alone gives, and every wheel sees that the same**: the rule with a step is namely a seam table that changes with the order of the word, and such a dependence is caught with any dealing of signs. It says nothing about the wheel; about the text it says what we already know otherwise (the unit is the line), and here it is not measured so that it could be written down as a fact.

### Geometry against order

The average of the six forms of each hand (hand 1 / 2 / 3), only rules with the angle from the geometry and only with the angle from the order:

| part of the family | geometry | order |
|---|---|---|
| fixed φ for the whole text | 19 / 61 / 75 % | 27 / 32 / 25 % |
| φ free for every page | 46 / 72 / 41 % | 29 / 45 / 29 % |
| φ free for every line | 80 / 64 / 68 % | 62 / 27 / 66 % |
| φ as state: a step after every word | 70 / 23 / 29 % | 50 / 56 / 50 % |
| φ set by the first sign of the line | 71 / 9 / 78 % | 49 / 61 / 70 % |

**Neither came out better.** Thirty averages, the smallest 9 % (state, hand 2, geometry), none under 5 %. In the check the test sees planted rules of both kinds the same and names the source of the angle correctly.

## How much was tried

- Rules: 720 + 8,640 + 1,440 with a parameter, plus a free turn for the page (4 × 180) and for the line (4 × 90). On each of 18 texts.
- **Main null:** 90 cells (part of the family × hand × form of the text), under 5 % two (by chance 4.5). The smallest 3.00 %, times 90 cells 270 %, i.e. nothing. The five smallest: 3.00 and 4.00 % (step, hand 2), 6.40 % (whole text, hand 3, bucket), 7.40 % (state, hand 2, bucket), 8.50 % (whole text, hand 1, careful cut).
- **Second null:** 54 cells, under 5 % seven (by chance 2.7). The smallest under 1 % of 100 dealings, times 54 cells under 54 %; the number of dealings does not resolve more.
- The measure for the fixed φ was chosen from fourteen tried, on planted texts (see below); on the manuscript only that one was run.

## Prediction

Before the first run (the docstring of the script): manuscript nothing, the smallest share times 90 cells above 5 %, the second null agrees; the check sees the fixed φ from 10 % of words by the order measure (not "z") and names the turn; step and state from 5 %; page from 20 %; line not below 40 %; geometry and order do not differ.

- **Manuscript: came out** (the smallest 3.00 %, times 90 cells nothing).
- **The second null agrees: did not come out.** It sees the dependence of the first sign on the place in the line; it has nothing to do with the wheel, but I expected silence.
- **Order measure: did not come out.** It was worse than "z" (the first printout); the power came only with the clipped deviations, and from 10 % only for 6 rules of 7.
- **Step from 5 %: did not come out** (from 10 %). **State from 5 %: came out.** **Page from 20 %: came out** (whole pages from 12 %).
- **Line not below 40 %:** for scattered words it came out (from 40 %), for whole lines it did not (from 9 %); I did not think of the second form of planting before the run.
- **Geometry and order do not differ: came out.**

## The first version, which had no power

`data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt`: only planted texts, the manuscript was not counted; 300 wheels. The measure for the fixed φ was the average rank of the outputs of the rule among the first signs after each last sign. The planted rules saw worse than "z": 40° at 10 and 20 % of words 96.3 and 17.0 % ("z" 84.7 and 1.0 %), 130° at 10 % 17.7 % ("z" under 0.3 %), 200° at 20 % 6.7 % ("z" under 0.3 %). The ceiling of that measure is low because the rule reads only about seven last signs. Then I tried fourteen measures on the same three rules (without a printout, still without the manuscript) and chose the clipped deviations of the cells. Because it was chosen on those three rules, I named four more before I planted them; the power I read from them (3 of 4 at 10 % of words, 4 of 4 at 20 %).

## Limits

- **Below 10 % of words the test does not see a fixed turn** and at 10 % one rule of seven also not. A wheel that drove a twentieth of the words cannot be excluded this way.
- **The check is only in the text of hand 1, as written.** The other texts are equally large or larger, but have a different seam; the power for hands 2 and 3 I did not measure.
- **The planted rule gives all its outputs equally often** and its words are scattered over the text. A rule that held only at one or two last signs looks like the seam itself and the test does not recognise it.
- **Only the row and the fourth ring.** The first and the third ring against the fourth I did not try (the family would double).
- **The rule speaks of at most 35 to 50 % of seams**; `q`, `ch`, `sh` at the start of a word and `n` at the end are missing, they do not stand on the wheel.
- **A step only ±1 to ±3 places**, counted from the start of the line or page; state only the first sign of the line. The state "the last sign of the word two back" is in the broad search (there trace 1), not here.
- **The null deals signs among all places of the ring.** The stricter null of the broad search (only among places of the same kind) I did not run.
- **Line has 80 wheels** (resolution 1.25 %), step 300, second null 100 dealings. Six forms of the text are not six independent measurements.
- **The reading of the wheel is one** (RemoteFox); other readings of the fourth ring I did not try.
- No review.

## What I would try next

1. **Power below 10 %** the measure no longer raises; it would be raised by a still smaller family (one direction and one source of the angle stated in advance: 180 rules) or a test that does not read the seam table but what the wheel would do in addition (for example that words written round the wheel stay together in the line).
2. **The trace of hand 2 at the step** with 2,000 wheels and with a question stated in advance: does one rule hold in all six forms? Now it does not.
3. **The dependence of the first sign on the place in the line** to measure separately and without the wheel (which place of the line, which signs), so that it is known what exactly the second null sees.
4. **The check in hands 2 and 3** and a stricter null (`--within` of the broad search).

## Files

`scripts/archive/analysis/wheel_two_rings.py`, `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt` (final run, 294 s, without `Pool`, BLAS on two threads), `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt` (first version, only checks).
