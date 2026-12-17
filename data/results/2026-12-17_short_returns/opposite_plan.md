# Opposite copies preserve the sum modulo 34

The observed lower end with raw single-character fallback is above
1/34. If each input letter is always chosen from a fixed pair of
opposite copies, every step is a translation modulo 34, even if a
previous input, a figure or the current position chooses which of
the two copies to use. For uniform initial outer positions only two
of 68 starts can reach 53 at a given step. The same applies if a
schedule chooses the pair independently of the initial outer
position and of any state that depends on that position. Test the
invariant with simulated input streams and a selector aiming for
outer 53 whenever possible. A required opposite move on doubles
alone does not impose a fixed pair for other letters.

The bound is a pooled expectation. To assess its sensitivity, take
the 21 equal excerpts from I566. Start in one phase, or restart in
one common phase at the same ZL block boundaries. Use the same
two halves as in the previous fixed-start check. For a fixed letter
assignment mod 17 there are 2^17 lifts to opposite pairs mod 34.
First use the unpermuted demonstration order at home 32. Sample
2048 distinct lifts with seed 566 and the first-copy lift included.
Try all 34 phases. The favorable rule writes qo whenever eligible,
ignoring every other output requirement. Include every step here.
On the first half, choose the largest hit fraction, then smallest
trial and phase index. Evaluate the held second half. On the full
excerpt report the best selected fraction separately. Compare the
maxima with 5178/167192. Verify winners with direct simulation.
Do not turn this diagnostic into a proof about all letter orders
or even all lifts. The sampled test need not be run if an exact
reduction permits evaluating every lift at similar cost.
