# Test a fixed phase without using future letters at each start

The 1.76 percent pooled floor on complete books is above 56/4535,
but an adversary choosing a phase for each clean run can avoid short
returns entirely. Separate one chosen phase from pooled rates.

Use all 21 texts of adequate length. Train on the first half of the
131500-letter excerpt, splitting at the nearest complete ZL block
boundary. Find the optimal zero letter and unordered opposite pairs
on the training part. Hold them fixed. Opposite pairs can be assigned
to eight residue pairs, with either sign, without changing the pooled
score. The multiplicative symmetry permits fixing one nonzero letter
to 1. Sample 2048 distinct such assignments per book, including the
canonical ordering used in qo_short.py, with a fixed seed. Try all 17
starting residues for each. Compare continuous motion through the
excerpt with a fixed common restart at each block. Exclude anchors
without two following steps inside a block in both versions.
For each book and model choose the smallest training fraction, breaking
ties by higher denominator then earlier trial and smaller phase index.
Evaluate only this choice in the other half. For continuous motion
carry the final training state across the split.

Secondary check. On all 131500 letters, choose a favorable fixed
phase after seeing the whole excerpt, using the minimizing pairs
from optima.tsv and the same 2048 trials. This is an existence
test of how far below the pooled rate one can get by selection,
not a new lower bound. Record raw counts and one witness per case.
Compare to the generous 56/4535 threshold and to the direct rate
including all I564 physical two-step spellings. Check candidate
scores independently with a sequential simulation. Do not equate
block restarts to known manuscript practice.
