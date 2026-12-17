# Can the next y replace a table of copy choices?

Follow-up to I555 and I556. This is a feasibility study on the same
geometry, with no manuscript fit. Every direct hole in I556 involves
input place 15. Try to preserve a readable y before committing a turn.
Use the same 800 nonzero post-switch starts and two-arrow output. Each
next state must accept every continuation and decode one letter per
delimited output, without any extra return flag.

For each letter try its readable copies in 1234 order. The primary
rule skips a copy if an ordinary return leaves no readable y. Compare
with no guard, and with trying the exceptional return if the ordinary
one would fail. Compare normal-first across all copies vs trying both
returns for each copy. Secondary priorities are clockwise from the
inner home and nearest in either direction with clockwise ties. Include
zero movement first in both. Positions increase clockwise on the dial,
so rotating it clockwise brings lower indices to the top.

For each rule count the greatest closed sets for arbitrary writing and
immediate inverse. If two letters emit the same string, test separately
a local tie-break giving the letter with fewer distinct available strings
first choice (ties by input position), then taking the first unused
spelling. This requires inspecting other letters but no stored state
table. Compare with I556 bounds. Test the primary rules first. Select
a demonstration by most immediately decodable starts, breaking ties
by no collision handling, then 1234, clockwise, nearest, then ordinary,
normal-first, copy-first. Verify all cells, round-trip folded Latin if
possible, and expose any short counterexample. Include an independent
check that y readability covers all 17 direct inputs. Report controls
on the same state set before interpreting positive results.
