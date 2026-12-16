# I544 · Frozen before calibration or manuscript scoring

Exploratory construction under the owner's invitation to test command signs.
The owner proposed commands, not these tables or this motion. Prior observations
I539–543, familiar examples including I290 and the common endings informed the design.
No blind discovery claim. A timing run on random integers used no reader or manuscript scores.

One family of two programs. A stationary 17-place index copied by count,
home at ring 2 o, clockwise, one moving Latin17 alphabet, one pointer.
Set the first key mark against the pointer, go clockwise to the desired letter,
copy the band at that place and move the pointer there. No shifts between sections.
Only the alphabet order is unknown (17! possible orders, searched approximately
by the same battery solver, whose Latin output alphabet also permits variants).
The three proposed bands are fixed by hand, zero based, in this order.

    o l d r qo ch k m f p t s sh aiin y e a
    ef l ek r et ch k ep f p t s sh ech esh el er
    o al dy ar ody eody eeody am or ol aiin aiir ey eey y edy eedy

One head, zero through two middles, one tail per written group. A gallows
k t p f is written cXh exactly when crossing home (landing counts, staying
does not). RESET then returns home, CARRY stays at the copied place. No other
control, filler, optional mark or fitted setting. Start at home per G9 segment,
carry across spaces. Require exact inversion including the next state for all
17 starts and all 2–4 letter inputs in each mode. Stop on any collision.

## Calibration gate

Four pairs with seeds 54401–54404, each using 324 groups on consecutive
G9 B segment layouts from the beginning of the file, last segment clipped
and layouts disjoint. Uniform independent lengths 2–4. Consecutive folded
Bacon letters from offset 2000 times the zero-based pair number. One random
alphabet permutation per pair. Same input, layout and key for both writers.
One fit per writer × reader × pair, one section with slips between segments.
Use box.battery.decrypt.measure, words null, 3 draws, 3 restarts, 12 kicks,
no shifts, pair seed. Rank by C_latin (higher log likelihood per letter wins).
Read the observed marks even in the wrong mode to give both fits the same
letters, separately count mandatory mark errors. This projection is not legal
decoding. A pair member passes if the right reader has zero errors, the wrong
reader makes at least one mark error, the right fit recovers at least 90% of
folded letters with unknown key and beats the other fit AND all six shuffled
fits strictly. Require at least 3 of 4 for EACH writer. Otherwise stop inference
about mode and language, still report compatibility. No retry or tuning.

## Compatibility

Use real rows of I529 G9 eva.tsv, even pages then odd as a separate check,
split after the indicated zero-based breaks. Exclude f57v, f66r and any row
containing the I290 four-word sequence. No fit on either split. Show I290
separately. Score exact uninterrupted segments. Also use a generous local
test. If a word has no band split it fails. Otherwise check the marks from
the known previous tail, or from any start if that tail was unreadable.
Use home at a segment start. An illegal mark cannot erase a legible tail.
Tally the two failure types separately and give an upper bound ignoring marks.
Any failure defeats exact coverage. As a tolerance screen require at least
90% local acceptance on each split. If calibration passes and both survive,
require at least a 1 percentage point local advantage in the same direction
on both splits to prefer a mode. One survivor favours that mode only on
compatibility. Neither surviving rejects this family as a general reader.
All other outcomes are undecided. No Latin claim from coverage. No fitting
to the manuscript if the screen fails. Any extra observations are post hoc.
