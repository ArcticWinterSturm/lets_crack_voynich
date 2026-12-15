# I525. Following the letters around four quadrants

Absolute pointing after I524. The operator points at the desired letter in the next quadrant. The displacement is recorded by the analyst. This test assumes no preferred key, input language, frequency model or random choice among compatible moves.

Use all seven-character windows starting at q in the I520 joined P stretches. Count sites, types and sites within one transcribed group. The first move starts at q (verify), and the last output can be truncated. Use the I504 reader at (15,52), then the other five I504 tied pairs as sensitivity checks. Score only the sites that the corresponding unrestricted reader can already write. Report the original denominator and the excluded sites separately.

The previous input position and machine state are free at each window. Positions 0 through 67 form four consecutive quadrants of 17. An edge with displacement d takes position x to (x+d) modulo 68. All starting positions, both ring choices and every input are allowed. A shared shift of the quadrant boundary is immaterial with these free starts. Test the internal quadrant transitions from the first observed destination onward. The move to that first destination is unrestricted to allow a fresh start.

Check the clockwise and reverse cycles and all six orders visiting each quadrant once, all 256 maps with one successor per quadrant (including repeats), and all graphs allowing at most two successors per quadrant. Then find the smallest total number of arrows, with at least one outgoing arrow per quadrant, sufficient to retain all readable types. Count alternatives, report losses, leading rejected examples and the best coverage by graph size. Compare to a direct physical pointer simulation on the common types and verify that paths planted under a known schedule survive. A graph may allow more than one choice, so fitting everything does not give a procedure for deciding what to do. Passing individual windows does not imply connected reading or successful decipherment.

This is an exploratory test on previously seen data. Stop after these scans. No substitution of another window length or offset to improve coverage.
