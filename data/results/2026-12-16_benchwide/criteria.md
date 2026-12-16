# I546 · Last same-page bench pair test on the I529 B pages

Frozen before computing any predictor, calibration or manuscript score.
The I545 post hoc census and its two previously tested pairs are already
known, including a descriptive 60.6% for position in the smaller sample.
This is a larger overlapping follow-up on the same pages. It pools marks
that may have different functions. No independent replication claim.

## Fixed sample and four tests

Apply [the I545 census](../2026-12-16_benchchoice/census.py) literally.
Keep interior groups with exactly one gallows anywhere, grouping by page
and identical spelling after removing the bench. Both outcomes must occur
in a cell. No new exclusions. Preserve I529 breaks, drop segment endpoints,
f57v, f66r and rows with the I290 sequence. Mask all members of mixed cells
before using any history. Constant words outside those cells cannot change
under any assignment. Never carry history across a break.

| I529 panel | Pages | Cells | Slots | Disjoint pairs at most | k | t | p | f |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 train | 23 | 40 | 130 | 43 | 108 | 22 | 0 | 0 |
| 1 test | 20 | 39 | 130 | 45 | 100 | 30 | 0 | 0 |

Keep I545 cell-centred ridge (penalty 1), fit on panel 0 only. Position
uses whole-line relative index, its square and paragraph start and end line
flags. Three separate extensions add the preceding word's last sign, the
last gallows class in that word (bare, marked, none), or the number of earlier
gallows in the uninterrupted segment modulo four. No interactions or windows.
Within each held-out cell average all marked versus bare wins, ties within
1e-10 half. Give cells equal weight. Report k, t, p and f separately as
descriptive only. No form-specific gate in this broader sample.

Four one-sided tests. Position uses accuracy minus .50. Each extension uses
accuracy minus position accuracy. Hold fits fixed, shuffle labels 999 times
within each test cell preserving quotas (seed 54699). Use the largest of
all four statistics per shuffle as the common reference. Plus-one adjusted
p counts ties against the observation. Each hit requires accuracy at least
.60, strictly positive contrast and adjusted p at most .05. This controls
the search under exchangeable marks. A gain under this null alone cannot
prove independence from layout. Require at least four mixed pages and ten
mixed cells per panel in every dataset.

## Stop before manuscript scoring if calibration fails

On these exact mixed sites, run 32 seeds (54600–54631) for each of three
writers. Preserve each cell's number of marks. The strong ending writer
places marks first after y, with random ties. The position writer places
marks first at later relative positions in the line, with random ties.
The coin assigns the quota uniformly. Refit separately. Require at least
24/32 hits by the ending model for the first writer, at least 24/32 by
position for the second writer and at most 3/32 hits by any model for
the coin. One attempt. Commit calibration before any decision to implement
the manuscript scoring path. If any requirement fails, do not implement
or execute that path. Report the failed sensitivity or specificity check
and leave the manuscript question undecided.

If all pass, score the manuscript once and repeat the same procedure
on the sixteen I529 G9 controls and the I542 project ZL and IT readings.
Publish the first ten mixed test sites in input order for position and
for the extension with largest gain (ties in list order). Give the known
cell quota to the highest ranks, ties in file order. No hit means no
detection by these four tests. A hit is sample-specific unless the same
test also hits on IT and at least 14 of 16 G9 controls are adequately sized
and free of all hits. A G9 hit demonstrates a possible synthetic match.
Even a consistent hit predicts a spelling choice only. It cannot identify a
physical setting. No new subgroup tests. Label later diagnostics post hoc.
End this bench pair series on these pages whatever the outcome.
