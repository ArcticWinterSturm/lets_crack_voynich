# A tolerance bound without overlapping counts

After seeing the witnesses, ask how many distinct starts would have
to be set aside to reduce the required number of states. At first
keep every start and check that a second algorithm gives the same
no-error threshold as the pairwise witnesses. Then stop before the
next qo. This leaves disjoint count observations and tests a weaker
condition, allowing a new arbitrary start at each qo. Also report
all tails from the first qo per run. Do not equate errors on the
full overlapping set with independent misreadings.

Let each possible state choose an arbitrary response tree, with no
memory limit after the start. Give each basic next input all the
available trees. For that input partition them between visible
outputs to maximize the number of fitting tails. Empty tails are
free if a tree remains. Compare against exhaustive deletion in
small cases. Report the optimum number of excluded starts for
1, 2, 4, 8 and 17 trees. Check the effect of excluding all triple
and longer e and i counts from the whole relevant tail, and bench
occurrences when testing count lengths alone. Use the same domains
and mark conventions as before.
