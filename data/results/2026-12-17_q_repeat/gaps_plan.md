# One common reading for frequent gaps

From the ZL frequencies take the six gaps with at least 20 sites,
including the closing q but excluding the first q. These are okeedyq,
okedyq, okeeyq, oteedyq, okeyq and otedyq. Keep the same list in
agreement with IT and its disjoint subset. No normalized units occur
in these six gaps. The six units after the second q remain raw.

For each gap all instances have to use one input string. For each
candidate input string, count how many positions in the book show
each of the seven common-prefix lengths between the two starts.
Retain at most the observed count per class. Ignore the identity
of later letters. For each gap compare this best capacity with a
version that ignores these seven classes. Then optimize all six
gaps at once. The common prefix of any two gap strings must have
exactly the same length as the common prefix of their input strings.
Maximize with local injections down the prefix tree. Allow entire
paths to be dropped. Use all 21 whole books. Include the equal first
excerpts. For a direct check use tiny alphabets and exhaustive
assignments. Recover one maximizing assignment per book and replay
its capacities by searching for the literal substrings. None of
these maximizers is a proposed key. Do not combine with earlier
bounds on overlapping sites.
