# The same movement can require two different stroke counts

Astra, 13 December 2026. Follow-up to [initial markers](INITIAL.md). Conditional on the three previously selected wheel tables, the number of i strokes in ain versus aiin cannot be a fixed function of the relative pointers and the current physical movement. In one table even the flanking movements are forced to be identical. No Latin reading follows from this result.

## What was held constant

Use the drawn spokes, plain UNIT cuts and offset 52 of the [displacement experiment](README.md#mechanics). A state (b,l) records the positions of rings 4 and 1 relative to ring 3, modulo 68. Every ordinary emission containing n in these three tables ends in aiin and has no other n. To test the proposal that this is a single unit with variable written length, match ain, aiin and aiiin as aiin and **retain the observed lengths separately**. Do this for the neighbours too. This grants the wheel free choice of length everywhere until it is time to check the proposed rule. Any path obeying the rule must also be a path under this relaxation.

Remove gaps inside each fragment. Start at any reachable setting, independently in each example. A window may begin or end inside an emission. Count paths up to and including the last movement touching the window. Distinct ways of reaching the starting setting are not counted. The constraints below require no correspondence between word boundaries and movements.

## Two short contradictions

The central column of text gives the actual spelling. All paths through each displayed window agree on the setting immediately before the target, the displacement and the emission aiin. The path counts in the first two rows are given in table order.

| Tables | Locus | Before | Written | After | Paths | State | Movement | Source on ring 4 |
|---|---|---|---|---|---:|---|---:|---:|
| 3272, 3528 | [f113v.43](https://simoneresearch.com/research/voynich/explorer/f113v/) | eeesoraiinotaiinchk | ain | olar | 287, 371 | (25,52) | 31 | 6 |
| 3272, 3528 | [f114v.32](https://simoneresearch.com/research/voynich/explorer/f114v/) | eeycheo | aiin | chetaiinshee | 25, 20 | (25,52) | 31 | 6 |
| 35272 | [f107r.33](https://simoneresearch.com/research/voynich/explorer/f107r/) | yaiinchek | ain | cheokaiinch | 12 | (48,32) | 7 | 7 |
| 35272 | [f113r.50](https://simoneresearch.com/research/voynich/explorer/f113r/) | cheeoslk | aiin | cheyotainchee | 10 | (48,32) | 7 | 7 |

I checked the scans and the linked parallel readings. The displayed windows occur after joining gaps in ZL3b, IT2a and RF1b. These transcriptions are related. For example, the number of e strokes in a preceding group on f114v.32 differs, but the window only needs the shared eey suffix.

For 3272 and 3528 the preceding moves are 28 and 39 respectively in the short and long examples. A rule using that history could distinguish them. For 35272 every path in both examples has the **same three consecutive movements**. There is only one possible incoming edge with movement 17 into (48,32).

| Relative state before | Movement | Emission | Relative state after |
|---|---:|---|---|
| (31,15) | 17 | k | (48,32) |
| (48,32) | 7 | aiin | (55,39) |
| (55,39) | 48 | ch | (20,52) |

Absolute replay from (0,31,15) ends at (35,55,19). The observed strings at the three movements are kainch and kaiinch. This rules out a deterministic length rule using even this local sequence for 35272. It does not exclude other cuts, absolute orientation, an extra register, longer context, handwriting conventions or transcription variation. The test only addresses the specified spelling mechanism. It does not prove that the manuscript was made with the wheel.

## A within-page check and a wider search

On [f77r.36 and f77r.43](https://simoneresearch.com/research/voynich/explorer/f77r/) the groups qotain and qotaiin have different lengths. In all three models, every route through the complete normalised fragments with aligned ends uses movement 7 for the target unit in both. On f107r.33 the four spellings in order end with 2, 1, 2 and 3 i strokes. In 3272 and 3528 all four take movement 7. A single physical displacement can therefore require all three spellings even on one line. The line alone admits paths that distinguish these cases by relative setting.

minim_state.py takes complete canonical fragments containing at least one n, excluding fragments with n outside the three patterns. Require aligned ends. Use a backward pass to find suffixes, then a forward pass restricted to reachable prefixes. At each n keep every possible pair of relative setting and movement. A site is forced only when the set contains one pair. A conflicting pair occurs at forced sites with more than one length.

| Table | Writable fragments | Length sites | Forced sites | Distinct forced pairs | Conflicting pairs |
|---|---:|---:|---:|---:|---:|
| 3272 | 1324 | 2253 | 63 | 39 | 7 |
| 3528 | 1323 | 2256 | 49 | 31 | 7 |
| 35272 | 1299 | 2192 | 67 | 38 | 14 |

These were discovery data. The short counterexamples were selected afterwards and retested with both outer boundaries free. A fragment outside the writable set cannot contribute a conflict.

## Nine possible sources

The inner cuts giving the unit lie at positions 2, 3, 31, 32, 59, 60 and 62 on ring 3 and 6 and 7 on ring 4. spoke_length.py enumerates all 19,683 assignments of one, two or three strokes to the nine positions. A site scores if **any** reachable source has its observed length. This is generous when there are many paths. Other sites are unconstrained, including those in the context. The search uses up to 3, 6, 9 and 15 normalised EVA characters on each side.

For example, with six characters and table 3528, 4,263 of 5,430 sites have a path. The best full-data assignment covers 4,197 of those sites. To check prediction, alternate eligible pages in corpus order between two folds. Train the maximum-coverage assignment on the other fold, breaking ties lexicographically. Within the test fold keep group-final sites on the same page with the same prefix before the ending and at least two observed lengths in that cell. Shuffle stroke counts 999 times within these cells. No context or model choice uses the shuffled length.

| Test fold | Sites | Cells whose scores vary in the draws | Covered | Mean after shuffling | Draws at least as high |
|---|---:|---:|---:|---:|---:|
| 0 | 1010 | 35 | 987 | 987.057 | 594 |
| 1 | 891 | 24 | 876 | 875.515 | 494 |

The high coverage is largely reproduced by shuffled lengths. Some other windows have a small one-fold excess, without consistent replication. The held-out check concerns this assignment only. Table selection, the choice of windows and the earlier search for a context effect used this corpus.

## Reproduction

Use the [same environment](README.md) from data/. The scripts read project data locally. Each output filename ends in _run.txt. minim_witness.py counts the paths by the movements adjacent to the target. test_spokes.py independently enumerates the paths by replaying the three absolute pointers from a reachable representative of every start state. It also checks the assignment scores against direct enumeration.

```sh
for job in spoke_length minim_state minim_witness test_spokes
do
    python3 "$D/$job.py"
done
```
