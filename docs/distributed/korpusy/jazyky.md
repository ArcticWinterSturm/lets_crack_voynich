# Languages: real texts as a source

One of the text sources in the [measurement system](../system.md). Until 5 Oct 2026 the comparison with languages was always done against the manuscript as written, and the language texts did not go through the system at all. Now they take the same route as the machines: the same lines, the same set of measures, the same comparison. The results are in the [language results](vysledky_jazyku.md), the analysis in the [extreme corpora](../../pozorovani/krajni_korpusy.md#languages-by-the-same-route).

## Which texts

The folder `data/period` (overview in `docs/distributed/korpusy/jazyky_skupiny.md`). From each text the first 20,000 words, lowercase, without diacritics, in lines and paragraphs of the same length as in language B. The text must have at least 12,000 words.

The largest text of each of the 83 language groups is measured (four groups have no text that long: Cornish, Cuman, Lombard, Piedmontese). The remaining roughly 590 texts were not reached; a run of `metrics.py languages` picks up on them where it left off.

## Three forms

1. **As is.** Read against the table of the manuscript "as written".
2. **Glued by the manuscript's habit.** The space after a word drops out as often as the manuscript omits it after a word of the same length (1, 2, 3, 4 or more signs; separately for a word that is itself attached to the previous one). The habit is read off the careful reading of the manuscript and omits about 16 % of the spaces (the manuscript 17 %). It is again read against "as written", because the written manuscript is that glued text.
3. **Glued and split again.** The glued text goes through a careful cut learned on itself. In place of the word pattern, which the language does not have, there stands "one syllable" (consonants, vowels, consonants). Only texts in Latin script. Read against the table "carefully split".

The manuscript's own cuts (by the pattern of its word) cannot be applied to another script.

## A language damaged the same way as the manuscript

Forms 2 and 3 are an experiment with a known answer. For a language we know where the words end, so we can measure what the gluing and the cut do to the measures on their own, and how many boundaries come back.

- **A second gluing rule,** so that it is visible how much the result hangs on the rule: the most frequent short word of the text (up to three letters) is glued as often as the most frequent short word of the manuscript, the second as the second and so on; the other words as the other words of the manuscript. The two rules give almost the same numbers.
- **The cut returns fewer boundaries than for the manuscript.** On the language texts 58 % of the omitted spaces come back (second rule 50 %) and 5 % of the words that were not glued are split by the cut. The check of the cut on the manuscript itself gave 85 to 90 %; "one syllable" is a cruder substitute for the word pattern.
- **Controls:** the same text with the words shuffled and with the signs shuffled inside each word, by the same route.

## What to know about it

- **Eleven measures are tailored to the signs of the manuscript** (`qok` after `-y`, `ok` after `-n`, `ch` with a prefix, cores, front and back piece, preference for endings). On Latin script they are computed, but mean little; the results mark them and give the count also without them.
- **The lines are artificial.** The language text is broken after the same number of words as the manuscript, not where its own scribe broke it. The line-edge measures therefore say only "nothing there" for languages.
- **Common ground is missing.** The form that would depend neither on the spaces nor on the word pattern (spaces found again) [failed the check](korpusy.md#what-did-not-become-a-corpus).
