# Can occasional resets extend the f108v.40 reading?

1. Freeze the I584 six-word key at 131.4 degrees. Keep the 17
   input slots, angles and copy lengths fixed. A reset changes
   only the next active pointer. It costs one, with a free initial
   pointer. Never cut inside an output piece. Recorded word breaks
   allow a reset but do not require a piece boundary. Check the
   entire line, its neighbours, the longest unbroken spans of
   complete words and the minimum resets. Repeat with resets
   anywhere and specifically before q.
2. Keep the six-word reading, then allow other slots to change
   their length within I584's instantaneous prefix constraints.
   Also screen all I584 geometries. Require one code per slot and
   phase for a positive construction. A relaxed negative test
   allows fresh lengths at each visit. Allow arbitrary input and
   try both directions. Measure costs against the original table.
3. For any successful version give a step trace, try to describe
   when a reset is needed with a rule visible in the text, and
   report what happens off the fitted line. Use previous ZL and IT
   prose, exclude f57v and f66r. Compare alternate cuts and
   shuffled controls. A reset located after seeing the answer
   conveys information. It is not a recovered operating rule.
