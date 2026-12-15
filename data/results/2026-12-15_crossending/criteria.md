# Does a page transfer its i count across endings? (exploratory)

I220 and P29 already describe page variation. I239 reports a page association with n versus r after holding the count fixed. Ask a different predictive question. On a previously unseen numerical folio, does the spelling of an n ending on other lines of the same page help predict the i length before r? Earlier studies informed this question.

## Data

Use only P loci and hands 1–3. Exclude every other category including labels. Use only lowercase unmarked groups on ZL3b-n, counted from the groups retained in I497 outside f57v. Use terminal a followed by exactly one or two i characters and n or r. Replace all ai+[nr] in context with a single marker plus the ending before measuring predictors. Predict a double i. Preserve page panel names. A source must be in the same hand and page panel as the target and on a different numbered locus. Require at least three eligible source tokens per target. In a separate stricter check also require a different masked stem. Check the opposite direction and n to n across different stems as descriptive comparisons. Do not treat same-page support as a prediction made without seeing that page.

## Prediction

Split training and testing by numerical folio parity. A separate logistic baseline for each ending uses hand, section, hand by section, quire, masked stem, stem suffixes of length one and two, position at either edge of a retained stretch and neighboring group edge characters. Use a free intercept and summed natural log loss with half squared norm on coefficients, scale hand at one and all other features at 0.2. No page identifier as a baseline predictor.

For each eligible r target compute the average residual (double indicator minus baseline probability) on source n tokens outside the target line, shrunk by adding four zero residuals. Learn one coefficient on that score in the training half, using the target baseline log odds as a fixed offset with half squared penalty on the coefficient. Positive or negative transfer is allowed. Compare the augmented and baseline predictions on identical test targets. Neither model sees the held-out r labels. A positive coefficient means a tendency toward the same length across endings. A negative coefficient means a tendency toward opposite lengths.

Measure held-out gain in bits per target. Require the same sign of the coefficient, positive gain and upper p <= 0.05 in both directions. Use 9,999 independent sign flips of held-out score totals by numerical folio, add one and include ties (seed 151540 plus training parity). They assume symmetric independent folio contrasts. Report gains by hand descriptively. Check a stricter source rule excluding identical stems and the reverse direction, without substituting them for the primary test.

Check sensitivity by simulating a target label from the fitted baseline log odds plus four times the shrunk source residual on the observed eligible sites. Use the same offset-only fit on the simulated training targets, retaining the original baseline as known. Use 200 panels from seed 151541 plus training parity. Report the fraction yielding positive gains and positive coefficients. A weak or rare signal remains undecided. This power check does not simulate learning a new baseline. Recheck source exclusions and raw labels independently.
