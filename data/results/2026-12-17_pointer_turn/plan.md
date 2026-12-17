# Turn to the next input letter before reading the next pink arm

Unlike I581 each extracted piece has its own new input and angle.
Unlike I322 this uses one moving ring, advancing the active arm at
every input, without a bench flag. Use ring 2 as four copies of
17 input places. Turn the selected letter to a fixed outer mark h.
Read on ring 1 at the current pink pointer and advance one arm.
Carry only the active arm. No additional angle memory. Keep the
observed irregular angles. Try all 3600 marks. No restriction on
letter names, frequencies or order.

For phase p and input x the read angle in tenths of a degree is
(h + pointer[p] - centre[copy,x]) mod 3600. Compare a fixed copy,
a copy advancing with the pointer at a fixed relative offset and
free choice of copies per turn. Both directions of phase advance.
Allow one to three consecutive signs starting at the nearest sign,
also free cuts including the nearest sign. Include a stationary arm
control. Test for 17 distinct choices at every phase, with and
without permitting cuts to depend on the input. Verify planted
round trips where possible. Unique codewords at one phase do not
guarantee decipherability across unknown boundaries.

Use joined ZL prose within readable lines, exclude f57v and f66r,
expand cXh as X ch, and repeat selected settings with literal text,
the reverse order ch X and IT. Require complete runs with arbitrary
initial phase. Also measure individual words with fresh starts.
Fit by the count of whole runs on odd folios, then words, then
lowest home. Report even folios separately, also for the best
single setting per family. Include e runs after k or t. Check
how often they can be supplied and whether they require a repeated
input in successful settings. Measure controls before attributing
any ability to the particular geometry.
