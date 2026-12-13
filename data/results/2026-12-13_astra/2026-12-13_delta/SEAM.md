# A change of vowel on f83r

At offset 52 the wheel can write **qekaiin.chedy** on f83r.4 and **qokaiin.chedy** on f83r.6 with exactly the same six spokes and the same six inner-ring choices. I recovered a consistent set of input sequences for 46 groups across five lines. The test has low specificity. **20 of 39 reordered controls** also admit shared inputs. The recorded example fails a Latin vocabulary check when its two adjacent inputs must be an attested pair. No plaintext follows.

## What happened to the 46 crossings?

The 46 short occurrences in the [previous experiment](OPPOSITE.md) are unrelated to the 46 groups on f83r. Those occurrences were selected for a mechanical conflict, length at most seven and coverage on at least ten page sides. Their breaks turn out to be easy to anticipate from their letters.

* Remove occurrences contained in the three original motifs. Of the remaining 35 occurrences of eeyshe, all 35 have a break after y. For eeyke the count is 13 of 15.
* Consider other types of length six with 13 through 17 occurrences on at least ten sides. Among 532 such types, 346 cross a gap at **every** occurrence. Restricting them to ones containing eyk or eys gives 10 of 12. At length seven the corresponding counts are 288 of 376 and 1 of 1. This is a descriptive comparison with overlapping observations, not a significance test. [Break counts](seam_cases_run.txt).

I then removed both the frequency threshold and the length ceiling. Collapse ain, aiin and aiiin to N, joining internal gaps. Ignore breaks within N. For each starting position, find the longest substring writable with unrestricted copies and the longest writable under a specified restriction. A start or end may fall within a movement. A forbidden interval is minimal if removing its first or last symbol makes it legal. It must also be legal in full with unrestricted copies.

[seam.cpp](seam.cpp) works backwards. For each position and pointer state, try every matching emission. A partial match gives its common prefix length. A complete match can also take the optimal continuation in the new state. For a fresh start permit every nonempty suffix of an unrestricted emission. The initial setting (0,0) may contribute only at the start when it is outside the usual reachable states. For each of four offsets I checked this calculation against an independent Python enumeration on [213 substrings](seam_check_run.txt).

| Offset, ordinary UNIT | Occurrences lost with compulsory +34 | Entirely inside a group | Internal occurrences lost by forbidding only +51 |
|---|---:|---:|---:|
| 8 | 865 | 39 | 35 |
| 15 | 4 | 0 | 0 |
| 32 | 2 | 0 | 0 |
| 52 | 5 | 2 | 0 |

Counts are for minimal conflicts under each rule separately. In the [full counts](seam_report_run.txt), bit values 1, 2, 4 and 8 allow repeated inputs at 0, 17, 34 and 51 respectively. Mask 7 excludes only 51. Columns after the mask give occurrences, distinct strings, internal occurrences, internal distinct strings and the most frequent examples.

At offset 8, 30 within-group occurrences requiring +51 agree by locus and substring across ordinary UNIT, run-completed UNIT, run-completed SIGN and the ZL check under ordinary UNIT. Five are qokeechy. I inspected the scans at f103r.14, f104v.28, f106r.5, f111r.30 and f111v.14. In each I see one group. There are 44 whole-group paths at 8, all with +51 from movement three to four. Only f103r.14 admits a path through both neighbouring groups with all three boundaries respected. None of the five entire clean fragments works at 8 even with gaps removed. [Standalone paths](seam_walk_run.txt) and [neighbour checks](seam_context_run.txt).

## Two actual spellings and one relative shift

At 52 the two within-group cases under +34 are both qekaiin, on f50v.5 and f83r.4. I checked the scans. On f83r the second glyph in this group looks open. Compare the closed o of qokaiin on the preceding line. I kept both readings. At f50v.5 the three-group window already fails with free copies, even after substituting qokaiin. On f83r.4 the entire line works.

Use the [absolute input](FIXED.md), ordinary UNIT, no empty steps, arbitrary starting state per line and no reset at gaps. Require complete emissions at group boundaries in what follows. Under this model qekaiin has 47 standalone routes. Every one has exactly one +17 repeat. In 46 routes the second and third input letters match. In one route the first two match. This depends on the cut. Run-completed SIGN has no complete route through qekaiin.

Here is the shortest route in coordinates with ring 3 at zero. Start with outer pointer 52. Put ring 4 at 25 for qekaiin or at 8 for qokaiin. Use ring 4 throughout.

| Spoke | Outer index | Outer output | Inner index | Inner output | Combined |
|---:|---:|---|---|---|---|
| 36 | 52 | q | 11 or 28 | e or o | qe or qo |
| 53 | 33 | empty | 17 | k | k |
| 60 | 23 | empty | 7 | aiin | aiin |

The first step erases the difference in ring 4. Both routes end at (0,60,44) in ring order 3, 4, 1. The input is (2,2,9) modulo 17, or (0,0,7) relative to its first letter.

**This appealing local explanation fails a test on the two neighbouring lines.** Insist on these exact relative settings for qokaiin on f83r.3 and qekaiin on f83r.4. Taking the first input of each target as 4, the daiin earlier on each line has six possible input strings on line 3 and thirteen on line 4. Their intersection is empty. This holds even before demanding consistency of chey, qotal or chedy. Allow other routes for qokaiin and 55 of 78 locally extendible routes with the same relative pattern give some overlap. [Direct enumeration](seam_daiin_run.txt) and [simultaneous tests](seam_pair_run.txt).

## Five lines with a common assignment

First keep both occurrences of chedy on f83r.4 identical on input. Set their first input to zero, fixing the otherwise arbitrary rotation. For qekaiin, these are the only surviving strings.

| Input | Equality pattern | Compatible chedy strings |
|---|---|---:|
| 4, 4, 11 | AAB | 15 |
| 0, 11, 11, 1 | ABBC | 7 |

The result survives removing the internal boundaries between qokedy and shedy inclusive. [All offsets](seam_crib_run.txt) show whether the joined line works, how many relative target shapes work with no chedy constraint, and the number of joint assignments. The second field is true when the intervening groups retain all boundaries.

Take the complete clean rows 1, 2, 3, 4 and 6 near the start of f83r. Row 5 is present in the project transcription. It fails the literal test described below. This is a selected passage. Require each repeated spelling to have the very same input everywhere. Different spellings may share an input. Every line may begin with a new orientation. Both qekaiin patterns survive [before joining spellings](seam_link_run.txt). Requiring qokaiin to have the same input as qekaiin leaves [only AAB](seam_tie_run.txt).

[seam_link.py](seam_link.py) stores a word path by its initial and final relative pointer states, input shape, first input and net shift of ring 3. A 17-bit mask carries its possible orientations. Forward and backward passes trim incompatible paths, intersecting possible input strings at every repeated group. Branch on a shared input if more than one remains. The search stops at a first consistent assignment. [seam_replay.py](seam_replay.py) then reconstructs actual positions modulo 68 and replays all three pointers using the drawn lookup tables.

The [complete witness](seam_replay_run.txt) gives the input in the second column, then spoke/ring/output for every movement. On lines 4 and 6 the six movements are 55/4, 4/4, 11/4, 51/3, 1/4, 31/4. The starting pointers are (19,44,3) and (15,18,2). These differ in more than one pointer. On line 3 the first three spokes for qokaiin are 21, 38 and 45. The two daiin groups use 42 and 41 on both lines, with the inner rings exchanged.

### Why line 5 fails and what repairs it

The project reading of f83r.5 includes chem where ZL records alternatives. The mechanical failure occurs earlier. The model cannot emit even the substrings ck and kh in checkhy, allowing arbitrary initial states and partial movements at both ends. Joining all gaps does not restore the line.

As a separate test, freeze the inputs already assigned to shedy and qoteedy on the other lines. Keep their placements in line 5. Treat the benched gallows ckh as a mark recording **one actual move whose outer and inner outputs are both empty**. The five-line assignment now extends to line 5. In checkhy the reconstruction reads che at spoke 35 on ring 3, makes an empty move at 7 on ring 4, then reads y at 37 on ring 4. Before the empty move the outer pointer is 19 and ring 4 is at 37. The two empty lookups use indices 56 and 38.

The three controls also work. They omit ckh, replace it with k, or replace it with ch. For each control only groups identical in the original transcription carry the fixed inputs. The altered group itself is free. This example does not identify a special function for the bench. [Line 5 replay and alternatives](seam_bench_run.txt).

## Controls and the attempted reading

Keep line 4, the site that motivated the search, exactly intact. Within each other line keep chedy and qokaiin fixed in place and shuffle the remaining groups. Fit the shared inputs anew. The requirement concerns equality of inputs, without requiring the same six physical choices observed in the example. The [first pass](seam_shuffle_run.txt) found 19 successes, 19 failures and one case hitting the search limit. In shuffle 23 the only two qotal groups are adjacent. Combining their arcs with equal inputs before searching gives [one further success](seam_adjacent_run.txt). This leaves 20 successes in 39 controls.

For a separate check, treat the two adjacent groups as complete Latin words. In the project's 25 folded Latin sources, 164 AAB tokens precede another token among 646,163 nonempty words. The 15 possible chedy strings reduce to four equality patterns for the pair. They allow 23 observed pairs counting repetitions. The specific witness requires AAB followed by CDE, with five different letters. It matches three occurrences. None of those partial alphabets can assign dictionary words to all seven repeated input strings in the witness simultaneously. Removing the observed-pair requirement makes a dictionary fit possible. Neither of the two previously fitted offset-52 alphabets yields an observed pair for any of the 15 choices after rotation. [Latin check](seam_latin_run.txt). These constraints concern one selected witness and vocabulary. The Latin reference set does not exhaust possible phrases.

## Reproduction

Run from data using the [existing Python path](README.md#reproduction). D points to this directory. W is a writable scratch directory.

~~~sh
g++ -std=c++17 -Wall -Wextra -O3 "$D/seam.cpp" -o "$W/seam_dp"
python3 "$D/seam_cases.py"
python3 "$D/seam_check.py" "$W"
python3 "$D/seam_data.py" "$W" 8 15 32 52
python3 "$D/seam_report.py" "$W"
for job in walk context crib link tie replay pair daiin latin bench
do
    python3 "$D/seam_$job.py"
done
python3 "$D/seam_shuffle.py"
python3 "$D/seam_shuffle.py" 23 24 adjacent
python3 "$D/test_seam.py"
~~~

The shuffle program also accepts a half-open range of trial numbers for shorter runs. Trial 0 is the manuscript. The Latin check and the independent absolute replay test read the saved witness. The two comparison alphabets are the free-52 row of [the earlier search](fixed_report_run.txt).
