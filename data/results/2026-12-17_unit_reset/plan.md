# A shared turn that writes one unit, with a forced reset at q

The I562 opening test admits too many cuts to identify the start.
Try a different full machine. Fix one actual unit under an indicator
per letter. Keep I555 shared motion with the I558 VM2 tables. For
each state and input letter, select one of its four copies and write
a single unit directly under the reached spoke on ring 1, 3 or 4.
Allow other rings to be empty. Use wheel unit spelling, including
aiin as a single unit. Exclude v and numbered marks. The same choice
must apply whenever that state and input recur. Require 17 distinct
outputs in every retained state and no blocked continuations.
No prefixes, omitted o, shortened i, bench decorations or plaintext
copies inside this test. A known segmentation into units is supplied.
The output may determine its own next state only through the input
and the selected copy. Do not silently give it an extra memory.

## Feasibility independent of plaintext

Use all 68 outer starts and test both known homes 19 and 32. The
availability graph depends only on the relative state, so a common
alphabet matched at all 68 states works at any home. Enumerate all
17-element subsets of the unit inventory. Record the count and union
of full-match states per alphabet and the greatest closed subset at
19 and 32. Compare a variable alphabet with any available 17 outputs.
Inspect whether q is possible for all states, both with and without
the restriction to a single common alphabet. Use an independent
matching implementation and construct and replay a complete machine
where possible. If multiple common alphabets are feasible, illustrate
one containing q with the greatest coverage of clean ZL units and
alphabetical tie breaking. Compare the 17 most frequent available
units without the feasibility condition. Describe parsing limitations.

## The q invariant

Prior q_anchor_sieve placed q on qokar. On the I555 unit grid, q is
directly under the pointer only on outer 53. If it is emitted the
outer state becomes 53, irrespective of how it got there. Hence the
same run immediately after q must stand for the same sequence of
input letters throughout one fixed key. Differing runs of the same
length require different input sequences. Neither the alphabet order
nor a plaintext distribution is needed to derive this. The prediction
may fail if the operator reads another part of the item, has more
state, uses varying keys or can write q some other way.

Take ZL clean paragraph runs across reliable spaces, breaking at line
ends, gaps of uncertain status and uncertain words. Exclude f57v and
f66r. Use UNIT within each original word. Report alphabet coverage
and interruptions first. For the repetition diagnostic alone grant
the entire observed unit inventory, including exceptional units, as
potential outputs of an unknown one-unit writer. Keep the same
fixed reset and deterministic inverse. Compare the most frequent
post-q continuation at depths 1 through 12 to *the most frequent
substring anywhere* at each depth in the 25 Latin and 18 Italian
texts folded into the demonstration 17 letters with the toolkit.
Also compare cumulative counts of the ten most frequent distinct
types and the sum of positive sorted-count deficits. Use all letters
of a book, including joins across its spaces and lines. For a full
length comparison require at least as many input letters as observed
units and provide the entire book as a generous pool even if longer.
Also show the first equal-length excerpt per long enough source.
Shorter books are diagnostic only. This can rule out a specific
source string, not an entire language. No independence or p-value
claim for nested continuations. Test the invariant on a known plant.
Report actual support and the effect of agreement with IT, keeping
the ZL length as a conservative allowance for that comparison.
