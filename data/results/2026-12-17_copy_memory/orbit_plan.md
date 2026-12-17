# Follow-up on the observed triples

Both samples have all eight length-three strings on 1 and 2, the
pair 23 and a start at 3. Thus at least ten initial states are
necessary if the count at k e is determined before encountering
the next contact. The two longer rows include the run 22112.

Record maximal paths from qo k e to the next qo k e via d y only.
Do not require the last occurrence to continue as d y. Recompute
with every occurrence required to contain d y, and with triple e
treated as a break. Count errors in non-overlapping marks, not
sliding windows. Test the ten-state lower bound by a construction
and find the shortest single cycle for the observed chains.
For 1 through 4 states exhaust all emission and transition tables
on the observed counts. Include free starts per chain, plus fits
allowing different rules on each side and on each line. Separately
test the motivating pair. Under these very generous freedoms report
the minimum number of count edits. The input letters between chains
remain unconstrained.

After that, take the basic prefix test one step further. At any
fork a deterministic rule may reuse the same state on two different
basic inputs, but cannot reuse one on two outputs for the same basic
input. Recursively maximize over inputs and sum over outputs to
find the largest pairwise contradictory set of starts. Retain the
witnesses. Check agreement, side and line results. Report lower
bounds only, as this ignores consistency between visits.
