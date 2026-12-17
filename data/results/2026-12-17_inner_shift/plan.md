# Is the printed alignment needed for the simple inner key?

I325 and I326 considered different two-disc procedures and fixed
outputs. I567 used actual grid contacts with permuted residue
controls. Here leave the I567 **single-unit** rule fixed. Move
only the contact list on ring 4 relative to ring 3. This changes
which ordinary marks a letter can access while keeping the cyclic
order, repetitions and holes on each ring. Do not shift the outer
qo contact. No extra cuts or optional overrides.

Use zero-based indices for the transformation only. At spoke p,
look up ring 4 at p + d modulo 68. Separately test reflection
d minus p. Shifts d and d+34 give the same possible assignments,
because the same letter may use either end of the diameter. Check
that invariance explicitly. Report all 34 distinct shift parameters
in each direction. The real grid is forward 0. Keep odd and even
spokes separate, then maximize over the two parities. Each parity
has 17 possible homes. Use 19 and 32 as the original fixed-home
tests. Treat the all-home comparison as primary.

Enumerate every assignment of 17 different ordinary units. Count
distinct keys, raw uniquely decodable codes with qo and the number
of ordinary unit sets. Use a second maximum matching check. Repeat
I567 selection of a joined key and home on 1767 training sites
then test on 448 other sites. Compare the number of unaltered and
shifted settings with a usable key. Among settings with a key,
report how many score at least as well on held sites. Also give
the rank if unavailable settings receive zero. Distinguish the
number of available keys from their performance. Inspect both
one-step neighbours. Count how often the best shift actually reads
qokeedy. Do not claim a unique alignment or a probability of an
intentional design from these related controls. The grid is an
interpretation of an image and the zero shift is not evidence
that the parts were meant to be operated in this alignment.
