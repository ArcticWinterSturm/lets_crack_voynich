# I548 · Is the margin a pointer reading before the line?

This is a necessary-condition test. It is not a cipher proposal. It asks
whether any fixed steps attached to visible units, words and lines can
connect successive observed positions. No plaintext, key or word generator
is fitted. The simultaneous test on three pages uses the I547 observations
and earlier column studies. Page layouts, sign classes, alternative readings
and the 19 + 7 + 12 gaps were inspected before this specification. No
coefficient, rank, residual or fit has been computed.

## Constraints

Use RemoteFox via box.sources, with its normal fallback to ZL. On ring 2
read the 17 positions in order starting at o = 0. Keep only ordinary
single signs whose occurrences on all four copies give one position
(f and p both 8). Do not assign new values to special codes or q.
Use the margin as the position before writing the corresponding line.
For two successive usable anchors in one paragraph count every line
from the first inclusive to the second exclusive. Include intervening
unmarked lines. Never bridge paragraphs. On f49v and f76r pair each L
locus with the immediately following P locus. On f66r require agreement
between the paper row and the nearest scan line, with exactly one sign
nearest to the line. Exclude line 5 (I290, f66r.54) and do not bridge it.

Two fixed families. In each, a unit can move the pointer any number of
places from 0 to 16. Add a free step for each word and each line, including
the option zero. The same coefficients serve all three pages. One column
per unit of the project's first canonical reading in CANON. In EVA split
the written string into ch, sh, ckh, cth, cph and cfh as individual units
and all other letters one by one. In either family allow each type of
benched gallows an independent step. Steps add modulo 17, so a change
of origin cancels and reversal negates all steps without changing fit.

Main input takes first readings. Also remove every gap containing a word
with multiple written variants, an unknown sign or flagged uncertainty,
without bridging removed gaps. This gives a common subsystem required by
every choice among those written variants. Do not select a tokenisation,
split or subset by its score. Report all four matrices.

## Test and tolerance

Solve A x = b modulo 17 with b the successive differences. Record rank,
number of independent checks and one explicit cancelling combination of
equations for each inconsistent system. Measure the minimum number of
exceptional events up to three. An event frees one gap entirely (an
unmodelled movement or a text error), or changes one marginal reading
by an arbitrary residue, affecting both adjacent differences if present.
All coefficients can be refitted. An event count above three is a lower
bound. A witness for a finite nonzero count is one possible correction
in the arithmetic, never a proposed emendation. Check with known synthetic
step vectors and zero, one and two disturbances. A planted count is an
upper bound on the minimum, since another solution may exist.

For context, 199 random permutations of retained anchor values within
each connected run on the same page, with the same two counts matrices
and fixed gaps. Seed 54801 for the full input, 54802 for the reduced one.
Report proportions at least as close, ties included, plus one. No selection
or positive inference from this descriptive reference. A solution means
only compatibility. A contradiction excludes a universal error-free
additive pointer in that family on those assignments. At least one failure
in the reduced system excludes repair by choosing explicit variants alone.
If no checks remain say so. If the bound stops at three do not tune
the rule, anchors or radius. Any extra observations are post hoc.
