# Same number of steps, different place for the information

The joint deficit falls from 70 to 8 at best on 159 paired sites
when qo is one unit and e length is carried by a single unit. Shorter
gaps have more opportunities in a book. Keep the 159 sites, exact
gap lengths, distinct path counts and four-step horizon. Compare
only the geometry of the prefix tree and the continuation matches.

Move the e count to the immediately preceding unit or to the
following unit, replacing all e runs with one e. For the left tag
the entire preceding unit has to be known, including its following
e length. For the right tag use the length of the preceding e.
Use the central tag for the original labelled e unit. Compare
against a second alignment. Read yq at a gap end as one unit
instead of qo at the start. In that case the first unit after q
will be o. Keep the shared reset after q. Only treat y immediately
before q as a combined yq. The initial q may have been produced
by any route to the common state.

Use the original full clean run to provide lookahead. Check that the
four steps are unambiguous in all alignments, removing incomplete
sites from all models if necessary. Keep lookahead used for tag
placement separate from the four scored steps. For a strict disjoint
control also restrict to one witness per line, first eligible start.
Compare whole books within book and give all values. Do not treat
related books, tags or loci as independent. Multiple equally short
readings may be indistinguishable by this test. If so, report that.
