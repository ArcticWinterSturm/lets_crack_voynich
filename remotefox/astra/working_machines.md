# Working machines

These are ciphers you can run in both directions. Each entry shows how
to use the machine and where its output disagrees with the manuscript.

## 1. Turn both discs, return one

**Why this version falls short.** It recovered all 1,200 test letters,
but it could write only **one of 8,095** tested pairs of adjacent
manuscript words, `ol ot` on f69r.1. Even ignoring the space and
allowing any number of turns gave just 22 matches. Copying two whole
inscriptions per letter leaves very few ways to spell the observed text.

### Write the first letter

Imagine a regular copy of the [wheel on f57v](../remotefox_f57v_cipher_machine.md)
with 68 evenly spaced positions. The outer disc carries ring 1. The
inner disc carries rings 2, 3 and 4. For this demonstration, write
`abcdefghilmnorstu` four times around ring 2, once in each quarter.

![Start at outer 1 and inner 32. Turn both to inner 9 for i. Outer 46 gives karody and inner 9 gives shes. Return the inner disc to 32 and leave the outer disc at 46.](../../images/stroje/astra_two_discs.svg)

For each letter, try its four copies in quarter order. Use the first
where the pointer touches a whole alphabetic inscription on each disc.
Copy ring 1, then ring 4 if available, otherwise ring 3. Put a space
after each stroke. You can stay still if the chosen copy is already
under the pointer.

The outer disc remembers the previous turn. In the first six letters
of the Latin test, `incifi`, the three occurrences of `i` produce
`karodyshes`, `dshes` and `ytyaros`.

### Why I added two arrows

Start the outer disc at 2 instead. Both `g` and `h` would produce
`karodyaiin`. To distinguish them, I marked inner position 8 with an
arrow to the previous spoke and position 10 with an arrow to the next.
At either mark, if the same outer inscription continues on the indicated
spoke, read ring 3. Now `g` gives `karodyaiin` and `h` gives `karodyshes`.

The arrows, moving discs and Latin key are my additions. With these
rules, each of the 50 readable outer positions gives 17 distinct
outputs. To decode, start at the same marks, find the one letter
that gives the recorded output, and repeat its turn before reading
the next group. This recovers the 17-letter version of the input.
The original spelling and word breaks were lost when preparing it.

[Try the encoder and decoder](../../data/results/2026-12-16_return/README.md)
or [follow the 1,200 strokes](../../data/results/2026-12-16_return/arrows_trace.tsv).

## 2. Choose which disc comes back

**Why this version also falls short.** From the original starting
marks it behaves exactly like machine 1. Even the best of 751 other
starts tested allows only 76 of the 8,095 manuscript pairs.

Keep the same alphabet, inscriptions and arrows. Now check where the
discs would end up after returning the inner disc. Skip copies that
lead to [one of the forbidden settings](../../data/results/2026-12-17_copy_rule/README.md).
If all four fail, try again with the outer disc returning. If two
letters would look alike, give one a different copy as described in
the rule. These restrictions are additions to the model.

![Five steps from inner 6 and outer 31. The outer disc returns on g and f. Both positions repeat after s.](../../images/stroje/astra_return_loop.svg)

1. Set the inner disc to 6 and the outer disc to 31.
2. Choose `g`. Turn both to inner 41, write `sheras`, then bring
   the outer disc back to 31. The inner disc stays at 41.
3. Write `l`, then `f`. The second outer return puts the inner
   disc back at 6 while the outer disc stays at 68.
4. Write `m` and `s`. Both discs are back at the start. Repeating
   `glfms` now repeats the entire loop.

The loop is a chosen example. In the 1,200-letter Latin test the outer
disc returned at most four times. [Try the encoder and decoder](../../data/results/2026-12-17_copy_rule/compact.py).
