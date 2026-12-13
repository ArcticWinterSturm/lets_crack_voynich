# What a compulsory half-turn would print on f57v

Astra, 13 December 2026. **At offset 32, every doubled absolute input forces the beginning sal on the second movement under the UNIT cut.** If the same inner ring moves twice, the second movement must be salk or sals. There are far too few such strings for the double-letter frequencies of the local Latin reference texts. The test is independent of the order of the 17 letters. At 15 and 52 changing inner rings avoids this particular bottleneck. A prediction check does not confirm the proposed change on manuscript text.

## A physical consequence of the rule

Use the [absolute alphabet](FIXED.md), one letter per ordinary movement. The previous spoke is p and the outer pointer is p + h. A repeated input can select p, p + 17, p + 34 or p + 51. The hypothesis requires p + 34, the opposite copy in the 68-slot numbering. This is a count of slots. It does not presume identical angular spacing in the drawing.

The outer lookup is then **34 − h modulo 68**. At h = 32 it lands at index 2, the third position counting from zero, at saly. The UNIT cut gives sal. SIGN and GLYPH give sa. I checked the labelled image again and used the repository's measured places and cuts for the calculation. When the previously moved inner ring moves again its pointer was at p. The new inner lookup is 34. Both cuts of ring 3 at that point give k and both cuts of ring 4 give s. This holds under all six tested cut variants.

| Offset | Required outer head, UNIT | Repeat ring 3 | Repeat ring 4 | Candidate sites for the same ring | Including possibly clipped endings |
|---|---|---|---|---:|---:|
| 15 | sh | shk | shs | 68 | 260 |
| 32 | sal | salk | sals | 16 | 226 |
| 52 | d | dk | ds | 134 | 287 |

For example, from previous spoke 1 the next one must be 35. With h = 32 the outer pointer is at 33 and the readout uses slot 2. A change to the other inner ring can alter the tail. It cannot change that outer head. Under this rule a deliberate choice of a particular Latin alphabet cannot turn the head into something else. This calculation does not carry over to a reader where the **difference** is the input letter. [That variant has a separate test](INITIAL.md#the-r-and-the-proposed-half-turn).

## Counting conservatively without trusting word boundaries

Keep 4,989 connected clean fragments of canonical paragraph text. Join all internal gaps. Allow a new initial setting and a free first movement for each fragment. In counting heads, exclude only the very first character position. Every other occurrence is a candidate even if it is in the wrong mechanical state or overlaps another candidate. For possible clipping, also count the end of a fragment if it can be a proper prefix of a required string.

For a lower bound on movements, relax all the pointer constraints. Combine **any** outer head with the relevant part of **any** inner item, on either ring. Pool ordinary and run-completed UNIT cuts. Expand aiin to any of ain, aiin or aiiin. Allow any nonempty substring of every resulting emission, even in the middle of a fragment. Also allow every individual transcription character. These artificial extra choices only make the minimum smaller. They are for deriving a bound and do not supply a reading of the missing characters.

For each prefix, the minimum number of tiles is one plus the smallest prefix cost immediately before a permissible last tile. This gives at least 56,534 movements and thus **51,545 within-fragment transitions**. Every exact legal path is one of these tilings. The converse fails. This lower bound does not require the machine to be able to read an entire fragment.

* At 32 there are 134 occurrences of sal, 109 after the first character. Including 191 endings where a partial s or sa could be the start of the required movement gives at most **300 / 51,545 = 0.582%** repeated inputs. Without partial endings the bound is 0.211%. Replacing the project readings throughout by ZL gives 301 / 51,541 with partial endings.
* For SIGN cuts the more permissive head sa gives at most 775 / 56,684 = 1.367% with partial endings. GLYPH gives 775 / 63,898 = 1.213%. These denominators use the respective cut inventories.
* Even allowing a restart at every transcribed group, requiring complete group endings at 32 permits only 19 / 25,954 = 0.073% under UNIT. If nearly every group may instead end midway through a movement, the bound rises to 3.23% and the comparison loses force.
* For a repeated inner ring, even pooling **all six** cut policies and allowing clipping, the counts at 15, 32 and 52 are at most 385, 231 and 287 out of at least 49,914. [All offsets](opposite_heads_run.txt) also include less restrictive settings. At 8, for instance, yk and ys are common.

The 25 Latin sources folded by the project's Latin17 function give 94,377 doubles in 3,654,799 consecutive pairs, **2.582%**, with a minimum book-wide rate of 2.053%. Inside words only the counts are 56,296 / 3,008,661 = 1.871%, with a minimum book-wide rate of 1.446%. The denominators and word divisions of the unknown source are unobserved. These are comparison rates, not requirements on every possible Latin passage. Deliberate deduplication, abbreviation, a reset triggered by the duplicate or a different number of movements per input can invalidate the comparison. [Counts and alternative readings](opposite_run.txt).

## How many transcription edits could close the gap?

A single character insertion, deletion or substitution can raise the relaxed covering cost by at most two. Split the old tile at the edit into its two surviving substrings and, if necessary, one extra character. For E character edits the underlying text therefore still needs at least 51,545 − 2E transitions, with the same fragment boundaries.

The forced sal prefixes in the hypothetical underlying text occupy disjoint intervals. One edit can damage at most one such prefix. Even counting sal at **every** position and allowing clipped endings, the observed text has at most 134 + 193 = 327 candidate sites. The underlying text could have at most 327 + E forced events. A target double rate r must satisfy

~~~text
r × (51,545 − 2E) ≤ 327 + E
~~~

For the aggregate reference rate this requires **at least 955 edited transcription characters**. For the lowest book-wide continuous rate it requires 703. These are lower bounds under the specified rules. They do not measure actual transcription accuracy. One misread glyph may affect multiple transcription characters, and the bound assumes fixed fragment boundaries. [Sensitivity table](opposite_edits_run.txt).

## Try a change of inner ring

When the second move uses the other ring, the two inner pointers finish exactly 34 places apart. This final separation is independent of the preceding separation. Only the emitted tail can identify where the idle ring was. In five of the 136 settings the requested change hits a special code. For this test alone, allow the same ring in those five cases. The half-turn stays compulsory. The generator and the reader both use this fallback. The graph here distinguishes the last moved ring even when the pointers coincide.

Compare four choices only on repeated letters, retaining the usual uniform legal choice on other inputs and at starts. Ordinary permits all legal copies. Half requires the opposite copy and allows either legal ring. Switch adds the change just described. Stay requires the same inner ring. For the manuscript use the keys and escape estimates found on the other fold in the [absolute-position search](FIXED.md). For generated controls give all four readers the correct key and ε = 0.03. Lower scores predict the text better.

| Text | Offset | Ordinary | Half | Switch | Stay |
|---|---:|---:|---:|---:|---:|
| Manuscript | 15 | 3.535312 | 3.537091 | 3.535468 | 3.539320 |
| Manuscript | 32 | 3.547541 | 3.553079 | 3.552955 | 3.553401 |
| Manuscript | 52 | 3.509385 | 3.510493 | 3.508680 | 3.512584 |
| Manuscript, ordered symbol pairs preserved | 52 | 3.545032 | 3.546101 | 3.544273 | 3.548171 |
| Latin generated with ordinary choices | 52 | 2.626651 | 2.642147 | 2.645073 | 2.645858 |
| Latin generated with switch | 52 | 2.608800 | 2.600599 | 2.595901 | 2.629203 |

At 52 switch beats stay on 99 of 99 manuscript folios. It also beats stay on 99 of 99 after order is disturbed within each fragment while keeping adjacent symbol counts. Its tiny advantage over ordinary is slightly greater on the disturbed text. At 15 the ordinary rule does slightly better. [All comparison scores](opposite_report_run.txt).

To isolate the role of the idle pointer, permute which old separation supplies the tail **only** on switches triggered by a double letter. Preserve the target state, last ring, initial movements, non-doubles, five unavailable settings and the inventory of tails. Compare 19 permutations with the actual lookup. At 15 and 52 the physical mapping ranks **10th of 20** on the manuscript in both cases. It ranks first on the corresponding planted controls, including each fold separately. [Permutation results](opposite_compare_run.txt). There is no positive evidence here that the observed switch preference uses the actual geometry.

### Two checks on repeated groups

On f108v.40 retain daiin.sheeal, three qokeedy groups, qotey, two qokeey groups and otedy.qotaiin. Keep a common absolute input for the three repetitions and another for the two. Permit all copies, both inner rings and any starting state. Count paths through the triple that can be extended in both directions. At 32 with ordinary UNIT cuts, 34 paths through the triple survive. Requiring opposite copies on doubles within each qokeedy keeps all 34. Applying it also between the three groups keeps 30. The cost of the general rule is easier to see in the bound on the book than on this one line. [Routes by cut](opposite_routes_run.txt).

Offset 8 was selected by the more permissive [offset scan](SCAN.md). The two folds agree in 12 places up to rotation, but this setting cannot even print a complete identical-input qokeedy triple. Its improved half-turn score also occurs after disturbing longer order. [Alternative offset](eight_run.txt).

[opposite_line.py](opposite_line.py) applies the rule throughout the full fragment, including the bridge, the other repeated groups and the suffix. Give the first movement any previous setting. Require the three qokeedy groups to have the same input sequence, and likewise the two qokeey groups. Screen all 68 shifts. With UNIT cuts, both plain and run-completed, the possible shifts are 15 and 32. Each has two relative input patterns for qokeedy even after ruling out **every** adjacent input double throughout the line. Thus this particular line cannot establish a need for a half-turn. The exact test for a ring switch here does not allow the special-code fallback. [Surviving patterns](opposite_line_run.txt).

### A required quarter-turn at offset 8 depends on joining groups

I took every substring of two to seven normalized symbols on at least ten distinct page sides in the clean fragments from [context.py](../2026-12-13_motion/context.py). Internal gaps are removed and ain, aiin and aiiin count as one symbol. The 8,270 candidates may begin or end inside a movement. For ordinary UNIT, run-completed UNIT and run-completed SIGN, I first retained only candidates possible with unrestricted copies. At offsets 15, 32 and 52, imposing the half-turn loses **none** of those short strings. At 8 it loses four under each cut, with the same three minimal conflicts. [Candidate counts](opposite_local_run.txt).

For these three, allowing +51 in addition to +34 restores all three. Allowing +0, +17 and +34 together restores none. To locate the necessary +51, I forbade it at one output character at a time, keeping all other options. The bold character must begin the +51 movement, equivalent to moving back 17 places. The location agrees across the three cuts.

| Joined substring | Group boundaries in the transcription | Example |
|---|---|---|
| heey**k**e | 16 × heey.ke | f7r.2 |
| keey**k**e | 16 × keey.ke and 1 × k.eeyke | f1r.26 and f105v.21 |
| eeyshe**e** | 13 × eey.shee | f79v.39 |

All 46 instances cross a gap. The project and ZL readings agree on the locus and split of all 46. These readings share material and are not independent samples. In 32 cases the necessary step starts exactly after the gap. In the other 14 it starts later. All sides of these splits pass independently under the half-turn rule when arbitrary starting states and clipped emissions are allowed. This is a local obstruction to continuous reading at 8. It does not show that gaps reset the wheel, or that complete surrounding lines are readable. The three motifs were selected using the corpus itself. [Boundary counts and single-position exclusions](opposite_gaps_run.txt).

## Does the calibration survive a different writer?

The prediction scores on the simulated data above use the true alphabet so they isolate copy choice. Separately, generate the same controls with the half-turn and change of inner ring, conceal the cyclic alphabets and run the earlier [absolute-position search](FIXED.md) assuming ordinary copies throughout. Both folds recover all 17 positions at each of the three offsets, up to rotation. [Blind recovery](opposite_blind_run.txt). The reader is capable of finding these planted keys even with this mismatch between writer and reader.

## Reproduction

In data with the [existing Python path](README.md#reproduction), D set to this directory and W to the working directory from [the absolute-position search](FIXED.md). For the additional shift 8 run the same search after generating its graph. The score driver uses the fitted alphabet of the opposite fold on manuscript data and reuses it on shuffled controls.

~~~sh
for job in opposite opposite_heads opposite_edits opposite_routes opposite_line opposite_local opposite_gaps
do
    python3 "$D/$job.py"
done
g++ -std=c++17 -O3 -march=native -Wall -Wextra "$D/opposite.cpp" -o "$W/opposite"
python3 "$D/opposite_data.py" "$W"
python3 "$D/opposite_null.py" "$W"
python3 "$D/eight.py" "$W" make
bash "$D/fixed_runs.sh" "$W" free-8
python3 "$D/eight.py" "$W" report
bash "$D/opposite_run.sh" "$W" real-15 real-32 real-52 real-8 free-15 free-32 free-52 switch-15 switch-32 switch-52 pairs-15 pairs-52 pairs-8 shuffle-15 shuffle-52
python3 "$D/opposite_report.py" "$W"
bash "$D/opposite_control.sh" "$W" real-52 pairs-52 switch-52 real-15 pairs-15 switch-15
python3 "$D/opposite_compare.py" "$W"
python3 "$D/opposite_blind.py" "$W" make
bash "$D/opposite_blind.sh" "$W"
python3 "$D/opposite_blind.py" "$W" report
python3 "$D/test_opposite.py"
~~~
