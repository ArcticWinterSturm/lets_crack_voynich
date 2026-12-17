# Does an input double choose the spelling?

In the first example at home 19 the path cho k ch reads f twice
at the end. This follow-up was chosen after seeing traces.tsv.
The input labels can be permuted. Only equality should matter.
Test the two fixed target sets and both homes. Enumerate completions
for o and e together at state 39. Score a double at X followed
by ch, for the three observed endings ch, cho and che. Check both
rules, merged on double and separate on double. Give each occurrence
one vote and compare to always choosing the common form, and to an
unrestricted rule by ending and X. Keep bounds separate for k,t,p,f.
Check the formula against the actual transition and report the size
of the search. Do not select or refit a plaintext alphabet.
