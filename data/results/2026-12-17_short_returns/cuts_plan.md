# Block sensitivity before evaluating the books

On the first 131500 letters, partition the input into successive
blocks with the ZL clean-run lengths measured in the original UNIT
convention. Retain only anchors leaving at least two further letters
in that block. Use the assignment minimizing the pooled short rate
on this excerpt. For each block, among the 17 possible initial
residues, minimize the number of short returns and break ties by
maximizing the number of eligible anchors. Then maximize eligible
anchors subject to zero short returns. Report the resulting capacity
alongside the number of eligible manuscript anchors. Do not equate
the block lengths to the original missing line layout. This is a
deliberately generous sensitivity test. It allows a fresh initial
residue at every observed interruption and knows the upcoming input.
