# Does an arbitrary choice of destination remove the q bottleneck?

On the I555 cuts, the only nonempty outer pieces beginning q
come from 53, 54, 55. At a fixed outer start s and inner home h
a landing j requires p = j + h - s modulo 68. Thus a deterministic
one-letter writer can offer at most three q words from that start.
Check this on all positions.

Now allow all 68 starts freely before every word. For fixed h, a
physical pair (j,p) already determines the prior state and the
input residue. Two different q spellings cannot use that same pair
under a deterministic key with only the outer position retained.
Optimize a weighted matching to these pairs. This also enforces
the one-output constraint since distinct q landings give different
residues at each start. The choice of h only renames starts.

Use every clean q-initial word, no need for a writable neighbour.
Check agreeing slots, individual sides, one- and two-start optima
and an all-start maximum. Save every eligible contact and identify
the largest obstruction by total sites among single identical
contact sets. Test whether dropping the restriction of one optional
omitted o changes the obstruction by separately requiring exact
piece concatenation. Counts are generous ceilings for a conditional
model, not plaintext frequencies. The earlier exploration has
already shown 2601 of 5265 clean ZL occurrences individually possible.
