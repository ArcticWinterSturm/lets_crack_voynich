# Which disc returns after a benched gallows?

Follow-up to I555 after reviewing I287 (output ring), I322 (starting
disc in an alternating writer), I509–511 (quarter commands), I518
(expansions) and I544 (crossing home). Both discs move together to a
letter here. The input alphabet stays on the inner disc. A return means
undoing the current turn on that disc only, to its pre-stroke position.
A bench on the current output changes **this** return. No new alphabet.

## Mechanical feasibility before the manuscript

Start from every one of the 850 cells of the I555 two-arrow writer.
Read normally and then exceptionally return the outer disc instead of
the inner. Freeze the resulting inner position for subsequent normal
strokes. Can the next letter be any of the 17? Can every possible
continuation be written? And read back with known output boundaries?
Use the same copy order and both arrow tests. Compute the greatest
closed set of positions by repeated removal. Also test returning both.
These are upper bounds for a single exception with an externally visible
flag, no queued future exceptions. Count zero turns separately.

## Text test

Do not force whole items. Use the generous I555 two-fragment reader,
up to one omitted internal o, freely chosen plaintext and copy. At a
single central gallows collapse cXh to X. Compare three-word windows
with ordinary or marked central gallows. Require exactly one k,t,p,f
in the central word, plain internal spaces, clean words and a possible
individual reading of each word. Exclude f57v and f66r. Primary ZL,
then IT, exact agreement by ordinal, no omission. Use only strata of
the same collapsed middle spelling and same hand with both labels.
A new starting outer position is free per triple. The inner starts at
any h, returns there after word one, and can return normally, return
the other disc instead or return both after word two.

For each triple count the homes permitting the three strokes. Primary
score = homes for outer return at the middle minus homes for normal
return. Estimate its marked minus bare difference within strata weighted
by the number of marked sites. Compare to 999 shuffles of the label
within strata preserving counts, upper tail with ties. Secondary score
for both discs returning. Report outright rescues and losses, including
the preselected I555 home 19 and constructed home 32. Report sparse
support. A home count measures compatibility, not path probability.
This tests a local change after a word, not a persistent role exchange
or a command inside a word.

Before using manuscript labels, verify home masks against direct
enumeration and test a planted one-stroke switch. Generate triples of
whole emitted strings with random available physical contacts, from a
known initial home, balanced between ordinary and changed returns.
Check the generating home is always accepted under its true rule, that
known-home coverage distinguishes the rules, and whether the unknown
home score recovers the change. Use 32 independent panels of 100 pairs
sharing the same first and middle contacts with separately generated
third strokes. Require at least 24 positive differences out of 32 for
the unknown-home statistic to support a negative interpretation. If
that fails report the manuscript comparison as descriptive only. No
interpretation as recovered plaintext or an identified machine.
