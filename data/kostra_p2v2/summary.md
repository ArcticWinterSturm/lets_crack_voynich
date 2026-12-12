# Skeleton p2, measure v2 (17 Oct 2026)

Verdict: measure v2 is sensitive even in manuscript mode. The checks passed (plant above all 19 nulls in all 32 branches, coverage 1.00) and the check in manuscript mode passed as well (plant unrolled only in the same share as the manuscript, 20 to 37%): 11 of 12, for vword and line on all 4 devices, char for c4above not (with char the wheel step is not determined). The manuscript shows nothing on the measured steps: the max-statistic over steps gives at best c3first1 1 null of 19 ≤ manuscript (p ≈ 0.10 per device, expected from 4 devices), the others 6 to 19. Limit: 3 to 4 steps per device instead of all 68/59, 19 nulls (smallest p 0.05); the full recomputation of floor 2 with measure v2 (e0, vword) is running.

Note: "4.12 against nulls 4.73 to 4.82" from the interim report is a check (plant c3whole, vword seamnone), not the manuscript.

Devices: c3whole = k2c23 copy3 whole e0, c3first1 = copy3 first1 e1, c4above = copy4 proj_above e1, signs = k4c34 signs2 e0 (all g2-4, form B, reach nearest). Script: `m2_try_96cb5c7c.py`.

## Checks

Bits per letter of the plant, (range of 19 nulls), power = share of the 4 wrong steps that the correct step beats.

| branch | c3whole | c3first1 | c4above | signs |
|---|---|---|---|---|
| 0 vword none | 4.12 (4.73 to 4.82) 4/4 | 2.85 (3.27 to 3.52) 4/4 | 4.14 (5.82 to 6.04) 4/4 | 3.14 (4.05 to 4.12) 4/4 |
| 1 vword fwdov100 | 3.91 (4.70 to 4.76) 100% | 3.00 (3.27 to 3.42) 50% | 4.04 (5.74 to 6.00) 100% | 2.98 (3.71 to 3.77) 100% |
| 2 vword revpr80 | 4.36 (4.72 to 4.83) 100% | 3.17 (3.35 to 3.56) 100% | 4.07 (5.84 to 6.05) 75% | 3.08 (4.05 to 4.15) 100% |
| 3 char none | 4.47 (4.81 to 4.88) 100% | 3.33 (3.50 to 3.61) 25% | 4.62 (5.86 to 6.06) 100% | 3.22 (4.10 to 4.15) 100% |
| 4 line none | 3.92 (4.77 to 4.84) 100% | 3.07 (3.38 to 3.51) 100% | 4.15 (5.86 to 6.04) 100% | 3.28 (4.09 to 4.15) 100% |
| 5 line fwdpr60 | 3.64 (4.77 to 4.85) 100% | 3.17 (3.43 to 3.58) 100% | 3.48 (5.85 to 6.04) 100% | 3.20 (4.09 to 4.15) 100% |
| 6 char revov60 | 3.95 (4.74 to 4.87) 100% | 3.25 (3.42 to 3.56) 50% | 4.56 (5.86 to 6.04) 75% | 3.17 (4.07 to 4.11) 100% |
| 7 line revov100 | 3.90 (4.68 to 4.81) 100% | 2.69 (3.09 to 3.37) 100% | 4.04 (5.79 to 6.03) 100% | 3.08 (3.97 to 4.08) 100% |

## Check in manuscript mode

The planted text as in the check (20 pages, random step, 19 nulls), but part of its words replaced by manuscript words that the real wheel does not unroll under any setting (words the wheel does not write), so that the plant unrolls in the same share as the manuscript on the given device. The replaced words take their letters with them, the rest of the text stays encrypted. The nulls unroll the same manuscript words that got into the plant, so any difference in coverage favours the nulls. Bits per letter of the plant, (range of 19 nulls), power = share of the 4 wrong steps that the correct step beats. Script: `m2_ctl_cov.py`, mode `cov`.

| branch | c3whole | c3first1 | c4above | signs |
|---|---|---|---|---|
| plant coverage (nulls) | 0.196 (0.20) | 0.367 (0.37) | 0.336 (0.06 to 0.37) | 0.225 (0.22) |
| words replaced | 80% | 63% | 66% | 78% |
| 0 vword none | 5.693 (5.807 to 5.825) 100% | 5.132 (5.255 to 5.319) 100% | 5.490 (5.586 to 6.013) 100% | 4.684 (4.868 to 4.889) 100% |
| 3 char none | 5.818 (5.833 to 5.846) 100% | 5.228 (5.279 to 5.317) 25% | 5.648 (5.629 to 6.026) 50%, neprošla | 4.844 (4.850 to 4.864) 100% |
| 4 line none | 5.640 (5.814 to 5.829) 100% | 5.096 (5.254 to 5.309) 100% | 5.333 (5.538 to 6.017) 100% | 4.700 (4.872 to 4.890) 100% |

11 of 12 passed; char for c4above did not (plant 5.648, lowest null 5.629). Gap between the plant and the nearest null: vword and line 0.10 to 0.21 bits, char 0.006 to 0.051 bits, and with char the nearest wrong step lies only 0.003 bits above the correct one (c3whole, signs), for c3first1 three of the four wrong steps below it (power 25%), for c4above all four at 5.645 to 5.648. So the check in manuscript mode determines the wheel step for vword and line, not for char. For comparison the manuscript (vword): for copy3 the best steps lie inside the band of nulls or below it by 0.05 bits (c3first1 k21, k43), the plant in manuscript mode is below the nulls on the same devices by 0.11 to 0.12 (vword).

## Manuscript against nulls (vword seamnone, pf/rs asis, q strip, 40 pages)

| device, step | bits | nulls (19) | nulls ≤ manuscript | coverage (nulls) | stands out |
|---|---|---|---|---|---|
| c3whole k0 | 5.551 | 5.551 to 5.551 | 19 | 0.196 (0.196) | ne |
| c3whole k17 | 5.772 | 5.668 to 5.763 | 19 | 0.196 (0.196) | ne |
| c3whole k34 | 5.671 | 5.593 to 5.700 | 14 | 0.196 (0.196) | ne |
| c3whole k51 | 5.772 | 5.668 to 5.764 | 19 | 0.196 (0.196) | ne |
| c3first1 k17 | 5.167 | 5.145 to 5.273 | 1 | 0.367 (0.367) | ne |
| c3first1 k21 | 5.259 | 5.311 to 5.434 | 0 | 0.367 (0.367) | ano |
| c3first1 k43 | 5.300 | 5.343 to 5.447 | 0 | 0.367 (0.367) | ano |
| c3first1 k45 | 5.288 | 5.274 to 5.408 | 3 | 0.367 (0.367) | ne |
| c4above k13 | 5.813 | 5.443 to 6.026 | 10 | 0.336 (0.09 to 0.58) | ne |
| c4above k16 | 5.798 | 5.451 to 6.027 | 8 | 0.336 (0.09 to 0.58) | ne |
| c4above k17 | 5.612 | 5.194 to 5.985 | 6 | 0.336 (0.09 to 0.58) | ne |
| c4above k54 | 5.790 | 5.434 to 6.031 | 8 | 0.336 (0.09 to 0.58) | ne |
| signs k0 | 4.684 | 4.575 to 4.610 | 19 | 0.235 (0.235) | ne |
| signs k15 | 4.853 | 4.765 to 4.877 | 10 | 0.225 (0.225 to 0.235) | ne |
| signs k30 | 4.903 | 4.768 to 4.889 | 19 | 0.225 (0.227 to 0.235) | ne |
| signs k45 | 4.867 | 4.806 to 4.897 | 14 | 0.225 (0.220 to 0.235) | ne |

k0 is degenerate (no wheel): for c3whole the nulls are bit for bit equal to the manuscript, for signs all nulls lie below it.

## Manuscript, max-statistic over steps

Manuscript = the best (lowest bits) of the measured steps; null j = the best of the same steps (the null index matches across steps: coverage by indices for c4above is the same between steps, for copy3 constant, so verified only there). p = (nulls ≤ manuscript + 1) / 20.

| device | steps | best step, bits | nulls (min over steps) | nulls ≤ manuscript | p |
|---|---|---|---|---|---|
| c3whole | 0, 17, 34, 51 | k0 5.551 | 5.551 to 5.551 | 19 | 1.00 |
| c3whole without k0 | 17, 34, 51 | k34 5.671 | 5.593 to 5.700 | 14 | 0.75 |
| c3first1 | 17, 21, 43, 45 | k17 5.167 | 5.145 to 5.273 | 1 | 0.10 |
| c4above | 13, 16, 17, 54 | k17 5.612 | 5.194 to 5.985 | 6 | 0.35 |
| signs | 0, 15, 30, 45 | k0 4.684 | 4.575 to 4.610 | 19 | 1.00 |
| signs without k0 | 15, 30, 45 | k15 4.853 | 4.765 to 4.877 | 14 | 0.75 |

The hits of c3first1 k21 and k43 (0/19) disappear individually: the manuscript's best step is k17 (5.167) and one null has 5.145 in k17. Over 4 devices a p of 0.10 for the best one is expected (~0.34 chance of at least one such).

## Limits

- The check runs at coverage 1.0, the manuscript parses in only 20 to 37%: the manuscript's bits are mainly a penalty for unparsed words; for copy3 the nulls parse the same as the real wheel. The check in manuscript mode (coverage 0.2 to 0.37) is in the section above.
- Floor 1 with vword seamnone asis/strip left nothing close; the steps of c3first1/c4above were taken from close of other configurations, c3whole 0/17/34/51 and signs 0/15/30/45 spread out.
- Added 17 Oct (12 runs): checks signs 5, 6; manuscript c3whole k0/17/51, c3first1 k17/43/45, c4above k16/17, signs k0/30. Still missing: p3; manuscript only 3 to 4 steps per device (not all 68/59), so the max-statistic holds only for this selection of steps.
- Stateless devices (`kostra.steps` = only step 0) are not measurable by floor 2 with measure v2: the nulls are only the relabelled real wheel, the measure in principle cannot tell them from the manuscript (p 1.0, power 0), so their tasks are left out of p2v2.
