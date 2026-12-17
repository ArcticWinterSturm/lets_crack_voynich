# How many starts after qo does a count mark need?

The two motivating lines were already inspected. ZL gives
qokeedy qokeedy qokedy qokedy qokeedy on f75r.38 and a triple
qokeedy on f108v.40. Confirm exact slots before using them.

Hypothesis: after qo, the machine has a hidden state. Given the
same state and the same sequence of basic contacts it writes the
same count on each marked contact and advances to the same state.
The mark can affect the next move. There is no independent plaintext
choice *within* a contact once its basic identity and the state are
known. The same holds for closing qo. This includes a count read
off a disc or copy. It excludes a second independent input e,
lookahead, fresh operator choices and ambiguous basic cuts.
It does not assume Latin frequencies, spaces as input or a key.

Count necessary states in two ways. First, after each qo collect
equal basic prefixes and count distinct marked readings. One per
start is possible. Only compare counts before any difference in
basic contacts. Do this for e runs, positive i counts in a…n,
and bench versus bare k/t/p/f. Combine masks as a separate test.
Use the I563 clean runs without crossing a line and the IT agreement
subset. Use whole corpus, folio side, and line as key domains.
Report a concrete witness at each maximum and minimum number of
exceptions on any one prefix at limits 1, 2 and 4.

Second, find consecutive repetitions from one qo to the next,
with the final copy allowed to lack its closing qo. Given a stream
of the same basic contacts, find the smallest autonomous state
machine consistent with its mark sequence. Compare a cyclic advance,
an arbitrary function on up to four states, and a permutation.
Allow a different initial state in every observed run. In particular
test the k-e-d-y example on real lines, including a common machine
across the two motivating lines, then on individual sides. Check
the effect of allowing a misread count. Do not equate state count
with evidence of a particular mechanical implementation.
