# I545 · Can earlier writing predict a bench within a fixed spelling?

Frozen before predictor tabulation, pairing, calibration or scoring. The pair
counts, fourteen pages shared by cheky and checkhy, their lack of same-line
pairs, and I540–544 findings on endings, i/o counts and following qo are
already known on these pages. This is a follow-up, not a fresh corpus.

## Selection and split

Use every I544 conflict spelling with a non-gallows head and first middle
ending in a gallows, no other bench, and at least 20 of each spelling pooled
before positional cuts. Only two qualify by count. Ordered bare and marked,
the even and odd panel counts are cheky/checkhy 23/19 and 19/26,
sheky/sheckhy 16/16 and 9/17. Use I529 B in file order with the original
panel flag, train on 0, test on 1. Exclude f57v, f66r and any row containing
the I290 sequence. Omit first and last words of each uninterrupted segment
including line endpoints. No predictor crosses a break. Mask all four target
forms to bare before reading any history, even at excluded sites.

A cell is a page and a spelling pair with both outcomes present. Use all
marked versus bare combinations within it, including across lines. Give
each cell equal weight. Report page and cell counts, both pairs separately
and together. No independence claim for repeated sites.

## Three extensions of a fixed baseline

Regress the mark (0/1) on full-line relative index i/(n−1) with zero-based i,
its square and paragraph start and end line flags. Subtract cell means of
each column and label before fitting. This removes every page and form
intercept, including hand and section effects constant on page. Ridge least
squares with penalty 1 on every slope, no intercept. At test time rank
within cell, so no page intercept is needed. Fit exactly three more models,
each adding one categorical feature as a full set of indicator columns.

1. Last sign of the preceding word.
2. Last gallows in the preceding word, bare, benched or absent.
3. Number of gallows since segment start before this word modulo four,
   a quarter step for each gallows regardless of its bench.

Use I540 signs (ch, sh and each benched gallows count as one). An unseen
level adds zero. No direction, window or interaction search. Fixed fits
from even pages only. Chance is 50% correct on which of two sites carries
the bench. Count ties within 1e-10 as half. For each extension take the
held-out mean accuracy difference from baseline. Shuffle mark locations
uniformly within each odd cell 999 times, preserving exact counts. Compare
each observed difference to the maximum of the three differences per draw
with plus-one p and ties counted against. Use seed 54599. Report the first
ten eligible held-out sites in mixed cells in file order for the largest
difference (ties in list order). Predict individual marks by filling each
cell's known quota in descending score order, file order for ties. This is
a matched ranking exercise, not a free reading of an unknown line.

## One gate

Require at least four mixed pages and at least one mixed cell of each form
in each panel. A hit requires accuracy at least 60%, positive gain, adjusted
p at most .05 and accuracy above chance on cheky/checkhy. Before real scores
run 32 paired controls on the identical eligible slots and counts, seeds
54500–54531. The strong writer puts marks first after a final y of the
previous word, breaking ties uniformly to fill the page and form quota.
The coin assigns the same quota uniformly without looking at the text.
Refit from scratch for each control. Require the ending feature to hit in
at least 24 strong controls and any feature to hit in at most 3 coins.
This measures sensitivity to one strong prior event, not to all settings.

Run all summaries once regardless of gate. Apply exactly the same extraction,
fit and ranking to the two I529 G9 families (eight each) and I542 project ZL
and IT readings on the same panel assignments. A G9 hit would demonstrate
that a synthetic control can also give this pattern. Require at least 14
adequately sized G9 runs without hits for specificity. An IT hit on the
same feature checks transcription robustness on the same pages only.

Inadequate size or calibration means undecided. With a good gate, no hit
means no detection by these predictors. A hit without specificity or IT
confirmation remains a sample result only. With all checks it predicts
the mark in these pairs. None of the outcomes identifies a device or key.
No second attempt or changes after scores. Label additional diagnostics
post hoc. Keep the ten examples even if the gate fails.
