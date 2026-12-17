# A fixed inner letter and one outer override

I566 found that even displacements leave odd outer positions closed,
with 17 distinct choices on each row. Can those rows share a single
inner key with just one exception? Use homes 19 and 32. For each
of 17 letters pick a permanent spoke p of the same parity as home
from its four copies. Select a permanent mark directly under p on
ring 3 or 4. Begin on odd outer 53. Turn both discs to p. If outer
53 is under the pointer write qo from ring 1. If the opposite point
19 is under it, turn both a half turn further and write qo from 53.
Otherwise write the permanent inner unit. Return the inner to home.

Require 17 different ordinary units. Enumerate all assignments, first
with I563 single-unit cuts only, then with ke and te allowed on the
inside as in I564. Collapse choices that differ only by a physical
copy but have the same unit per letter, retaining a witness and
physical multiplicity. For joined reading require a uniquely
decodable code of 17 ordinary units plus qo using the exhaustive
suffix test in I563. This sufficient condition may miss keys relying
on state to resolve collisions. Check the surviving assignments with
direct VM2 tables, replay and known inputs. If no such assignment
exists, report segmented results separately.

The q test is independent of the Latin names of the letters. After
qo, decode each ordinary unit to its step modulo 17. A visible
ordinary run is possible precisely until its running sum returns to
zero. Then qo would have been mandatory. A final qo is always possible
and its input is prescribed by the preceding sum. Test every adjacent
qo interval of I565, splitting raw EVA by the code. Require equality
between this arithmetic test and replay. Record the inventory ceiling.

Controls if joined keys exist. Use the same keys but permute all
17 input residues together, preserving their ordinary alphabets,
one common permutation per draw. Use 999 draws at seed 567.
For each draw reselect the best key on ZL sites outside folios
numbered 0 modulo 5 and test on the remaining folios. Break ties
by alphabetical output sequence, then home. Include a diagnostic
allowing reselection on all ZL. Report IT agreement, unique types,
the six I564 design strings separately and the unaltered single-cut
subset. The wheel and test were developed after seeing these data.
A gain over random residues would require confirmation elsewhere.
