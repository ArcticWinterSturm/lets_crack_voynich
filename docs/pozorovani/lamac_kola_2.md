# The second wheel cracker: search by linkage (7 Oct 2026)

**Result: partly managed.** When it knows the quadrant of the page and has about 48,000 written words, the second cracker reads on lines it did not see during the search 35 to 90% of words correctly and returns 75 to 92% of the linkage of the plaintext; on 12,000 words and without knowing the quadrant of the page it does not crack the aid.

Script `scripts/archive/wheel_device_solver2.py`, output `data/results/2026-10-07_wheel_device_solver2/wheel_device_solver2_run.txt`. All numbers below are from the output unless said otherwise. The cracker was not run on the manuscript.

## How the cracker works

The cracker sees only what `solver.observed()` returns: for each word its remainder (the word without the beginning) and the turn at which it was written, and the order of words in lines. It does not use the true wheel, the order of words on the wheel, or the fact that the trial aid gives a unit its place by frequency. The truth serves only for evaluation.

- **Model.** A remainder standing at place c, written at turn s, is the unit c − s. An "atom" is a remainder at one turn. Two atoms of the same remainder are units exactly a turn difference apart, so only the distances between remainders are unknown.
- **Measure.** The likelihood of pairs of neighbouring units in a line: each unit has its own distribution of what follows it (a Dirichlet prior, β = 0.15 per unit), and the measure is the logarithm of the likelihood of the whole text in nats. An unplaced remainder has each atom as its own unit. Merging two atoms into one unit pays off when the same units stand after them and before them. Against the first cracker the measure thus does not measure how unequally frequent the units are, but how they link to each other.
- **Search.** The most frequent remainders each start as their own "island". The cracker tries to shift whole islands onto each other and to attach individual remainders to islands. A move is accepted only if its gain exceeds by the threshold both the second best shift and the possibility of staying aside; it takes the strongest connection first and lowers the threshold in steps (28 → 5 nats). After each round each placed remainder may move to a better place. A remainder for which the evidence is not enough stays unplaced and its words are not read.
- **Evaluation.** The wheel is searched on even lines, measured on odd ones. "Correct" means: the word read as the true unit up to one common shift; unread words count as wrong.

I chose the parameters (β and thresholds) on Latin with wheels turned little by the share read correctly, that is, with a view of the truth. The checks below guard that the cracker does not invent linkage; they do not guard that elsewhere a different setting would not come out better.

## Results on odd lines

Linkage in thousandths of a bit (`solver.order`): units read / remainders before cracking / plaintext units. "Wheel" is the share of words whose remainder stands on the wheel at the true distance (it does not depend on the quadrant of the page). "Shuffled" is the linkage of the units read on a text with remainders dealt anew.

Quadrant of the page known:

| language, wheels | words | read | correct | wheel | linkage: read / remainders / plaintext | shuffled | row backwards: correct / linkage |
|---|---|---|---|---|---|---|---|
| Latin, little | 12,000 | 48.0% | 16.8% | 17.3% | 306 / 162 / 767 | −7 | 0.9% / 158 |
| Latin, little | 24,000 | 77.7% | 26.9% | 27.1% | 731 / 233 / 1,027 | 5 | 1.5% / 281 |
| Latin, little | 47,740 | 83.7% | 64.8% | 65.7% | 1,083 / 339 / 1,292 | −11 | 3.3% / 365 |
| Latin, fully | 12,000 | 0.0% | 0.0% | 0.0% | 115 / 115 / 767 | −1 | 0.0% / 115 |
| Latin, fully | 24,000 | 8.1% | 2.3% | 2.3% | 203 / 194 / 1,027 | 1 | 0.7% / 203 |
| Latin, fully | 47,740 | 91.5% | 90.4% | 91.0% | 1,183 / 285 / 1,292 | −3 | 2.3% / 302 |
| Italian, little | 12,000 | 38.9% | 7.9% | 7.9% | 189 / 103 / 576 | 3 | 2.2% / 117 |
| Italian, little | 24,000 | 65.8% | 47.5% | 48.1% | 496 / 155 / 782 | −5 | 2.0% / 195 |
| Italian, little | 48,000 | 82.6% | 35.4% | 35.6% | 808 / 256 / 1,073 | −2 | 3.4% / 295 |
| Italian, fully | 12,000 | 0.0% | 0.0% | 0.0% | 95 / 95 / 576 | 8 | 0.0% / 95 |
| Italian, fully | 24,000 | 2.5% | 1.2% | 1.2% | 160 / 155 / 782 | −5 | 0.4% / 160 |
| Italian, fully | 48,000 | 87.1% | 80.1% | 80.4% | 809 / 257 / 1,073 | −11 | 2.8% / 281 |

Quadrant of the page unknown:

| language, wheels | words | read | correct | wheel | linkage: read / remainders / plaintext | shuffled |
|---|---|---|---|---|---|---|
| Latin, little | 12,000 | 2.9% | 0.5% | 1.7% | 167 / 162 / 767 | −6 |
| Latin, little | 24,000 | 37.5% | 1.8% | 5.4% | 285 / 233 / 1,027 | 1 |
| Latin, little | 47,740 | 58.2% | 4.0% | 12.1% | 399 / 339 / 1,292 | 0 |
| Latin, fully | 12,000 | 0.0% | 0.0% | 0.0% | 115 / 115 / 767 | −1 |
| Latin, fully | 24,000 | 12.2% | 1.0% | 2.3% | 214 / 194 / 1,027 | 1 |
| Latin, fully | 47,740 | 70.2% | 3.9% | 12.5% | 326 / 285 / 1,292 | 2 |
| Italian, little | 12,000 | 14.1% | 1.0% | 2.3% | 120 / 103 / 576 | 12 |
| Italian, little | 24,000 | 41.4% | 1.9% | 3.8% | 191 / 155 / 782 | −0 |
| Italian, little | 48,000 | 63.1% | 4.1% | 8.6% | 342 / 256 / 1,073 | 4 |
| Italian, fully | 12,000 | 0.0% | 0.0% | 0.0% | 95 / 95 / 576 | 8 |
| Italian, fully | 24,000 | 5.6% | 0.6% | 1.5% | 164 / 155 / 782 | −5 |
| Italian, fully | 48,000 | 64.0% | 5.5% | 5.5% | 286 / 257 / 1,073 | 5 |

Latin has only 47,740 syllables, hence not 48,000.

What I read from the tables:

- **With a known quadrant and the longest text the linkage returns.** The units read link to each other 3.1× to 4.2× more than the remainders before cracking (1,083 against 339; 1,183 against 285; 808 against 256; 809 against 257) and reach 75 to 92% of the linkage of the plaintext.
- **Wheels turned fully go better with enough text than wheels turned little** (90.4 and 80.1% against 64.8 and 35.4%), but have a sharper threshold: on 24,000 words the cracker places almost nothing for them (2.3 and 1.2%), whereas for wheels turned little it already reads 26.9 and 47.5%.
- **On 12,000 words the cracker does not crack the aid** (0 to 16.8%). For wheels turned little it at least raises the linkage (306 against 162; 189 against 103), because it finds small correct islands that it cannot join.
- **The result is neither monotonic nor stable:** Italian with wheels turned little has 47.5% on 24,000 words and only 35.4% on 48,000. See "Where it got stuck".
- **Without knowing the quadrant of the page the cracker does not read** (0 to 5.5% correct; the wheel itself 0 to 14.3%) and raises the linkage only a little (399 against 339 in the best case).

## Checks

- **Remainders dealt anew (`dealt_anew`): passed.** On odd lines the linkage of the units read is −11.1 to 12.1 thousandths of a bit in all 24 cases, the same as the linkage of the shuffled remainders themselves (−11.2 to 8.5). The cracker does not invent linkage. It is good to know, however, that even on a shuffled text it composes islands (up to 187 remainders in one) and its measure on even lines grows in doing so (Latin, wheels little, 47,740 words: −162,883 → −154,776 nats). The measure on the training lines thus proves nothing by itself; the odd lines decide.
- **A wrong turning rule (row backwards): passed.** On the longest texts 2.3 to 3.4% read correctly against 35.4 to 90.4% with the correct rule (where the cracker finds nothing even with the correct rule, that is, for wheels fully on 12,000 words, the check says nothing); the linkage stays at the linkage of the remainders (365 against 339, 302 against 285, 295 against 256, 281 against 257 on the longest texts), whereas with the correct rule it is 808 to 1,183. The cracker uses the turning rule.

## Where it got stuck

The value of the measure on even lines (nats; higher is better), quadrant known:

| case | wheel found | the same remainders at the true places | the whole true wheel | nothing placed |
|---|---|---|---|---|
| Latin, little, 12,000 | −32,232 | −32,105 | −30,331 | −33,450 |
| Latin, little, 24,000 | −66,410 | −65,888 | −64,130 | −72,900 |
| Latin, little, 47,740 | −134,537 | −134,232 | −131,325 | −153,532 |
| Latin, fully, 47,740 | −148,991 | −149,215 | −147,799 | −173,637 |
| Italian, little, 48,000 | −131,867 | −129,906 | −127,320 | −148,313 |
| Italian, fully, 48,000 | −146,520 | −143,582 | −142,019 | −166,755 |

- **The measure is fine, the search is stuck.** The whole true wheel has the best value in all cases and the wheel found is below it. This is a reversal from the first cracker: there a false wheel scored better than the true one. (For Latin fully the wheel found is 224 nats above "the same remainders at the true places"; the whole true wheel is still better.)
- **First difficulty: the seeding threshold.** As long as the neighbours are not deciphered, two atoms of the same unit look like different units and the measure penalises merging them. The evidence for the true place of a remainder is weak or negative until 20 to 40 remainders stand correctly on the wheel; then it is strong. That is why plain greedy placement, annealing and gradual addition of a penalty all ended with islets of seven remainders and 4 to 7% (development runs, not in the output). On 12,000 words and for wheels turned fully on 24,000 words not even this cracker gets over the threshold.
- **Second difficulty: wrong mergers of islands.** Small islands are almost always correct, the error arises when two correct islands are joined at a wrong shift and never come apart. This shows in the difference between "correct" and "correct when each island has its own shift": Latin little 24,000 has 26.9 against 54.6%, Italian little 12,000 has 7.9 against 31.0%. The cause is in the measure: it values the chance agreement of two frequent units the same as the agreement of two rare ones, so large islands collect chance gain.
- **Fragility.** On Latin with wheels turned little the neighbouring settings (β 0.15 and 0.3, final threshold 5 and 8) gave on 24,000 words 36 to 64% and on 48,000 words 20 to 65% (development runs, not in the output). One deal of the text, one split into even and odd lines; I did not measure the variance.
- **Unknown quadrant.** The cracker does not count with it: it reads a unit as c − s, where s is only the position of the inner wheel, so each atom is a mixture of four units depending on the page. That is not a failure of the search, but a missing piece of the model.

## What next

1. **The shift of the page as another unknown.** With an unknown quadrant the wheel is the same, only each page reads it shifted elsewhere. Alternating the search for the wheel and the estimate of the shift of each page (a couple of values per page, 270 words of evidence) is probably the largest single gain, and it is the case closest to the manuscript.
2. **Weight the measure against chance:** a prior on successors proportional to the frequency of the unit instead of uniform. It should remove wrong mergers of large islands and reduce the fragility.
3. **A move that splits an island again,** or several runs from different seeds and agreement among them.
4. **Text length.** Language B has about 23,000 words, the whole manuscript about 35,000. At that length the cracker on an aid with a known setting reads 27 to 48% for wheels turned little and almost nothing for wheels turned fully. Without points 1 and 2 I would not run it on the manuscript; and even then only with a check on a shuffled text and with measurement on held-out lines.

## Limits

- Latin and Italian by syllables, step 2 "dealt", one deal, one split of lines. Words as units I did not try.
- Parameters chosen with a view of the truth on one of the evaluated cases (Latin, wheels little).
- Only remainders seen on even lines at least three times are placed; remainders without enough evidence stay unread (on the longest texts with a known quadrant 82.6 to 91.5% of words are read).
- The whole run takes about 26 minutes, so the output is composed of four parts (language × variant, each 5 to 7 minutes), run as `… wheel_device_solver2.py latin small` etc. and joined one after another; the summary table is therefore in the output four times, each time for one part.
- No review.
