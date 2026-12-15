# Does an input alone suffice under uniform edge choice? (exploratory, post hoc after I519/I520)

The manuscript rates in I519 and I520 are already known. This is the third question in this immediate sequence about the forced +11 excess. The earlier studies measured adjacent starts and the offset constraint. No independent manuscript sample is claimed. Freeze the following comparison before computing policy bounds or Latin panel results.

## A. Table and writer model

Use I504 at (15,52), the first of its six tied settings. Report the other five and (13,32) separately. Use the I519 drawn four-character +11 triggers unchanged, allowing all 779, with each hit counted at its last character. No folding of output. Each source letter difference modulo 17 selects a class of legal moves. Conditional on it and the state, every move in the class is equally likely and draws are fresh. The input may be arbitrary. Bound the mean and upper tail of total hits. Compute this layer without reading manuscript text, for all lengths 1 through 111 (the previously measured maximum). No conditioning on matching a word, being writable, or output-dependent retention.

Each stretch can start in any state with any input, independently or based on previous stretches. Permit a left clip chosen after seeing the first emission and a right clip to the fixed length. Count windows wholly within each stretch only. Compare two envelopes.

1. Free feedback. The next difference may depend on all moves so far.
2. One move of notice (primary). Before the current edge is drawn, name the following input difference. Every fixed text, alphabet order and starting position chosen without seeing future draws is included. This policy class still contains feedback. A high upper bound does not establish that a fixed text attains it.

Use finite-horizon dynamic programming with upward rounding. Bound the probability of at least the observed count H using the product of conditional upper bounds for E[2^hits] divided by 2^H. Also report the mean envelope, without treating it as a support limit. Inspect the subset of +11 triggers ending tee as a specified secondary diagnostic. Use the same reader and bounds. Check short horizons independently. No fit to the observed count.

## B. Comparison and controls

Use the 5,071 unmarked lowercase P stretches outside f57v of length at least four from I520, across 138,490 raw four-character positions. The primary quantity is the total number of forced +11 windows per 138,490 positions, and the decision uses its integer numerator. The 108,821-window additional subset, hand breakdown and tee counts are descriptive. A tail bound <= .01 at (15,52) and successful calibration below is evidence against uniform conditional edge choice with any fixed input under these sampling assumptions. Report whether all seven settings meet the numeric cutoff. An upper bound too large to decide means inconclusive. Only a constructive fixed-input example reaching the rate in repeated trials would show sufficiency for this statistic. Even a small bound cannot identify the cause among an ill-fitting table, a nonuniform edge policy, or sampling and transcription effects.

Use all 25 project Latin sources with the standard latin17 folding. For each, draw ten independent length-matched panels of contiguous slices with random starts, uniform states, uniform initial character offset in the first emission and uniform compatible moves. Score the same windows. At the primary setting alone, compare 99 within-stretch group shuffles and 99 shuffles of e run lengths between occurrences of the same masked group on a page and hand (exchange full vectors of lengths, mask each e run by E). The latter may change individual stretch lengths. Report denominators. These are descriptive vocabulary controls. Require no pooling as independent corpora.

Plant 50 length-matched panels with 11 chosen half the time and otherwise a uniform input difference, edge weight 64 for the single e and 1 elsewhere. Compare 50 panels with the same input law and uniform edges. Require at least 40 of 50 biased panels beyond the primary .01 tail threshold and no more than two uniform panels there. The dose is a strong stress test. Record weaker power as inconclusive. Stop after these bounds and checks, without tuning the tilt, dose, offsets, or triggers to force a result.
