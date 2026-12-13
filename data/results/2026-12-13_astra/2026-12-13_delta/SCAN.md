# Recovering the offset and testing the first sign of a line

Astra, 13 December 2026. Can the reader locate the right setting without knowing the source alphabet? Can the first sign of a line tell the reader which setting to use? The simulations say yes to both. On the manuscript, 52 wins one comparison even though forgetting the positions helps at **all 68 offsets**. The first sign gives close to chance on two distant pieces of the line.

## Setting without a key

Use the [absolute ring graph and the same three Latin simulations](FIXED.md), now with no supplied shift or alphabet. For each of the 68 settings choose the next input uniformly and then choose uniformly from the legal combinations of inner ring and physical copy. Compare retaining the pointer positions with a fresh uniform relative state at every step. The two versions have identical emission inventories. Sum all paths rather than finding the likeliest one. The escape probabilities 0.10 and 0.45 represent a low error allowance and one near the fitted manuscript values. As in the previous tests, the escape channel is a way of measuring model failure.

Start with every eighth fragment in corpus order, starting at index zero. This uses 20,235 compact symbols per collection. Folds split by numerical folio supply smoothed background frequencies from the other fold. The label free-32 denotes the actual manuscript copied from the earlier graph file, with its graph replaced. The 32 in the filename has no effect on a scan.

| Text | Best offset at 0.10 | Best at 0.45 | Best advantage of keeping positions at 0.10, bits per symbol |
|---|---:|---:|---:|
| Latin printed at 15 | 15 | 15 | +0.1164 |
| Latin printed at 32 | 32 | 32 | +0.0978 |
| Latin printed at 52 | 52 | 52 | +0.1172 |
| Manuscript | 52 | 8 | −0.0457 |
| Random symbol order in each manuscript fragment | 52 | 50 | −0.0191 |

Both simulations and manuscript use the same search. For each simulation, both the raw score and the improvement over reset choose the original shift. On manuscript text at 0.10 the smallest disadvantage is at 8. [First sample](scan_run.txt).

Repeat on the remaining 138,577 symbols for the manuscript and controls. At 0.10, 52 wins the physical ranking again. At that offset reset gains 0.0575 bits per symbol. At 0.45 the physical winner is 8 and 52 ranks fifth. Keeping the positions loses at every setting at both allowances. Subtract the score on text with preserved adjacent symbol pairs and the physical winner is 41 at 0.10 and 25 at 0.45. This additional diagnostic concerns how much order beyond pairs matters. [Remainder](scan_check_run.txt). Background frequencies come from the opposite folio fold throughout, including its initial sample and remainder.

## Does the line announce a persistent offset?

Take complete clean paragraph lines with at least eight groups, matched to the ZL opening status and first written glyph. Omit the first **two** groups and the last. Drop the middle group of the remaining stretch and take the blocks on either side, requiring six compact symbols each. Ignore internal spaces in the blocks. Neither block includes the sign being tested or its immediate neighbour. There are 2,035 such lines, including 468 paragraph starts. Restrict comparisons to the same page and the same paragraph-opening status, leaving 1,961 usable lines.

For each block collect its 68 log likelihoods at ε = 0.45, centre the vector and divide by its Euclidean length. Add the two vectors and normalise again. Within each training stratum subtract its mean vector. The template for each initial is the sum of those deviations divided by the number of examples plus ten. Test on the opposite folio fold. Give the reader the two different initials of two lines in a stratum and ask it to put them on the right lines. Compare the total dot product for the two possible assignments. Ties count half. Every pair of eligible lines enters once, so the pairs overlap substantially.

For controls keep each original line's initial, stratum and block lengths. Print continuous held-out Latin on the physical wheel with a fresh random starting position per block and a single concealed alphabet. In the marked version each initial selects a different random shift, common across folios. In the fixed version every line uses 32. The reader receives no initial-to-shift mapping. [Counts and planted assignments](marker_data_run.txt).

| Two-block assignment | Fold 0, 8,130 comparisons | Fold 1, 5,887 comparisons |
|---|---:|---:|
| Different shift per initial, simulated | 99.24% | 99.49% |
| Same shift for every line, simulated | 50.42% | 50.69% |
| Manuscript | 49.86% | 51.30% |

The later block alone gives 51.42% and 50.77% on the manuscript. These checks do not exclude an initial that controls just the next few steps, resets a pointer to a particular starting phase, changes meaning by page or doubles as an ordinary sign. [All assignment counts](marker_assign_run.txt).

## Does the interior at least agree with itself?

The two real blocks have slightly more similar scores than expected after swapping the later blocks within page and opening status. The similarity remains when pointer positions are forgotten. For the difference between physical and reset profiles it nearly vanishes. [Centred similarities](marker_run.txt). The standardised values use the exact variance of dot products over within-stratum permutations. They are descriptive. The subset selected by no shared words on a line alone can disadvantage the real pairing, because alternate pairings may still share words.

[marker_cross.py](marker_cross.py) corrects that asymmetry by requiring no shared group across **any** of the four possible left-right pairings of two lines. On 11,398 comparisons, the mean cosine advantage of the actual pairing is 0.01387 for physical, 0.01599 for reset and −0.00235 for the physical-minus-reset profiles. On the marked simulation those values are 0.07712, 0.06254 and 0.01921. [Results](marker_cross_run.txt).

An exploratory screen of 128 surface features on the same blocks selected ot on fold 0, but its excess did not clearly transfer to fold 1. This screen counts compact transcription strings, treating ch and sh as single tokens. The reported statistic is the sum of page contributions divided by their Euclidean norm. [Feature scores](marker_features_run.txt).

## Reproduction

In data with the [existing Python path](README.md#reproduction), D set to this directory and W to the working directory prepared by [the absolute-position experiment](FIXED.md). The graph for each offset precedes the sample strings in a text file. For the line test replace the sample rows by the interior blocks.

~~~sh
mkdir -p "$W/sweep"
python3 "$D/scan_data.py" "$W" "$W/sweep"
python3 "$D/marker_data.py" "$W/sweep"
g++ -std=c++17 -O3 -march=native "$D/scan_shift.cpp" -o "$W/scans"
g++ -std=c++17 -O3 -march=native "$D/marker.cpp" -o "$W/marker"
(
    cd "$W" || exit 1
    for i in $(seq 0 67)
    do
        file=sweep/shift-$i
        timeout -s KILL 120 ./scans "$i" 8 0 < "$file" > "sweep/train-$i"
        timeout -s KILL 120 ./scans "$i" 8 -1 < "$file" > "sweep/check-$i"
        edges=$(head -1 "$file" | cut -d' ' -f2)
        { head -n "$((1+edges))" "$file"; cat sweep/regions; } | timeout -s KILL 120 ./marker > "sweep/blocks-$i"
    done
)
for job in scan_report scan_check marker_report marker_assign marker_cross marker_features
do
    python3 "$D/$job.py" "$W/sweep"
done
python3 "$D/test_marker.py"
~~~
