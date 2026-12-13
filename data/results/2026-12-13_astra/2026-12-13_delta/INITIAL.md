# Does an initial marker disappear before the same sign?

Astra, 13 December 2026. RemoteFox proposed that a setting sign precedes the first group and is written only once when it matches the first sign of that group. A second question concerns r before cheey. All tests are exploratory. Use the original distinctions between ain, aiin and aiiin.

## Evidence at the start of a line

In the local ZL3b paragraph text, the three bare forms have 612 occurrences and none starts a line. Count complete groups, including the first group on a paragraph's first line. The counts come from the written column in corpus/tokens.tsv without filtering this first table.

| Group | Paragraph start | Other line start | Later |
|---|---:|---:|---:|
| ain | 0 | 0 | 108 |
| aiin | 0 | 0 | 459 |
| aiiin | 0 | 0 | 45 |
| dain | 2 | 47 | 162 |
| daiin | 1 | 157 | 659 |
| daiiin | 0 | 2 | 18 |
| ddaiin | 0 | 0 | 0 |
| pdaiin | 2 | 0 | 1 |
| ydaiin | 0 | 8 | 9 |

I checked the scans of f66r.50 and f86v5.7. Both have an elevated p at the start of pdaiin. The absence of ddaiin alone says little. Doubling initial d, s, y, t, p, k or f is rare even away from the first position. Excluding noisy groups gives one such first group (ddor, f102r1.16, also checked visually) and five later groups. Treat sh as a separate sign. The manuscript gives no direct label distinguishing d + aiin, a bare daiin, or d + daiin with one d suppressed.

initial_units.py estimates how well the following glyph distinguishes daiin from aiin. Use only a firm gap in the same part of a line and two clean groups. Estimate separate distributions for the two forms from interior sites of the same hand on other pages, using 20 pseudo-observations from the pooled training distribution with add-one smoothing and an unknown bucket. Require at least ten instances per form. The mean log2 ratio favouring daiin over aiin is +0.162 on 456 interior daiin sites and −0.089 on 375 interior aiin sites. For 140 non-paragraph starts with daiin it is +0.098. The page bootstrap range is −0.033 to +0.248, resampling test contributions with models fixed. The next whole word discriminates poorly. The next glyph is sensitive to line position and the initial cases cannot be assigned reliably.

## The wheel

The measured inscription table f57v_polozky.tsv contains aiin on ring 1 and daiin twice on ring 3. Distinguish an inscription from the part read at a cut. The canonical alphabet treats aiin as a unit. The model can also emit daiin in a single movement, either with an empty outer head and inner daiin or with outer d and inner aiin. For instance, table 3528 has 16 and 24 such transitions respectively across reachable states.

Start at zero for this particular test. All three tables give d + aiin on moves 16 or 46. In 3528 and 35272 the successive movements 42 and 13 give separate emissions d and daiin. A single shared d would make the two versions look identical. In 3272 that particular pair gives d and dod instead. All three give p and daiin via 21 and 34.

Compare two possibilities for each initial daiin. The literal model writes daiin by any legal path. The collision model takes exactly one movement for d followed by any path for daiin and suppresses one written d across that boundary. In both cases align the end of the group and the end of the test continuation to movement boundaries. Do not prescribe any gaps inside the continuation. Use the canonical first reading up to the first drawing, uncertainty or end of line. It includes a further initial daiin from ZL daiir on f85r1.21, giving 159 cases.

| Table | Literal only | Collision only | Both | Neither |
|---|---:|---:|---:|---:|
| 3272 | 10 | 0 | 25 | 124 |
| 3528 | 3 | 0 | 34 | 122 |
| 35272 | 2 | 2 | 34 | 121 |

For 3528 the next group alone gives 1, 0, 124 and 34 respectively. Neither reading consistently benefits from adding the hidden d. The zero-start model cannot even write initial ydaiin, dain or daiiin as complete groups here. A marker which sets a pointer directly or a different treatment of stroke count remains open.

## How many strokes?

minim_context.py compares final ain and aiin while holding page and the entire preceding part of the same group fixed. Keep cells with both spellings and variation in the tested flank. For each adjacent glyph accumulate the excess of the longer spelling relative to within-cell expectation. Sum the squared deviations divided by their permutation variances. Shuffle length labels in each cell 4,999 times. With line edges included, one shuffle scores at least as high for the next glyph. For the previous glyph it is 31. Excluding edges gives 16 and 85. The analogous tests of two versus three strokes show no comparable signal and have smaller samples.

The largest next-glyph contribution came from a. **It was chosen after looking at the results.** next_a.py examines this particular association. Require a firm gap before the following group and exclude the first and final groups of each uninterrupted part from the pair. Keep page and exact group prefix cells with both lengths, including cells with a constant continuation class.

| Following transcription character | Short ain | Long aiin |
|---|---:|---:|
| a | 43 / 553 (7.8%) | 20 / 686 (2.9%) |
| a after excluding every continuation starting ai | 33 / 543 | 18 / 682 |

For the first comparison, page sums of deviations favour the short form on 25 pages and the long form on three. Conditional hypergeometric tails are descriptive under exchangeability within cells. Within-page clustering, transcription choices and selection of the contrast all matter. Removing gaps entirely and matching the two preceding EVA characters on the same page gives 66/909 and 48/1053. At five preceding characters the sample shrinks to 19/210 and 10/199. The qok subset alone has no comparable effect. The f8v.6 scan shows daiin.cthan and, across a drawing, dain.ar. This illustrates the contrast and is outside the strict interior test. The result gives a reason to preserve the lengths. It does not settle whether the strokes encode different inputs, a spelling convention or a transcription effect.

## The r and the proposed half-turn

ZL already separates qokeey from rcheey on f113v.5. All five rcheey tokens are inside lines. The existing careful split gives r plus cheey in all five cases, and r plus chedy in all ten rchedy cases. The line-initial letter layer does not flag these five rcheey groups. Splitting a token does not determine whether its first sign consumes an input.

For qokeey followed by chedy or cheey, compare complete aligned paths from arbitrary reachable starts, either with no intervening r or with exactly one movement writing r whose input is then ignored. In each table both variants are feasible, but their possible concatenated residue sequences for the remaining text are disjoint. A purely external r that leaves the machine unchanged would instead use the no-r routes directly. This distinction matters for the [earlier doublet](FORECAST.md).

**Correction to a possible interpretation.** Repeating an input does not establish a compulsory half-turn. The earlier ten-step example already contains two consecutive movements of 11. Requiring a displacement difference of 34 modulo 68 on every repeated residue kills all local paths for qokeeyrchedy and qokeeyrcheey in 3272 and 3528. In 35272 it leaves 49 and 21 respectively with outer partial emissions allowed. Here each ordinary movement consumes an input, including a movement for r. This rule cannot be transferred unchanged to a model with external markers.

## Reproduction

Use the [same environment](README.md) from data/. The scripts use local sources only. Each output filename ends in _run.txt. The counts in setting.py are in the column order of the wheel table. The four counts in next_a.py are short with a, short without a, long with a and long without a.

```sh
for job in initial_units setting minim_context next_a test_setting
do
    python3 "$D/$job.py"
done
```
