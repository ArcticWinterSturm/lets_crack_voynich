# Exploratory joint check after choosing y and o

The strict page-by-base cross leaves only 66 ZL observations. A weaker
but still useful control can keep both sets of margins without fixing
every intersection. Use all marked non-paragraph starts with a third
word, separately for ZL and IT. Treat y versus all other signs as binary.
Prohibit changes to the count of y on any page or in any combination
of hand, language and written base. Also try adding the ending of word
two to the latter combination. This conditions on two additive effects
on the log odds, allowing no unrestricted page-by-base interactions.

Each occurrence joins a page vertex to a base vertex. Direct y from page
to base and other signs the other way. Follow random outgoing edges from
a uniform vertex until stopping at a sink or revisiting a vertex. Reverse
the cycle on the first revisit. Parallel edges are distinct occurrences.
The reverse move follows the same prefix and the reversed cycle. Every
vertex has the same outdegree and the product of path probabilities is
unchanged. This gives a symmetric transition on assignments with fixed
margins. No dependency on an outcome is allowed in choosing a move.

Take 1,000 steps to a common ancestor, then draw 1,999 independent
1,000-step descendants. Under a uniform conditional null, reversibility
makes the observed assignment and the descendants exchangeable given
the ancestor. Count ties against the observation. The reference mean
is local to the ancestor. Poor movement costs power. Audit transition
symmetry by exact path enumeration on a small multigraph and verify
margins on every draw. Count overlaps with o as before. No inference
of replication, as this uses selected signs in the same manuscript.
