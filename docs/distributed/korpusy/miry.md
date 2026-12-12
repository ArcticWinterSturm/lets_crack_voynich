# Measures: what is computed on each text

The third box of the [measurement system](../system.md). One function (`measured` in `scripts/metrics.py`) takes a text as paragraphs of lines of words and returns 38 numbers. The same function measures the manuscript and the output of a machine. The values for the manuscript are in the [tables](tabulky.md).

The first 21 measures are the sieve of facts (`scripts/archive/facts.py`), the remaining 17 come from the summary of machines (`scripts/archive/analysis/unglued_machines.py`). Where a measure subtracts chance, it says how.

## Signs and the word

| measure | what it says | how it is computed |
|---|---|---|
| bits per sign | how much information one sign carries | entropy of the sign given the previous one |
| firmness of sign positions | how firm a place in the word each sign has | share of the occurrences of a sign at its most frequent place |
| word length | average length | in signs of the transcription |
| spread of word length | how much the lengths differ | standard deviation, once on the first part of the text (sieve), once on the whole text |
| length of the twenty most frequent words | are frequent words shorter? | average length of the twenty most frequent against the average of the text; in languages below 1 |
| outside the pattern | how many words cannot be written as front piece + number of `e` + back piece | share of words |
| four most frequent cores | how much the text stands on a few cores | share of words that have one of the four most frequent cores |
| coupling of front and back piece | how much the back piece of a word depends on the front one | bits over a text shuffled by pages |

## Vocabulary

| measure | what it says | how it is computed |
|---|---|---|
| distinct words in the first 9,000 | size of the vocabulary | fixed length so that a half can be compared with the whole |
| of them once | how many distinct words occur only once | share of the distinct words |
| once of all words | how often a reader meets such a word | share of all words of the text |
| share of words written once | the same from the sieve | on the first 9,000 words |
| distinct words per word | richness of the vocabulary | on the first 9,000 words |
| entropy of words | how evenly the words alternate | on the first 20,000 words |
| coverage by the ten most frequent words | how much of the text ten words make up | on the first 12,000 words |
| words known from B | how many words of the text occur in language B of the same corpus | only an indication, it has no range |

## The seam between words

The end of a word and the beginning of the next depend on each other more strongly in the manuscript than in languages.

| measure | what it says | how it is computed |
|---|---|---|
| coupling across the space | last sign of a word → first sign of the next | bits, from the sieve |
| seam | the same, as it is measured for machines | bits over a text shuffled by pages |
| coupling inside a line | the seam only between words of the same line | millibits over shuffled pairs |
| coupling across the end of a line | the seam between the last word of a line and the first of the next | millibits; in the manuscript around zero |
| last sign against the word | what predicts the beginning of the next word better: the last sign, or the whole word? | ratio; above 1 the sign leads |
| `qok` after `-y` | what form the core in `k` has after a word in `-y` | share of `qok` among `k`, `ok`, `qok` |
| `ok` after `-n` | the same after a word in `-n` | share of `ok` |
| `ch` with a prefix | how often a core in `ch` has `o` or `qo` before it | share of words |
| ending → next core | what the ending of a word says about the core of the next | bits over shuffled blocks |

## Word order

| measure | what it says | how it is computed |
|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | bits per word on a text the model has not seen |
| core linkage | the same for the cores of words | bits |
| repeated pairs | how many pairs of neighbouring words repeat in the text | ratio against the same words shuffled |
| ABA chain | how often a word returns after one | ratio against a chain that knows only the last sign of the previous word |
| agreement of neighbours' endings | do neighbouring words have the same ending more often than by chance? | ratio against a shuffled page; in languages with an agreement of 1.4 to 1.7 |

## Page and sheet

| measure | what it says | how it is computed |
|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks? | blocks of 200 words, the twenty most frequent words; a coin toss gives 1 |
| preference for endings | what a block of a hundred words says about the ending of a word | millibits over shuffled words |
| sheet → back piece | the same for the back piece of a word and a block of 300 words | bits over shuffled blocks |
| own repeated words | does a section of 90 words have words that repeat only in it? | share of sections; measures the topic |
| words bound to a paragraph | do words keep to their section more than when dealt by chance? | ratio; 1 means no topic |
| once: line beginning against the inside | do words written once stand more often at the beginning of a line? | ratio of shares on lines with five or more words |

## Which measures hold in which form

Since 5 Oct 2026 every measure in every form of the text has to pass a check: does it tell the manuscript from its own signs from which someone has removed the words? Four such texts from language B (lines and word counts stay): signs shuffled inside each word; signs dealt across the whole text; words drawn sign by sign by one and by two previous signs. Each went through the layers of the form like a machine. A measure in a form **holds** when none of those four texts lies in the range of B (`scripts/archive/analysis/extreme_corpora.py earn`, output `data/extreme/corpora_run.txt`).

| form | measures of 36 that tell the manuscript from all four controls | only from signs shuffled in words | only from words drawn by two signs |
|---|---|---|---|
| as written | 11 | 24 | 17 |
| cleaned | 11 | 25 | 14 |
| carefully split | 14 | 29 | 17 |
| loosely split | 16 | 32 | 17 |
| standalone words | 14 | 27 | 15 |
| bucket corpus | 12 | 28 | 17 |
| to the end (study only) | 10 | 22 | 13 |

- **In all forms hold:** the seam (all three seam measures inside a line), `qok` after `-y`, `ok` after `-n`, preference for endings and sheet → back piece. These are properties of the text that neither the shape of the word nor the spaces produce.
- **The share of words written once** in the text as written and in the cleaned one does not tell the manuscript from words drawn by two previous signs (69 % against 65 %). After the careful and the loose cut and after the cut into standalone words it does. After the cut to the end it does not tell it from any control; that is why that form is not a measurement corpus.
- **Nowhere hold** (a text without words is always in range): bits per sign and firmness of positions (drawn words have them the same), the seam across the end of a line (the manuscript does not have it, nor do the controls), own repeated words, words bound to a section, word length. These are not bad measures; they only say "the machine must not spoil this", not "only the manuscript has this".
- **Word linkage** holds only after the cut: in the written text it is almost zero for the manuscript and for the texts without words too.
- After the cut to the end the seam is partly produced by the cut itself: a text with shuffled signs has 0.21 bit of seam after it (the manuscript 0.41), because neighbouring pieces of one word fit each other by the rule of the cut.

The count "the machine has N measures in range" is still computed from all 36. The check says which of them a claim that the machine can do something should lean on.

## What to know about the measures

- **Blocks instead of sheets.** A machine has no sheets, so here "sheet" is a block of 300 words and "paragraph" a section of 90 words. The real sheets of the manuscript are measured by one-off experiments.
- **Length of the text.** The vocabulary measures are taken on a fixed number of words. Entropy and coverage take the first part of the text, so a shorter sample (a half of A has 5,000 words) comes out differently because of length, not content.
- **The halves are not equally large.** They are divided by the number of paragraphs; the first half of B has 13,580 words, the second 9,504.
- **Merging of variants.** All measures read the text with the free variants of signs merged.
