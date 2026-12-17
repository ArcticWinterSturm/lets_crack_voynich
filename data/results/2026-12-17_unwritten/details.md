# Decisions before manuscript scoring

Use the VM2 C transition table for all initial contacts, carried positions
and shifted contacts. Check all 55,488 entries against direct arithmetic.
The order of assignments in the pair fit is defined in plan.md, independent
of the opcode numbering of wheel_rules. A pair starts anywhere, so its
first outer position can be arbitrary for any legal first input. Do not
reset the position within a pair, triple or strip.

For the free segmentation experiment take all I555 ZL strips in corpus
order. Pair each with a character shuffle using one Random(558) across
the strips. Use all strips for unshifted flag sets and uniform actions.
For the 16 displaced flag sets and the 120 substitution keys use the same
400 strips drawn by Random(1558). Report the undisplaced settings also on
those 400. If practical, calculate the complete comparison on all strips.
Do not pick a winner on the subset and call the remainder held out.

* An input command preempts reading, even at an empty inscription.
  For an output command require both original inscriptions to be present.
  Check the whole touched items for instructions using I287, including
  v inside a longer item. If both fire, use the outer one for substitution.
  Treat 1171 as 171 prime. Show the numbered-only variant for both
  triggers. No literal v or numbered symbol can be written, even in
  the baseline. Unmarked strokes always require both pieces.
* Quarter moves only the outer disc forward by 17, even for an inner
  trigger. Also try moving each marked disc by 17 for output triggers.
  Jump goes to the first strictly following flagged row position from
  the reached outer index, keeping the input. For both moves read the
  resulting pair once and keep the resulting outer position. No cascade.
* Single-ring actions use the same index as ordinary reading. Other
  switches the chosen inner track, keeping both pieces. With an input
  trigger this only renames two free choices. Reverse swaps piece order.
* Literal emits the input letter under box.plaintext.latin17.LETTERS17.
  This demonstration key is fixed. Substitute maps v, 169v, 170, 171,
  172 in that order to o, e, y, d, a. For rotated inputs rotate this
  association with the flags. Try all permutations of these five letters
  for both unrotated five-mark triggers. The numbered-only sensitivity
  keeps the last four associations. Wildcard accepts any one observed
  character except v, varying at each occurrence. This is trivially
  permissive for input triggers because any input may be selected.
  These actions retain the ordinary outer position.
* Track every reachable state at each character boundary, with no silent
  emissions. Count only complete paths. Compare a sample with direct
  replay. Compare ordinary reading with I555. Report raw counts and
  differences with shuffled order. No significance claim for search
  maxima. These controls do not match plaintext statistics.

## Exploratory follow-up after the pair run

Home 32 led both ranks with a stable setting in the five folds. Before
scoring strips, add a transfer diagnostic at 32. For each of the 17 flag
layouts take its most frequent pair-selected assignment (first fold in
case of ties) and run it without word boundaries. Compare the no-command
baseline and report all 17, including the number of strips gained and lost
against the baseline. This reuses the same text and is exploratory.

## Exploratory check after the uniform actions

Output-triggered literal copying at home 19 raised coverage to 2883,
also raising shuffled coverage to 431. Check all 17 cyclic placements
of the demonstration alphabet and suppress one literal character at a
time in the original placement. Keep the rest of the rules unchanged.
Also isolate the outer and inner triggers. Compare with adding only
a literal i, a repeated character whose input index coincides with
inner vo at spoke 43. This is a diagnosis of a selected action on
the same material, with no independent validation.

## Exploratory check after rotating the Latin key

The original assignment led the 17 rotations. Removing literal i alone
cost 698 strips. A single Latin character in EVA transcription could be
only part of a sign. For the manuscript, keep the UNIT boundaries from
canon_alphabet inside each original word. Join the words as before.
First allow literal copying only for a complete one-character unit.
Then also require every stroke to start and end at a unit boundary.
Neither check constrains the internal join of two pieces within a stroke.
Compare all 17 alphabet rotations with ordinary reading in each case.

## Exploratory attribution after the boundary check

Of the 1133 gains, 951 require at least one literal copy of part of a
transcription unit. Individually protect each family of multi-character
units from such copies while permitting the others. Count losses from
2883. Families may overlap in the same path or substitute for each
other. Save one reproducible path on a lost strip for each family.
This is an audit of transcription dependence, not a reconstruction.

## Exploratory split after the family audit

Protect each multi-character a unit other than aiin separately.
The grouped loss was 652, compared with one for aiin. Keep the same
operator, paths and definition of loss. No claims about visual readings.
