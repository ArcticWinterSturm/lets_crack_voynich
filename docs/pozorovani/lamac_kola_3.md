# The second cracker with the page shift as an unknown and a measure weighted against chance (7 Oct 2026)

**Result: partly.** The page shift can be found and with it the cracker without knowing the quadrant gets exactly to the numbers of the case with a known quadrant, but reliably only on the longest texts and not for every split of lines (3 cases of 4 on 48,000 words; with a different split of the same lines 64.8% → 8.1 and 2.4%). The measure weighted by the frequency of the unit did not help: outside the case on which I tuned it, it is worse than the measure of the second cracker.

Script `scripts/archive/wheel_device_solver3.py`, output `data/results/2026-10-07_wheel_device_solver3/wheel_device_solver3_run.txt`. It follows on from `docs/pozorovani/lamac_kola_2.md`. Numbers are from the output unless said otherwise. The cracker was not run on the manuscript.

## What was added

**Page shift (block "pages").** When the cracker does not know the quadrant, it sees only the position of the inner wheel; a remainder at place c, written at the seen turn t on a page with shift z, is the unit c − t − z. The cracker knows the rule (a page of 30 lines has one of four settings, a quarter of the wheel apart), it does not know the setting of any page. The procedure:

1. It sorts the pages into four groups by which remainders they write at which seen turn (without the wheel; six starts from the mutually most distant pages, the most likely sorting is taken).
2. It finds the wheel entirely without shifts (blurred), by it gives the groups settings in the most likely of 24 orders and lets individual pages move elsewhere.
3. It searches for the wheel with those shifts, sets the pages again, and so on, at most five times, as long as some page moves.

The wheel is searched here by the measure of the second cracker unchanged, so that the question of the page shift is not mixed with the question of the measure.

**A measure weighted against chance (block "frequency").** The prior of what follows a unit is proportional to the frequency of the following unit (α = 300 times its share) and the likelihood of the units themselves is subtracted: the measure says by how much better the pairs predict the text than the frequencies. A repeated pair weighs a lot when the following unit is rare and little when it is frequent. The search is the same as for the second cracker, except that an island when moving may release an eighth of the remainders that would land on occupied places (without it one wrongly placed remainder blocked the true merger). The quadrant is known in this block.

**Parameters.** α and thresholds (10 → 1.2 nat) I chose on a single case: Latin, wheels little, 24,000 words, quadrant known, even and odd lines. All other cases are measured with them unchanged. The block "pages" has no newly tuned wheel parameter.

## Page shift: quadrant unknown

"Pages" is the share of pages with the true setting (up to a common shift; chance is 25%). The last column gives for comparison the "correct" of the second cracker with a known quadrant (from `lamac_kola_2.md`).

| language, wheels | words | pages | correct | linkage: read / remainders / plaintext | shuffled | last time without the quadrant | with a known quadrant |
|---|---|---|---|---|---|---|---|
| Latin, little | 12,000 | 26.7% | 0.5% | 167 / 162 / 767 | −6 | 0.5% | 16.8% |
| Latin, little | 24,000 | 100.0% | 26.9% | 731 / 233 / 1,027 | 1 | 1.8% | 26.9% |
| Latin, little | 47,740 | 100.0% | 64.8% | 1,083 / 339 / 1,292 | 0 | 4.0% | 64.8% |
| Latin, fully | 12,000 | 51.1% | 0.0% | 115 / 115 / 767 | −1 | 0.0% | 0.0% |
| Latin, fully | 24,000 | 50.6% | 1.1% | 203 / 194 / 1,027 | 1 | 1.0% | 2.3% |
| Latin, fully | 47,740 | 25.4% | 5.6% | 326 / 285 / 1,292 | 2 | 3.9% | 90.4% |
| Italian, little | 12,000 | 26.7% | 1.2% | 120 / 103 / 576 | 12 | 1.0% | 7.9% |
| Italian, little | 24,000 | 50.6% | 3.9% | 202 / 155 / 782 | 5 | 1.9% | 47.5% |
| Italian, little | 48,000 | 100.0% | 35.4% | 808 / 256 / 1,073 | 4 | 4.1% | 35.4% |
| Italian, fully | 12,000 | 26.7% | 0.0% | 95 / 95 / 576 | 8 | 0.0% | 0.0% |
| Italian, fully | 24,000 | 25.8% | 0.4% | 160 / 155 / 782 | −5 | 0.6% | 1.2% |
| Italian, fully | 48,000 | 100.0% | 80.1% | 809 / 257 / 1,073 | 5 | 5.5% | 80.1% |

- **Where the cracker finds the setting of all pages, the result is the same to the tenth as with a known quadrant** (26.9; 64.8; 35.4; 80.1%). An unknown quadrant is thus not an obstacle by itself; the obstacle is finding it.
- **It finds it in 4 cases of 12:** for wheels turned little from 24,000 words in Latin and from 48,000 in Italian, for wheels fully only in Italian on 48,000. On 12,000 words nowhere.
- **Latin fully on 47,740 words did not pass** (25.4% of pages, 5.6% correct, with a known quadrant 90.4%).
- **Where it sticks.** Sorting pages into groups without the wheel works well (in development runs that are not in the output the groups for wheels fully came out flawless already on 12,000 words). What stays undetermined is which group has which setting: one of 24 possibilities. For wheels little the atoms themselves or the blurred wheel decide it; for wheels fully the units of different quadrants do not meet at all without the wheel (a shift by 17 places, the inner wheel has 17 positions), so only the wheel can decide the order, and the wheel is searched badly without the order. With the true wheel in hand the setting of all pages can be found 100% from any start (development run).

## A measure weighted against chance: quadrant known

| language, wheels | words | correct | each island its own shift | linkage: read / remainders / plaintext | shuffled | row backwards: correct / linkage | second cracker: correct / linkage |
|---|---|---|---|---|---|---|---|
| Latin, little | 12,000 | 6.3% | 46.8% | 294 / 162 / 767 | −3 | 1.0% / 161 | 16.8% / 306 |
| **Latin, little (tuned here)** | 24,000 | 44.0% | 60.4% | 821 / 233 / 1,027 | 2 | 1.3% / 290 | 26.9% / 731 |
| Latin, little | 47,740 | 22.3% | 22.3% | 1,085 / 339 / 1,292 | 13 | 1.0% / 454 | 64.8% / 1,083 |
| Latin, fully | 12,000 | 2.1% | 7.6% | 123 / 115 / 767 | 0 | 0.5% / 125 | 0.0% / 115 |
| Latin, fully | 24,000 | 4.4% | 10.1% | 231 / 194 / 1,027 | −0 | 0.8% / 230 | 2.3% / 203 |
| Latin, fully | 47,740 | 7.7% | 12.9% | 404 / 285 / 1,292 | 12 | 1.2% / 391 | 90.4% / 1,183 |
| Italian, little | 12,000 | 3.5% | 31.3% | 165 / 103 / 576 | 0 | 1.1% / 128 | 7.9% / 189 |
| Italian, little | 24,000 | 4.0% | 43.9% | 294 / 155 / 782 | 9 | 1.4% / 228 | 47.5% / 496 |
| Italian, little | 48,000 | 13.2% | 62.3% | 795 / 256 / 1,073 | 18 | 1.1% / 431 | 35.4% / 808 |
| Italian, fully | 12,000 | 2.6% | 9.5% | 106 / 95 / 576 | 11 | 0.6% / 107 | 0.0% / 95 |
| Italian, fully | 24,000 | 3.9% | 15.1% | 195 / 155 / 782 | −0 | 0.8% / 196 | 1.2% / 160 |
| Italian, fully | 48,000 | 9.5% | 14.2% | 385 / 257 / 1,073 | 10 | 1.1% / 386 | 80.1% / 809 |

- **It did not help.** On the case where I tuned it, it gives 44.0% against 26.9%; on all other cases from 24,000 words it is worse, for wheels fully dramatically (7.7 and 9.5% against 90.4 and 80.1%).
- **Are there fewer wrong mergers of islands? Definitely not.** Correct with each island's own shift comes out in places better and in places worse than for the second cracker (Latin little 12,000: 46.8 against 36.5%; Italian little 12,000 / 24,000 / 48,000: 31.3 / 43.9 / 62.3 against 31.0 / 54.3 / 41.2%), and the islands do not join into one wheel, so "correct" is low. On Latin 47,740, on the contrary, everything merges into one island with wrong shifts (22.3%).
- **The non-monotonicity did not disappear, it only moved:** Italian little now grows (3.5 / 4.0 / 13.2%), but Latin little has 6.3 / 44.0 / 22.3%.
- **The measure itself is fine here too as regards the truth:** the whole true wheel always has the best value (Latin little 47,740: found 10,302, true 11,078; Latin fully 47,740: 8,021 against 11,117). For wheels fully, however, the wheel found scores better than the same remainders at the true places (8,021 against 7,822; Italian 6,740 against 4,937): a partly assembled true wheel is worse in this measure than a wrong one, and the search has no way to get to the truth.
- **Why it is so (interpretation, not measurement):** the balanced measure takes away the gain from chance agreements of frequent units, and that gain for the second cracker evidently helped over the seeding threshold. The honest evidence is smaller than it looked; with thresholds low enough that something joins on 24,000 words, even rubbish joins on 48,000.

## Variance: three splits of lines into halves

Even and odd lines, and two random splits of the same lines into halves. The text and the deal of the aid are the same (the seed of the aid is fixed in the aid's script and I did not touch it).

| case | even and odd | random 1 | random 2 |
|---|---|---|---|
| Latin, little, 47,740, quadrant unknown: correct (pages) | 64.8% (100.0%) | 8.1% (50.3%) | 2.4% (25.4%) |
| Italian, fully, 48,000, quadrant unknown: correct (pages) | 80.1% (100.0%) | 83.6% (100.0%) | 53.1% (74.7%) |
| Latin, little, 24,000, weighted measure, quadrant known (tuning case) | 44.0% | 23.3% | 27.3% |
| Italian, little, 48,000, second cracker unchanged, quadrant known | 35.4% | 27.9% | 65.9% |

- **The numbers jump by tens of percentage points.** The second cracker unchanged gives on the same 48,000 words 27.9 to 65.9% depending on which lines it gets. Differences between the rows of tables in this and the previous report smaller than roughly 30 points thus mean nothing, including the earlier "non-monotonicity" of Italian (47.5 and 35.4%).
- **Linkage is more stable than the share read correctly:** for Italian little 803 to 849 at 27.9 to 65.9% correct.
- **The search for the page shift is most sensitive to the split of lines:** Latin little drops from 100% of pages to 50 and 25%. With a random split a page has an unequal number of training lines (with even and odd always 15), some only a few; that is probably the cause, I did not verify it.
- **The gain of 44.0% on the tuning case was largely luck of that split** (23.3 and 27.3% elsewhere; the second cracker had 26.9% there).

## Checks

- **Remainders dealt anew, block with page shift: passed.** Linkage of the units read −6.5 to 12.1 thousandths of a bit in all 12 cases (the shuffled remainders themselves −11.2 to 8.5), correct 0.0 to 0.6%.
- **Remainders dealt anew, weighted measure: passed with a reservation.** −2.8 to 18.1; the upper end (18.1 for Italian little 48,000, 13 and 12 for Latin) is above the range of the shuffled remainders themselves. Against 795 to 1,085 for the true text it is little, but it is not zero; correct 0.0 to 0.2%.
- **Row backwards, weighted measure, wheels little: passed** (correct 1.0 to 1.4%; linkage 454 against 1,085, 290 against 821, 431 against 795).
- **Row backwards, weighted measure, wheels fully: failed.** The linkage with a wrong rule is the same as with the correct one (391 against 404, 386 against 385, 230 against 231, 196 against 195). The cracker with this measure for wheels fully does not use the turning rule; the little it finds there is not a reading of the aid.
- In the block with page shift I did not run the row backwards (last time it was measured only with a known quadrant); the wheel is searched there by the second cracker, which passed this check.

## What follows

1. **An unknown setting of a page is not a fundamental obstacle, it is a question of the amount of text and of the order of groups.** Where it is found, the cracker reads the same as with knowledge of the quadrant.
2. **Keep the measure of the second cracker.** The balanced measure is theoretically cleaner and practically worse. If we return to it, then only as a measure for final verification, not for search.
3. **The biggest debt is variance.** One number from one split says almost nothing; every further measurement of the cracker wants at least three splits and a range as the result.
4. **For the manuscript:** at its length (23,000 to 35,000 words) the cracker finds the setting of pages only for Latin with wheels little and then reads 26.9%; elsewhere nothing. I would not run it on the manuscript in this state.

What could unlock this: for wheels fully, decide the order of groups by searching for a wheel that has its own counts for each group of pages (units of different groups must not be mixed until the order is known; today's construction of the cracker cannot do this without fourfold memory); and join several runs from different splits of lines by voting on the distances of remainders.

## Limits

- Latin and Italian by syllables, step 2 "dealt", one deal of the aid. The variance is only over the split of lines and only for four cases.
- The cracker knows the page rule (30 lines, four settings, step of a quadrant). If it did not know the page length or the number of settings, the task is harder and I did not measure it.
- The gain of a move for the balanced measure is approximate in one term (cells already standing in a column whose frequency the move changes are taken as seen twice); the values of the measure in the tables are computed exactly.
- Rejected paths (development runs, not in the output): a condition that every move must gain also on a quarter of the training lines held aside (even the true moves do not pass); choosing the final threshold by lines held aside (tuning case 11%); the order of groups by brute force over 24 short searches for the wheel (for Italian the order with 75% of pages won, for wheels fully nothing is placed; 10 minutes per case).
- The output is composed of 11 parts run separately, at most two at once (block × language × variant; 112 minutes of one core in total) and joined one after another in the order: weighted measure, page shift, variance. Without arguments the script produces the same in one run, only in the order by cases; the summary table is in the output by parts.
- No review.
