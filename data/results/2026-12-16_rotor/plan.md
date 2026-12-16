# Does a turning centre select edits inside words?

Exploratory plan before scoring. The centre, I166, I212, I532 and the
I553 repair counts and examples are known. Previous work includes
hand and gaze graphs, HMM states, dictionary keys and conditions on
transitions. The tests below concern edits. The operational choices
are Astra's, including the number of input steps per written word.
Do not use f57v or f66r as corpus evidence.

## Are the centre labels examples of transformations?

Use the four arcs and four rays from box.sources.wheel.centre(), treating
ocfhor okear as one radial caption with two possible readings as individual
examples. Also try joining those words. First see which of the I553
inventory operations can write the labels themselves. Then pair the arc
at the clockwise end of each sector with the ray inside that sector.
Turn the four rays by zero, one, two or three quarters relative to the
arcs. Each of four pairs gives two directions of change, hence eight
candidate edits. Compare all 24 permutations of rays. Check sensitivity
without the supplied aralarar reading.

For each pair keep all shortest unit edit scripts (insert, delete,
substitute, copy). Every copied unit becomes a variable matching any
one unit, shared with the output. Changed units must match literally.
Apply the entire script to a contiguous span of a new word, preserving
its outside. Require a copy within the span. Ask how many otherwise
unavailable tokens and types in the I553 ZL outside sample can be
obtained from any unedited two-piece assembly on two different rings.
Also allow a direct local exchange of the mismatched span after
trimming the longest common prefix and then suffix. No claim about
plaintext. Compare actual placements to rearrangements with exactly
the same search. Verify with a planted example.

## Does the order work even with unknown meanings?

Give eight positions eight different actions. Choose the most frequent
repairs from the I553 CANON inventory: one fragment only, both pieces on
one ring, or skip one internal o, e, k, d, t or ch. A marker must have
no ordinary two-ring assembly and exactly one repair among ALL those
checked by I553, including rarer omissions. This is conditional on the
inventory and does not establish that the writer used the operation.

Use paragraph text in ZL outside the two reserved pages. Take consecutive
markers in each line. Keep all intermediate written positions, including
words with no assignment. Each line can start in any phase. Test whether
the first marker predicts the possible actions at the next one.
Primary model: four quarters with two choices each, one step per word.
A second model: eight slots (alternate arc and ray), one step per word.
Additional checks: step only on a marker, and advance by the number of
CANON units written from the first marker through the word before the
second. Learn the entire assignment on four whole-folio folds and score
the fifth. Exhaust every order up to rotation. Reversing is included.
Average predictions over tied training optima. The main score counts
successes on pairs of DIFFERENT actions so near-duplicate words cannot
win by repeating one action. Report equal-action compatibility separately.

Refit on 499 shuffles of marker identities within page, holding their
positions and the line breaks fixed. Compare the main score with its
shuffle distribution. Treat the other clocks as exploratory. Repeat
on IT and with plain boundaries and no unknown symbols across each
interval in ZL. Check power on planted trajectories with the observed
marker positions and a free initial phase. No interpretation as a test
of all rotors, irregular motion driven by hidden plaintext, or proof
that the labels have the meanings of our eight classes.
