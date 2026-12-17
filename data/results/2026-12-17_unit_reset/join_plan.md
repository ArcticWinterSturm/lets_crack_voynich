# Which common alphabets allow raw EVA concatenation?

The most frequent universal 17 include a, l and al. Since the output
alphabet is available at every state, every possible sequence over it
is writable, so the state cannot cure a spelling ambiguity of the code.
Test all 322 universal alphabets for unique decodability of unspaced
EVA using exhaustive suffix comparison. Report both the most frequent
covering alphabet from the plan and the highest-coverage unambiguous
one containing q (break ties alphabetically). Compare the latter's
loss in unit coverage with its gain in boundary-free decoding. Test
the reset by comparing outputs decoded from every possible start,
including after a mistaken start. Check whether any other unit shares
the guaranteed reset property directly through unique outer placement.
