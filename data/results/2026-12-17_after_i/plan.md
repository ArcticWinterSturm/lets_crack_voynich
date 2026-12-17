# Does an i stroke direct the next movement?

Motivation. I558 could only write ain through partial literal copies.
I240 studied the next ring and displacement under a different anchor.
I508 estimated the hidden movement that emits an i group. This test
instead lets its written length change the retained position *after*
an otherwise identical read. It is an exploratory diagnostic of a
complete reader, with no free-letter language model or decryption claim.

Use the I555 permissive reader with I558 VM2 transitions and both known
homes (19, 32). Use every terminal ain or aiin on a clean paragraph word
with a clean space and clean following word on the same ZL line, excluding
f57v and f66r. Normalize all a + one or more i + n to aiin in both words
before deriving any paths. No literal-copy rescue. Keep at most one
internal o omission per stroke. Compare one stroke per word with any
positive number per word. In the latter require stroke ends at UNIT
boundaries. Each pair starts in any position. A command at the word
boundary adds one of 0, +1, -1, +17, -17, +34 to the retained outer state.
For two successive words the after-read change before the second stroke
is exactly the VM2 shift on that stroke. Allow independent commands for
short and long spellings, including identical commands. Use the same
two-word test backwards in context, inserting the command just before
the target, with the preceding word as context and normal reading order.

The primary test compares the 36 ordered command pairs with the best
single shared command. Count all pairs, including failures under every
rule. For each of four forward readers compute its best net gain in
number of accepted sites. Take the maximum across the four. Refit the
same maximum in each of 1999 permutations within page side and identical
masked target word. Reuse each permuted label vector across readers.
Check both label counts per stratum and the simple mathematical upper
bound allowing a separate command per occurrence. Diagnose the number
of movable sites with distinct outcomes within a stratum. Also show a
stricter shuffle preserving the first UNIT of the following word, plus
the backward maximum with its own standard shuffles. These are sensitivity
checks. Score forward assignments chosen on other numbered folios
(modulo 5) against a shared command also chosen there. Break ties in
favour of identical commands and then in the listed order. Report
descriptive transfer, without treating overlapping training folds as
independent.

Calibrate before interpretation. In the actual masked contexts keep
each stratum's exact number of short forms. Give the short form to sites
where a +17 shift beats 0 most strongly, using a fixed random tie break,
under home 19 and multiple strokes. Show how extreme this favourable
assignment is under the same maximum test. This bound is optimistic.
Also test a planted VM2 text with many copies of one fixed anchor and
random viable following inputs, comparing +17 for short and 0 for long.
Do not infer absence from an insensitive test. Save machine-readable
site masks for independent inspection. All these checks use ZL strings,
not visual calls about uncertain individual strokes.
