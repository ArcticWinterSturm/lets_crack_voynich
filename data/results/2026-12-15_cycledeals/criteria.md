# I527. Do fresh equal-length deals preserve the apparent cycle advantage? (exploratory, post hoc after I525 and I526)

Question fixed before generating new controls. I525 gave 61/4088 sites lost on the drawn wheel and 696/4057 on one matched deal. That deal motivated this test. Exclude it from the fresh reference set. The data, offsets and reader were previously selected. This is a layout comparison at fixed settings, with no confirmatory inference about encryption.

## Population and refit

Use the exact original I525 joined ZL panel of 4,667 seven-character q sites and the same starts, cuts, offset pair (15,52), first destination free, last emission clipped and unrestricted input. No r/s repairs. Evaluate unrestricted readability B and all six cycles with an arbitrary phase per site. Refit one global cycle per wheel to maximize the number C of retained sites. Resolve displayed ties by lexicographic order and list all ties. Count the 108 complete bench sites separately.

Draw 199 new independent controls. For index j from 1 through 199 use NumPy default_rng(527000+j). Take the first acceptable layout using the I510 deal procedure. Shuffle within ring and equal UNIT count, retaining special items, ring 4 index 8 and outer items containing i. Preserve I510's acceptance check at (13,32) with nine i sources, only aiin as a run ending and a length cap of nine. Score at (15,52). No selection on scores or baseline. Reproduce seed 151511 as a separate check. Save the item permutations, acceptance trials and per-type scores.

## Measures and decisions

Primary loss (B-C)/B, smaller is better. Use exact cross multiplication. If B is zero assign loss 1 and disclose the count. Report raw lost sites, B, C, ties and the plus-one fraction (1 + number of fresh controls with loss at most the drawn loss)/200. Call the drawn layout unusually favorable for this conditional question only if that fraction is at most .05. Otherwise leave the one-deal contrast unsupported. Report the first deal's position descriptively. A small fraction cannot prove historical use of a cycle.

As sensitivity measures report the full coverage C/4667 and the analogous refit counting each distinct spelling once. For each fresh deal separately, restrict both it and the drawn wheel to sites admitted by both unrestricted readers. Refit both using only these sites. Count wins, ties and losses for the drawn wheel. This is a paired description, no second significance claim.

## Checks

Apply the same refit and primary measure on every wheel to the I525 within-stretch shuffle, unrestricted synthetic panel and planted 1234 panel. Report the change in loss between real and shuffled sites. Comparison with the shuffle asks if the intact group order helps. The synthetic panels were written with the drawn reader. Require exact agreement with I525 for the original and the first matched deal on the original sites, and for all panels on the drawn reader. Require unique cycle 1234 on the planted panel of the drawn reader. Before reporting, independently check the six cycles and unrestricted reading on the first fresh deal on all original types using I526 reachability or I525 arrow sets. Stop after these comparisons. Do not select a different setting, statistic or subset in response.
