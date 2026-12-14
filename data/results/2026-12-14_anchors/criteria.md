# Conditions for the anchor and candidate screens

Recorded before measuring the screens. Both are exploratory. Earlier work selected the mask, offsets and alphabet.

## I497

Primary reader I489 mask 2 at offsets (13,32). No special action on doubled letters. Unknown plaintext, both rings and all advances. Scan ZL3b-n outside f57v. Join maximal runs of clean groups matching [a-z]+ across dots and commas only. A marked group or a new locus breaks a run. Keep every nonempty run in the coverage denominator. No correction of i, e or other signs. An admissible run is a substring of the output of one connected walk. The first and last moves can extend outside the run, including a run lying inside a single move.

Primary context is the entire run. Score all internal raw character boundaries on admissible runs. A boundary is mandatory if no valid path can cross it inside a move. A forced state requires a mandatory cut and exactly one relative state there. A forced input difference requires a mandatory cut and one residue modulo 17 among the next moves. This is a property of the specified reader. Compare with up to six characters each side of the same boundary, clipping at run ends. Check both forced and ambiguous results against a separate solver on up to 100 admissible and 100 inadmissible runs, selected by SHA-256 of their identifiers in each class. Plant 100 walks of 32 moves using actual consecutive input from the first project Latin book with a seeded choice of available moves. Verify the true path survives and report pruning on those plants.

## I498

Use the same fixed reader and primary runs. Before looking at any Latin matches, select up to four admissible runs per raw length band 10–14, 15–19, 20–24, 25–29 in SHA-256 order of the identifier. No ranking by candidate success. For each, consider every starting input index of each of the 25 project Latin books separately. A candidate has to write the entire observed run contiguously, under the same clipped-end convention and arbitrary initial wheel state. Keep the actual incoming Latin difference except at book start. Count each start at most once regardless of path multiplicity. Compare partial and complete constraints. Use the same search on within-book letter shuffles and the alternate alphabet from I495. Plant positive matches to check that pruning preserves actual starts. These data describe selectivity and cannot by themselves identify a plaintext or language.

## I499

Selected after I497. Compare the longest chain on f70v1.12 with the IT2a/RF1b change from otchykey to oteeykey on the same stretch. Treat it as sensitive if the nine moves are no longer forced. Use f111r.17, the next longest chain on a distinct run, as an exploratory test of unknown alphabet order. Check that the entire observed run requires exactly two ten-move paths from cut 33 to cut 49. Count eleven-letter windows in all 25 books and the I495 shuffles that meet the equality constraints under any bijection of 17 letters to residues. Also compare the project and alternate fixed orders. For the arbitrary-order candidates, extend while retaining a single bijection, counting a candidate at most once per start, in the same book, up to both ends of the run. Use a deliberately planted input to check recovery. No claims about ruling out Latin outside these specific books.
