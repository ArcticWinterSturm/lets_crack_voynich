# Repeated resets without a language key

I563 leaves a gap between equal excerpts and long books. I488 and
neighbours (outgoing, echo) previously used particular offset and
shift rules. Here the only mechanical assumptions are one input per
unit, deterministic writing and reading, one common state immediately
after every q, and one key. No assumptions about the letter producing
the first q. No restrictions on how often a given state can recur.

Take I563 clean continuous runs in ZL and separately in agreement
with IT, with and without normalized units. Take every adjacent pair
of q signs distance d from 1 to 12 with another six units after the
second q in the same run. For each d the ciphertext from just after
the first q up to six past the second is a string of d+6 units.
Compare its first six units with its last six. Their exact common
prefix length, capped at six, must be identical in the input. This
includes the inequality at first divergence. Overlap is allowed.
Count all such sites even if they overlap. Distinct strings of the
same length must use distinct input strings. Use the complete
folded Latin and Italian sources from I563 of sufficient length,
and their equal first excerpts. Include available input positions
anywhere without space, word, line or q restrictions.

For each distance sort the demand counts and supply counts, then
sum positive deficits. Repeat within common-prefix classes. Use
the same instances in both tests. Report the sums across distances
because every site belongs to one distance, although the same
source position may be offered at many distances. Relax again to
m = 2 or 3 possible reset states. Ignore prefix classes entirely
there, as two q signs may disagree in state. Each ciphertext type
now has at most m source strings. For any k top types they must
fit in the top m*k distinct source strings, counting each source
position once. Report a necessary bound, not an assignment.

Check the logic on the I563 artificial trace, direct small counts
including overlap, a pair with a different first unit and a pair
with six equal units. Compare to actual long-book counts. Locate
witnesses by line and token without assuming word boundaries.
Differences from the references do not exclude an unknown source
or other keys. No hypothesis about the reference texts being the
actual message and no probability claims.
